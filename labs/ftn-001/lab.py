"""Lab: 缺的是知识，还是缺的是固定说法。玩具，不是真的微调。

知识库里补一条事实，回答就能用上，模型原来的说法不用改。
要把回答改成固定格式，得改模型自己的规则，检索补不上这个。
python3 lab.py
"""

KNOWLEDGE = {"年假": "入职满一年有 5 天年假"}


def answer_with_retrieval(question, knowledge):
    for key, fact in knowledge.items():
        if key in question:
            return fact
    return "资料里没有"


def answer_with_style(text, style):
    if style == "short":
        return "答：" + text
    return text


if __name__ == "__main__":
    print("检索前", answer_with_retrieval("年假有几天", {}))
    print("检索后", answer_with_retrieval("年假有几天", KNOWLEDGE))
    print("原来的说法", answer_with_style("5 天", "plain"))
    print("改成固定格式", answer_with_style("5 天", "short"))
