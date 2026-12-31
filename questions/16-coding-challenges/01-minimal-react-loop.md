<!-- question-metadata
---
id: COD-001
volume: 地基卷
chapter: 手写代码题
tracks: [agent, 应用]
difficulty: 3
evidence_level: official
verified_at: 2026-12-18
half_life_days: 180
lab: labs/cod-001/lab.py
asked_in_interviews: 0
---
-->

# Q1. 手写一个最简版的 ReAct Agent Loop

`地基卷` · `难度` ⭐⭐⭐ · `轨道` Agent/应用 · `证据` 官方一手 · `保质期` 2026-12-18 核验

## 30 秒速答

> 我的思路一句话：写一个带步数上限的循环，每轮把消息历史喂给模型，模型要么给最终答案、循环结束，要么请求调工具，我校验后执行、把结果写回历史、进入下一轮。模型自己不执行任何东西，执行权在我手里，所以工具不存在、参数不对、工具抛异常，我都转成一条观察结果喂回去，而不是让程序崩掉。

## 原理图解

我先把分工说清：模型只负责「下一步干什么」，我的代码负责「真的去干」。每一轮就三件事：问模型、判类型、执行并回填。

```mermaid
flowchart LR
    A[消息历史] --> B[问模型]
    B --> C{最终答案?}
    C -->|是| D[返回, 结束]
    C -->|否, 调工具| E[校验工具名和参数]
    E --> F[执行, 异常也转成观察]
    F --> A
    B -.-> G{步数到上限?}
    G -->|是| H[明确报失败]
```

下面这版我把模型调用做成参数 `call_llm` 传进来。好处很实在：面试时不用真连 API，塞一个假的 `call_llm` 就能跑通整条链路，测试也一样。真实项目里这个函数内部才去读 `os.environ` 里的 key、发请求、把厂商的响应格式翻译成 `ModelResponse`。

<details>
<summary>参考实现，先自己写再展开</summary>

```python
from dataclasses import dataclass, field


@dataclass
class ModelResponse:
    type: str                      # "final_answer" 或 "tool_call"
    content: str = ""              # final_answer 时的答案
    tool_name: str = ""            # tool_call 时的工具名
    tool_args: dict = field(default_factory=dict)


def run_agent_loop(user_input, tools, call_llm,
                   system_prompt="你是一个能调用工具的助手。",
                   max_steps=10):
    """tools: {工具名: callable}，callable 收 dict 参数、返回结果。
    call_llm: 收 (messages, 工具名列表)，返回 ModelResponse。"""
    if not user_input or not user_input.strip():
        raise ValueError("user_input 不能为空")
    if max_steps < 1:
        raise ValueError("max_steps 至少为 1")

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input},
    ]

    for _step in range(max_steps):
        response = call_llm(messages, list(tools.keys()))

        if response.type == "final_answer":
            return response.content

        if response.type != "tool_call":
            # 模型返回了没见过的类型：把问题喂回去让它纠正，
            # 而不是默默烧掉剩余步数
            messages.append({"role": "assistant", "content": str(response)})
            messages.append({"role": "user",
                             "content": "上一条响应格式不对，请给最终答案或工具调用。"})
            continue

        # 执行前先校验，不信任模型给的名字和参数天然合法
        if response.tool_name not in tools:
            observation = f"错误：工具 '{response.tool_name}' 不存在"
        elif not isinstance(response.tool_args, dict):
            observation = "错误：工具参数必须是对象（dict）"
        else:
            try:
                observation = str(tools[response.tool_name](response.tool_args))
            except Exception as e:
                observation = f"错误：工具执行失败 - {e}"

        # 调用请求和结果都写回历史，模型下一轮才知道自己干过什么
        messages.append({"role": "assistant",
                         "tool_call": {"name": response.tool_name,
                                       "args": response.tool_args}})
        messages.append({"role": "tool", "name": response.tool_name,
                         "content": observation})

    return "任务未能在最大步数内完成，请检查任务复杂度或调高步数上限。"
```

</details>

我盯住四个点写，其余都先砍掉：

