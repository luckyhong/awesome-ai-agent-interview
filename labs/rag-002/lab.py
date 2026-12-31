"""Lab: 分块大小与召回 —— 太小丢上下文，太大被稀释。

零依赖，python3 lab.py 直接跑。配套题目：questions/07-rag/02-chunking-strategies.md
玩具语料：6 篇文档，答案藏在《售后政策》里、跨 3 句话；
促销页满篇「退款」但没有答案。检索打分用最朴素的查询词密度，
这里只是词密度排序。覆盖率不是模型答案正确率或真实向量结果。
"""

QUERY = ["退款", "期限", "三十天"]
ANSWER_KEYS = ["退款", "期限", "三十天", "签收", "吊牌", "全额"]  # 完整答案要凑齐的词


def _sent(text: str) -> list:
    return text.split()


def build_corpus() -> list:
    target = [_sent(f"公司 政策 第{i}条 日常 运营 说明 员工 手册 内部 流程")
              for i in range(12)]
    target[5] = _sent("客户 申请 退款 时 客服 需要 先 核对 订单 编号")
    target[6] = _sent("退款 期限 从 签收 日 起算 最长 三十天 超过 不予")
    target[7] = _sent("三十天 内 保持 商品 完好 吊牌 未拆 可以 全额")
    docs = [("售后政策", target)]
    for d in range(3):
        docs.append((f"促销页{d}",
                     [_sent(f"促销 活动 第{i}期 退款 优惠 券 叠加 使用 说明 页")
                      for i in range(12)]))
    for d in range(2):
        docs.append((f"物流页{d}",
                     [_sent(f"物流 配送 第{i}区 时效 说明 仓库 发货 揽收 扫描")
                      for i in range(12)]))
    return docs


def chunk_words(words: list, size: int, overlap: int = 0) -> list:
    if size <= 0 or not 0 <= overlap < size:
        raise ValueError("require size > 0 and 0 <= overlap < size")
    out, step = [], size - overlap
    for i in range(0, len(words), step):
        out.append(words[i:i + size])
        if i + size >= len(words):
            break
    return out


def top1(size: int, overlap: int = 0, offset: int = 0) -> dict:
    """按查询词密度取第一名，报它来自哪篇、答案词凑齐了几成。"""
    if offset < 0:
        raise ValueError("offset must be nonnegative")
    best = None
    for name, doc in build_corpus():
        words = [w for s in doc for w in s]
        if name == "售后政策":
            words = ["中性"] * offset + words
        for c in chunk_words(words, size, overlap):
            density = sum(c.count(q) for q in QUERY) / len(c)
            if best is None or density > best["density"]:
                best = {"doc": name, "density": density, "chunk": c}
    best["completeness"] = sum(k in best["chunk"] for k in ANSWER_KEYS) / len(ANSWER_KEYS)
    return best


if __name__ == "__main__":
    print("查询「退款期限三十天」，不同分块大小下 top-1 的下场：")
    for size in (10, 30, 60, 120):
        r = top1(size)
        print(f"  块大小 {size:>3} 词  命中《{r['doc']}》  答案关键词覆盖 {r['completeness']:.0%}")
    print()
    print("10 词切太碎，命中了但条件句被切走；60 词起答案被稀释，促销页抢走第一名。")
    print("基线 30 词碰巧完整；改变偏移与 overlap：")
    for offset in (0, 25):
        for overlap in (0, 10):
            print(offset, overlap, f"{top1(30, overlap, offset)['completeness']:.0%}")
