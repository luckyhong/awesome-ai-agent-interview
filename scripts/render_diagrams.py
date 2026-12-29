#!/usr/bin/env python3
"""把手绘风格图解渲成 PNG，并写出可再编辑的 .excalidraw 源文件。

用法：
  python3 scripts/render_diagrams.py

PNG 用本机中文字体栅格化，GitHub 上不依赖读者系统字体。
.excalidraw 可在 https://excalidraw.com 打开继续改。
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "diagrams"
FONT_PATH = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"

INK = "#2b2a28"
MUTED = "#5c584f"
PAPER = "#f6f0e4"
BOX = "#fffaf1"
ACCENT = "#b45309"
TEAL = "#0f6e62"
BLUE = "#1d4e89"


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_PATH, size=size, index=0)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    lines, cur = [], ""
    for ch in text:
        trial = cur + ch
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines or [""]


class Board:
    def __init__(self, w: int, h: int, seed: int, title: str):
        self.w, self.h = w, h
        self.rng = random.Random(seed)
        self.img = Image.new("RGB", (w, h), PAPER)
        self.draw = ImageDraw.Draw(self.img)
        self.elements = []
        self._id = 0
        self._grid()
        self.text(36, 22, title, 28, INK)

    def _nid(self) -> str:
        self._id += 1
        return f"el{self._id}"

    def _grid(self):
        # 很淡的格子，像白板纸，不抢内容
        for x in range(0, self.w, 28):
            self.draw.line([(x, 0), (x, self.h)], fill="#efe6d4", width=1)
        for y in range(0, self.h, 28):
            self.draw.line([(0, y), (self.w, y)], fill="#efe6d4", width=1)

    def _jitter(self, n=1.6):
        return self.rng.uniform(-n, n)

    def line(self, x1, y1, x2, y2, color=INK, width=3):
        pts = []
        steps = max(8, int(math.hypot(x2 - x1, y2 - y1) / 18))
        for i in range(steps + 1):
            t = i / steps
            pts.append((x1 + (x2 - x1) * t + self._jitter(), y1 + (y2 - y1) * t + self._jitter()))
        self.draw.line(pts, fill=color, width=width)
        self.elements.append({
            "id": self._nid(), "type": "line",
            "x": x1, "y": y1, "width": x2 - x1, "height": y2 - y1,
            "strokeColor": color, "backgroundColor": "transparent",
            "fillStyle": "solid", "strokeWidth": 2, "roughness": 1,
            "points": [[0, 0], [x2 - x1, y2 - y1]],
        })

    def arrow(self, x1, y1, x2, y2, color=INK):
        self.line(x1, y1, x2, y2, color=color, width=3)
        ang = math.atan2(y2 - y1, x2 - x1)
        size = 12
        p1 = (x2 - size * math.cos(ang - 0.45), y2 - size * math.sin(ang - 0.45))
        p2 = (x2 - size * math.cos(ang + 0.45), y2 - size * math.sin(ang + 0.45))
        self.draw.polygon([(x2, y2), p1, p2], fill=color)
        self.elements.append({
            "id": self._nid(), "type": "arrow",
            "x": x1, "y": y1, "width": x2 - x1, "height": y2 - y1,
            "strokeColor": color, "backgroundColor": "transparent",
            "fillStyle": "solid", "strokeWidth": 2, "roughness": 1,
            "points": [[0, 0], [x2 - x1, y2 - y1]],
        })

    def rect(self, x, y, w, h, fill=BOX, stroke=INK):
        self.draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=fill, outline=stroke, width=3)
        # 再描一圈歪一点的边，看起来像手画
        self.line(x + 2, y + 1, x + w - 2, y + self._jitter(1.2), stroke, 2)
        self.elements.append({
            "id": self._nid(), "type": "rectangle",
            "x": x, "y": y, "width": w, "height": h,
            "strokeColor": stroke, "backgroundColor": fill,
            "fillStyle": "solid", "strokeWidth": 2, "roughness": 1,
            "roundness": {"type": 3},
        })

    def text(self, x, y, text, size=20, color=INK):
        fnt = font(size)
        self.draw.text((x, y), text, font=fnt, fill=color)
        self.elements.append({
            "id": self._nid(), "type": "text",
            "x": x, "y": y, "width": max(40, len(text) * size), "height": size + 8,
            "strokeColor": color, "backgroundColor": "transparent",
            "fillStyle": "solid", "strokeWidth": 1, "roughness": 0,
            "text": text, "fontSize": size, "fontFamily": 1,
            "textAlign": "left", "verticalAlign": "top",
        })

    def box_text(self, x, y, w, h, title, body="", fill=BOX, stroke=INK, title_size=20):
        self.rect(x, y, w, h, fill=fill, stroke=stroke)
        self.text(x + 14, y + 10, title, title_size, stroke if stroke != INK else INK)
        if body:
            fnt = font(16)
            yy = y + 40
            for line in wrap(self.draw, body, fnt, w - 28):
                self.draw.text((x + 14, yy), line, font=fnt, fill=MUTED)
                yy += 22

    def note(self, x, y, text, color=ACCENT):
        self.text(x, y, text, 16, color)

    def save(self, stem: str):
        OUT.mkdir(parents=True, exist_ok=True)
        png = OUT / f"{stem}.png"
        src = OUT / f"{stem}.excalidraw"
        self.img.save(png, "PNG")
        payload = {
            "type": "excalidraw",
            "version": 2,
            "source": "awesome-ai-agent-interview",
            "elements": self.elements,
            "appState": {"viewBackgroundColor": PAPER, "gridSize": None},
            "files": {},
        }
        src.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"wrote {png.relative_to(ROOT)}  {src.relative_to(ROOT)}")


def react_vs_plan():
    b = Board(1400, 860, 11, "ReAct 和 Plan-and-Execute，差在「计划什么时候改」")
    b.note(36, 64, "左边：走一步看一步。右边：先把步骤写完，再动手。")

    b.text(48, 110, "ReAct：边想边做", 22, TEAL)
    steps = [
        (48, 160, "1 想", "先判断下一步\n要不要查、查什么"),
        (300, 160, "2 做", "真的去调工具\n搜索 / 查库 / 跑代码"),
        (552, 160, "3 看", "把工具返回的结果\n写回上下文"),
        (300, 340, "4 再想", "根据刚才看到的\n决定继续还是收工"),
    ]
    for x, y, t, body in steps:
        b.box_text(x, y, 220, 120, t, body.replace("\n", " "), fill="#e7f4f1", stroke=TEAL)
    b.arrow(268, 220, 300, 220, TEAL)
    b.arrow(520, 220, 552, 220, TEAL)
    b.arrow(662, 280, 520, 360, TEAL)
    b.arrow(300, 400, 158, 280, TEAL)
    b.note(48, 500, "适合：答案事先不知道，下一步取决于刚才搜到了什么。")
    b.note(48, 528, "代价：每一步都可能再调一次模型，又慢又贵。")

    b.text(860, 110, "Plan-and-Execute：先规划再执行", 22, ACCENT)
    b.box_text(860, 160, 480, 90, "1 先写出完整计划", "步骤 1 / 步骤 2 / 步骤 3，最好能给人看一眼", fill="#fff4e8", stroke=ACCENT)
    b.arrow(1100, 250, 1100, 280, ACCENT)
    b.box_text(860, 280, 150, 100, "2 做步骤1", "可并行的就并行", fill="#fff4e8", stroke=ACCENT)
    b.box_text(1025, 280, 150, 100, "3 做步骤2", "", fill="#fff4e8", stroke=ACCENT)
    b.box_text(1190, 280, 150, 100, "4 做步骤3", "", fill="#fff4e8", stroke=ACCENT)
    b.arrow(1100, 380, 1100, 420, ACCENT)
    b.box_text(860, 420, 480, 90, "5 对不上就重新规划", "工具报错、结果空了，再回到第 1 步", fill="#fff4e8", stroke=ACCENT)
    b.note(860, 530, "适合：步骤事先大体清楚，要控成本和风险。")
    b.note(860, 558, "坑：开头信息不够，计划会过期，必须留 re-plan。")

    b.box_text(48, 620, 1290, 190, "面试时怎么收",
               "别说 Plan-and-Execute 就是 Plan-and-Solve。后者是提示技巧：让模型先列解题计划再作答，没有工具循环。工程上的 Plan-and-Execute 是规划器和执行器拆开。真做过的人会补一句：顶层先规划，子任务里再用 ReAct 处理意外。",
               fill="#fffaf1", stroke=INK, title_size=22)
    b.save("agt-001-react-vs-plan")


def agent_loop():
    b = Board(1400, 820, 22, "Agent Loop：一个带刹车的 while")
    b.note(36, 64, "模型自己没有记忆。每一圈都把当前状态重新喂进去。")
    boxes = [
        (60, 160, "1 看状态", "用户的话 + 历史 + 上次工具结果"),
        (400, 160, "2 模型决定", "直接回答，或者提出要调哪个工具"),
        (740, 160, "3 代码执行", "校验参数，真正去跑，模型碰不到副作用"),
        (1080, 160, "4 写回结果", "Observation 进状态，准备下一圈"),
    ]
    for x, y, t, body in boxes:
        b.box_text(x, y, 260, 140, t, body, fill="#eef3fb", stroke=BLUE)
    b.arrow(320, 230, 400, 230, BLUE)
    b.arrow(660, 230, 740, 230, BLUE)
    b.arrow(1000, 230, 1080, 230, BLUE)

    b.box_text(400, 400, 600, 130, "5 刹车：三种停法",
               "模型给出最终答案；步数到上限；下一步是高风险操作，先停下来问人。",
               fill="#fff4e8", stroke=ACCENT)
    b.arrow(1210, 300, 1000, 430, ACCENT)
    b.arrow(400, 465, 190, 300, TEAL)
    b.note(60, 560, "没停，就回到第 1 步。停了，把结果交给用户。")

    b.box_text(60, 610, 1280, 160, "容易讲错的一句",
               "这不是更聪明的 if-else。if-else 的分支是你事先写死的；Loop 里「下一步做什么」是模型当场决定的。代码只负责执行、校验和踩刹车。状态一直涨，先给工具结果瘦身，再摘要，最后才把历史卸到外部存储。",
               fill="#fffaf1")
    b.save("agt-002-agent-loop")


def function_calling():
    b = Board(1400, 780, 33, "Function Calling：模型只填单，跑腿的是你的代码")
    steps = [
        (50, 140, "1 你先登记工具", "名字、干什么用、参数 schema。这段说明会进模型上下文。"),
        (390, 140, "2 模型决定调不调", "它输出的是一段结构化请求：调哪个、传什么。还没执行。"),
        (730, 140, "3 你的代码执行", "先校验，再查库或发请求。权限和确认都卡在这里。"),
        (1070, 140, "4 结果喂回去", "Observation 进下一轮。模型再决定继续调，还是给用户答案。"),
    ]
    for x, y, t, body in steps:
        b.box_text(x, y, 290, 180, t, body, fill="#e7f4f1", stroke=TEAL)
    b.arrow(340, 230, 390, 230, TEAL)
    b.arrow(680, 230, 730, 230, TEAL)
    b.arrow(1020, 230, 1070, 230, TEAL)
    b.arrow(1215, 320, 1215, 400, TEAL)
    b.arrow(1215, 400, 535, 400, TEAL)
    b.arrow(535, 400, 535, 320, TEAL)
    b.note(560, 410, "没结束，就带着结果回到第 2 步")

    b.box_text(50, 480, 1300, 240, "安全边界就这一句",
               "模型从头到尾没有真的联网、没有真的改数据库。它只是写出「我想调用」。所以 schema 校验、最小权限、高风险操作的人工确认，都必须写在你的代码里。写在提示词里的「请先询问用户」，模型可以不听。一次要调三个工具时：互不依赖的可以并行，有依赖的串行；写操作我默认不并行。",
               fill="#fffaf1", title_size=22)
    b.save("tol-001-function-calling")


def rag_pipeline():
    b = Board(1400, 900, 44, "RAG 两条线：上面建库，下面答题")
    b.text(50, 110, "离线：先把资料变成能搜的库", 22, TEAL)
    offline = [
        (50, 160, "1 解析", "PDF / 网页先变成干净文本。表格解析错了，后面全白做。"),
        (380, 160, "2 切块", "切成能检索的小段。太大搜不准，太小没上下文。"),
        (710, 160, "3 向量化", "每段变成一串数字，意思近的向量也近。"),
        (1040, 160, "4 入库", "向量和原文一起存进向量库，建好索引。"),
    ]
    for x, y, t, body in offline:
        b.box_text(x, y, 300, 150, t, body, fill="#e7f4f1", stroke=TEAL)
    b.arrow(350, 235, 380, 235, TEAL)
    b.arrow(680, 235, 710, 235, TEAL)
    b.arrow(1010, 235, 1040, 235, TEAL)

    b.text(50, 360, "在线：用户问一句，系统走一趟", 22, ACCENT)
    online = [
        (50, 410, "5 理解问题", "必要时改写口语，或拆成几个子问题。"),
        (380, 410, "6 检索", "向量搜意思，关键词搜专有名词。两路结果再合并。"),
        (710, 410, "7 精排", "初筛可能有几十段，用更贵的模型把最相关的排到前面。"),
        (1040, 410, "8 生成", "只把留下的片段塞进提示词，并要求标出处。"),
    ]
    for x, y, t, body in online:
        b.box_text(x, y, 300, 150, t, body, fill="#fff4e8", stroke=ACCENT)
    b.arrow(350, 485, 380, 485, ACCENT)
    b.arrow(680, 485, 710, 485, ACCENT)
    b.arrow(1010, 485, 1040, 485, ACCENT)
    b.arrow(1190, 310, 530, 410, BLUE)
    b.note(860, 330, "第 6 步从库里取")

    b.box_text(50, 610, 1300, 240, "先问一句：这库真的需要 RAG 吗",
               "资料不到大约 20 万 token，先考虑整份塞进提示词并做缓存，往往更简单也更准。真上了 RAG，评估要拆开：检索看该召回的段落回来没有，生成看回答有没有超出材料。Anthropic 那组数要分层记：纯向量失败率 5.7%，只加 Contextual Embeddings 到 3.7%，再加 Contextual BM25 到 2.9%，再加 Rerank 到 1.9%。",
               fill="#fffaf1", title_size=22)
    b.save("rag-001-pipeline")


def mcp_arch():
    b = Board(1400, 860, 55, "MCP：Host 里住着 Client，一个 Client 只连一个 Server")
    b.box_text(60, 140, 560, 400, "Host  用户打开的那个应用",
               "IDE、聊天窗口都算。它管界面和权限，决定连哪些外部能力。",
               fill="#eef3fb", stroke=BLUE, title_size=22)
    b.box_text(100, 250, 220, 110, "Client 1", "只连右边的 Server A", fill="#fffaf1", stroke=BLUE)
    b.box_text(100, 390, 220, 110, "Client 2", "只连右边的 Server B", fill="#fffaf1", stroke=BLUE)

    b.box_text(820, 180, 500, 150, "Server A  比如 GitHub",
               "Tools：创建 Issue。Resources：读某个文件。Prompts：预置的模板。",
               fill="#e7f4f1", stroke=TEAL)
    b.box_text(820, 390, 500, 150, "Server B  比如本地文件夹",
               "同样三类能力。挂了只影响它自己，别让 Host 等所有 Server 到齐才开口。",
               fill="#fff4e8", stroke=ACCENT)
    b.arrow(320, 305, 820, 255, TEAL)
    b.arrow(320, 445, 820, 465, ACCENT)

    b.box_text(60, 600, 1260, 210, "2026-07-28 之后，别再背握手",
               "现行规范是无状态的：没有 initialize，没有会话 ID。每个请求自己带上协议版本和客户端能力，能力发现走 server/discover。老教程里的握手是 2025 版。Tools 由模型决定调不调，Resources 由应用决定读不读，Prompts 由用户点不点——这三个「谁驱动」比背名词有用。",
               fill="#fffaf1", title_size=22)
    b.save("mcp-002-architecture")


def memory():
    b = Board(1400, 860, 66, "记忆三层：模型当场看见的，只是最上面那一层")
    b.box_text(80, 140, 1120, 140, "1 工作记忆  ·  这一次调用真正看见的内容",
               "系统提示、当前对话、刚返回的工具结果。窗口再大也有限。别的层必须先被捞进这里，才能影响回答。",
               fill="#eef3fb", stroke=BLUE, title_size=22)
    b.box_text(80, 320, 1120, 140, "2 短期记忆  ·  这一场会话的全部历史",
               "可能已经比窗口长，所以会被裁剪、摘要，或放到会话存储里。新开一场对话，这层通常就没了。",
               fill="#e7f4f1", stroke=TEAL, title_size=22)
    b.box_text(80, 500, 1120, 140, "3 长期记忆  ·  跨会话还在的东西",
               "用户偏好、反复出现的事实、上次踩过的坑。存在库里，用的时候再检索回来。不是所有短期内容都配写进去。",
               fill="#fff4e8", stroke=ACCENT, title_size=22)
    b.arrow(700, 280, 700, 320, TEAL)
    b.arrow(700, 460, 700, 500, ACCENT)
    b.arrow(1260, 560, 1260, 200, BLUE)
    b.note(720, 292, "装不下就往下沉")
    b.note(720, 472, "值得留的才沉淀")
    b.note(1218, 248, "用时检索回来")
    b.box_text(80, 670, 1240, 150, "面试时补一句就够用",
               "长期记忆现在常再拆三类：语义是事实，情景是经历，程序是做法。产品分数别直接比，答题模型和裁判口径往往不一样。",
               fill="#fffaf1", title_size=22)
    b.save("mem-001-hierarchy")


def multi_agent():
    b = Board(1400, 880, 77, "多 Agent：先问写操作能不能拆开，再谈要几个角色")
    b.box_text(500, 120, 400, 100, "Supervisor 主管", "拆任务、派活、收结果。子 Agent 之间不直接聊。", fill="#eef3fb", stroke=BLUE)
    b.box_text(80, 360, 360, 120, "研究员", "只负责查资料，把发现交回主管", fill="#e7f4f1", stroke=TEAL)
    b.box_text(520, 360, 360, 120, "写作者", "只负责成文。写操作尽量留在一条线上", fill="#fff4e8", stroke=ACCENT)
    b.box_text(960, 360, 360, 120, "校验者", "换一个干净上下文来挑错", fill="#fffaf1", stroke=INK)
    b.arrow(560, 220, 260, 360, TEAL)
    b.arrow(700, 220, 700, 360, ACCENT)
    b.arrow(840, 220, 1140, 360, INK)
    b.note(300, 280, "派活")
    b.note(710, 280, "派活")
    b.note(1000, 280, "派活")
    b.arrow(260, 360, 540, 220, TEAL)
    b.arrow(700, 360, 700, 220, ACCENT)
    b.arrow(1140, 360, 860, 220, INK)

    b.box_text(80, 540, 1240, 140, "另外三种，面试提一句就行",
               "Pipeline：顺序写死，上一个的输出就是下一个的输入。Blackboard：大家盯一块共享状态，谁能做谁上，难调试。辩论：多个角色互相挑刺，成本成倍涨。",
               fill="#fffaf1", title_size=22)
    b.box_text(80, 710, 1240, 130, "2026 年更要紧的一句",
               "无结构的一群 Agent 一起改同一份东西，很容易各改各的。跑通的形态通常是：多个 Agent 贡献判断，真正落笔的写操作保持单线程。",
               fill="#fff4e8", stroke=ACCENT, title_size=22)
    b.save("mas-001-supervisor")


def main():
    react_vs_plan()
    agent_loop()
    function_calling()
    rag_pipeline()
    mcp_arch()
    memory()
    multi_agent()


if __name__ == "__main__":
    main()
