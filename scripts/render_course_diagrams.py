#!/usr/bin/env python3
"""Editable bilingual whiteboard diagrams for the Knowledge & Action Agent.

Requires fonttools, LXGW WenKai Regular 1.531 and Caveat Regular (SIL OFL 1.1).
See the fonts listed in render_readme_diagram.py.
Usage: python scripts/render_course_diagrams.py /path/to/WenKai.ttf /path/to/Caveat.ttf

All node geometry, pen strokes and label text are defined here. SVG lettering is
outlined so a reader needs neither the fonts nor Mermaid.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from html import escape
from math import hypot
from pathlib import Path
import sys
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from render_readme_diagram import STYLE

OUT = Path(__file__).resolve().parents[1] / "projects" / "knowledge-action-agent" / "diagrams"


@dataclass
class Sketch:
    name: str
    height: int
    title: tuple[str, str]
    description: tuple[str, str]
    strokes: list[str] = field(default_factory=list)
    labels: list[tuple] = field(default_factory=list)

    def path(self, data, color="pen", dashed=False):
        dash = ' stroke-dasharray="8 6"' if dashed else ""
        self.strokes.append(f'<path class="{color}" d="{data}"{dash}/>')

    def box(self, x, y, w, h, color="pen", dashed=False):
        # Slightly uneven whiteboard borders; text never depends on box fill.
        a, b = x + w, y + h
        self.path(f"M{x} {y+1} Q{x+w/2:.1f} {y-3} {a-2} {y+1} "
                  f"L{a} {b-2} Q{x+w/2:.1f} {b+2} {x+1} {b} Z", color, dashed)
        if not dashed:
            self.path(f"M{x+4} {y+4} Q{x+w/2:.1f} {y+1} {a-6} {y+4}", "echo")

    def arrow(self, points, color="pen", dashed=False, start=False, end=True):
        data = f"M{points[0][0]} {points[0][1]}"
        for (x0,y0),(x,y) in zip(points, points[1:]):
            # Shallow quadratic wobble on long straight segments.
            dx,dy=x-x0,y-y0
            length=hypot(dx,dy)
            if length == 0:
                continue
            wobble=min(2.2,length/16)
            mx,my=(x+x0)/2-dy/length*wobble,(y+y0)/2+dx/length*wobble
            data+=f" Q{mx:.1f} {my:.1f} {x} {y}"
        self.path(data,color,dashed)
        for p,q in ([ (points[-2],points[-1]) ] if end else []) + ([(points[1],points[0])] if start else []):
            dx,dy=q[0]-p[0],q[1]-p[1]
            length=hypot(dx,dy)
            if not length:
                continue
            u,v=dx/length,dy/length
            bx,by=q[0]-10*u,q[1]-10*v
            self.path(f"M{bx-6*v:.1f} {by+6*u:.1f} L{q[0]} {q[1]} {bx+6*v:.1f} {by-6*u:.1f}",color)

    def label(self,x,y,size,zh,en,color="ink",angle=0,maxw=None):
        self.labels.append((x,y,size,color,angle,zh,en,maxw))

    def underline(self,x1,x2,y,color="accent"):
        self.path(f"M{x1} {y} Q{(x1+x2)/2:.1f} {y-3} {x2} {y-1}",color)


def target():
    s=Sketch("target-architecture",665,("最终目标架构（设计稿）","Target architecture (planned)"),
        ("用户通过 CLI 或 Web/API 获取可信身份；运行时组织任务和状态，连接模型、任务事件及检查点，查询有版本的证据，执行前独立校验权限及审批。拒绝或暂停不调用工具，实际业务结果回填；SQLite 保存业务状态及回执，Trace 和 Eval 贯穿流程。本图为未来设计，并非全部已实现。",
         "The CLI/Web enters through an API and trusted identity. The runtime uses model, durable task state, checkpoint and versioned evidence. The application checks authorization and approval before business tools. Denial or pause does not execute; observed results return, and SQLite stores business state and receipts. Trace and evaluation span the workflow. This is a target, not completed implementation."))
    s.label(310,30,28,"目标架构 · 尚未完整实现","Target architecture · planned","blue",-.7,560)
    s.label(310,68,28,"用户 · CLI / Web","User · CLI / Web","ink",-.6,350)
    s.arrow([(310,73),(310,101)],start=True)
    s.box(165,101,290,58)
    s.label(310,128,28,"API 与可信身份","API + trusted identity",maxw=265)
    s.label(310,150,21,"应用建立身份","App establishes identity","note",.4,260)
    s.arrow([(310,160),(310,188)],start=True)
    s.box(164,189,292,66,"accent")
    s.label(310,216,30,"Agent 运行时","Agent runtime","blue",-.7,280)
    s.label(310,242,23,"任务 · 决策 · 状态","Task · decisions · state","note",.5,275)
    s.box(14,190,112,63)
    s.label(70,219,26,"语言模型","Model",maxw=105)
    s.label(70,242,20,"提出建议","Proposes","note",0,104)
    s.arrow([(126,212),(164,212)],start=True)
    s.box(492,190,114,63)
    s.label(549,216,23,"任务 / 事件","Tasks / events",maxw=108)
    s.label(549,240,21,"检查点","Checkpoint","note",.4,104)
    s.arrow([(456,212),(492,212)],start=True)
    # Evidence request and return, distinct from the tool branch.
    s.arrow([(195,255),(195,278),(134,278),(134,314)])
    s.arrow([(228,314),(228,255)],"accent")
    s.box(42,315,211,62)
    s.label(148,344,30,"证据检索","Retrieval",maxw=197)
    s.label(148,367,22,"按权限筛选","Filter by access","note",.4,200)
    s.arrow([(134,377),(134,428)])
    s.arrow([(164,428),(164,377)],"accent")
    s.box(42,430,211,56)
    s.label(148,456,29,"版本化文档","Versioned docs",maxw=197)
    s.label(148,477,22,"引用可定位","Citable passages","note",0,197)
    # Tool request and authorization.
    s.arrow([(391,255),(391,278),(440,278),(440,314)])
    s.box(342,315,228,62,"accent")
    s.label(456,343,29,"执行前检查","Tool gate","blue",-.7,210)
    s.label(456,367,22,"参数 · 权限 · 审批","Args · access · approval","note",0,216)
    s.arrow([(415,378),(415,429)],"accent")
    s.label(371,405,20,"允许","Allow","blue",-.5,68)
    s.arrow([(527,377),(558,389)],"stop")
    s.label(557,413,24,"暂停 / 拒绝","Pause / deny","red",-.9,118)
    s.label(557,438,21,"无工具调用","No call","red",.5,118)
    s.box(337,430,155,57)
    s.label(414,457,27,"业务工具","Business tools",maxw=145)
    s.label(414,479,21,"实际执行","Execute","note",.4,145)
    s.arrow([(337,458),(303,458),(303,255)],"accent")
    s.label(289,359,22,"实际结果","Observed result","blue",-90,180)
    s.arrow([(419,488),(419,530)])
    s.box(320,532,198,56)
    s.label(419,557,27,"SQLite","SQLite",maxw=188)
    s.label(419,580,22,"业务状态及回执","State + receipt","note",.5,185)
    s.path("M53 616 Q310 613 574 616","echo")
    s.label(310,645,25,"贯穿：Trace 与 Eval","Across the run: Trace + Eval","note",-.7,540)
    return s


def week_one():
    s=Sketch("week-one",585,("第一周实际架构","Week-one implemented architecture"),
        ("D01–D05 的命令行输入由应用验证，模型接口选择本地副本或明确启用的 REST 适配器；只选择一个。原始响应回到应用，严格校验以后组装未核验结果。评测以固定夹具运行，真实模型未由维护者调用。尚无检索、工具或持久化。",
         "D01–D05 CLI input is validated by the application. The model interface chooses one implementation: offline fixture or explicitly enabled REST adapter. Raw responses return for strict validation and an unverified application Result. Evaluation uses frozen fixtures; no maintainer live model call. Retrieval, tools and persistence are not present yet."))
    s.label(310,35,29,"D05 · 第一周收尾架构","D05 · Week-one architecture","blue",-.6,560)
    s.box(55,66,318,55)
    s.label(214,101,29,"CLI 输入 / 输出","CLI input / output",maxw=300)
    s.arrow([(214,122),(214,151)],start=True)
    s.box(55,152,318,75,"accent")
    s.label(214,180,30,"应用 · service.ask","App · service.ask","blue",-.8,305)
    s.label(214,210,24,"验证输入 · 限制调用次数","Validate input · bound attempts","note",.4,298)
    s.box(432,151,173,75)
    s.label(518,182,29,"模型接口","Model interface",maxw=165)
    s.label(518,211,23,"选择其一","Choose one","note",0,164)
    s.arrow([(373,178),(432,178)])
    s.arrow([(432,201),(373,201)],"accent")
    s.arrow([(475,226),(475,268)])
    s.box(429,269,177,62)
    s.label(518,297,29,"固定响应","Fixture",maxw=166)
    s.label(518,320,23,"默认离线","Offline default","note",.4,164)
    s.arrow([(566,226),(566,244),(611,244),(611,344),(566,344),(566,358)],"pen",True)
    s.box(429,358,177,65,"pen",True)
    s.label(518,387,27,"REST 适配器","REST adapter",maxw=165)
    s.label(518,412,21,"显式开启 · 未实测","Opt-in · untested","note",.4,166)
    s.arrow([(214,228),(214,278)],"accent")
    s.label(279,263,24,"原始响应","Raw reply","blue",.6,114)
    s.box(55,279,318,74)
    s.label(214,309,30,"严格解析","Strict parser",maxw=295)
    s.label(214,337,22,"kind / text","kind / text","note",.6,280)
    s.arrow([(214,354),(214,404)])
    s.box(55,405,318,72,"accent")
    s.label(214,435,30,"应用 Result","Application Result","blue",-.7,300)
    s.label(214,463,24,"verified = false","verified = false","note",.3,298)
    s.path("M43 155 Q34 156 36 183 L36 441 Q33 474 43 476","echo")
    s.label(24,317,21,"D05 独立评测","D05 separate eval","note",-90,216)
    s.path("M57 521 Q309 517 565 520","echo")
    s.label(310,555,25,"尚无：RAG / 工具 / 持久化","Not yet: RAG / tools / persistence","note",-.5,560)
    return s


def validation():
    s=Sketch("d03-validation",555,("D03：严格解析","D03: strict output validation"),
        ("原始响应首先检查 UTF-8 字节长度，再进行严格 JSON 解析（拒绝重复键和非有限数），再核验仅 kind/text、枚举和字符串长度。任何一步失败返回固定 invalid_response，不显示原始错误内容。通过也只得到 verified=false 的应用结果。",
         "Check raw UTF-8 byte size, strict JSON parsing (reject duplicate keys and nonfinite constants), then exact kind/text schema, enum and text bounds. Any failure yields a fixed invalid_response without raw upstream content. Passing still results in verified=false."))
    s.label(219,35,31,"模型原始响应","Raw model output","ink",-.7,360)
    s.arrow([(219,43),(219,72)])
    s.box(54,73,328,65)
    s.label(218,100,28,"① 字节上限","1. Byte limit",maxw=310)
    s.label(218,126,24,"UTF-8 ≤ 4096 字节","UTF-8 ≤ 4096 bytes","note",.4,312)
    s.arrow([(218,139),(218,183)])
    s.box(54,184,328,70)
    s.label(218,212,28,"② 严格 JSON 解析","2. Strict JSON parse",maxw=312)
    s.label(218,241,22,"拒绝重复键 / 非有限数","No duplicate keys / nonfinite values","note",.4,312)
    s.arrow([(218,255),(218,300)])
    s.box(54,301,328,77,"accent")
    s.label(218,329,28,"③ 校验 kind / text","3. Validate kind / text","blue",-.5,316)
    s.label(218,358,23,"字段 · 类型 · 长度","Fields · type · length","note",.3,310)
    for y in (105,218,337):
        s.arrow([(382,y),(443,y)],"stop")
    s.path("M443 105 Q446 225 443 337","stop")
    s.arrow([(443,337),(497,337)],"stop")
    s.label(511,272,24,"任一失败","Any failure","red",-.8,141)
    s.label(524,370,24,"固定错误","Fixed error","red",-.4,140)
    s.label(524,394,21,"invalid_response","invalid_response","red",0,165)
    s.label(524,421,22,"不回显原文","No raw output","note",.6,160)
    s.underline(467,582,433,"stop")
    s.arrow([(218,379),(218,432)],"accent")
    s.label(275,413,22,"合格","Valid","blue",.2,75)
    s.box(54,433,328,72)
    s.label(218,463,29,"应用 Result","Application Result",maxw=310)
    s.label(218,493,24,"verified = false","verified = false","blue",.4,310)
    s.label(310,538,25,"结构合法 ≠ 事实正确","Valid shape ≠ verified fact","note",-.4,556)
    return s


def retry():
    s=Sketch("d04-retry",655,("D04：有限重试","D04: bounded retry"),
        ("请求前检查尝试预算。预算为零不调用。每次 transport 观察成功响应或失败。仅对明确限流拒绝、有效 0–2 秒等待且还有预算的情形重试；其他情况停止并返回错误。提交状态未知的超时不自动重试，成功原始响应仍需校验。上限两次；图示为模拟预算 2，live 默认 1 次，不承诺费用。",
         "Check attempts budget before calling; zero means no call. Observe raw success or a transport failure. Retry only a confirmed rejected rate limit with valid 0–2 second delay and remaining budget. Other failures stop with an error. Unknown submission timeout is not retried. A successful raw response still needs validation. The mock example has budget 2; the live default is one attempt. At most two attempts; no cost guarantee."))
    s.label(310,30,28,"模拟示例 · 预算 2 次","Mock example · attempt budget 2","blue",-.5,550)
    s.box(57,63,302,64,"accent")
    s.label(208,90,28,"还有尝试预算？","Attempt budget left?","blue",-.6,281)
    s.label(208,116,22,"0–2 次","0–2 attempts","note",.5,278)
    s.arrow([(359,94),(428,94)],"stop")
    s.label(400,79,21,"0","Zero","red",0,60)
    s.label(521,94,25,"不调用","No call","red",-.6,156)
    s.label(521,120,22,"budget_exhausted","budget_exhausted","red",0,173)
    s.arrow([(208,127),(208,167)],"accent")
    s.box(57,168,302,65)
    s.label(208,196,28,"一次 transport","One transport call",maxw=285)
    s.label(208,221,22,"记录尝试次数","Count the attempt","note",.4,280)
    s.arrow([(359,201),(428,201)],"accent")
    s.label(400,183,21,"成功","Success","blue",0,75)
    s.label(521,205,25,"原始响应","Raw reply","blue",-.4,165)
    s.label(521,231,22,"交给校验","Validate next","note",.4,165)
    s.arrow([(208,233),(208,276)])
    s.label(252,260,22,"失败","Failure","note",0,80)
    s.box(57,277,302,69)
    s.label(208,305,28,"明确限流拒绝？","Confirmed rate limit?",maxw=284)
    s.label(208,333,22,"可信错误分类","Trusted error category","note",.4,280)
    s.arrow([(359,311),(428,311)],"stop")
    s.label(393,295,21,"否","No","red",0,64)
    s.label(520,307,26,"停止 · 不重试","Stop · no retry","red",-.5,174)
    s.label(520,336,21,"超时未知 / 其他错误","Unknown timeout / other","note",.6,180)
    s.arrow([(208,346),(208,393)],"accent")
    s.label(244,376,22,"是","Yes","blue",0,60)
    s.box(57,394,302,72)
    s.label(208,422,28,"预算与等待均合规？","Budget + wait valid?",maxw=285)
    s.label(208,452,24,"Retry-After 0–2 秒","Retry-After: 0–2 s","note",.5,280)
    s.arrow([(359,430),(428,430)],"stop")
    s.label(392,415,21,"否","No","red",0,64)
    s.label(520,430,26,"停止 · 返回错误","Stop · error","red",-.6,170)
    s.label(520,456,21,"不可重试 / 耗尽","Not retryable / exhausted","note",.5,180)
    s.arrow([(208,466),(208,516)],"accent")
    s.label(244,496,22,"是","Yes","blue",0,60)
    s.box(57,517,302,61,"accent")
    s.label(208,544,29,"等待 · 再尝试一次","Wait · retry once","blue",-.6,282)
    s.label(208,568,21,"测试注入 wait 函数","Inject wait in tests","note",.5,280)
    s.arrow([(57,548),(30,548),(30,201),(57,201)],"accent")
    s.path("M61 610 Q310 606 574 610","echo")
    s.label(310,640,25,"尝试次数上限 ≠ 最终费用保证","Attempt cap ≠ bill guarantee","note",-.5,555)
    return s


def week_two():
    s=Sketch("week-two",660,("第二周：从文档到证据","Week two: documents to evidence"),
      ("版本化合成资料先校验，按可信固定身份和当前版本筛选。搜索命令对可见片段作词法或固定向量排序；回答命令先限于单课程公开规则，再进行词法检索，仅引用完整原文，否则澄清或弃答。评测独立执行。没有生成模型调用。",
       "Validate versioned synthetic documents and filter by trusted fixture identity and active version. Search ranks visible chunks lexically or with fixed vectors; answer scopes to a single course's public policy before lexical retrieval, quoting only a complete original passage. Otherwise clarify or abstain. Evaluation is separate; no generative model call."))
    s.label(310,34,29,"D10 · 第二周收尾","D10 · Week-two checkpoint","blue",-.6,555)
    s.box(147,59,326,58)
    s.label(310,85,28,"版本化文档","Versioned documents",maxw=306)
    s.label(310,107,21,"合成资料 · 严格解析","Synthetic · validate","note",.4,306)
    s.arrow([(310,118),(310,146)])
    s.box(147,147,326,65,"accent")
    s.label(310,175,28,"先过滤 · 再检索","Filter before retrieval","blue",-.5,307)
    s.label(310,200,22,"当前版本 + 教学身份","Active version + fixture identity","note",.4,308)
    s.arrow([(473,178),(528,178)],"stop")
    s.label(552,158,20,"过期 / 不可见","Stale / invisible","red",0,128)
    s.label(552,204,21,"不排名","Not ranked","red",.4,125)
    s.arrow([(240,212),(240,237),(153,237),(153,245)])
    s.arrow([(380,212),(380,237),(467,237),(467,245)],"accent")
    s.label(153,260,23,"search：对照实验","search: comparison","note",-.4,266)
    s.label(467,260,23,"answer：规则查询","answer: rule lookup","blue",.4,267)
    s.box(22,274,262,66)
    s.label(153,301,28,"切块 · 词法或固定向量","Chunks · lexical or vectors",maxw=244)
    s.label(153,326,22,"同一可见候选集","Same eligible corpus","note",.4,246)
    s.box(336,274,262,66,"accent")
    s.label(467,301,28,"限定单课程公开规则","Scope one public policy","blue",-.6,243)
    s.label(467,326,21,"无 / 多课程：澄清","No / multiple: clarify","note",.4,244)
    s.arrow([(153,341),(153,382)])
    s.arrow([(467,341),(467,382)],"accent")
    s.box(22,383,262,62)
    s.label(153,409,28,"排序 · top-k","Rank · top-k",maxw=247)
    s.label(153,433,22,"候选不等于答案","Candidates ≠ answer","note",.4,248)
    s.box(336,383,262,62,"accent")
    s.label(467,410,28,"词法查找完整段落","Lexical · full passage","blue",-.5,246)
    s.label(467,433,21,"引用原文及偏移","Quote + source offsets","note",.4,246)
    s.arrow([(467,446),(467,478)],"accent")
    s.label(467,504,26,"完整：引用；缺失：弃答","Complete: quote / else abstain","blue",-.4,286)
    s.underline(337,594,518)
    s.path("M28 550 Q310 546 596 550","echo")
    s.label(310,580,26,"独立 evaluate：Recall@k + 回答门禁","Separate evaluate: Recall@k + answer gates","ink",-.4,570)
    s.label(310,625,23,"无真实 Embedding · 无生成模型调用","No real embeddings · no generation call","note",.4,570)
    return s


def chunk_window():
    s=Sketch("d07-chunk-offsets",450,("D07：字符窗口与引用偏移","D07: character windows and citation offsets"),
      ("原文九个 Unicode 字符，零基偏移 0 到 9。size=4、overlap=1 时，窗口是 [0,4)、[3,7)、[6,9)。块 ID 包含文档版本、段落索引、起止字符位置；从原文按同样的切片重建。不是字节或 token 偏移。",
       "A nine-character source has zero-based offsets 0 through 9. Size four and overlap one produce [0,4), [3,7), [6,9). Chunk ID includes document version, paragraph and character range; reconstruct by slicing the original. Offsets are not bytes or tokens."))
    s.label(310,34,29,"段落 0 · 9 个字符","Paragraph 0 · 9 characters","blue",-.5,550)
    chars_zh=["甲","乙","丙","a","b","c","丁","戊","己"]
    chars_en=["A","B","C","D","E","F","G","H","I"]
    for i in range(10):
        x=40+60*i
        s.label(x,82,23,str(i),str(i),"note",0,42)
        if i<9:
            s.box(x,92,59,45)
            s.label(x+30,123,25,chars_zh[i],chars_en[i],maxw=45)
    for x1,x2,y,zh,en in ((40,280,176,"[0, 4) · 第一块","[0, 4) · First"),
                          (220,460,256,"[3, 7) · 第二块","[3, 7) · Second"),
                          (400,580,336,"[6, 9) · 第三块","[6, 9) · Third")):
        s.path(f"M{x1} {y-13} L{x1} {y} Q{(x1+x2)/2} {y+4} {x2} {y} L{x2} {y-13}","accent")
        s.label((x1+x2)/2,y+31,25,zh,en,"blue",-.5,245)
    s.path("M220 139 L220 245 M280 139 L280 163 M400 139 L400 324 M460 139 L460 244","echo",True)
    s.label(490,181,23,"重叠 1 字符","Overlap 1 character","note",.4,210)
    s.arrow([(425,187),(265,187)],"pen",True)
    s.label(310,403,25,"引用 = 文档版本 + 段落 + [start, end)","Citation = version + paragraph + [start, end)","ink",-.4,563)
    s.label(310,434,20,"字符偏移，不是字节或 token","Character offsets, not bytes or tokens","note",.3,555)
    return s


def week_three():
    s=Sketch("week-three",755,("第三周：只读 Agent 执行循环","Week three: read-only agent loop"),
        ("先由应用分流意图并确定可信教学身份及课程。规则查询走 D10 引用；不支持或歧义直接退出。资格任务在上下文预算内调用脚本 planner，提出 tool call 或 finish。工具先校验名称、参数、范围和调用预算，再执行只读 handler 并记录真实观察；失败、连续三次同观察或预算耗尽退出。只有 finish 才由应用根据 ledger 求资格，证据不足则弃答。无真实模型调用。",
         "The app routes intent and establishes fixture identity/course. Policy lookup uses D10; unsupported or ambiguous requests exit. Eligibility invokes a scripted planner within context/model budgets; it proposes a tool call or finish. Validate name, args, scope and tool budget before a read-only handler; record actual observations. Failure, three consecutive identical observations or budget exhaustion stop. On finish the application computes eligibility from the ledger or abstains without evidence. No real model call."))
    s.label(310,30,29,"D15 · 有界只读 Agent","D15 · Bounded read-only agent","blue",-.6,560)
    s.box(61,58,286,58)
    s.label(204,84,28,"意图 + 可信任务范围","Intent + trusted scope",maxw=271)
    s.label(204,107,21,"固定身份 · 单一课程","Fixture identity · one course","note",.4,267)
    s.arrow([(347,86),(400,86)])
    s.label(497,76,23,"规则 / 澄清 / 弃答","Policy / clarify / abstain","note",.2,203)
    s.label(497,106,22,"不进入循环","No loop","note",-.2,198)
    s.arrow([(204,117),(204,152)],"accent")
    s.box(61,153,286,68,"accent")
    s.label(204,180,28,"上下文 + 模型预算","Context + model budget","blue",-.5,270)
    s.label(204,207,22,"脚本 planner · 提议","Scripted planner · propose","note",.3,266)
    s.arrow([(347,185),(399,185)],"accent")
    s.label(375,170,20,"finish","finish","blue",-.2,82)
    s.box(401,158,203,104,"accent")
    s.label(502,186,26,"应用计算资格","App computes eligibility","blue",-.5,185)
    s.label(502,211,20,"依据真实观察账本","Use observed ledger","note",.4,187)
    s.label(502,240,21,"缺证据：弃答","Missing: abstain","red",.1,187)
    s.arrow([(204,222),(204,269)])
    s.label(244,251,21,"call","call","note",0,72)
    s.box(61,270,286,70,"accent")
    s.label(204,297,28,"执行前校验","Validate before execute","blue",-.5,268)
    s.label(204,326,21,"名称 · 参数 · 范围 · 预算","Name · args · scope · budget","note",.4,270)
    s.arrow([(347,305),(400,305)],"stop")
    s.label(495,301,23,"非法 / 耗尽","Rejected / exhausted","red",-.4,200)
    s.label(495,330,22,"零额外工具调用","No additional tool call","red",.2,197)
    s.arrow([(204,341),(204,391)],"accent")
    s.box(61,392,286,63)
    s.label(204,419,29,"真实只读工具","Actual read-only handlers",maxw=270)
    s.label(204,444,21,"get_rule / get_progress","get_rule / get_progress","note",.4,266)
    s.arrow([(204,455),(204,502)],"accent")
    s.box(61,503,286,79,"accent")
    s.label(204,531,28,"保存真实观察","Record actual observation","blue",-.5,268)
    s.label(204,557,22,"调用 + 结果，完整一组","Call + result as one group","note",.4,268)
    s.arrow([(347,535),(401,535)],"stop")
    s.box(402,506,200,99,"stop")
    s.label(502,533,24,"错误 / 无进展","Error / no progress","red",-.4,186)
    s.label(502,557,20,"三次连续相同观察","3 identical groups in a row","note",.4,186)
    s.label(502,585,22,"停止，不假报成功","Stop; no fake success","red",0,186)
    s.arrow([(204,583),(204,624),(30,624),(30,188),(61,188)],"accent")
    s.label(115,613,23,"继续下一步","Next decision","blue",-.3,155)
    s.path("M61 665 Q310 659 560 665","echo")
    s.label(310,700,25,"模型提出动作，应用拥有事实与权限","Model proposes; app owns facts and authority","ink",-.4,560)
    s.label(310,736,22,"本地 fixture · 无真实模型或写入","Local fixture · no live model or writes","note",.3,560)
    return s


def context_groups():
    s=Sketch("d14-context-groups",500,("D14：上下文裁剪保留完整观察","D14: trim context, keep complete observations"),
        ("应用账本保留 G1、G2、G3，每组含工具调用与真实结果。模型视图始终包含固定身份、课程、权限约束；预算紧张时从最老的完整组开始删除，保留连续后缀 G2、G3。若最后一个组装不下则拒绝下一次模型调用。裁剪视图不删账本。预算为字符数，不是 token。",
         "The application ledger retains G1, G2, G3; each contains a tool call and observed result. The model view always includes identity, course and authority constraints. If over budget, remove oldest complete groups, retaining a contiguous suffix G2, G3. If even the latest group cannot fit, refuse the next model call. Trimming the view never erases the ledger. Budget uses characters, not tokens."))
    s.label(310,34,29,"应用账本 · 全部观察保留","Application ledger · all retained","blue",-.4,560)
    for i,x in enumerate((33,220,407),1):
        s.box(x,61,180,112)
        s.label(x+90,88,23,f"G{i}",f"G{i}","blue",-.3,160)
        s.label(x+90,117,24,"工具调用","Tool call",maxw=163)
        s.path(f"M{x+12} 126 Q{x+90} 123 {x+168} 126","echo")
        s.label(x+90,154,24,"实际结果","Observed result",maxw=166)
    s.arrow([(310,174),(310,218)],"accent")
    s.label(427,202,22,"复制，非删除账本","Copy; don't erase ledger","note",.4,226)
    s.box(31,219,558,65,"accent")
    s.label(310,246,28,"固定：身份 · 课程 · 权限约束","Pinned: identity · course · constraints","blue",-.4,530)
    s.label(310,271,20,"始终保留，先检查预算","Always retain; check budget first","note",.4,525)
    s.box(33,307,180,90,"stop",True)
    s.label(123,334,23,"丢弃 G1","Drop G1","red",-.3,166)
    s.label(123,368,21,"整组，不拆","Whole group","red",.3,166)
    for i,x in enumerate((220,407),2):
        s.box(x,307,180,90,"accent")
        s.label(x+90,333,23,f"G{i}",f"G{i}","blue",-.3,165)
        s.label(x+90,360,23,"调用 + 结果","Call + result",maxw=166)
        s.label(x+90,384,20,"完整保留","Retained intact","note",.4,166)
    s.path("M220 415 L220 428 Q405 431 587 428 L587 415","accent")
    s.label(405,454,24,"模型视图：连续后缀","Model view: contiguous suffix","blue",-.5,363)
    s.label(310,485,22,"末组装不下：拒绝下次模型调用","Latest group cannot fit: refuse next call","red",.3,570)
    return s


def report_approval():
    s=Sketch("d18-approval",605,("D18：确认哪一份报告","D18: approve the exact report"),
        ("只读 Agent 产生规则与进度观察，应用核验身份和授权后生成报告预览，不写数据库。主体、课程、任务、动作与完整内容参与摘要。人工审批入口持有用户看过的摘要，事务内再次核验授权并生成新预览；不匹配拒绝。匹配后保存意图和五分钟有效期；取消或拒绝不写报告。模型没有审批工具。",
         "The read-only agent produces observations. The app checks identity and grant, creates a preview without writing rows, and hashes the subject, course, task, action and content. The separate human approval entry compares the reviewed digest with the regenerated preview, rechecks access in a transaction, and refuses mismatches. Matching approval stores an intent with five-minute expiry. Cancellation or refusal writes no report. The model has no approval tool."))
    s.label(310,32,29,"确认的是哪一份报告？","Which report was approved?","blue",-.5,570)
    s.box(34,62,248,83)
    s.label(158,91,27,"D13 只读观察","D13 read-only observations",maxw=226)
    s.label(158,118,21,"规则 + 学习进度","Rule + learning progress","note",.3,220)
    s.arrow([(282,102),(330,102)],"accent")
    s.box(330,63,256,83,"accent")
    s.label(458,91,28,"应用生成预览","Application preview","blue",-.4,235)
    s.label(458,119,22,"数据库零写","No database writes","note",.3,235)
    s.arrow([(458,147),(458,185)],"accent")
    s.box(85,186,500,98)
    s.label(335,216,27,"规范化报告 + SHA-256 摘要","Canonical report + SHA-256 digest",maxw=468)
    s.label(335,249,22,"主体 · 课程 · 任务 · 动作 · 完整内容","Owner · course · task · action · full content","note",.3,470)
    s.arrow([(335,284),(335,326)])
    s.label(458,312,21,"人工检查报告","Human reviews report","note",-.3,210)
    s.box(85,327,500,87,"accent")
    s.label(335,355,27,"显式审批 · 重新校验","Explicit approval · revalidate","blue",-.5,460)
    s.label(335,387,21,"当前授权 + 最新摘要 + 任务状态","Current grant + fresh digest + task state","note",.3,470)
    s.arrow([(335,415),(335,464)],"accent")
    s.arrow([(85,371),(30,371),(30,445)],"stop")
    s.label(122,458,22,"变化 / 无权：拒绝","Changed / denied: refuse","red",-.3,210)
    s.box(211,465,374,82,"accent")
    s.label(398,494,27,"持久意图 · 300 秒","Durable intent · 300 seconds","blue",-.3,350)
    s.label(398,524,22,"只写审批元数据","Only approval metadata written","note",.3,350)
    s.label(310,580,25,"模型无审批工具；此时尚无业务报告","No model approval tool; no saved report yet","red",-.4,570)
    return s


def commit_boundary():
    s=Sketch("d19-commit-boundary",570,("D19：两处崩溃，两种恢复","D19: two crash points, two recovery paths"),
        ("审批已经持久化。重新验证授权、审批有效期及当前报告后，单一 SQLite 事务写报告、回执及 committed 状态。在 commit 之前退出子进程，再开库没有报告或回执，任务仍 approved；以有效审批重试。commit 后响应丢失，数据库已有两行且状态 committed；重新授权后查询原回执，不再次写入。只保证本地事务内的效果。",
         "Approval is already durable. Recheck grant, expiry and current report; one SQLite transaction writes report, receipt and committed state. If a child exits before commit, reopening shows no report or receipt and the intent stays approved; retry with valid approval. If the response is lost after commit, both rows and committed state persist; reauthorize and return the original receipt without another write. This guarantee covers the local transaction only."))
    s.label(310,34,29,"响应丢失 ≠ 提交失败","Lost response is not failed commit","blue",-.5,575)
    s.box(100,64,420,62)
    s.label(310,91,27,"已审批 · 再校验权限与内容","Approved · recheck grant and content",maxw=395)
    s.label(310,114,20,"未提交时必须未过期","Uncommitted: approval must be current","note",.4,395)
    s.arrow([(310,127),(310,164)],"accent")
    s.box(101,165,418,109,"accent")
    s.label(310,193,26,"同一个 SQLite 事务","One SQLite transaction","blue",-.3,390)
    s.label(310,223,23,"写报告 + 写回执 + committed","Store report + receipt + committed",maxw=389)
    s.label(310,253,20,"三者尚未提交","All still uncommitted","note",.3,380)
    s.arrow([(100,220),(36,220),(36,382)],"stop")
    s.label(88,291,23,"崩溃 1","Crash 1","red",-.4,110)
    s.arrow([(310,275),(310,310)],"accent")
    s.box(231,311,158,49,"accent")
    s.label(310,343,28,"COMMIT","COMMIT","blue",-.4,142)
    s.arrow([(390,334),(582,334),(582,382)],"stop")
    s.label(499,323,22,"崩溃 2 · 无回执响应","Crash 2 · no response","red",.4,196)
    s.box(22,383,278,126,"stop")
    s.label(161,411,26,"重新打开：未提交","Reopen: not committed","red",-.3,258)
    s.label(161,443,22,"报告 0，回执 0","0 reports, 0 receipts",maxw=250)
    s.label(161,470,21,"状态 approved","State: approved","note",.4,250)
    s.label(161,496,21,"有效审批可重试","Retry with valid approval","blue",-.3,250)
    s.box(320,383,278,126,"accent")
    s.label(459,411,26,"重新打开：已提交","Reopen: committed","blue",-.3,256)
    s.label(459,443,22,"报告 1，回执 1","1 report, 1 receipt",maxw=250)
    s.label(459,470,21,"状态 committed","State: committed","note",.4,250)
    s.label(459,496,21,"授权后找回原回执","Reauthorize; return receipt","blue",-.3,250)
    s.label(310,551,23,"本地事务的边界，不是外部服务原子性","Local transaction, not external atomicity","note",.3,568)
    return s


def lease_fence():
    s=Sketch("d23-lease-fence",560,("D23：租约必须在提交时有效","D23: validate the lease before commit"),
        ("任务领取由 SQLite 事务串行化。worker 1 获得租约 L1；到期后 worker 2 领取 L2。旧 L1 无法通过同一业务事务内的 fence 检查，报告、回执、成功事件均回滚。L2 仍有效且审批有效才可提交。业务与成功事件共用事务；取消未提交任务同样撤销租约。","SQLite transactions serialize claims. Worker 1 gets L1; after expiry worker 2 gets L2. A stale L1 fails the fence inside the business transaction, rolling back report, receipt and success event. L2 can commit only with a valid lease and approval. Effect and success event share a transaction; cancellation of pending work also invalidates the lease."))
    s.label(310,33,29,"谁还拥有提交权？","Who still owns the commit?","blue",-.5,570)
    s.box(38,66,238,74)
    s.label(157,94,27,"Worker 1","Worker 1",maxw=220)
    s.label(157,122,22,"领取 L1 · 到期","Claim L1 · expires","note",.3,220)
    s.box(344,66,238,74,"accent")
    s.label(463,94,27,"Worker 2","Worker 2","blue",-.3,222)
    s.label(463,122,22,"重新领取 L2","Reclaim L2","note",.3,222)
    s.arrow([(276,102),(344,102)],"stop",True)
    s.label(310,82,20,"到期","Expiry","red",.3,65)
    s.arrow([(157,141),(157,174),(224,174),(224,190)],"stop")
    s.arrow([(463,141),(463,174),(396,174),(396,190)],"accent")
    s.box(133,191,354,94,"accent")
    s.label(310,218,26,"业务事务内检查 fence","Fence inside write transaction","blue",-.4,332)
    s.label(310,247,21,"running · 当前 token · 未过期","running · current token · valid","note",.4,330)
    s.label(310,270,21,"还需当前授权与审批","Also grant + approval","note",0,330)
    s.arrow([(133,250),(65,250),(65,323)],"stop")
    s.arrow([(487,250),(555,250),(555,323)],"accent")
    s.box(16,324,282,124,"stop")
    s.label(157,353,26,"L1 拒绝：旧租约","L1 refused: stale lease","red",-.4,261)
    s.label(157,384,22,"回滚报告与回执","Roll back report + receipt",maxw=260)
    s.label(157,414,21,"不产生成功事件","No success event","red",.3,260)
    s.box(320,324,284,124,"accent")
    s.label(462,353,26,"L2 有效：提交","L2 valid: commit","blue",-.3,265)
    s.label(462,384,22,"报告 + 回执 + 状态","Report + receipt + state",maxw=260)
    s.label(462,414,21,"同一事务写成功事件","Success event in same tx","note",.3,265)
    s.label(310,495,24,"取消未提交任务也会撤销 lease","Cancel pending job also revokes lease","red",-.3,570)
    s.label(310,529,21,"本地固定租约 · 最多 3 次领取","Local fixed lease · at most 3 claims","note",.3,570)
    return s


def event_replay():
    s=Sketch("d24-event-replay",490,("D24：连接断开后按游标恢复","D24: reconnect by event cursor"),
        ("同一主体同一任务的 SQLite 事件依次为 1 queued、2 running、3 succeeded。浏览器完整消费 1 后断开，worker 继续提交。重连时发送 after=1，服务端重新检查当前权限、任务与游标，只回放 2、3。重复事件不追加，部分帧不推进 cursor。事件回放不会重新执行业务。",
         "SQLite stores ordered events for one owner/task: 1 queued, 2 running, 3 succeeded. The browser fully consumes 1 then disconnects while the worker commits. On reconnect it sends after=1. The server rechecks current access, task and cursor and replays only 2 and 3. Duplicate events do not append; an incomplete frame does not advance cursor. Replay never executes business work."))
    s.label(310,33,29,"连接断了，任务没断","Connection lost, task continues","blue",-.4,570)
    s.label(310,71,23,"持久事件 · 同一主体 / 同一任务","Durable events · same owner / task","note",.3,570)
    for i,(x,state) in enumerate(((33,"queued"),(220,"running"),(407,"succeeded")),1):
        s.box(x,88,180,76,"accent")
        s.label(x+90,116,25,str(i),str(i),"blue",-.4,165)
        s.label(x+90,145,24,state,state,maxw=164)
    s.arrow([(123,165),(123,224)],"accent")
    s.box(33,225,180,68)
    s.label(123,252,24,"消费事件 1","Consume event 1",maxw=165)
    s.label(123,278,21,"cursor = 1","cursor = 1","note",.2,165)
    s.arrow([(213,260),(300,260)],"stop",True)
    s.label(266,244,22,"断线","Offline","red",-.3,95)
    s.path("M295 250 L305 271 M302 247 L312 268","stop")
    s.arrow([(217,315),(217,180),(310,180),(310,164)],"accent",True)
    s.label(142,313,22,"重连 after=1","Reconnect after=1","blue",-.4,190)
    s.label(404,201,21,"复核授权与游标","Recheck grant + cursor","note",.3,166)
    s.arrow([(310,165),(310,335)],"accent")
    s.arrow([(497,165),(497,335)],"accent")
    s.box(220,336,367,69,"accent")
    s.label(403,364,25,"只回放 2、3","Replay only 2, 3","blue",-.4,340)
    s.label(403,390,21,"完整帧才推进 cursor","Advance only on complete frame","note",.4,338)
    s.label(310,458,24,"重放事件不重放业务写入","Replay events, not business effects","red",-.4,570)
    return s


def protocol_boundary():
    s=Sketch("d26-protocol-boundary", 456,
        ("D26：协议接入不会扩大权限", "D26: protocol does not grant authority"),
        ("可信启动配置固定 Bob；本地 stdio 传输调用，服务端只公布两种只读工具。参数校验和当前 grant 检查先于真实读取；撤销授权后同一会话仍拒绝。不能传身份、写工具或审批。",
         "Trusted launch fixes Bob; the local stdio transport carries calls to two read-only tools. Argument validation and current grant checks precede actual reads. Revocation blocks the same session. No identity argument, write tool or approval."))
    s.label(310,34,29,"协议不是授权","Protocol is not authority","blue",-.4,570)
    s.box(36,65,260,72)
    s.label(166,94,26,"本地 MCP client","Local MCP client",maxw=236)
    s.label(166,119,21,"可信启动固定 Bob","Trusted launch fixes Bob","note",.2,236)
    s.box(330,65,252,72)
    s.label(456,94,26,"stdio server","stdio server",maxw=230)
    s.label(456,119,21,"list / call","list / call","note",.3,230)
    s.arrow([(296,102),(330,102)],start=True)
    s.arrow([(456,138),(456,179)])
    s.box(134,180,447,92,"accent")
    s.label(357,210,27,"ReadBoundary","ReadBoundary","blue",-.5,425)
    s.label(357,239,22,"参数校验 + 当前 grant","Validate args + current grant","note",.2,420)
    s.label(357,259,20,"固定 actor · 事务内检查","Fixed actor · check in tx","note",0,415)
    s.arrow([(134,231),(53,231),(53,305)],"stop")
    s.box(17,306,215,86,"stop")
    s.label(125,337,24,"拒绝 · 零调用","Refuse · zero calls","red",-.3,200)
    s.label(125,369,21,"写工具 / 越权 / 撤销","Write / scope / revoked","note",.4,199)
    s.arrow([(456,273),(456,305)],"accent")
    s.box(308,306,274,86,"accent")
    s.label(445,336,25,"只读 ToolSession","Read-only ToolSession","blue",-.3,260)
    s.label(445,365,21,"get_rule / get_progress","get_rule / get_progress","note",.2,255)
    s.label(310,432,23,"本地合成数据 · 不开放写接口","Local fixtures · no write endpoint","note",.3,570)
    return s


def container_delivery():
    s=Sketch("d28-container-delivery",472,
        ("D28：本地容器与持久数据卷","D28: local containers and durable volume"),
        ("宿主浏览器只通过 127.0.0.1:8765 访问 API 容器。API 创建持久任务，worker 读取同一 SQLite 数据卷并提交报告与回执。重启容器不会删除卷；新教学令牌恢复原任务，不能把本地容器宣称为生产认证。",
         "The host browser accesses API only through 127.0.0.1:8765. API queues durable jobs; worker reads the same SQLite volume and commits report and receipt. Restart leaves the volume intact; reconnect with a new demo token. This is not production authentication."))
    s.label(310,34,29,"服务可以重启，数据要留下","Restart services, keep data","blue",-.4,570)
    s.label(310,73,25,"宿主机浏览器","Host browser",maxw=500)
    s.arrow([(310,78),(310,95),(164,95),(164,157)],"accent",start=True)
    s.label(429,94,21,"127.0.0.1:8765","127.0.0.1:8765","note",.2,230)
    s.box(27,115,567,230,"pen",True)
    s.label(427,142,24,"Compose · 本地网络","Compose · local network","note",.3,300)
    s.box(51,158,227,76,"accent")
    s.label(164,187,26,"API 容器","API container","blue",-.3,210)
    s.label(164,215,21,"预览 / 审批 / 入队","Preview / approve / enqueue","note",.2,210)
    s.box(343,158,227,76)
    s.label(456,187,26,"Worker 容器","Worker container",maxw=210)
    s.label(456,215,21,"领取 / 提交","Claim / commit","note",.2,210)
    s.arrow([(164,234),(164,273)],"accent",start=True)
    s.arrow([(456,234),(456,273)],"accent",start=True)
    s.box(87,274,446,52,"accent")
    s.label(310,306,26,"共享 /data · SQLite","Shared /data · SQLite","blue",-.3,420)
    s.arrow([(310,327),(310,370)],"accent")
    s.box(123,371,374,58,"accent")
    s.label(310,397,25,"命名卷 · 重启保留","Named volume · survives restart","blue",-.4,354)
    s.label(310,419,20,"报告与回执","Report + receipt","note",.3,354)
    s.label(310,456,23,"宿主机仅回环端口 · 非生产认证","Host loopback only · not production auth","red",.2,570)
    return s


def render(sketch, index, font_path):
    face = TTFont(font_path)
    glyphs = face.getGlyphSet()
    cmap = face.getBestCmap()
    units = face["head"].unitsPerEm
    defs, rows = {}, []
    for x, y, size, color, angle, zh, en, maxw in sketch.labels:
        label = (zh,en)[index]
        names = [cmap[ord(c)] for c in label]
        widths = [glyphs[n].width for n in names]
        scale = (size * (1.24 if index else 1))/units
        if maxw is not None:
            scale = min(scale, maxw/max(1,sum(widths)))
        # Both source label and path outlines are retained. Fit labels within
        # the allotted width; preview actual glyph bounds before publication.
        offset = -sum(widths)/2
        uses=[]
        for char,name,width in zip(label,names,widths):
            if not char.isspace():
                gid=f"g{face.getGlyphID(name)}"
                if gid not in defs:
                    pen=SVGPathPen(glyphs,ntos=lambda n:f"{n:.0f}")
                    glyphs[name].draw(pen)
                    defs[gid]=pen.getCommands()
                uses.append(f'<use href="#{gid}" xlink:href="#{gid}" x="{offset:.1f}"/>')
            offset+=width
        rows.append(f'<g class="{color}" aria-label="{escape(label)}" transform="translate({x} {y}) rotate({angle}) scale({scale:.6f} {-scale:.6f})"><title>{escape(label)}</title>{"".join(uses)}</g>')
    glyph_defs="\n".join(f'<path id="{gid}" d="{data}"/>' for gid,data in defs.items())
    label_groups="\n".join(rows)
    strokes="\n".join(sketch.strokes)
    height=round(sketch.height*680/620)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="680" height="{height}" viewBox="0 0 620 {sketch.height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(sketch.title[index])}</title>
<desc id="desc">{escape(sketch.description[index])}</desc>
<!-- Editable source: scripts/render_course_diagrams.py. Lettering: {"Caveat" if index else "LXGW WenKai"}, SIL OFL 1.1. -->
<style>{STYLE}</style>
<defs>
{glyph_defs}
</defs>
{strokes}
{label_groups}
</svg>
'''


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    for sketch in (target(),week_one(),validation(),retry(),week_two(),chunk_window(),week_three(),context_groups(),report_approval(),commit_boundary(),lease_fence(),event_replay(),protocol_boundary(),container_delivery()):
        for i,font_path in enumerate(sys.argv[1:]):
            dest=OUT/(sketch.name+(".en.svg" if i else ".svg"))
            dest.write_text(render(sketch,i,font_path),encoding="utf-8")
            print(dest.name)