1. **两条终止路径**：模型给最终答案，或者步数耗尽。前者正常结束，后者明确报失败，不静默截断。没有步数上限的循环，模型一旦原地打转，烧的是真金白银的 token（防死循环见 [03-agent-fundamentals/06](../03-agent-fundamentals/06-avoiding-loops-and-hallucinated-tools.md)）。
2. **校验在执行前**：模型幻觉出一个不存在的工具名，是常事。我的处理不是抛异常，而是把「工具不存在」当普通观察喂回去，它下一轮通常会换一个。
3. **工具异常不崩循环**：查天气的接口超时了，这对模型来说只是一条信息——「这次没查到」。转成观察，它可以重试、换工具，或者如实告诉用户。
4. **状态就是消息历史**：`messages` 一直在长。真实系统要配裁剪或摘要（见 [10-context-engineering/02](../10-context-engineering/02-context-window-management.md) 和本章 Q4），最简版先不加，但我会主动说出来，免得面试官以为我没意识到。

本地先跑 `labs/cod-001/lab.py`。里面的 `call_llm` 是假的，不连 API。`test_lab.py` 会检查直接回答、调工具、未知工具和步数上限。

`call_llm` 本身抛的网络异常我故意不吞。重试是另一层的事（本章 Q5），在这里捕获只会把问题藏起来。

## 追问链

**L1（概念层）**：为什么模型不自己执行工具，非要你写这个循环？
→ 因为模型只产出文本（或结构化请求），它没有手。厂商的 tool use 协议就是这么定的：模型发请求，我的代码执行，结果再喂回去。循环的所有权在我这边，步数、权限、审计也才管得住。

**L2（工程层）**：复杂度怎么样？一次返回多个并行工具调用怎么改？
→ 每轮一次模型调用，`max_steps` 就是调用次数上限；真正的成本在历史越滚越长，每轮重发的 token 近似随步数平方增长，所以长任务要裁剪历史。并行调用改法不大：`tool_call` 变 `tool_calls` 列表，逐个校验，互相独立的用线程池或异步并发执行，结果按调用 id 一一对应写回。循环骨架不动。重复调用检测我会再加一道：记下最近几次 `(工具名, 规范化参数)`，完全重复就提前打断并提示模型换思路，不等步数耗尽。

**L3（限时与边界验真）**：面试官当场改需求——空输入怎么办？工具返回一个 dict 不是字符串呢？模型连续返回乱格式呢？用户中途取消呢？
→ 空输入我在入口就拦了，抛 `ValueError`，不浪费一次模型调用。工具返回 dict 我用 `str()` 兜底，但我会补一句：生产里应该 `json.dumps` 并截断超长结果，一次返回 10 万字会把上下文撑爆。乱格式我喂回纠正提示，但它同样消耗步数，连续乱三次基本就该放弃并报错。取消要靠外部信号：每轮开头查一个 `cancelled` 标志或超时 deadline，正在执行的工具则要它自己支持超时——循环层管不了已经发出去的请求。限时手写时我先写骨架和终止条件，校验细节边写边补，顺序反了容易写到一半没收尾。

## 常见踩坑

- 循环没有步数上限。模型原地打转时，停不下来。
- 工具名不存在或参数不是对象时直接抛异常。应该把错误当成观察结果喂回去。
- 工具返回很长的对象，原样 `str()` 塞回历史。上下文会被一次结果撑满。
- 把 `call_llm` 的网络异常也吞掉。重试是另一层的事，吞掉之后失败原因看不见。

## 证据与来源

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629v1) — 论文一手源：推理与行动交错、观察回填的原始设计
- [Anthropic — How tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works) — 官方一手：模型只发结构化请求、应用执行、结果回填的 agentic loop 契约
- [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling) — 官方一手：五步工具调用流程，以及给整个任务设 deadline 和最大调用次数的建议
- 证据等级说明：循环结构与分工为官方一手；步数默认值、纠正提示的写法是我自己的取舍

## 过关标准（掌握门禁）

- [ ] 闭卷口述 30 秒速答，不卡壳
- [ ] 限时 20 分钟手写完整循环：含步数上限、工具名校验、异常转观察，不看参考
- [ ] 塞一个假的 `call_llm` 跑通三条路径：直接答、调一次工具后答、步数耗尽
- [ ] L3 的四个边界（空输入、非字符串返回、乱格式、取消）能逐个说清改法
