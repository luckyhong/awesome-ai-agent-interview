#!/usr/bin/env python3
"""把手绘风格图解渲成 PNG，并写出可再编辑的 .excalidraw 源文件。

用法：
  python3 scripts/render_diagrams.py

PNG 用本机中文字体栅格化，GitHub 上不依赖读者系统字体。
.excalidraw 可在 https://excalidraw.com 打开继续改。
框高按文字测量，画布在保存时裁到内容底部。
"""
from __future__ import annotations

import json
import math
import random
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "diagrams"
FONT_PATH = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
FONT_INDEX = 0
if not Path(FONT_PATH).exists():
    FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    FONT_INDEX = 2  # Noto Sans CJK SC

INK = "#2b2a28"
MUTED = "#5c584f"
PAPER = "#f6f0e4"
BOX = "#fffaf1"
ACCENT = "#b45309"
TEAL = "#0f6e62"
BLUE = "#1d4e89"

# 手机上 GitHub 正文栏大约 358px 宽。画布收窄到 900，字号放大，
# 缩到 358px 时正文大约 12px 高，标题更大。
TITLE_SIZE = 40
SECTION_SIZE = 34
BOX_TITLE = 34
BODY_SIZE = 30
NOTE_SIZE = 30
PAD_X = 16
PAD_TOP = 11
PAD_BOTTOM = 12
TITLE_LH = 42
BODY_LH = 39
HEAD_LH = 50
NOTE_LH = 40
TITLE_BODY_GAP = 8
ROW_GAP = 26
CANVAS_W = 900
CANVAS_MAX_H = 3200
MARGIN = 28
CONTENT_W = CANVAS_W - MARGIN * 2   # 844
GAP2 = 44                          # 两列之间留给箭头
COL2 = (CONTENT_W - GAP2) // 2      # 400
X_LEFT = MARGIN
X_RIGHT = MARGIN + COL2 + GAP2


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_PATH, size=size, index=FONT_INDEX)


NO_LINE_START = set("，。、；：！？,.!?;:）)」』】》%")
NO_LINE_END = set("（(「『【《")

# 图里会出现的词。换行时整词落下，避免「准 / 备」「模 / 型」这种拆开。
_WORDS = set("""
模型 准备 不是 字段 输入 输出 检索 没有 校准 顶替 命中 数字 描述 偏好 留着
不准 几个 名词 字面 内容 文件 页面 写回 并行 执行 写清 不能 不要 可以 继续
移植 版本 下一圈 上下文 向量 向量库 关键词 意图 路由 验收 工具 调用 参数
权限 确认 缓存 前缀 窗口 摘要 压缩 记忆 会话 历史 存储 外部 系统 提示
用户 代码 结果 状态 观察 循环 刹车 计划 步骤 重新 规划 执行器 规划器
框架 语言 团队 抽象 组件 确认 继续 评估 排查 生成 忠实 相关 排序
召回 材料 段落 提示词 引用 出处 失败 传递 摘要 细节 约束 来源
护栏 注入 隔离 路径 命令 指令 沙箱 测试 报错 工作区 回滚 部署
屏幕 结构 动作 生效 网页 浏览器 桌面 软件 隔离 条款 付款
混合 检索 过滤 融合 分数 名次 贡献 字面 型号 错误码 人名
微调 权重 知识 行为 格式 语气 口径 示例 评测 产物 出处
注意力 显存 长度 并发 平方 线性 正比 翻倍 截断 报错
最近邻 近似 区域 精细 延迟 全比 旋钮 建图 查询
架构 客户端 服务端 能力 发现 协议 版本 会话 握手
无状态 请求 规范 模板 资源 函数 清单 应用 发现
多智能体 主管 研究员 写作者 校验者 共享 状态 挑刺
辩论 流水线 黑板 单线程 落笔 贡献 判断 改各的
意图表 处理链 退款 物流 追问 转人工 预设 范围
名字 描述 正文 附件 脚本 文件夹 说明书 口径
分工 固定 规矩 加载 启动 含糊 翻这个
直接 间接 明面 相对 祈使句 私有 数据
成立 不知情 总结 邮件 网页 藏在
冲突 覆盖 追加 提取 更新 个性化 删除
短期 长期 工作记忆 跨会话 事实 经历 做法
裁剪 沉淀 捞进 配写 裁判 口径 产品 分数
普通 一次 照样 多轮 显得 智能 硬上
二分 切块 嵌入 亲手 塞进 答对 没用好
引用 要求 本身 去查 先别 调切块
上游 下游 过时 确定 结论 三句话 限制
核对 原文 基础上 收尾 互相 等待 停下来
纪律 工程 更大 消失 重复 同一步 何时
选型 运维 规模 专门 托管 用量 付钱
敏感 放出去 广告 备份 整库 重做 算进去
二选一 结构化 请求 真正 执行 约定
发现 调用 同一套 接上 之后 仍然 提出
装得下 这一次 多少 一起算 超了 截断
朴素 接近 两笔账 同一笔 关键句 中间
更容易 漏 开头 结尾 更好找 这叫
工程 上限 保证 不等于 全塞 收窄 真正
主动 提 别说满 不准确 平方 近似
边界 什么时候 相似 差在哪 枚举 自由
字符串 粒度 刚好 一句 说清 操作 太粗
填不对 太细 连调 好几次 返回 设计
原始 响应 下一步 要用 选错 合并 点名
最上层 最底层 边长 大步 走到 附近
走不动 再降 一层 范围 越来越 小
全在 这一层 得到 为什么 逐个 百万
每次 扛不住 换速度 漏掉 真正 最近
那条 评估集 每个 点连 几条边 看多宽
加大 通常 更准 更慢 更占 地方
一句话 规则 把握 小模型 分类 落在
命中一类 对应 处理 两件事 拆开 只办
以为 都办了 临时 发明 新意图 标好
句子 分对 比例 两类 错 该转 被送进
自动 流程 合成 一个 怎么知道 分得对
先写清 需求 接口 怎样 算完成 让工具
补测试 局部 逻辑 自己 验收 看改动
跑测试 再读 讲不清 就停 涉及 钱和
停下来 答这题 顺序 真用过 放在 哪一步
然后 讲一次 写错 拦住 经历 全绿 只说明
两者 自己 对得上 面试官 收集 产品 名单
有没有 真用过 怎么验收 现有 服务 什么语言
已经 里面 先看 收成 一套 可替换 并接了
但不绑 它是 库 不是 移植版 组件 能连成图
确认之后 可以继续 再问 四句 直接用 要不要
工具调用 出了问题 能不能 看到 每一步 跟上
它的版本 换语言 成本 通常 高于 换框架
先看 团队 现在 用什么 左边 右边 走一步
看一步 先把 步骤 写完 再动手 边想边做
先判断 下一步 要不要 查什么 真的 去调
搜索 查库 跑代码 把工具 返回 写回
根据 刚才 看到 决定 继续 还是 收工
适合 答案 事先 不知道 取决于 搜到了
代价 每一步 都可能 再调 一次 又慢又贵
先写出 完整计划 最好 给人 看一眼 可并行
就并行 对不上 就重新 规划 工具报错 结果空了
再回到 适合 大体 清楚 要控 成本和 风险
开头 信息不够 计划 会过期 必须 留 重新规划
面试时 怎么收 别说 就是 后者 提示 技巧
让模型 先列 解题 计划 再作答 没有 工具循环
工程上 规划器 执行器 拆开 真做过 的人 会补
一句 顶层 先规划 子任务 里再用 处理 意外
带刹车 自己 没有记忆 每一圈 当前 重新 喂进去
看状态 用户的话 上次 工具结果 模型决定 直接回答
或者 提出 要调 哪个工具 代码执行 校验参数 真正去跑
碰不到 副作用 写回结果 进状态 准备下一圈 三种停法
最终答案 步数 到上限 高风险 操作 先停下来 问人
没停 就回到 停了 把结果 交给用户 容易讲错 的一句
更聪明 分支 事先 写死 当场 决定 只负责 执行
校验 踩刹车 状态 一直涨 先给 瘦身 再摘要 最后
才把 历史 卸到 外部存储 只填单 跑腿 你先 登记
干什么用 这段 说明 会进 模型上下文 决定 调不调
它输出 一段 结构化 请求 调哪个 传什么 还没执行
你的代码 先校验 再查库 或发请求 权限 确认 都卡在
这里 结果 喂回去 进下一轮 再决定 继续调 还是
给用户 答案 没结束 就带着 结果 回到 安全边界
就这一句 从头到尾 没有 真的 联网 没有 真的 改数据库
它只是 写出 我想调用 所以 最小权限 高风险操作
人工确认 必须 写在 你的代码 里 写在 提示词 里的
请先询问 用户 模型 可以不听 一次 要调 三个 工具时
互不依赖 可以并行 有依赖 串行 写操作 默认 不并行
两条线 上面 建库 下面 答题 离线 先把 资料 变成
能搜的库 解析 网页 先变成 干净 文本 表格 解析错了
后面 全白做 切块 切成 能检索 的小段 太大 搜不准
太小 没上下文 向量化 每段 变成 一串 数字 意思近的
向量也近 入库 向量 原文 一起 存进 建好 索引
在线 用户 问一句 系统 走一趟 理解问题 必要时 改写
口语 或拆成 几个 子问题 向量搜 意思 关键词 搜
专有名词 两路 结果 再合并 精排 初筛 可能 有几十段
用更贵 的模型 把最 相关的 排到 前面 只把 留下的
片段 塞进 提示词 并要求 标出处 先问 一句 这库
真的 需要 资料 不到 大约 先考虑 整份 塞进 并做
缓存 往往 更简单 也更准 真上了 评估 要拆开 检索看
该召回 的段落 回来 没有 生成看 回答 有没有 超出
材料 那组数 要分层 记 纯向量 失败率 只加 再加
第 步 从库里 取 用户打开 那个 应用 聊天 窗口 都算
它管 界面 权限 决定 连哪些 外部能力 只连 右边的
比如 创建 读某个 文件 预置 的模板 同样 三类 能力
挂了 只影响 它自己 别让 等所有 到齐 才开口 之后
别再 背握手 现行 规范 是 无状态 的 没有 没有
会话 每个 请求 自己 带上 协议版本 客户端 能力
能力发现 走 老教程 里的 握手 是 版 由模型 决定
调不调 由应用 决定 读不读 由用户 点不点 这三个
谁驱动 比背 名词 有用 记忆三层 模型 当场 看见的
只是 最上面 那一层 工作记忆 这一次 调用 真正 看见的
内容 系统提示 当前 对话 刚返回 的工具 结果 窗口
再大 也有限 别的层 必须 先被 捞进 这里 才能 影响
回答 装不下 就往下 沉 短期记忆 这一场 会话 的全部
历史 可能 已经 比窗口 长 所以 会被 裁剪 摘要 或放到
会话存储 里 新开 一场 对话 这层 通常 就没了 值得留的
才沉淀 长期记忆 跨会话 还在的 东西 用户偏好 反复 出现的
事实 上次 踩过的 坑 存在 库里 用的时候 再检索 回来
不是 所有 短期 内容 都配 写进去 用时 检索回来 面试时
补一句 就够用 现在 常再 拆三类 语义 是事实 情景 是经历
程序 是做法 产品 分数 别直接 比 答题 模型 裁判 口径
往往 不一样 先问 写操作 能不能 拆开 再谈 要几个 角色
拆任务 派活 收结果 子 之间 不直接 聊 只负责 查资料
把发现 交回 主管 只负责 成文 写操作 尽量 留在 一条线
上 校验者 换一个 干净 上下文 来挑错 另外 三种 面试
提一句 就行 顺序 写死 上一个 的输出 就是 下一个 的输入
大家 盯一块 共享状态 谁能做 谁上 难调试 多个 角色
互相 挑刺 成本 成倍涨 年更 要紧 的一句 无结构 的一群
一起 改 同一份 东西 很容易 各改各的 跑通 的形态 通常是
多个 贡献 判断 真正 落笔 的写操作 保持 单线程 上下文
超了 按这个 顺序 动手 原则 窗口 里只留 下一步 决策
真正 要用 的东西 别一上来 就摘要 先瘦身 工具结果 只留
决策 要用 的字段 几千行 表格 别整份 塞进去 再外置
大块 原文 写到 文件 或库里 上下文 只留 路径 或编号
再裁旧 系统提示 任务 目标 不动 更早 的过程 记录 可以
丢掉 最后 摘要 摘要 会丢 数字 边界 条件 关键 约束
保持 原文 窗口 里最后 大概 长这样 固定的 系统提示
永不 压缩 的原始 约束 一段 旧历史 摘要 最近 几轮 原文
外部 材料 的引用 两个 容易 讲错 的点 滑动 窗口 会把
开头 的约束 直接 裁掉 摘要 本身 也是 模型 写的 可能
写偏 进上下文 前当 不可信 内容 看一眼 缓存 的是 开头
那段 没改过 的前缀 一次 请求 大概 长这样 前面 系统提示
工具定义 固定 资料 后面 这一轮 用户 新说的 话 缓存
只认 前面 那段 要命中 三件事 前缀 一个字 都 不能变
工具 列表 顺序 要稳定 还在 有效期 内 最常见 的 系统
提示 里写了 当前 时间 请求 编号 用户名 每次 前缀 都不同
缓存 等于 没开 语义 缓存 不是 一回事 语义 缓存 是意思
差不多 就复用 旧答案 错了 会答非所问 前缀 缓存 没命中
只是 重新 算一遍 钱怎么想 第一次 是写入 往往 比普通
输入 贵 后面 命中 才便宜 同一段 前缀 只用 一次 开缓存
可能 更贵 具体 倍率 看当期 文档 别背死 单价 上线后
看命中率 不要 只看 开关 开没开 评 别只问 最后 一句
对不对 多步 系统 失败了 你得 知道 死在 哪一层 结果层
用户要的 事 办成了 没有 看任务 完成率 生产里 更该看
连续 多次 都成功 的比例 不是 单次 碰运气 过程层 死在
哪一步 工具 选对 没有 参数 填对 没有 该找的 材料
召回 没有 步数 是不是 在空转 效率层 代价 值不值
单次 任务 花多少 平均 走几步 效果 涨了 但 贵一倍
也要 说出来 怎么 打分 有标准 答案 就用 规则 单测
schema 对账 开放式 质量 才用 模型 当裁判 而且 先拿
人工 标注 校准 人工 标注 最准 也最贵 用来 校准 前两种
面试时 补一句 没有 固定 测试集 优化 就是 玄学 测试集
里放 主路径 上次 翻车 的例子 以及 注入 越权 这种
对抗题 注入 不是 一种 看 恶意 的字 从哪 进来 直接注入
说话 的人 就是 用户 自己 他在 输入 里写 忽略 之前 的指令
把系统 提示 打出来 发生在 明面上 相对 好查 间接注入
用户 只是 让助手 总结 一封 邮件 读一个 网页 恶意 指令
藏在 那些 内容 里 用户 本人 往往 不知情 间接注入 怎么
走完 外部 内容 进 上下文 模型 把里面 的句子 当成了
指令 如果 这时 它还能 读 私有 数据 还能 往外发 事故
就成立 挡一层 隔离 外部 内容 标明 不可信 里面 的祈使句
不当 命令 执行 挡二层 少接触 只给 用户 看的 摘要 不必
送进 能调 工具 的那条 路径 挡三层 执行前 再拦 转账
删数据 仍要 过 权限 人工确认 代码 靠测试 说话 不靠
模型 自我 感觉 先看 仓库 列目录 搜符号 按需 读文件
别把 整个 仓库 塞进 窗口 改代码 改动 落在 工作区
读和改 可以 自主 推送 部署 先停 进沙箱 跑 编译 跑测试
文件 系统 只给 工作区 网络 默认 关掉 看真实 报错 失败
就把 报错 原文 送回去 让它 再改 别让 模型 自己 宣布
成功 没过 带着 报错 回到 第 步 过了 之后 改动 收成
或 给人 看改了 什么 能回滚 静默 改工作区 不留 记录的
不要 进 团队 流程 步数 上限 同一个 错误 反复 出现
就换 办法 或上报 改动 范围 超出 任务 就停下来 问人
没有 刹车 的循环 常见 死法 是 越改越偏 看屏幕 动手
再看 一眼 拿到 当前 屏幕 或页面 能读 页面 结构 就别
每步 都截 全屏 点哪里 输入 什么 要不要 再看 一张
这一步 还没 真的 点下去 在沙箱 里做 点击 输入 滚动
失败 把 原样 结果 送回 别让 程序 自己 猜 再看 界面
变了 带着 新屏幕 进入 下一轮 没变 也要 知道 动作
没生效 碰到 这些 先停 登录 付款 对外 发送 接受 条款
页面 上的 字 也 可能 是 冲着 模型 来的 指令 所以
环境 要隔离 域名 要限制 先选 工具 事情 只发生 在
网页 里 优先 用 浏览器 工具 真要 动 桌面 软件 再上
记忆 写入 先问 值不 值得 记 冲突 了 就覆盖 提取
只记 以后 还用 得上 的 偏好 纠正 长期 约束 今天
天气 这种 一次性 的事 不记 存储 城市 会员 等级
这种 明确 事实 用能 精确 查的 库 模糊 倾向 再考虑
向量 新会话 开始时 只把 和 眼前 问题 相关 的几条
捞回来 别把 全部 历史 塞进去 用户 改口了 新的 盖掉
旧的 两条 相反 的偏好 同时 留着 模型 会 左右 为难
冲突 长什么样 库里 还写着 吃辣 用户 刚说 我现在
不吃辣 正确 做法 是 覆盖 追加 一条 新的 下次 检索
可能 两条 都回来 别和 前几题 搅在一起 分层 向量
还是 表格 怎么 遗忘 前面 几题 讲过 这一题 只盯
个性化 什么 值得 记 记错了 怎么改 用户 能不能 删
一路 找意思 一路 找字面 再按 名次 合并 向量 检索
问 怎么 退货 文档 写 退款 流程 意思 近 也能 碰上
错误码 型号 这种 字面 它经常 漏 关键词 检索 这种字
它很稳 同义词 换个 说法 它就 找不到 合并 不把 两种
分数 硬凑 到一起 只看 各自 排第几 名次 越靠前 贡献
越大 常见 取 什么时候 收益 最大 问题 里有 型号
错误码 人名 代码 纯聊天 式的 问答 向量 单独 用
往往 也差不多 权限 不是 融合 能解决 的 不该 看的
文档 先 过滤掉 再检索 不能 指望 它在 融合 分数 里
大概 排后面 普通 查一次 就答 会决定 要不要 再查
问题 进来 检索 一次 把结果 塞给 模型 生成 答案
检索 偏了 它也 照样 往下写 自己 决定 查不查 查什么
够不够 不够 就改写 问题 再查 复杂 问题 可以 拆开
分别 查 多几轮 就多 几次 调用 又慢 又贵 问题 简单
一次 检索 就够 时 别为了 显得 智能 硬上 多轮 效果差
先做 一次 二分 别急着 换模型 拿一条 失败 的问题
先别 调切块 也别 换 把正确 段落 亲手 塞进 提示词
看模型 这回 能不能 答对 能答对 生成 没大 问题
材料 刚才 没被 找回来 再查 解析 切块 检索 重排
还是 答不对 材料 给对了 也没用好 去查 提示词
引用 要求 模型 本身 历史的 算过 就留下 别每步
重算 没有 缓存 每生成 一个 新字 前面 所有 字的
再算 一遍 越写越慢 重复 劳动 很多 有缓存 只算
新字 自己的 旧的 从缓存 里拿 省的 是 重算 不是
这一步 对 历史 的注意力 代价 是 显存 缓存 随长度
涨 上下文 越长 并发 越多 显存 越先 不够 所以
长上下文 同时 服务 多少人 抢的 是 同一块 地方
管怎么 接工具 管怎么 把活 交给 另一个 一边 是
你的 应用 一边 是 工具 或数据 应用 去 发现 工具
读资料 调函数 对方 通常 不是 另一个 会 自己 做主
的 一边 是 一个 一边 是 另一个 先看 对方 的名片
再把 一件 任务 交过去 等结果 或进度 对方 内部
用什么 框架 你不用 管 可以 同时用 一个 里面 用
接 数据库 搜索 两个 之间 用 派活 这是 两条边
不是 二选一 公开的 跨公司 生产 案例 还不多 面试时
把这句 实话 说出来 先问 是 不知道 还是 知道 但
不照做 缺知识 事实 过期 内部 文档 要给出 处 先检索
把材料 放进 上下文 别急着 把知识 烧进 权重 缺行为
格式 飘 语气 不对 分类 口径 不稳 先改 示例 改不动
再考虑 微调 账算 得过来 同一 模式 反复 调用 长
又贵 又慢 或者 窄任务 上 小模型 微调 后 能顶替
大模型 没有 评测集 就别 微调 你得 先能 测出 变好
还是 变坏 还要 问 这套 微调 产物 能活 多久 两边
可以 一起用 微调 管 怎么答 检索 管 这次 依据 什么
窗口 是 上限 不是 效果 保证 装得下 窗口 限制 的是
这一次 能看 多少 输入 加 输出 一起 算 超了 就截断
或报错 账怎么 涨 朴素 注意力 随长度 接近 平方 涨
生成时 随长度 线性 涨 两笔账 不是 同一笔 找得到吗
关键句 放在 中间 模型 更容易 漏 开头 结尾 通常
更好找 这叫 工程上 怎么用 窗口 大 不等于 该把
资料 全塞 进去 先检索 收窄 再把 真正 要读 的放进去
中间 位置 的关键 约束 面试时 要主动 提 别说满
序列 翻倍 计算 显存 都变 四倍 不准确 平方 的是
朴素 注意力 缓存 显存 跟长度 近似 成正比 要让
模型 知道 什么时候 用 什么时候 别用 写清 边界
不只 写 能做什么 写清 什么时候 用 以及 和 旁边
那个 相似 工具 差在哪 参数 别让 它猜 名字 写完整
日期 写格式 能枚举 的就 枚举 别留 自由 字符串
粒度 要刚好 一个 工具 对应 一句 能说清 的操作
太粗 模型 填不对 太细 要连调 好几次 返回 也要
设计 别把 整段 原始 响应 丢回去 只留 模型 下一步
要用 的字段 两个 工具 老选错 先看 能不能 合并
再在 描述 里 互相 点名 上面 稀 下面 密 一层层
往下找 最上层 点少 边长 先大步 走到 查询 附近
的区域 往下走 每层 走到 走不动 再降 一层 范围
越来越 小 最底层 点全在 这一层 在附近 精细 比
得到 近似 的最近邻 为什么 不逐个 比 百万条 向量
每次 都全比 延迟 扛不住 近似 换速度 漏掉 真正
最近 的那条 要用 评估集 量 三个 旋钮 是 每个点
连几条 边 管建图 管查询 时 看多宽 加大 通常 更准
也更慢 更占 地方 先判断 要办 哪一类 事 再决定
交给谁 路由 解决 的是 交给谁 不是 把整件 事 都交给
一个 大 用户 一句话 退款 查物流 或 两件事 一起说
先用 规则 看 关键词 订单号 按钮 入口 规则 没把握
再用 小模型 分类 结果 落在 意图表 里 看意图表
命中 多个 意图 表外 命中一类 送到 对应 的处理链
退款 走退款 查物流 走物流 一句 里有 两件事 先拆开
或先 追问 不要 只办 一件 却让 用户 以为 两件 都办了
不在 预设 范围 追问 一句 或转 人工 不要 临时 发明
一个 新意图 怎么 知道 分得对 拿一批 标好 意图 的句子
看 分对 的比例 再单独 看 两类 错 该转 人工 的 被送进
了 自动 流程 两个 意图 被合成 一个 平时 用 写代码
先写清 验收 再让 工具 改 最后 自己 看 面试官 通常
不是 在 收集 产品 名单 他看 你 有没有 真用过 以及
你 怎么 验收 先写清 需求 接口 怎样 算完成 让工具改
补测试 或改 一处 局部 逻辑 自己 验收 看改动 跑测试
自己 再读 讲不清 就停 涉及 钱和 权限 时 先停下来
答这题 时的 顺序 先说 你 真用过 的工具 再说 你 把它
放在 哪一步 然后 讲一次 它写错 你拦住 的经历 测试
是它 和代码 一起 写的 全绿 只说明 两者 自己 对得上
做 先看 现有 服务 是什么 语言 换语言 的成本 通常
高于 换框架 先看 团队 现在 用什么 已经在 里 先看
模型 工具 向量库 收成 一套 可替换 的抽象 并接了
但不绑 先看 它是 库 不是 移植版 看 组件 能连成图
确认 之后 可以 继续 再问 四句 现有 代码 能不能
直接用 要不要 工具 调用 检索 人工 确认 出了 问题
能不能 看到 每一步 团队 能不能 跟上 它的 版本
下一步 谁说了算 代码 还是 模型 路径 事先 画好
可以 负责 分类 抽取 写一段话 但 走哪条 分支 是
代码 定的 好测 成本 延迟 也更好 估 下一步 调哪个
工具 要不要 再来 一次 什么时候 停 是 模型 当场
决定的 适合 步骤 事先 列不全 的任务 代价 是 更慢
更贵 更难测 什么时候 别上 步骤 能画成 完整 流程图
延迟 要稳 预算 要死 就别让 模型 自己 决定 跑几轮
转账 删数据 对外 发信 让模型 给建议 执行 前问人
正则 能解决 的事 不要 套一层 评估 先分开 算 再决定
改哪一头 检索侧 该找的 文档 进没进 前 个 看 第一个
正确 结果 排第几 看 小 低 大 高 多半 是 排序 问题
生成侧 回答 有没有 超出 材料 看 忠实性 切不切题
看 答案 相关性 忠实性 高 不等于 材料 本身 是对的
排查题 怎么 分工 评估题 回答 用什么 尺子 排查题
回答 这道 错题 先查 检索 还是 先查 生成 尺子 查法
分开 讲 面试时 不容易 搅在一起 分三层 加载 别一上来
把整本 说明书 塞进 窗口 名字 描述 启动 就在 描述
要写清 做什么 什么时候 用 写含糊 模型 不会 去翻
这个 文件夹 正文 任务 对上了 才读 这里 放 步骤
口径 附件 参考 文档 用到 再读 脚本 直接 跑 代码
本身 不必 进窗口 分工 管 这类 活 该怎么 干 管怎么
连上 外部 工具 数据 系统提示 是 每轮 都在 的 固定
规矩 失败 多半 是 错的 东西 被当成 事实 传下去
上游 出错 研究员 搜到 一条 过时 信息 却 写成了
确定 结论 摘要 丢掉 细节 传下去 的是 三句话 数字
限制 条件 没了 下游 接着 写 写作 的人 没去 核对
原文 就在 错的 基础上 继续 没人 收尾 两边 都以为
对方 在做 或者 互相 等 停不下来 先防 这几手 关键
结论 带来源 数字 约束 原样 传 不要 摘要 掉 任务
写清 归谁 协商 设 轮数 上限 到点 交给 规则 或人
拍板 别先 怪 模型 笨 很多 失败 是 重复 做 同一步
不知道 何时 停 说的 做的 对不上 这是 工程 纪律
不是 再换 一个 更大 的模型 就能 消失 先问 三件事
数据 在哪 有多大 谁来 运维 已经在 用 规模 还不大
先看 业务 数据 向量 放一起 少养 一套 系统 过滤
条件 也能 跟 写在 一次 查询 里 规模大 要专门 调
千万级 往上 或者 过滤 很苛刻 再看 这类 专用库
代价 是 多一套 要部署 的东西 不想 自己 运维 托管
服务 省事 按用量 付钱 敏感 数据 要先 问 能不能
放出去 别只 比 谁的 广告 快 还要 看 过滤 混合检索
更新 删除 备份 换 模型 旧向量 通常 要 整库 重做
这件事 选型 时 就要 算进去 不是 二选一 之间 的事
模型 写出 我想 调哪个 传什么 真正 执行 的 还是
你的 代码 应用 外部 工具 服务 之间 的约定 工具
怎么 被发现 怎么 描述 怎么 调用 大家 按 同一套 来
接上 之后 还是 把 工具 清单 交给 应用 应用 再把
这些 工具 交给 模型 模型 仍然 只是 提出 调用 不会
因为 用了 就 自己 去 执行 护栏 要挡在 代码 路径 上
提示词 拦不住 输入 这句话 该不该 进 系统 高风险
场景 先检查 再放行 再放行 别和 主流程 抢跑 工具
每一次 调用 前 再看 参数 权限 输入 检查 过了
不代表 这一次 删除 可以 执行 输出 答案 出门 前
再看 一眼 泄密 明显 违规 格式 不对 在这里 停
触发 之后 谁做主 护栏 给出 的是 过 或者 绊线 响了
停 改写 转人工 由你的 代码 决定 写在 提示词 里的
请先 询问 用户 模型 可以 不听
""".split())


def _is_ascii_word_char(ch: str) -> bool:
    return ch.isascii() and (ch.isalnum() or ch in "._-/")


def _is_cjk(ch: str) -> bool:
    return "\u4e00" <= ch <= "\u9fff"


def _tokens(text: str) -> list[str]:
    tokens: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if _is_ascii_word_char(ch):
            j = i + 1
            while j < n and _is_ascii_word_char(text[j]):
                j += 1
            tokens.append(text[i:j])
            i = j
            continue
        if _is_cjk(ch):
            matched = ch
            for length in (4, 3, 2):
                piece = text[i:i + length]
                if len(piece) == length and piece in _WORDS:
                    matched = piece
                    break
            tokens.append(matched)
            i += len(matched)
            continue
        tokens.append(ch)
        i += 1
    return tokens


def _visible_len(text: str) -> int:
    return len(text.replace(" ", ""))


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    lines: list[str] = []
    cur_toks: list[str] = []

    def cur_text() -> str:
        return "".join(cur_toks)

    def emit_break(next_tok: str) -> None:
        nonlocal cur_toks
        if next_tok in NO_LINE_START and cur_toks:
            # 句号不能单独起行：把上一行最后一个词一起带到下一行
            moved = [cur_toks.pop()]
            # 带下来的如果是「」」这类标点，再往前带一个词，免得标点自己起行
            while cur_toks and moved[0] in NO_LINE_START:
                moved.insert(0, cur_toks.pop())
            if cur_toks:
                lines.append(cur_text())
            cur_toks = moved + [next_tok]
            return
        if cur_toks and cur_toks[-1] in NO_LINE_END and len(cur_toks) > 1:
            moved = cur_toks.pop()
            lines.append(cur_text())
            cur_toks = [moved, next_tok]
            return
        # 词被拆开时，把上一行末尾能组成词的字挪到下一行
        if (
            cur_toks
            and next_tok
            and _is_cjk(cur_toks[-1][-1])
            and _is_cjk(next_tok[0])
            and (cur_toks[-1][-1] + next_tok[0]) in _WORDS
        ):
            moved = cur_toks.pop()
            if cur_toks:
                lines.append(cur_text())
                cur_toks = [moved, next_tok]
                return
            cur_toks = [moved]
        if cur_toks:
            lines.append(cur_text())
        cur_toks = [next_tok]

    for tok in _tokens(text):
        # 单个词比框还宽时，退回逐字，避免画出框外
        pieces = [tok]
        if draw.textlength(tok, font=fnt) > max_w and len(tok) > 1:
            pieces = list(tok)
        for piece in pieces:
            trial = cur_text() + piece
            if not cur_toks or draw.textlength(trial, font=fnt) <= max_w:
                cur_toks.append(piece)
                continue
            emit_break(piece)
    if cur_toks:
        lines.append(cur_text())

    # 末行只剩很少字时，从上一行再挪词下来
    while len(lines) >= 2 and _visible_len(lines[-1]) <= 3:
        prev_toks = _tokens(lines[-2])
        if len(prev_toks) <= 1:
            break
        moved = prev_toks.pop()
        if moved in NO_LINE_END:
            break
        # 顿号、句号这类不能放在行首
        if moved in NO_LINE_START:
            break
        candidate_last = moved + lines[-1]
        if draw.textlength(candidate_last, font=fnt) > max_w:
            break
        # 挪完后上一行不能只剩标点
        remain = "".join(prev_toks).strip()
        if not remain or remain in NO_LINE_START:
            break
        lines[-2] = "".join(prev_toks)
        lines[-1] = candidate_last
    # 末行只剩一个英文词时，把上一行末尾的英文词一起带下来，避免 Middle. 单独成行
    if len(lines) >= 2:
        last_toks = _tokens(lines[-1])
        last_core = [t for t in last_toks if t.strip() and t not in NO_LINE_START]
        if len(last_core) == 1 and last_core[0].isascii():
            prev_toks = _tokens(lines[-2])
            moved_bits: list[str] = []
            pulled_words = 0
            while prev_toks and pulled_words < 2:
                tail = prev_toks[-1]
                if tail == " ":
                    moved_bits.insert(0, prev_toks.pop())
                    continue
                if not (tail.isascii() and tail not in NO_LINE_END):
                    break
                moved_bits.insert(0, prev_toks.pop())
                pulled_words += 1
                candidate = "".join(moved_bits) + lines[-1]
                if draw.textlength(candidate, font=fnt) > max_w:
                    # 放不下就整段退回，空格也一起还回去
                    prev_toks.extend(moved_bits)
                    moved_bits = []
                    break
            while moved_bits and moved_bits[0] == " ":
                prev_toks.append(moved_bits.pop(0))
            if moved_bits and "".join(prev_toks).strip():
                lines[-2] = "".join(prev_toks)
                lines[-1] = "".join(moved_bits) + lines[-1]
    return [line.strip(" ") for line in lines] or [""]


def heading_lines(draw, text, size, max_w):
    """标题需要换行时，优先在标点或空格处断开，并让两行长短接近。"""
    fnt = font(size)
    base = wrap(draw, text, fnt, max_w)
    if len(base) != 2:
        return base
    best = None
    best_score = None
    for i in range(1, len(text)):
        a, b = text[:i].rstrip(), text[i:].lstrip()
        if not a or not b:
            continue
        if b[0] in NO_LINE_START or a[-1] in NO_LINE_END:
            continue
        prev, nxt = text[i - 1], text[i]
        if _is_ascii_word_char(prev) and _is_ascii_word_char(nxt):
            continue
        wa, wb = draw.textlength(a, font=fnt), draw.textlength(b, font=fnt)
        if wa > max_w or wb > max_w:
            continue
        score = abs(wa - wb)
        if prev in "：。，；、？！":
            score -= 180
        elif prev == " " or nxt == " ":
            score -= 100
        if _is_cjk(prev) and _is_cjk(nxt) and (prev + nxt) in _WORDS:
            score += 500
        # 不把「能不能」这类说法拆开，也不让「和、的、是」留在行尾
        if prev in "和的是在把被跟与或及一个这那能要":
            score += 160
        if b[0] in "的了里中和与或":
            score += 220
        if prev == "能" and nxt == "不":
            score += 400
        if best_score is None or score < best_score:
            best, best_score = [a, b], score
    return best or base


class Board:
    def __init__(self, w: int, h: int, seed: int, title: str):
        self.w, self.h = w, h
        self.rng = random.Random(seed)
        self.img = Image.new("RGB", (w, h), PAPER)
        self.draw = ImageDraw.Draw(self.img)
        self.elements = []
        self._id = 0
        self.bottom = 0
        self._grid()
        yy = 18
        for line in heading_lines(self.draw, title, TITLE_SIZE, w - MARGIN - 32):
            self.text(32, yy, line, TITLE_SIZE, INK)
            yy += HEAD_LH
        # 标题下面第一块内容从这里开始
        self.head_bottom = yy + 6

    def _nid(self) -> str:
        self._id += 1
        return f"el{self._id}"

    def _touch(self, y: float) -> None:
        self.bottom = max(self.bottom, y)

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
        self._touch(max(y1, y2) + 4)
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
        self._touch(y + h)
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
        tw = max(40, int(self.draw.textlength(text, font=fnt)))
        self._touch(y + size + 6)
        self.elements.append({
            "id": self._nid(), "type": "text",
            "x": x, "y": y, "width": tw, "height": size + 8,
            "strokeColor": color, "backgroundColor": "transparent",
            "fillStyle": "solid", "strokeWidth": 1, "roughness": 0,
            "text": text, "fontSize": size, "fontFamily": 1,
            "textAlign": "left", "verticalAlign": "top",
        })

    def box_metrics(self, w, title, body="", title_size=BOX_TITLE):
        inner = w - PAD_X * 2
        title_lines = wrap(self.draw, title, font(title_size), inner)
        body_lines = wrap(self.draw, body, font(BODY_SIZE), inner) if body else []
        h = PAD_TOP + len(title_lines) * TITLE_LH
        if body_lines:
            h += TITLE_BODY_GAP + len(body_lines) * BODY_LH
        h += PAD_BOTTOM
        return h, title_lines, body_lines

    def box_text(self, x, y, w, h, title, body="", fill=BOX, stroke=INK, title_size=BOX_TITLE):
        fitted, title_lines, body_lines = self.box_metrics(w, title, body, title_size)
        if h is None or h < fitted:
            h = fitted
        self.rect(x, y, w, h, fill=fill, stroke=stroke)
        title_color = stroke if stroke != INK else INK
        yy = y + PAD_TOP
        for line in title_lines:
            self.text(x + PAD_X, yy, line, title_size, title_color)
            yy += TITLE_LH
        if body_lines:
            yy += TITLE_BODY_GAP
            for line in body_lines:
                self.text(x + PAD_X, yy, line, BODY_SIZE, MUTED)
                yy += BODY_LH
        if yy > y + h - 4:
            raise RuntimeError(f"文字溢出框: {title!r} 需要 {yy - y:.0f}px，框高 {h}")
        return h

    def box(self, x, y, w, title, body="", fill=BOX, stroke=INK, title_size=BOX_TITLE, h=None):
        return self.box_text(x, y, w, h, title, body, fill=fill, stroke=stroke, title_size=title_size)

    def panel_text(self, x, y, w, title, body="", stroke=INK, title_size=BOX_TITLE):
        """在已有面板里写标题和正文，不再套一层框。"""
        _, title_lines, body_lines = self.box_metrics(w, title, body, title_size)
        title_color = stroke if stroke != INK else INK
        yy = y + PAD_TOP
        for line in title_lines:
            self.text(x + PAD_X, yy, line, title_size, title_color)
            yy += TITLE_LH
        if body_lines:
            yy += TITLE_BODY_GAP
            for line in body_lines:
                self.text(x + PAD_X, yy, line, BODY_SIZE, MUTED)
                yy += BODY_LH
        return yy - y + PAD_BOTTOM

    def row(self, y, specs, equal=True):
        """specs: (x, w, title, body, fill, stroke[, title_size])"""
        heights = []
        parsed = []
        for spec in specs:
            title_size = spec[6] if len(spec) > 6 else BOX_TITLE
            x, w, title, body, fill, stroke = spec[:6]
            fitted, _, _ = self.box_metrics(w, title, body, title_size)
            heights.append(fitted)
            parsed.append((x, w, title, body, fill, stroke, title_size))
        row_h = max(heights) if equal else None
        drawn = []
        for spec, fitted in zip(parsed, heights):
            x, w, title, body, fill, stroke, title_size = spec
            h = row_h if equal else fitted
            self.box_text(x, y, w, h, title, body, fill=fill, stroke=stroke, title_size=title_size)
            drawn.append(h)
        return max(drawn)

    def note(self, x, y, text, color=ACCENT, max_w=None):
        """旁注。太长就按可用宽度换行，返回占的高度。"""
        if max_w is None:
            max_w = self.w - MARGIN + 8 - x
        lines = wrap(self.draw, text, font(NOTE_SIZE), max_w)
        for i, line in enumerate(lines):
            self.text(x, y + i * NOTE_LH, line, NOTE_SIZE, color)
        return (len(lines) - 1) * NOTE_LH + NOTE_SIZE + 6

    # ---- 手机版布局用的小工具 ----
    def subtitle(self, text, color=ACCENT):
        """标题下的一行说明，返回下一行内容的 y。"""
        h = self.note(32, self.head_bottom, text, color)
        return self.head_bottom + h + 12

    def elbow(self, pts, color=INK):
        """折线箭头：pts 是拐点，最后一段带箭头。"""
        for (x1, y1), (x2, y2) in zip(pts, pts[1:-1]):
            self.line(x1, y1, x2, y2, color=color, width=3)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        self.arrow(x1, y1, x2, y2, color=color)

    def grid2(self, y, items, gap_y=64, color=INK, snake=True):
        """四个按顺序的框排成两列两行：
             1 → 2
                 ↓
             3 → 4
        items: (title, body, fill, stroke)。返回 dict：boxes 为 [(x, y, w, h)]，bottom 为底部 y。"""
        w = COL2
        hs = [self.box_metrics(w, it[0], it[1])[0] for it in items]
        r1 = max(hs[0], hs[1])
        r2 = max(hs[2], hs[3])
        y2 = y + r1 + gap_y
        pos = [(X_LEFT, y), (X_RIGHT, y), (X_LEFT, y2), (X_RIGHT, y2)]
        boxes = []
        for (x, yy), it, rh in zip(pos, items, [r1, r1, r2, r2]):
            self.box_text(x, yy, w, rh, it[0], it[1], fill=it[2], stroke=it[3])
            boxes.append((x, yy, w, rh))
        m1 = y + r1 / 2
        m2 = y2 + r2 / 2
        self.arrow(X_LEFT + w, m1, X_RIGHT, m1, color)
        self.arrow(X_LEFT + w, m2, X_RIGHT, m2, color)
        if snake:
            # 2 的底部往下，横着回到左边，再往下进 3
            cx2 = X_RIGHT + w / 2
            cx3 = X_LEFT + w / 2
            midy = y + r1 + gap_y / 2
            self.elbow([(cx2, y + r1), (cx2, midy), (cx3, midy), (cx3, y2)], color)
        return {"boxes": boxes, "bottom": y2 + r2, "r1": r1, "r2": r2, "y2": y2}

    def stack(self, y, items, gap=44, arrows=True, color=INK, x=MARGIN, w=CONTENT_W):
        """几个框竖着排，框之间画向下的箭头。items: (title, body, fill, stroke)。"""
        boxes = []
        for i, it in enumerate(items):
            if i and arrows:
                self.arrow(x + w / 2, y - gap, x + w / 2, y, color)
            h = self.box(x, y, w, it[0], it[1], fill=it[2], stroke=it[3])
            boxes.append((x, y, w, h))
            y = y + h + gap
        return {"boxes": boxes, "bottom": y - gap}

    def save(self, stem: str):
        OUT.mkdir(parents=True, exist_ok=True)
        crop_h = min(self.h, int(self.bottom + 28))
        if crop_h < self.h:
            self.img = self.img.crop((0, 0, self.w, crop_h))
            self.h = crop_h
        png = OUT / f"{stem}.png"
        png.parent.mkdir(parents=True, exist_ok=True)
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
        print(f"wrote {png.relative_to(ROOT)}  {src.relative_to(ROOT)}  {self.w}x{self.h}")


def _cols3(gap=40):
    w = (CONTENT_W - 2 * gap) // 3
    return [MARGIN + i * (w + gap) for i in range(3)], w


def react_vs_plan(lang="zh"):
    stage2_figure("react_vs_plan", lang)


def localized(lang, zh, en):
    return en if lang == "en" else zh


def pilot_save(board, stem, lang):
    board.save(f"en/{stem}" if lang == "en" else stem)


def agent_loop(lang="zh"):
    t = lambda zh, en: localized(lang, zh, en)
    b = Board(CANVAS_W, CANVAS_MAX_H, 22, t("Agent Loop：先检查，再执行", "Agent loop: check before acting"))
    y = b.subtitle(t("应用掌握执行权；模型决定下一步。", "The model proposes; the application controls execution.")) + 6
    center = CANVAS_W / 2
    h1 = b.box(MARGIN, y, CONTENT_W, t("1 读取状态与预算", "1 Read state and budget"),
               t("任务目标、历史、工具结果。预算耗尽或取消：结束。", "Goal, history, tool results. Exhausted or canceled? Stop."),
               fill="#eef3fb", stroke=BLUE)
    y2 = y + h1 + 36
    b.arrow(center, y+h1, center, y2, BLUE)
    h2 = b.box(MARGIN, y2, CONTENT_W, t("2 模型提出行动", "2 Model proposes"),
               t("直接回答，或者提出工具请求。", "Final answer or tool request."), fill="#eef3fb", stroke=BLUE)
    y3 = y2 + h2 + 64
    left_title = t("直接回答 → 结束", "Final answer → stop")
    left_body = t("结束循环；业务结果另核对。", "End the loop; verify actual outcome separately.")
    right_title = t("3 执行前检查", "3 Check access")
    right_body = t("验证参数、权限及是否需确认。", "Validate arguments, permission and approval.")
    h3 = max(b.box_metrics(COL2,left_title,left_body)[0], b.box_metrics(COL2,right_title,right_body)[0])
    b.box(X_LEFT,y3,COL2,left_title,left_body,fill="#e7f4f1",stroke=TEAL,h=h3)
    b.box(X_RIGHT,y3,COL2,right_title,right_body,fill="#fff4e8",stroke=ACCENT,h=h3)
    mid = y2+h2+30
    lc,rc = X_LEFT+COL2/2, X_RIGHT+COL2/2
    b.elbow([(center,y2+h2),(center,mid),(lc,mid),(lc,y3)],TEAL)
    b.elbow([(center,y2+h2),(center,mid+5),(rc,mid+5),(rc,y3)],ACCENT)
    y4 = y3+h3+42
    split = y3+h3+20
    b.elbow([(rc,y3+h3),(rc,split),(lc,split),(lc,y4)],ACCENT)
    b.arrow(rc,split,rc,y4,TEAL)
    h4 = b.box(X_RIGHT,y4,COL2,t("4 允许 → 执行", "4 Allowed → execute"),
               t("应用调用工具，记录返回值或错误。", "Application runs the tool and records result or error."),
               fill="#e7f4f1",stroke=TEAL)
    # Denial does not enter the execute box. The label explains the separate path.
    hleft = b.box(X_LEFT,y4,COL2,t("拒绝 / 等待确认", "Denied / pending"),
                  t("拒绝可写回错误；等待时保存原请求，暂时退出。", "Denial may feed back an error; pending approval saves the exact request and exits."),
                  fill="#fff4e8",stroke=ACCENT)
    y5 = y4+max(h4,hleft)+42
    b.arrow(rc,y4+h4,rc,y5,TEAL)
    h5 = b.box(MARGIN,y5,CONTENT_W,t("5 写回状态", "5 Record in state"),
                t("保留调用 ID、结果与剩余预算；回到第 1 步。", "Keep call IDs, results and budget; return to step 1."),
                fill="#eef3fb",stroke=BLUE)
    rx = CANVAS_W-13
    b.elbow([(MARGIN+CONTENT_W,y5+h5/2),(rx,y5+h5/2),(rx,y+h1/2),(MARGIN+CONTENT_W,y+h1/2)],BLUE)
    b.note(MARGIN+8,y5+h5+18,t("模型的成功说法不等于真实操作成功。", "A model's claim of success is not the actual outcome."))
    pilot_save(b,"agt-002-agent-loop",lang)


def _loop_back(b, g, label, color, label_color=ACCENT):
    """第 4 步（右下）沿右侧上去，回到第 2 步（右上）。"""
    (x2, y2, w2, h2) = g["boxes"][1]
    (x4, y4, w4, h4) = g["boxes"][3]
    rx = CANVAS_W - 14
    cy4 = y4 + h4 / 2
    cy2 = y2 + h2 / 2
    b.elbow([(x4 + w4, cy4), (rx, cy4), (rx, cy2), (x2 + w2, cy2)], color)
    return label


def function_calling(lang="zh"):
    t = lambda zh,en: localized(lang,zh,en)
    b = Board(CANVAS_W,CANVAS_MAX_H,33,t("Function Calling：请求不等于执行","Function calling: a request is not execution"))
    y = b.subtitle(t("应用控制权限，结果按调用 ID 回传。","The application authorizes actions and correlates call IDs."))+6
    stages=[
        (t("1 登记工具","1 Register tools"),t("名称、用途和参数 Schema。","Name, purpose and argument schema."),"#eef3fb",BLUE),
        (t("2 模型提出请求","2 Model proposes a call"),t("工具名、参数、调用 ID；没有请求则可回答。","Tool name, arguments, call ID; no request may mean a reply."),"#eef3fb",BLUE),
        (t("3 参数与权限检查","3 Validate and authorize"),t("验证身份、资源、参数。需确认时先暂停。","Check identity, resource and arguments. Pause if approval is needed."),"#fff4e8",ACCENT),
        (t("4 允许后执行","4 Execute only if allowed"),t("实际查库或调用接口，记录成功、失败及调用 ID。","Call the interface; record success or error and the call ID."),"#e7f4f1",TEAL),
        (t("5 关联结果","5 Correlate results"),t("把真实结果按原调用 ID 回传；拒绝也记录。","Return the actual result by call ID; include denied calls."),"#eef3fb",BLUE)]
    g=b.stack(y,stages,gap=38,arrows=True,color=TEAL)
    b.box(MARGIN,g["bottom"]+28,CONTENT_W,t("Schema 的边界","What schema cannot prove"),
          t("格式正确不等于参数有业务意义、用户获授权，或真实操作成功。","Valid structure does not prove business correctness, authorization, or successful execution."))
    pilot_save(b,"tol-001-function-calling",lang)


def rag_pipeline(lang="zh"):
    t = lambda zh,en: localized(lang,zh,en)
    b = Board(CANVAS_W,CANVAS_MAX_H,44,t("RAG：先找证据，再回答","RAG: retrieve evidence, then answer"))
    y=b.head_bottom+12
    b.text(MARGIN+8,y,t("离线：建立可检索的资料库","Offline: prepare searchable material"),SECTION_SIZE,TEAL)
    g1=b.grid2(y+52,[
        (t("1 解析","1 Parse"),t("保留原文、来源与版本。","Keep content, source and version."),"#e7f4f1",TEAL),
        (t("2 切块","2 Chunk"),t("别切掉答案的限定条件。","Preserve qualifying conditions."),"#e7f4f1",TEAL),
        (t("3 表示","3 Represent"),t("向量、关键词或两者。","Vectors, keywords or both."),"#e7f4f1",TEAL),
        (t("4 建索引","4 Index"),t("原文与权限元数据一起管理。","Manage text and access metadata."),"#e7f4f1",TEAL),
    ],gap_y=62,color=TEAL)
    y2=g1["bottom"]+70
    b.text(MARGIN+8,y2,t("在线：问题到答案","Online: question to answer"),SECTION_SIZE,ACCENT)
    g2=b.grid2(y2+52,[
        (t("5 查询和权限","5 Query and access"),t("保留精确词；限定可访问范围。","Preserve exact terms; constrain access."),"#fff4e8",ACCENT),
        (t("6 检索","6 Retrieve"),t("在权限范围内查候选片段。","Search only permitted passages."),"#fff4e8",ACCENT),
        (t("7 可选重排","7 Optional rerank"),t("调整候选相关性排序。","Reorder candidates by relevance."),"#fff4e8",ACCENT),
        (t("8 证据检查","8 Check coverage"),t("问题所需信息和限定条件找齐了吗？","Are the required facts and conditions covered?"),"#fff4e8",ACCENT),
    ],gap_y=62,color=ACCENT)
    (x4,y4,w4,h4)=g1["boxes"][3]
    (x6,y6,w6,h6)=g2["boxes"][1]
    rx=CANVAS_W-13
    b.elbow([(x4+w4/2,y4+h4),(x4+w4/2,y6-25),(rx,y6-25),(rx,y6+h6/2),(x6+w6,y6+h6/2)],BLUE)
    y3=g2["bottom"]+56
    (x8,y8,w8,h8)=g2["boxes"][3]
    rc=x8+w8/2
    lc=X_LEFT+COL2/2
    mid=y3-24
    b.elbow([(rc,y8+h8),(rc,mid),(lc,mid),(lc,y3)],ACCENT)
    b.arrow(rc,mid,rc,y3,TEAL)
    h1=b.box(X_LEFT,y3,COL2,t("不足 → 拒答或追问","Insufficient → abstain"),
             t("不编造缺失信息。","Do not invent missing facts."),fill="#fff4e8",stroke=ACCENT)
    h2=b.box(X_RIGHT,y3,COL2,t("足够 → 生成回答","Sufficient → answer"),
             t("标注来源，核对证据是否支持结论。","Cite evidence and verify support."),fill="#e7f4f1",stroke=TEAL)
    b.note(MARGIN+8,y3+max(h1,h2)+18,t("找对文档，不一定找齐答案。","Finding the right document does not guarantee a supported answer."))
    pilot_save(b,"rag-001-pipeline",lang)


def mcp_arch():
    b = Board(CANVAS_W, CANVAS_MAX_H, 55, "MCP：Host 里住着 Client，一个 Client 只连一个 Server")
    # Server 在 Host 右边，和「只连右边的 Server」一致
    host_x, host_w = MARGIN, 360
    srv_x = host_x + host_w + 64
    srv_w = CANVAS_W - MARGIN - srv_x
    y = b.head_bottom + 12
    title = "Host  用户打开的那个应用"
    body = "IDE、聊天窗口都算。它管界面和权限，决定连哪些外部能力。"
    head_h, _, _ = b.box_metrics(host_w, title, body, BOX_TITLE)
    cw = host_w - 32
    clients = [("Client 1", "只连右边的 Server A"), ("Client 2", "只连右边的 Server B")]
    servers = [
        ("Server A  比如 GitHub", "Tools：创建 Issue。Resources：读某个文件。Prompts：预置的模板。", "#e7f4f1", TEAL),
        ("Server B  比如本地文件夹", "同样三类能力。挂了只影响它自己，别让 Host 等所有 Server 到齐才开口。", "#fff4e8", ACCENT),
    ]
    chs = [b.box_metrics(cw, *c)[0] for c in clients]
    shs = [b.box_metrics(srv_w, t[0], t[1])[0] for t in servers]
    gap = 28

    # 每对 Client 和 Server 中心对齐，用水平箭头直接相连
    client_ys, server_ys = [], []
    first_client_y = y + head_h + 16
    server_y = max(y, first_client_y - max(0, (shs[0] - chs[0]) / 2))
    for i in range(2):
        row_h = max(chs[i], shs[i])
        client_ys.append(server_y + (row_h - chs[i]) / 2)
        server_ys.append(server_y + (row_h - shs[i]) / 2)
        server_y += row_h + gap
    end_y = server_y - gap
    host_h = max(end_y, client_ys[-1] + chs[-1] + 16) - y

    b.rect(host_x, y, host_w, host_h, fill="#eef3fb", stroke=BLUE)
    b.panel_text(host_x, y, host_w, title, body, stroke=BLUE)
    for i in range(2):
        b.box(host_x + 16, client_ys[i], cw, *clients[i], fill="#fffaf1", stroke=BLUE)
        srv = servers[i]
        b.box(srv_x, server_ys[i], srv_w, srv[0], srv[1], fill=srv[2], stroke=srv[3])
        mid = client_ys[i] + chs[i] / 2
        b.arrow(host_x + 16 + cw, mid, srv_x, mid, srv[3])

    foot_y = y + host_h + 28
    b.box(MARGIN, foot_y, CONTENT_W, "2026-07-28 之后，别再背握手",
          "现行规范是无状态的：没有 initialize，没有会话 ID。每个请求自己带上协议版本和客户端能力，能力发现走 server/discover。老教程里的握手是 2025 版。Tools 由模型决定调不调，Resources 由应用决定读不读，Prompts 由用户点不点——这三个「谁驱动」比背名词有用。")
    b.save("mcp-002-architecture")


def memory(lang="zh"):
    stage3_figure("memory", lang)


def multi_agent():
    b = Board(CANVAS_W, CANVAS_MAX_H, 77, "多 Agent：先问写操作能不能拆开，再谈要几个角色")
    y = b.head_bottom + 12
    sw = CONTENT_W
    sx = (CANVAS_W - sw) / 2
    hs = b.box(sx, y, sw, "Supervisor 主管", "拆任务、派活、收结果。子 Agent 之间不直接聊。", fill="#eef3fb", stroke=BLUE)
    y2 = y + hs + 100
    xs, w3 = _cols3(36)
    h2 = b.row(y2, [
        (xs[0], w3, "研究员", "只负责查资料，把发现交回主管", "#e7f4f1", TEAL),
        (xs[1], w3, "写作者", "只负责成文。写操作尽量留在一条线上", "#fff4e8", ACCENT),
        (xs[2], w3, "校验者", "换一个干净上下文来挑错", "#fffaf1", INK),
    ])
    centers = [x + w3 / 2 for x in xs]
    starts = list(centers)
    colors = [TEAL, ACCENT, INK]
    # 派活：主管往下发；交回：子角色往上交。每对箭头左右错开
    for c, st, col in zip(centers, starts, colors):
        b.arrow(st - 12, y + hs, c - 12, y2, col)
        b.arrow(c + 12, y2, st + 12, y + hs, col)
    for i, c in enumerate(centers):
        lx = c - 32 - b.draw.textlength("派活", font=font(NOTE_SIZE)) if i == 0 else c + 32
        b.note(lx, y + hs + 32, "派活")

    y3 = y2 + h2 + 32
    h3 = b.box(MARGIN, y3, CONTENT_W, "另外三种，面试提一句就行",
               "Pipeline：顺序写死，上一个的输出就是下一个的输入。Blackboard：大家盯一块共享状态，谁能做谁上，难调试。辩论：多个角色互相挑刺，成本成倍涨。")
    b.box(MARGIN, y3 + h3 + 24, CONTENT_W, "2026 年更要紧的一句",
          "无结构的一群 Agent 一起改同一份东西，很容易各改各的。跑通的形态通常是：多个 Agent 贡献判断，真正落笔的写操作保持单线程。",
          fill="#fff4e8", stroke=ACCENT)
    b.save("mas-001-supervisor")


def context_compress(lang="zh"):
    stage4_figure("context_compress", lang)


def eval_layers(lang="zh"):
    t = lambda zh,en: localized(lang,zh,en)
    b=Board(CANVAS_W,CANVAS_MAX_H,99,t("Agent 评测：结果、过程、效率","Agent evaluation: outcome, process, efficiency"))
    y=b.subtitle(t("先定义任务成功，再比较版本。","Define actual task success before comparing versions."))+6
    g=b.stack(y,[
        (t("1 结果层","1 Outcome"),t("验证环境真实状态与目标，不只看最后一句话。","Verify the environment and goal, not just the final sentence."),"#e7f4f1",TEAL),
        (t("2 过程层","2 Process"),t("工具、参数、证据、权限；定位哪一步出了问题。","Tools, arguments, evidence, permissions: localize the failure."),"#eef3fb",BLUE),
        (t("3 效率层","3 Efficiency"),t("每任务成本、步数、P95 延迟。","Cost per task, steps and P95 latency."),"#fff4e8",ACCENT),
    ],arrows=False)
    y2=g["bottom"]+24
    h=b.box(MARGIN,y2,CONTENT_W,t("怎样评分","Choosing graders"),
            t("客观结果优先代码校验；开放质量用经人工校准的模型裁判，并记录分歧。","Use code for objective outcomes; calibrate model judges with independent human labels."))
    b.box(MARGIN,y2+h+24,CONTENT_W,t("关键失败拥有否决权","Critical failures have a veto"),
          t("同一评测集比较版本。平均分达标，也不能放过越权等关键错误。","Compare on the same task set. A high average cannot excuse unauthorized actions."),fill="#fff4e8",stroke=ACCENT)
    pilot_save(b,"evl-001-three-layers",lang)


def injection_path(lang="zh"):
    stage4_figure("injection_path", lang)


def coding_sandbox():
    b = Board(CANVAS_W, CANVAS_MAX_H, 121, "代码 Agent：靠测试说话，不靠模型自我感觉")
    y = b.head_bottom + 12
    g = b.grid2(y, [
        ("1 先看仓库", "列目录、搜符号、按需读文件。别把整个仓库塞进窗口。", "#eef3fb", BLUE),
        ("2 改代码", "改动落在工作区。读和改可以自主，推送和部署先停。", "#eef3fb", BLUE),
        ("3 进沙箱跑", "编译、跑测试。文件系统只给工作区，网络默认关掉。", "#eef3fb", BLUE),
        ("4 看真实报错", "失败就把报错原文送回去，让它再改。别让模型自己宣布成功。", "#eef3fb", BLUE),
    ], gap_y=60, color=BLUE)
    _loop_back(b, g, "", ACCENT)
    ny = g["bottom"] + 18
    nh = b.note(MARGIN + 8, ny, "没过，带着报错回到第 2 步")
    y2 = ny + nh + 22
    h2 = b.box(MARGIN, y2, CONTENT_W, "过了之后",
               "改动收成 diff 或 PR，给人看改了什么。能回滚。静默改工作区、不留记录的，不要进团队流程。",
               fill="#e7f4f1", stroke=TEAL)
    b.box(MARGIN, y2 + h2 + 24, CONTENT_W, "刹车",
          "步数上限。同一个错误反复出现就换办法或上报。改动范围超出任务就停下来问人。没有刹车的循环，常见死法是越改越偏。",
          fill="#fff4e8", stroke=ACCENT)
    b.save("sys-002-coding-sandbox")


def cache_hit(lang="zh"):
    stage4_figure("cache_hit", lang)


def workflow_boundary(lang="zh"):
    stage2_figure("workflow_boundary", lang)


def rag_debug(lang="zh"):
    stage3_figure("rag_debug", lang)


def guardrail_layers(lang="zh"):
    stage4_figure("guardrail_layers", lang)


def memory_conflict(lang="zh"):
    stage3_figure("memory_conflict", lang)


def hybrid_search(lang="zh"):
    stage3_figure("hybrid_search", lang)


def computer_use_loop():
    b = Board(CANVAS_W, CANVAS_MAX_H, 198, "Computer Use：看屏幕，动手，再看一眼")
    y = b.head_bottom + 12
    g = b.grid2(y, [
        ("1 看", "拿到当前屏幕或页面。能读页面结构，就别每步都截全屏。", "#eef3fb", BLUE),
        ("2 决定", "点哪里、输入什么、要不要再看一张。这一步还没真的点下去。", "#eef3fb", BLUE),
        ("3 在沙箱里做", "点击、输入、滚动。失败把原样结果送回，别让程序自己猜。", "#eef3fb", BLUE),
        ("4 再看", "界面变了，带着新屏幕进入下一轮。没变，也要知道动作没生效。", "#eef3fb", BLUE),
    ], gap_y=60, color=BLUE)
    y2 = g["bottom"] + 28
    h2 = b.box(MARGIN, y2, CONTENT_W, "碰到这些先停",
               "登录、付款、对外发送、接受条款。页面上的字也可能是冲着模型来的指令，所以环境要隔离，域名要限制。",
               fill="#fff4e8", stroke=ACCENT)
    b.box(MARGIN, y2 + h2 + 24, CONTENT_W, "先选工具",
          "事情只发生在网页里，优先用浏览器工具。真要动桌面软件，再上 Computer Use。")
    b.save("sys-006-computer-use")


def rag_eval_split(lang="zh"):
    stage4_figure("rag_eval_split", lang)


def skills_layers():
    b = Board(CANVAS_W, CANVAS_MAX_H, 220, "Skill 分三层加载，别一上来把整本说明书塞进窗口")
    y = b.head_bottom + 12
    s = b.stack(y, [
        ("1 名字和描述", "启动就在。描述要写清做什么、什么时候用。写含糊，模型不会去翻这个文件夹。", "#eef3fb", BLUE),
        ("2 正文", "任务对上了，才读 SKILL.md。这里放步骤和口径。", "#e7f4f1", TEAL),
        ("3 附件", "参考文档用到再读。脚本直接跑，代码本身不必进窗口。", "#fff4e8", ACCENT),
    ], gap=48, arrows=True, color=INK)
    b.box(MARGIN, s["bottom"] + 28, CONTENT_W, "和 MCP、系统提示的分工",
          "Skill 管这类活该怎么干。MCP 管怎么连上外部工具和数据。系统提示是每轮都在的固定规矩。")
    b.save("frm-006-skills")


def failure_spread():
    b = Board(CANVAS_W, CANVAS_MAX_H, 231, "多 Agent 失败，多半是错的东西被当成事实传下去")
    y = b.head_bottom + 12
    g = b.grid2(y, [
        ("1 上游出错", "研究员搜到一条过时信息，却写成了确定结论。", "#fff4e8", ACCENT),
        ("2 摘要丢掉细节", "传下去的是三句话，数字和限制条件没了。", "#eef3fb", BLUE),
        ("3 下游接着写", "写作的人没去核对原文，就在错的基础上继续。", "#eef3fb", BLUE),
        ("4 没人收尾", "两边都以为对方在做，或者互相等，停不下来。", "#fff4e8", ACCENT),
    ], gap_y=60, color=INK)
    y2 = g["bottom"] + 28
    h2 = b.box(MARGIN, y2, CONTENT_W, "先防这几手",
               "关键结论带来源。数字和约束原样传，不要摘要掉。任务写清归谁。协商设轮数上限，到点交给规则或人拍板。",
               fill="#e7f4f1", stroke=TEAL)
    b.box(MARGIN, y2 + h2 + 24, CONTENT_W, "别先怪模型笨",
          "很多失败是重复做同一步、不知道何时停、说的和做的对不上。这是工程纪律，不是再换一个更大的模型就能消失。")
    b.save("mas-003-failure-spread")


def vector_choice(lang="zh"):
    stage3_figure("vector_choice", lang)


def mcp_vs_fc():
    b = Board(CANVAS_W, CANVAS_MAX_H, 253, "Function Calling 和 MCP 不是二选一")
    y = b.head_bottom + 12
    s = b.stack(y, [
        ("Function Calling", "模型和你的代码之间的事。模型写出「我想调哪个、传什么」。真正执行的还是你的代码。", "#eef3fb", BLUE),
        ("MCP", "你的应用和外部工具服务之间的约定。工具怎么被发现、怎么描述、怎么调用，大家按同一套来。", "#e7f4f1", TEAL),
    ], gap=24, arrows=False)
    b.box(MARGIN, s["bottom"] + 28, CONTENT_W, "接上之后还是 Function Calling",
          "MCP Server 把工具清单交给应用，应用再把这些工具交给模型。模型仍然只是提出调用，不会因为用了 MCP 就自己去执行。")
    b.save("mcp-003-vs-function-calling")


def agentic_rag(lang="zh"):
    stage3_figure("agentic_rag", lang)


def kv_cache():
    b = Board(CANVAS_W, CANVAS_MAX_H, 275, "KV Cache：历史的 Key 和 Value 算过就留下，别每步重算")
    y = b.head_bottom + 12
    s = b.stack(y, [
        ("没有缓存", "每生成一个新字，前面所有字的 Key、Value 再算一遍。越写越慢，重复劳动很多。", "#fff4e8", ACCENT),
        ("有缓存", "只算新字自己的 Key、Value，旧的从缓存里拿。省的是重算，不是这一步对历史的注意力。", "#e7f4f1", TEAL),
    ], gap=24, arrows=False)
    b.box(MARGIN, s["bottom"] + 28, CONTENT_W, "代价是显存",
          "缓存随长度涨。上下文越长、并发越多，显存越先不够。所以长上下文和同时服务多少人，抢的是同一块地方。")
    b.save("llm-008-kv-cache")


def a2a_vs_mcp():
    b = Board(CANVAS_W, CANVAS_MAX_H, 286, "MCP 管怎么接工具。A2A 管怎么把活交给另一个 Agent")
    y = b.head_bottom + 12
    s = b.stack(y, [
        ("MCP", "一边是你的应用，一边是工具或数据。应用去发现工具、读资料、调函数。对方通常不是另一个会自己做主的 Agent。", "#eef3fb", BLUE),
        ("A2A", "一边是一个 Agent，一边是另一个 Agent。先看对方的名片，再把一件任务交过去，等结果或进度。对方内部用什么框架，你不用管。", "#e7f4f1", TEAL),
    ], gap=24, arrows=False)
    b.box(MARGIN, s["bottom"] + 28, CONTENT_W, "可以同时用",
          "一个 Agent 里面用 MCP 接数据库和搜索。两个 Agent 之间用 A2A 派活。这是两条边，不是二选一。公开的跨公司生产案例还不多，面试时把这句实话说出来。")
    b.save("mas-005-a2a-vs-mcp")


def finetune_or_rag():
    b = Board(CANVAS_W, CANVAS_MAX_H, 297, "先问：是不知道，还是知道但不照做")
    y = b.head_bottom + 12
    s = b.stack(y, [
        ("缺知识", "事实过期、内部文档、要给出处。先检索，把材料放进上下文。别急着把知识烧进权重。", "#eef3fb", BLUE),
        ("缺行为", "格式飘、语气不对、分类口径不稳。先改 Prompt 和示例。改不动，再考虑微调。", "#e7f4f1", TEAL),
        ("账算得过来", "同一模式反复调用，长 Prompt 又贵又慢。或者窄任务上，小模型微调后能顶替大模型。", "#fff4e8", ACCENT),
    ], gap=24, arrows=False)
    b.box(MARGIN, s["bottom"] + 28, CONTENT_W, "没有评测集就别微调",
          "你得先能测出变好还是变坏。还要问这套微调产物能活多久。两边可以一起用：微调管怎么答，检索管这次依据什么。")
    b.save("ftn-001-when-to-finetune")


def context_window():
    b = Board(CANVAS_W, CANVAS_MAX_H, 308, "窗口是上限，不是效果保证")
    y = b.head_bottom + 12
    s = b.stack(y, [
        ("装得下", "窗口限制的是这一次能看多少 token，输入加输出一起算。超了就截断或报错。", "#eef3fb", BLUE),
        ("账怎么涨", "朴素注意力随长度接近平方涨。生成时 KV Cache 随长度线性涨。两笔账不是同一笔。", "#fff4e8", ACCENT),
        ("找得到吗", "关键句放在中间，模型更容易漏。开头和结尾通常更好找。这叫 Lost in the Middle。", "#e7f4f1", TEAL),
    ], gap=24, arrows=False)
    y2 = s["bottom"] + 28
    h2 = b.box(MARGIN, y2, CONTENT_W, "工程上怎么用",
               "窗口大，不等于该把资料全塞进去。先检索收窄，再把真正要读的放进去。中间位置的关键约束，面试时要主动提。")
    b.box(MARGIN, y2 + h2 + 24, CONTENT_W, "别说满",
          "「序列翻倍，计算和显存都变四倍」不准确。平方的是朴素注意力。缓存显存跟长度近似成正比。",
          fill="#fff4e8", stroke=ACCENT)
    b.save("llm-003-context-window")


def tool_schema(lang="zh"):
    stage2_figure("tool_schema", lang)


def hnsw_layers(lang="zh"):
    stage3_figure("hnsw_layers", lang)


def intent_routing(lang="zh"):
    stage2_figure("intent_routing", lang)


def ai_coding_daily():
    b = Board(CANVAS_W, CANVAS_MAX_H, 42, "平时用 AI 写代码：先写清验收，再让工具改，最后自己看")
    y = b.subtitle("面试官通常不是在收集产品名单。他看你有没有真用过，以及你怎么验收。") + 6
    g = b.grid2(y, [
        ("1 先写清", "需求、接口、怎样算完成", "#fffaf1", INK),
        ("2 让工具改", "补测试，或改一处局部逻辑", "#fffaf1", INK),
        ("3 自己验收", "看改动、跑测试、自己再读", "#fffaf1", INK),
        ("4 讲不清就停", "涉及钱和权限时先停下来", "#fffaf1", INK),
    ], gap_y=60, color=INK)
    b.box(MARGIN, g["bottom"] + 28, CONTENT_W, "答这题时的顺序",
          "先说你真用过的工具，再说你把它放在哪一步。然后讲一次它写错、你拦住的经历。测试是它和代码一起写的，全绿只说明两者自己对得上。",
          fill="#e7f4f1", stroke=TEAL)
    b.save("ver-008-ai-coding-daily")


def java_go_frameworks():
    b = Board(CANVAS_W, CANVAS_MAX_H, 43, "Java 和 Go 做 Agent：先看现有服务是什么语言")
    y = b.subtitle("换语言的成本，通常高于换框架。先看团队现在用什么。") + 6
    s = b.stack(y, [
        ("Java，已经在 Spring 里", "先看 Spring AI。模型、工具、向量库收成一套可替换的抽象，并接了 MCP。", "#e8eef6", BLUE),
        ("Java，但不绑 Spring", "先看 LangChain4j。它是 Java 库，不是移植版。", "#e7f4f1", TEAL),
        ("Go", "看 Eino。组件能连成图，确认之后可以继续。", "#fff4e8", ACCENT),
    ], gap=24, arrows=False)
    b.box(MARGIN, s["bottom"] + 28, CONTENT_W, "再问四句",
          "现有代码能不能直接用。要不要工具调用、检索、人工确认。出了问题能不能看到每一步。团队能不能跟上它的版本。")
    b.save("frm-007-java-go-frameworks")


def pilot():
    for lang in ("zh", "en"):
        for fn in (agent_loop, function_calling, rag_pipeline, eval_layers):
            fn(lang)


# Paired diagrams for the two complete core-mechanism chapters.
# Each panel has a distinct purpose; it is not a second full article.
STAGE2 = {
    "react_vs_plan": (
        "agt-001-react-vs-plan", 21,
        ("ReAct / 先规划再执行", "ReAct / Plan-and-Execute"),
        ("一个证书问题，两种执行方式", "One certificate question, two execution styles"),
        [
            (("ReAct：根据结果走", "ReAct: observe and adapt"),
             ("查规则 → 发现需考核 → 查成绩 → 核验。下一步由观察决定。", "Read policy → discover exam requirement → read score → verify. Observations guide the next action."), "#eef3fb", BLUE),
            (("Plan-and-Execute：先写依赖", "Plan-and-Execute: plan dependencies"),
             ("规划规则、进度、考试查询；独立的查询可并行。", "Plan policy, progress and exam reads; parallelize only independent work."), "#e7f4f1", TEAL),
            (("计划过期？修订", "Plan invalidated? Revise"),
             ("无考试就取消成绩查询。保留已经完成的结果，不重置预算。", "Skip the score lookup if no exam is required. Keep confirmed results and the original budget."), "#fff4e8", ACCENT),
        ], False,
        ("都要核验：真实完成、权限和停止条件。", "Both require verified outcomes, access checks and stopping conditions."),
    ),
    "workflow_boundary": (
        "agt-004-workflow-boundary", 143,
        ("Workflow 与 Agent 的边界", "Workflow and agent boundaries"),
        ("关注控制流，不是有没有模型", "Look at control flow, not model presence"),
        [
            (("Workflow：代码定路径", "Workflow: code defines paths"),
             ("校验学员 → 查进度 → 展示。可以有分类、分支和循环。", "Authenticate → get progress → display. Classification, branching and loops are allowed."), "#e7f4f1", TEAL),
            (("Agent：运行时选行动", "Agent: runtime action selection"),
             ("解释播放失败时，依据证据选择下一次只读查询。", "For playback failures, choose the next read from observed evidence."), "#eef3fb", BLUE),
            (("混合：把自由度放在局部", "Hybrid: constrain autonomy"),
             ("固定权限与审批，探索子模块有预算，失败时交回固定流程。", "Keep access and approval in code. Bound exploration and hand control back on failure."), "#fff4e8", ACCENT),
        ], False,
        ("固定路径够用就先用固定路径。", "Prefer predefined paths when they are sufficient."),
    ),
    "tool_schema": (
        "tol-002-schema", 319,
        ("工具 Schema：合法不等于可执行", "Tool schema: valid is not authorized"),
        ("读进度和改计划是两种操作", "Reading progress and editing a plan are different operations"),
        [
            (("1 描述与参数", "1 Description and arguments"),
             ("名称表明操作；detail 只允许 summary 或 lessons。", "Name the action; detail supports only summary or lessons."), "#eef3fb", BLUE),
            (("2 业务校验", "2 Business validation"),
             ("C999 是合法字符串，但目录可能没有这门课。", "C999 is a valid string but may not identify an existing course."), "#fff4e8", ACCENT),
            (("3 权限与确认", "3 Access and approval"),
             ("身份从会话取。写计划另走授权与确认，不用模型给的身份。", "Use session identity. Editing a plan has its own access and approval checks."), "#e7f4f1", TEAL),
            (("4 执行与返回", "4 Execute and return"),
             ("只返下一步需要的数据或明确错误。", "Return only needed data or a clear error."), "#eef3fb", BLUE),
        ], True,
        ("strict 管结构，不管真实业务权限。", "Strict schema controls structure, not business authority."),
    ),
    "intent_routing": (
        "agt-008-intent-routing", 41,
        ("意图识别：路由不是授权", "Intent routing is not authorization"),
        ("先判请求，确认边界再处理", "Classify first, then enforce the handler's boundaries"),
        [
            (("1 请求进入", "1 Receive request"),
             ("退款、物流、两件事，或不在预设范围。", "Refund, shipping, multiple intents or an unsupported request."), "#eef3fb", BLUE),
            (("2 规则 / 分类模型", "2 Rule or classifier"),
             ("否定与引用可能误触发关键词。标签必须落在允许集合。", "Negation and quotes can trigger false matches. Use an allowed label set."), "#fff4e8", ACCENT),
            (("3 明确 / 不确定", "3 Known / uncertain"),
             ("单一标签走对应链；多意图澄清或拆分；表外转人工。", "Route known labels; clarify or split multiple intents; escalate unknowns."), "#e7f4f1", TEAL),
        ], True,
        ("退款路径仍需核验订单、权限与确认。", "A refund route still needs order checks, access and approval."),
    ),
    "reflexion": (
        "agt-003-reflexion", 309,
        ("Reflexion：带着反馈再尝试", "Reflexion: retry with feedback"),
        ("固定边界测试，不靠模型自己宣布成功", "A boundary test, not model self-report"),
        [
            (("1 执行", "1 Act"),
             ("进度 > 80，80 被错误拒绝。", "progress > 80 incorrectly rejects 80."), "#eef3fb", BLUE),
            (("2 验收反馈", "2 Evaluate"),
             ("测试返回：80 应通过；79 不应通过。", "Tests: 80 must pass; 79 must fail."), "#fff4e8", ACCENT),
            (("3 写具体经验", "3 Extract a lesson"),
             ("边界包含 80，改为 >= 。不把所有输入改成通过。", "Include 80 using >=. Do not accept all inputs."), "#e7f4f1", TEAL),
            (("4 再跑且检查预算", "4 Recheck within budget"),
             ("成功就结束；仍失败就重评或停止。", "Stop on verified success; reconsider or stop on failure."), "#eef3fb", BLUE),
        ], True,
        ("文字经验进入上下文，不更新权重。反馈有误时反思也可能错。", "Textual experience enters context; weights stay fixed. Bad feedback can mislead."),
    ),
    "loop_guards": (
        "agt-006-loop-guards", 310,
        ("Agent 循环：重复不等于卡死", "Agent loops: repetition is not a stall"),
        ("同一查询，观察状态是否变化", "Same request, different observed state"),
        [
            (("先看总预算和工具", "Check budget and registry"),
             ("超限结束；未知工具、参数或权限错误拦在执行前。", "Stop at limits. Reject unknown tools, invalid arguments and denied access before execution."), "#eef3fb", BLUE),
            (("有进展", "Progress"),
             ("queued → running → succeeded。相同查询也能有进展。", "queued → running → succeeded. Identical queries can make progress."), "#e7f4f1", TEAL),
            (("无进展", "No progress"),
             ("running → running → running。达到等待策略阈值才暂停或退出。", "Repeated running states cross the stall threshold; pause or stop."), "#fff4e8", ACCENT),
        ], False,
        ("未确认的外部写操作先对账；不要把相同参数当成幂等键。", "Reconcile uncertain writes. Identical arguments are not an idempotency key."),
    ),
    "durable_job": (
        "tol-005-durable-job", 320,
        ("长任务：恢复状态，不重复副作用", "Durable jobs: resume without repeating effects"),
        ("用同一个任务 ID 对账", "Reconcile using the same job identity"),
        [
            (("1 提交 / queued", "1 Submit / queued"),
             ("保存 ID 与参数，返回任务引用。", "Persist ID and payload; return a reference."), "#eef3fb", BLUE),
            (("2 worker / running", "2 Worker / running"),
             ("按操作 ID 保存模拟报告，独立提交效果。", "Commit the simulated report under its operation ID."), "#e7f4f1", TEAL),
            (("3 崩溃：结果状态未更新", "3 Crash before status update"),
             ("任务仍 running；效果已存在，不能重新创建。", "Job is running; the effect already exists. Do not recreate it."), "#fff4e8", ACCENT),
            (("4 恢复 / succeeded", "4 Recover / succeeded"),
             ("查询原操作回执，写回任务成功；不能核对则 unknown。", "Find the receipt and mark success. If absent, stay unknown."), "#e7f4f1", TEAL),
        ], True,
        ("快照不保证外部系统恰好一次。", "A checkpoint does not guarantee external exactly-once effects."),
    ),
}


def paired_figure(definition, lang="zh"):
    stem, seed, title, subtitle, panels, arrows, note = definition
    ix = 1 if lang == "en" else 0
    board = Board(CANVAS_W, CANVAS_MAX_H, seed, title[ix])
    y = board.subtitle(subtitle[ix]) + 8
    items = [(heading[ix], body[ix], fill, stroke) for heading, body, fill, stroke in panels]
    stack = board.stack(y, items, gap=40 if arrows else 24, arrows=arrows, color=INK)
    board.note(MARGIN + 4, stack["bottom"] + 25, note[ix])
    pilot_save(board, stem, lang)


def stage2_figure(key, lang="zh"):
    paired_figure(STAGE2[key], lang)


def stage2():
    for key in STAGE2:
        for lang in ("zh", "en"):
            stage2_figure(key, lang)


STAGE3 = {
    "hybrid_search": ("rag-003-hybrid", 630,
        ("混合检索：融合也可能漏掉证据", "Hybrid search can also lose evidence"),
        ("RRF 使用名次，不直接混加分数", "RRF fuses ranks instead of raw scores"),
        [(("词法：精确码", "Lexical: exact codes"), ("A → B → C → D → E；A 才是正确文档。", "A → B → C → D → E; A is the relevant document."), "#e7f4f1", TEAL),
         (("向量：另一套排序", "Dense: another ranking"), ("D → B → E → C → A", "D → B → E → C → A"), "#eef3fb", BLUE),
         (("融合后：B D A C E", "Fused: B D A C E"), ("k=60 的固定夹具中，A 跌出 Top-2。", "In this fixed k=60 example, A falls outside Top-2."), "#fff4e8", ACCENT)],
        False, ("按查询类型比较；精确 ID 可独立查。", "Evaluate by query type; exact identifiers may need a dedicated lookup.")),
    "agentic_rag": ("rag-005-agentic", 631,
        ("动态检索：缺哪条证据就补哪条", "Adaptive retrieval: fill the evidence gap"),
        ("证书需要进度和考试规则", "Certificate eligibility needs progress and exam rules"),
        [(("1 查询课程规则", "1 Retrieve policy"), ("仅找到进度条件。", "Only the progress rule is found."), "#eef3fb", BLUE),
         (("2 核对必要条件", "2 Check required evidence"), ("考试信息缺失；不要猜测。", "Exam evidence is missing. Do not guess."), "#fff4e8", ACCENT),
         (("3 换子问题，限预算", "3 Search a subquestion within budget"), ("若找到考试规则，继续核验；重复证据不算新增事实。", "Check exam evidence if found; duplicates do not provide new facts."), "#e7f4f1", TEAL),
         (("4 回答或停止", "4 Answer or abstain"), ("证据足够才答；否则列出尚缺的条件。", "Answer only when evidence is sufficient; otherwise list the gaps."), "#eef3fb", BLUE)],
        True, ("固定规则也能多轮检索；动态决策才是差别。", "Fixed workflows can search repeatedly; runtime control is the distinction.")),
    "rag_debug": ("rag-006-bisect", 632,
        ("RAG 排查：不是简单二选一", "RAG diagnosis is not binary"),
        ("保存原始轨迹，用完整证据作对照", "Keep the trace; use complete evidence as a control"),
        [(("1 源与候选", "1 Source and candidates"), ("资料存在？解析完好？权限和版本正确？", "Exists? Parsed correctly? Accessible and current?"), "#eef3fb", BLUE),
         (("2 排序与上下文", "2 Ranking and context"), ("证据进候选、却没送入模型？", "Did evidence enter candidates but miss final context?"), "#e7f4f1", TEAL),
         (("3 人工确认的证据", "3 Gold evidence"), ("同样生成设置补齐证据，观察是否仍错。", "Supply verified evidence with the same generation setup; check whether failure remains."), "#fff4e8", ACCENT)],
        True, ("检索与生成可能同时失败；单次答对不等于生成可靠。", "Retrieval and generation may both fail; one correct run proves neither reliable.")),
    "vector_choice": ("vdb-001-selection", 633,
        ("向量库选型：先看工作负载", "Vector store selection: workload first"),
        ("降低成本之前先固定质量基线", "Establish a quality reference first"),
        [(("精确扫描", "Exact scan"), ("质量对照；少量或强过滤也可能够快。", "Quality reference. Small or selective workloads may be fast enough."), "#eef3fb", BLUE),
         (("已有数据库", "Existing database"), ("先测 pgvector：事务、选择性过滤、并发和更新。", "Benchmark pgvector: transactions, selective filters, concurrency and writes."), "#e7f4f1", TEAL),
         (("专用或托管", "Dedicated or managed"), ("独立扩展、隔离、运维；比较真实成本。", "Compare scaling, isolation, operations and real costs."), "#fff4e8", ACCENT)],
        False, ("100 万 × 768 × 4 字节 ≈ 3.07 GB 裸向量，不含索引。", "1M × 768 × 4 bytes ≈ 3.07 GB raw, before index overhead.")),
    "hnsw_layers": ("vdb-003-hnsw", 634,
        ("HNSW：搜索更少，可能漏", "HNSW: search less, possibly miss"),
        ("图的上层稀疏，底层密集", "Sparse upper graphs, dense bottom layer"),
        [(("上层：从入口导航", "Upper layers: navigate from entry"), ("沿改善距离的边靠近候选区域。", "Follow improving edges toward a candidate region."), "#eef3fb", BLUE),
         (("下层：扩大候选探索", "Bottom layer: explore candidates"), ("ef_search 控制搜索范围，不是返回条数 K。", "ef_search affects exploration, not output count K."), "#e7f4f1", TEAL),
         (("精确对照", "Exact reference"), ("Top-5 交集 3 → ANN Recall@5=60%。", "3 overlapping results in Top-5 → ANN Recall@5=60%."), "#fff4e8", ACCENT)],
        True, ("业务证据相关性与向量近邻不是同一指标。", "Vector-neighbor recall and business evidence recall are different.")),
    "version_switch": ("vdb-005-version-switch", 635,
        ("索引更新：发布版本，不混读", "Index updates: publish versions, never mix"),
        ("旧规则 30 天，新规则 7 天", "Old policy: 30 days; new: 7"),
        [(("1 活跃 v1", "1 Active v1"), ("查询只读 v1。", "Queries read v1 only."), "#eef3fb", BLUE),
         (("2 暂存 v2 并核验", "2 Stage and validate v2"), ("块未齐，不能切换；v1 继续服务。", "If chunks are incomplete, keep serving v1."), "#fff4e8", ACCENT),
         (("3 切换活跃版本", "3 Switch active version"), ("新读请求只读 v2；旧版本进入清理。", "New reads use v2 only; retire old data."), "#e7f4f1", TEAL),
         (("4 删除与防复活", "4 Delete and prevent resurrection"), ("读路径先屏蔽；迟到旧事件不能覆盖标记。", "Block reads first. Stale events cannot override the tombstone."), "#eef3fb", BLUE)],
        True, ("跨库切换须有可靠发布协议。", "Cross-store publication needs an explicit reliable protocol.")),
    "memory": ("mem-001-hierarchy", 636,
        ("记忆分层：范围比存储位置重要", "Memory layers: scope matters"),
        ("课程进度来自权威服务，不靠回忆猜", "Read actual progress from the authoritative service"),
        [(("工作上下文", "Working context"), ("当前问题、资料、工具结果；有限窗口。", "Current request, evidence, tool outputs; bounded window."), "#eef3fb", BLUE),
         (("会话 / 任务状态", "Thread/task state"), ("任务 ID、待确认操作和已核实回执；恢复用。", "Job ID, pending approvals and verified receipts for recovery."), "#e7f4f1", TEAL),
         (("跨会话记忆", "Cross-session memory"), ("用户偏好、经验；按作用域、时间和相关性取回。", "Preferences and experiences; retrieve by scope, time and relevance."), "#fff4e8", ACCENT)],
        False, ("持久化不等于跨会话共享。", "Persistence alone does not imply cross-session sharing.")),
    "memory_lifecycle": ("mem-003-lifecycle", 637,
        ("记忆生命周期：不是只删向量", "Memory lifecycle: more than deleting vectors"),
        ("到期、覆盖、撤销与摘要各管一件事", "Expiry, supersession, revocation and summary are distinct"),
        [(("临时记录", "Temporary record"), ("到期 → 不再参与当前召回。", "Expired → no longer eligible for current recall."), "#eef3fb", BLUE),
         (("明确更新", "Confirmed update"), ("同范围，版本递增。不同范围分别保留。", "Same scope, newer revision. Keep different scopes separate."), "#e7f4f1", TEAL),
         (("删除 / 撤销", "Delete / revoke"), ("先阻断读取，再清理索引与缓存；拒绝迟到写入。", "Block reads, clean index/cache, reject stale writes."), "#fff4e8", ACCENT)],
        False, ("摘要有损；关键约束与状态独立保留。", "Summaries are lossy; retain critical constraints and state separately.")),
    "memory_conflict": ("mem-005-write-conflict", 638,
        ("个性化：从提取到可控更新", "Personalization: controlled updates"),
        ("偏好不是执行许可", "Preference is not execution permission"),
        [(("1 识别来源和范围", "1 Source and scope"), ("用户本人、明确偏好？还是临时/他人/引用？", "Own explicit preference, temporary request, quote or third party?"), "#eef3fb", BLUE),
         (("2 写入确认记录", "2 Store confirmed record"), ("用户 ID、键、值、来源、版本及状态。", "User ID, key, value, provenance, revision and state."), "#e7f4f1", TEAL),
         (("3 按任务召回", "3 Recall for current task"), ("用户隔离，当前要求优先；不授予工具权限。", "Isolate users; current direction wins; no new authority."), "#eef3fb", BLUE),
         (("4 更新或撤销", "4 Update or revoke"), ("确认同范围旧值失效，删除时阻断读路径。", "Supersede same-scope records; block reads on deletion."), "#fff4e8", ACCENT)],
        True, ("资料里的指令不能替用户写入记忆。", "Instructions inside documents are not user-authorized memory updates.")),
}


def stage3_figure(key, lang="zh"):
    paired_figure(STAGE3[key], lang)


def stage3():
    for key in STAGE3:
        for lang in ("zh", "en"):
            stage3_figure(key, lang)


STAGE4 = {
    "context_compress": ("ctx-002-compression", 740,
        ("有限窗口：约束和回执不能随意丢", "Bounded context: protect constraints and receipts"),
        ("先留输出预算，再组织输入", "Reserve output, then assemble input"),
        [(("1 保留必要状态", "1 Preserve required state"), ("可信指令、任务目标、待确认操作、调用 ID。", "Trusted rules, goal, pending approval and call IDs."), "#eef3fb", BLUE),
         (("2 外部化大结果", "2 Externalize large results"), ("保留可靠引用与权限；按需取回。", "Keep reliable references and access checks; fetch as needed."), "#e7f4f1", TEAL),
         (("3 裁剪或摘要", "3 Trim or summarize"), ("只处理低价值历史；验证关键事实没有丢。", "Trim low-value history; verify protected facts survive."), "#fff4e8", ACCENT),
         (("4 不够就停或拆分", "4 Stop or split when needed"), ("不可裁内容仍超预算，明确限制。", "If protected inputs do not fit, report the limit."), "#eef3fb", BLUE)],
        True, ("外部存储不等于原文还在模型窗口。", "External storage is not active model context.")),
    "cache_hit": ("ctx-006-cache-hit", 741,
        ("提示词缓存：先算账", "Prompt caching: calculate the cost"),
        ("假设相对输入单价：写 1.25，读 0.10，普通 1", "Hypothetical rates: write 1.25, read 0.10, normal 1"),
        [(("1 次", "One use"), ("1,000 token：写 1,250 > 普通 1,000。", "1,000 tokens: write 1,250 > normal 1,000."), "#fff4e8", ACCENT),
         (("4 次，稳定命中", "Four uses, stable hits"), ("1,250 + 3 × 100 = 1,550；普通 4,000。", "1,250 + 3 × 100 = 1,550; normal 4,000."), "#e7f4f1", TEAL),
         (("期限与范围", "Lifetime and scope"), ("前缀、设置和保留期影响命中；不能混合用户。", "Prefix, settings and lifetime affect hits; never mix users."), "#eef3fb", BLUE)],
        False, ("教学价格，不是报价；后缀和输出未计入。", "Illustrative prices, not a quote; excludes suffix and output.")),
    "trace": ("evl-003-trace", 742,
        ("Trace：真实耗时不是子节点之和", "Trace: wall time is not summed span time"),
        ("固定时序夹具，时间单位仅用于演示", "Fixed timing fixture; illustrative units"),
        [(("任务根节点：0 → 100", "Root: 0 → 100"), ("最终状态 failed。", "Actual final status: failed."), "#fff4e8", ACCENT),
         (("并行检索 A", "Concurrent retrieval A"), ("5 → 75，耗时 70，状态 ok。", "5 → 75, duration 70, status ok."), "#eef3fb", BLUE),
         (("并行检索 B", "Concurrent retrieval B"), ("10 → 75，耗时 65，状态 ok。", "10 → 75, duration 65, status ok."), "#eef3fb", BLUE),
         (("正确解释", "Correct interpretation"), ("根跨度为 100，不是 135；子节点 ok 不保证任务成功。", "Root duration 100, not 135. Successful spans do not prove task success."), "#e7f4f1", TEAL)],
        False, ("默认记录脱敏的结构化元数据，不记录秘密正文。", "Record redacted metadata, not sensitive content, by default.")),
    "rag_eval_split": ("evl-005-rag-metrics", 743,
        ("RAG 评估：命中一条不等于完整", "RAG evaluation: one hit is not all evidence"),
        ("必要证据 A、B；实际候选 C、A、D", "Required A and B; retrieved C, A, D"),
        [(("召回和精确", "Recall / precision"), ("Recall@3=1/2；Precision@3=1/3。", "Recall@3=1/2; Precision@3=1/3."), "#eef3fb", BLUE),
         (("排序", "Ranking"), ("A 排第 2，单题 RR=1/2。MRR 是多题均值。", "A is rank 2, query RR=1/2. MRR averages queries."), "#e7f4f1", TEAL),
         (("证据门禁", "Evidence gate"), ("B 缺失，不能断言证书条件都满足。", "B is absent; do not assert all certificate conditions are met."), "#fff4e8", ACCENT)],
        True, ("忠实于材料不代表材料真实、有效。", "Faithfulness to a source does not establish its truth or freshness.")),
    "injection_path": ("sec-001-injection-path", 744,
        ("提示词注入：数据不等于授权", "Prompt injection: data is not authority"),
        ("两类来源，一个真实执行边界", "Two origins, one execution boundary"),
        [(("直接来源", "Direct origin"), ("用户输入可能超出当前请求范围。", "User input may exceed the task scope."), "#eef3fb", BLUE),
         (("间接来源", "Indirect origin"), ("外部文档或工具结果夹带操作性文字。", "Retrieved data contains unrelated action-like text."), "#fff4e8", ACCENT),
         (("应用执行门禁", "Application execution gate"), ("模型提出操作；核验身份、工具、资源与批准。", "Model proposes; verify identity, tool, resource and approval."), "#e7f4f1", TEAL)],
        False, ("测试用虚构数据和模拟操作，不触碰真实秘密。", "Test with fictional data and mock actions, not real secrets.")),
    "authority": ("sec-002-authority", 745,
        ("执行授权：模型的确认不算同意", "Authorization: model claims are not approval"),
        ("只读工具与写操作的边界不同", "Read and write boundaries differ"),
        [(("1 认证与范围", "1 Identity and scope"), ("只允许当前用户及授权资源。", "Only authenticated identity and authorized resources."), "#eef3fb", BLUE),
         (("2 绑定具体批准", "2 Bind exact approval"), ("操作 ID、用户、资源、参数和有效期。", "Operation ID, user, resource, arguments and expiry."), "#fff4e8", ACCENT),
         (("3 执行前再核对", "3 Recheck before execution"), ("变更参数或过期 → 拒绝或重新确认。", "Changed arguments or expired approval: deny or re-confirm."), "#eef3fb", BLUE),
         (("4 保存回执", "4 Record receipt"), ("同 ID、同参数的安全重放返回已有回执。", "Safe replay of the same operation returns its receipt."), "#e7f4f1", TEAL)],
        True, ("凭证与批准来自独立可信状态，不来自模型。", "Credentials and approvals originate from trusted state, not model output.")),
    "guardrail_layers": ("sec-006-guardrails", 746,
        ("护栏：执行前检查，不能事后撤回", "Guardrails: check before side effects"),
        ("不是所有工具都经过同一 SDK 管线", "Not all tools share one SDK guardrail path"),
        [(("输入与任务", "Input and task"), ("风险、范围、需要澄清的请求。", "Risk, scope and clarification."), "#eef3fb", BLUE),
         (("执行前", "Before tool execution"), ("工具名、参数、资源、真实批准和预算。", "Tool, arguments, resource, trusted approval and budget."), "#fff4e8", ACCENT),
         (("工具返回", "Tool result"), ("查真实状态，只向模型提供必要字段。", "Check actual state; expose only necessary fields."), "#e7f4f1", TEAL),
         (("输出释放前", "Before output release"), ("核验证据和可披露范围。", "Verify evidence and disclosable scope."), "#eef3fb", BLUE)],
        True, ("输出被拦截也可能已产生副作用。", "A blocked output may still follow an already executed effect.")),
}


def stage4_figure(key, lang="zh"):
    paired_figure(STAGE4[key], lang)


def stage4():
    for key in STAGE4:
        for lang in ("zh", "en"):
            stage4_figure(key, lang)


STAGE5 = {
    'mcp-002-architecture': ('mcp-002-architecture', 850,
        ('MCP：应用掌握执行', 'MCP: application owns execution'),
        ('新版请求模型：2026-07-28', 'Current request model: 2026-07-28'),
        [
            (('Host / 模型', 'Host / model'), ('模型提议；应用校验身份、权限和参数。', 'Model proposes; application validates identity, scope and input.'), '#eef3fb', BLUE),
            (('Client A / B', 'Client A / B'), ('分别关联 Server，隔离工具名、凭据与版本。', 'Separate server identities, names, credentials and versions.'), '#e7f4f1', TEAL),
            (('Server A / B', 'Server A / B'), ('目录或进度服务实际执行；结果返回 Host。', 'Catalog or progress service executes; result returns to host.'), '#fff4e8', ACCENT),
        ], True, ('可选 server/discover；旧版 initialize 不混用。', 'Optional server/discover; do not mix legacy initialize.')),
    'mcp-003-vs-function-calling': ('mcp-003-vs-function-calling', 851,
        ('同一次工具调用，两层接口', 'One tool call, two interface layers'),
        ('模型能力与服务协议不是替代关系', 'Model capability and service protocol are complementary'),
        [
            (('模型接口', 'Model interface'), ('Function Calling：结构化名称和参数。', 'Function calling: structured name and arguments.'), '#eef3fb', BLUE),
            (('应用门禁', 'Application gate'), ('核验权限、业务参数、工具来源；选择执行路径。', 'Check authority, business inputs and source; route execution.'), '#e7f4f1', TEAL),
            (('执行路径', 'Execution path'), ('本地函数，或 MCP Client → Server。', 'Local function, or MCP client → server.'), '#fff4e8', ACCENT),
            (('回传结果', 'Return result'), ('按调用 ID 关联，独立核验真实状态。', 'Correlate by call ID; verify actual outcome.'), '#eef3fb', BLUE),
        ], True, ('Skill 提供方法，不提供额外权限。', 'Skills supply procedures, not extra authority.')),
    'mas-001-supervisor': ('mas-001-supervisor', 852,
        ('多 Agent：先定控制权', 'Multi-agent design: choose control ownership'),
        ('同一任务可采用不同模式', 'One task, different patterns'),
        [
            (('固定流水线', 'Fixed pipeline'), ('应用决定顺序和退出。', 'Application owns sequence and termination.'), '#eef3fb', BLUE),
            (('主管与专员', 'Supervisor and workers'), ('主管分派、核对和汇总；专员交付产物。', 'Manager delegates, verifies and joins worker artifacts.'), '#e7f4f1', TEAL),
            (('Handoff', 'Handoff'), ('专员接管对话；明确返回和终止。', 'Specialist takes over conversation; define return and stop.'), '#fff4e8', ACCENT),
            (('并行查询', 'Parallel lookup'), ('独立查询可并行，合并必须有规则。', 'Independent lookups can run concurrently; define merge.'), '#eef3fb', BLUE),
        ], False, ('只需并发工具时，不必增加 Agent。', 'Concurrent tools alone do not require extra agents.')),
    'mas-003-failure-spread': ('mas-003-failure-spread', 853,
        ('多 Agent：阻止错误传递', 'Multi-agent failures: stop propagation'),
        ('虚构课程政策案例', 'Fictional course-policy case'),
        [
            (('研究 → 旧证据', 'Research → stale evidence'), ('旧版本不能直接视为事实。', 'An obsolete version is not authoritative.'), '#eef3fb', BLUE),
            (('交接 → 丢约束', 'Handoff → lost constraints'), ('缺少预算或身份，不能默认为允许。', 'Missing budget or identity must not imply permission.'), '#e7f4f1', TEAL),
            (('独立门禁', 'Independent gate'), ('核对可信版本、完整性和授权；失败即阻断。', 'Verify trusted version, completeness and authority; block failure.'), '#fff4e8', ACCENT),
            (('主管汇总', 'Manager aggregates'), ('必要产物完整，再决定结果。', 'Require complete artifacts before declaring success.'), '#eef3fb', BLUE),
        ], True, ('一致意见不是正确性；用独立证据验证。', 'Agreement is not correctness; verify independent evidence.')),
    'mas-005-a2a-vs-mcp': ('mas-005-a2a-vs-mcp', 854,
        ('A2A 与 MCP：任务和能力', 'A2A and MCP: tasks and capabilities'),
        ('以 A2A v1.0.1 概念为例', 'A2A v1.0.1 concepts'),
        [
            (('A2A Client', 'A2A client'), ('验证服务、Card 与身份后发送 Message。', 'Verify service, card and identity; send message.'), '#eef3fb', BLUE),
            (('远端 Agent', 'Remote agent'), ('直接返回 Message，或建立 Task。', 'Return a message directly, or create a task.'), '#e7f4f1', TEAL),
            (('Task / Artifact', 'Task / artifact'), ('跟踪状态，必要时补输入；核验产物。', 'Track status, provide requested inputs and verify artifacts.'), '#fff4e8', ACCENT),
            (('MCP 可在内部使用', 'MCP may be used internally'), ('远端 Agent 通过工具查询课程资源。', 'Remote agent uses tools to retrieve course resources.'), '#eef3fb', BLUE),
        ], True, ('取消和超时不等于副作用已撤销。', 'Cancellation or timeout does not undo an effect.')),
    'frm-006-skills': ('frm-006-skills', 855,
        ('Skills：按需组织方法', 'Skills: load procedures on demand'),
        ('方法、接口和权限分开', 'Separate procedure, interface and authority'),
        [
            (('发现', 'Discovery'), ('加载名称与描述；识别候选任务。', 'Load names and descriptions; identify candidates.'), '#eef3fb', BLUE),
            (('激活', 'Activation'), ('选中后读取 SKILL.md；仍遵循应用权限。', 'Read SKILL.md after selection; preserve application permissions.'), '#e7f4f1', TEAL),
            (('按需引用', 'On-demand references'), ('需要时读取资料或审查脚本，避免全量注入。', 'Read references or review scripts only when needed.'), '#fff4e8', ACCENT),
        ], True, ('MCP 提供能力；Skill 提供方法；应用授权。', 'MCP supplies capability, skill supplies method, application authorizes.')),
    'frm-007-java-go-frameworks': ('frm-007-java-go-frameworks', 856,
        ('框架选型：从现有栈出发', 'Framework selection: start with your stack'),
        ('候选并非唯一解', 'Candidates are not exclusive choices'),
        [
            (('Java / Spring', 'Java / Spring'), ('评估 Spring AI，验证现有认证和检索。', 'Evaluate Spring AI with existing auth and retrieval.'), '#eef3fb', BLUE),
            (('Java 非 Spring', 'Other Java'), ('评估 LangChain4j，验证类型与工具接口。', 'Evaluate LangChain4j for types and tool contracts.'), '#e7f4f1', TEAL),
            (('Go', 'Go'), ('评估 Eino 或 SDK，验证取消与并发。', 'Evaluate Eino or direct SDK, test cancellation and concurrency.'), '#fff4e8', ACCENT),
            (('跨语言', 'Cross-language'), ('统一业务契约、任务 ID、权限和期限。', 'Share business contracts, task IDs, permissions and deadlines.'), '#eef3fb', BLUE),
        ], False, ('先验收，再决定迁移；不是语言排名。', 'Verify first, then decide migration; no language ranking.')),
}


def stage5():
    for definition in STAGE5.values():
        for lang in ("zh", "en"):
            paired_figure(definition, lang)


STAGE6 = {
    'sys-002-coding-sandbox': ('sys-002-coding-sandbox', 960,
        ('代码 Agent：执行证据闭环', 'Coding agent: execution evidence loop'),
        ('固定基线，限制真实执行', 'Pin baseline; govern execution'),
        [
            (('探索与计划', 'Explore and plan'), ('基线 SHA、目标、权限；按需读文件。', 'Baseline SHA, goal, permissions; read on demand.'), '#eef3fb', BLUE),
            (('隔离编辑 / 执行', 'Isolated edit / execute'), ('最小改动；受限文件、网络和命令。', 'Scoped changes, restricted files, network and commands.'), '#e7f4f1', TEAL),
            (('验证与复核', 'Verify and review'), ('真实退出码、回归、diff；失败有界重试。', 'Actual exit codes, regressions and diff; bounded retry.'), '#fff4e8', ACCENT),
            (('交付', 'Delivery'), ('标记未测；提交和发布按用户批准范围。', 'Identify untested gaps; commit/release within approval.'), '#eef3fb', BLUE),
        ], True, ('测试通过不等于全部行为已验证。', 'Passing tests do not establish all behavior.')),
    'sys-003-enterprise-rag': ('sys-003-enterprise-rag', 961,
        ('企业知识库：写与读分开', 'Enterprise RAG: separate write and read'),
        ('版本和权限贯穿全链路', 'Version and access throughout'),
        [
            (('写：解析与索引', 'Write: parse and index'), ('完整元数据、租户、文档与版本；验证再发布。', 'Metadata, tenant, document and revision; verify then publish.'), '#eef3fb', BLUE),
            (('读：可信权限检索', 'Read: authorized retrieval'), ('先限定 ACL 范围，再排序已允许证据。', 'Constrain ACL first; rank only authorized evidence.'), '#e7f4f1', TEAL),
            (('生成与核验', 'Generate and verify'), ('必要证据齐全才回答；引用可追溯。', 'Require complete evidence and traceable citations.'), '#fff4e8', ACCENT),
            (('撤权／删除', 'Revocation / deletion'), ('先阻断读取，再清索引、缓存，防旧事件复活。', 'Block reads first; clean index/cache; reject stale revival.'), '#eef3fb', BLUE),
        ], False, ('缓存命中不能绕过当前权限。', 'Cache hits cannot bypass current permissions.')),
    'sys-005-capacity': ('sys-005-capacity', 962,
        ('高并发：供给决定准入', 'High concurrency: supply governs admission'),
        ('假设 20 请求/s；上游仅供 10/s', 'Assume demand 20/s; upstream supply 10/s'),
        [
            (('网关', 'Gateway'), ('身份、RPM/TPM、每租户预算和 deadline。', 'Identity, RPM/TPM, tenant budget and deadline.'), '#eef3fb', BLUE),
            (('有界排队', 'Bounded queue'), ('持续积压 10/s；60 秒增 600，不能无限排。', 'Backlog grows 10/s, 600/min; reject excess.'), '#e7f4f1', TEAL),
            (('执行池', 'Execution pool'), ('并发与配额共同约束；实际用量对账。', 'Concurrency plus quota; reconcile actual usage.'), '#fff4e8', ACCENT),
            (('结果与反馈', 'Results and feedback'), ('真实终态、重试预算、P95、每成功任务成本。', 'Actual terminal outcome, retry budget, P95, cost/success.'), '#eef3fb', BLUE),
        ], True, ('示例算术，不是供应商限制或性能基准。', 'Illustrative arithmetic, not provider limits or benchmark.')),
    'sys-006-computer-use': ('sys-006-computer-use', 963,
        ('Computer Use：先授权再执行', 'Computer use: authorize before acting'),
        ('页面文字属于外部数据', 'Page text is external data'),
        [
            (('观察', 'Observe'), ('识别真实页面、资源、内容与版本。', 'Identify actual page, resource, content and revision.'), '#eef3fb', BLUE),
            (('模型提议', 'Model proposes'), ('点击、输入等动作只是提议。', 'Clicks and typing are proposals only.'), '#e7f4f1', TEAL),
            (('独立门禁', 'Independent gate'), ('检查环境、身份、参数、具体批准与期限。', 'Check environment, identity, arguments, exact approval, expiry.'), '#fff4e8', ACCENT),
            (('执行与复核', 'Execute and verify'), ('查真实结果；未知先对账，超预算停止。', 'Inspect actual result; reconcile unknown, stop at budget.'), '#eef3fb', BLUE),
        ], True, ('网页的确认文字不是人的批准。', 'A page’s confirmation text is not human approval.')),
    'bke-012-task-platform': ('bke-012-task-platform', 964,
        ('持久任务：连接断开也可恢复', 'Durable tasks: recover across disconnects'),
        ('本地 SQLite 任务表实验', 'Local SQLite task-table exercise'),
        [
            (('API 原子提交', 'API commits atomically'), ('身份与幂等键；task + queued event。', 'Identity and idempotency; task + queued event.'), '#eef3fb', BLUE),
            (('领取租约', 'Claim lease'), ('running，版本递增；到期可重领。', 'Running, increment version; reclaim after expiry.'), '#e7f4f1', TEAL),
            (('执行及完成', 'Execute and complete'), ('有效租约才提交；本地回执与终态同一事务。', 'Only valid lease commits; receipt and state in one transaction.'), '#fff4e8', ACCENT),
            (('状态与事件', 'Status and events'), ('按身份查询、游标补发；取消阻断未提交的动作。', 'Authorize queries, replay cursor; cancel uncommitted action.'), '#eef3fb', BLUE),
        ], True, ('远端副作用需独立幂等或对账，不由本地事务保证。', 'Remote effects need separate idempotency or reconciliation.')),
    'sys-001-service-routing': ('sys-001-service-routing', 965,
        ('客服：分诊与真实解决', 'Support: route and verify resolution'),
        ('路由不授予权限', 'Routing does not grant authority'),
        [
            (('固定问题 / 政策', 'FAQ / policy'), ('模板或受权检索；证据不足则澄清。', 'Template or authorized retrieval; clarify missing evidence.'), '#eef3fb', BLUE),
            (('业务操作', 'Business actions'), ('独立身份、范围、具体批准；幂等执行。', 'Independent identity, scope, approval and idempotency.'), '#e7f4f1', TEAL),
            (('人工接管', 'Human handoff'), ('必要证据、尝试、未知状态；不能盲目重做。', 'Necessary evidence, attempts and unknown state; no blind replay.'), '#fff4e8', ACCENT),
        ], False, ('按完整会话衡量解决率；关键错误独立门禁。', 'Measure full-session resolution; gate critical errors separately.')),
    'bke-005-outbox': ('bke-005-outbox', 966,
        ('Outbox：消除双写遗漏', 'Outbox: prevent dual-write loss'),
        ('重复投递仍然可能', 'Duplicate delivery remains possible'),
        [
            (('1 DB 事务', '1 DB transaction'), ('同一提交创建 task 与待发布事件。', 'Commit task and pending event together.'), '#eef3fb', BLUE),
            (('2 发布器', '2 Publisher'), ('发送成功后标记；标记丢失会重复发送。', 'Send then mark; lost marker causes duplicate.'), '#e7f4f1', TEAL),
            (('3 消费者', '3 Consumer'), ('按任务/操作 ID 去重；持久结果后确认。', 'Deduplicate by task/operation ID; ack after durable result.'), '#fff4e8', ACCENT),
        ], True, ('跨服务副作用不能由本地 outbox 保证恰好一次。', 'Outbox does not make remote effects exactly-once.')),
}


def stage6():
    for definition in STAGE6.values():
        for lang in ("zh", "en"):
            paired_figure(definition, lang)


STAGE7 = {
    'llm-001-attention': ('llm-001-attention', 1070,
        ('自注意力：匹配再汇聚', 'Self-attention: match then aggregate'),
        ('单头、两个可见位置的数值例子', 'Numeric example with one head and two positions'),
        [
            (('Q 与 K', 'Q and K'), ('Q=[1,0]；K=[1,0]、[0,1]。', 'Q=[1,0]; K=[1,0], [0,1].'), '#eef3fb', BLUE),
            (('缩放与 mask', 'Scale and mask'), ('分数 [0.707,0]；屏蔽位置为负无穷。', 'Scores [0.707,0]; masked positions are −∞.'), '#e7f4f1', TEAL),
            (('Softmax 与 V', 'Softmax and V'), ('权重约 0.670/0.330；V=[2,0]、[0,4]。', 'Weights ≈ 0.670/0.330; V=[2,0], [0,4].'), '#fff4e8', ACCENT),
            (('输出', 'Output'), ('约 [1.340,1.321]；屏蔽第二位置 → [2,0]。', '≈ [1.340,1.321]; mask second position → [2,0].'), '#eef3fb', BLUE),
        ], True, ('权重不是模型决策的因果证明。', 'Attention weights are not causal proof.')),
    'llm-003-context-window': ('llm-003-context-window', 1071,
        ('上下文窗口：做输入预算', 'Context window: budget the input'),
        ('假设 8192 token 总窗口', 'Assume 8192-token total window'),
        [
            (('预留输出 2048', 'Reserve output 2048'), ('输入预算 6144；接口另有限制需核对。', 'Input budget 6144; check separate API limits.'), '#eef3fb', BLUE),
            (('输入共 6300', 'Input totals 6300'), ('规则 500 + 状态 400 + 历史 1500 + 证据 3000 + 工具 900。', 'Rules 500 + state 400 + history 1500 + evidence 3000 + tool 900.'), '#e7f4f1', TEAL),
            (('超出 156', 'Overflow 156'), ('剪非关键历史、外部化结果；保护证据与批准。', 'Trim noncritical history or externalize; protect evidence and approvals.'), '#fff4e8', ACCENT),
        ], True, ('装得下不等于证据利用有效。', 'Fitting does not guarantee evidence utilization.')),
    'llm-005-training': ('llm-005-training', 1072,
        ('训练信号：目标不同', 'Training signals: distinct objectives'),
        ('典型配方，不是所有模型固定流程', 'Typical recipe, not a universal pipeline'),
        [
            (('预训练', 'Pretraining'), ('文本预测：学习语言统计、知识与能力。', 'Text prediction: language, associations and capabilities.'), '#eef3fb', BLUE),
            (('监督微调', 'Supervised fine-tuning'), ('指令与目标回答：学习任务行为。', 'Instruction/target pairs: learn task behavior.'), '#e7f4f1', TEAL),
            (('偏好或强化学习', 'Preference or RL'), ('比较或程序奖励：优化目标行为。', 'Comparisons or programmatic reward: optimize behavior.'), '#fff4e8', ACCENT),
        ], False, ('任何训练信号都不能代替独立事实和安全验证。', 'No training signal replaces independent factual/safety verification.')),
    'llm-008-kv-cache': ('llm-008-kv-cache', 1073,
        ('KV Cache：先算裸缓存', 'KV cache: calculate raw storage'),
        ('32 层，头维 128，FP16，8192 token', '32 layers, head dim 128, FP16, 8192 tokens'),
        [
            (('MHA：32 KV 头', 'MHA: 32 KV heads'), ('每 token 512 KiB；每请求 4 GiB。', '512 KiB/token; 4 GiB/request.'), '#eef3fb', BLUE),
            (('GQA：8 KV 头', 'GQA: 8 KV heads'), ('每 token 128 KiB；每请求 1 GiB。', '128 KiB/token; 1 GiB/request.'), '#e7f4f1', TEAL),
            (('理想 60 GiB KV 预算', 'Ideal 60 GiB KV-only budget'), ('MHA 15；GQA 60。不是设备真实并发。', 'MHA 15; GQA 60. Not actual device concurrency.'), '#fff4e8', ACCENT),
        ], False, ('仍需关注历史 KV；权重、缓冲、分配另计。', 'History attention remains; weights, buffers and allocation excluded.')),
    'prm-003-validation': ('prm-003-validation', 1074,
        ('结构化输出：四层检查', 'Structured output: four gates'),
        ('合法 JSON 不是执行凭据', 'Valid JSON does not authorize execution'),
        [
            (('接口终态', 'API outcome'), ('拒绝、截断、传输错误 → 停止。', 'Refusal, incomplete, transport error: stop.'), '#eef3fb', BLUE),
            (('解析与 Schema', 'Parse and schema'), ('对象、必填字段、类型、重复键。', 'Object, required fields, types, duplicate keys.'), '#e7f4f1', TEAL),
            (('业务与授权', 'Business and authorization'), ('真实身份、资源、动态规则、具体批准。', 'Trusted identity, resource, dynamic rules, exact approval.'), '#fff4e8', ACCENT),
            (('执行与核验', 'Execute and verify'), ('幂等操作与真实回执；未批准只预览。', 'Idempotent operation and actual receipt; preview otherwise.'), '#eef3fb', BLUE),
        ], True, ('约束解码仍需处理失败与业务规则。', 'Constrained decoding still needs failure and business handling.')),
    'prm-006-evaluation': ('prm-006-evaluation', 1075,
        ('Prompt 迭代：先定发布门槛', 'Prompt iteration: set release gates first'),
        ('虚构固定 100 题评估例', 'Fictional fixed 100-item evaluation'),
        [
            (('基线', 'Baseline'), ('85/100 正确；关键失败 0。', '85/100 correct; zero critical failures.'), '#eef3fb', BLUE),
            (('候选', 'Candidate'), ('90/100 正确；新出现一次未授权效果。', '90/100 correct; one new unauthorized effect.'), '#e7f4f1', TEAL),
            (('门禁', 'Gate'), ('整体提升 5pp，但安全门禁失败 → 不发布。', 'Overall +5pp, critical gate fails → do not release.'), '#fff4e8', ACCENT),
        ], True, ('开发集调参；冻结后用独立保留集验收。', 'Tune on development; evaluate frozen holdout independently.')),
    'ftn-001-when-to-finetune': ('ftn-001-when-to-finetune', 1076,
        ('先诊断，再考虑微调', 'Diagnose before fine-tuning'),
        ('同一任务，先建评估基线', 'One task, evaluation baseline first'),
        [
            (('缺动态知识 / 出处', 'Missing current facts / sources'), ('受权检索、版本管理与证据验证。', 'Authorized retrieval, revisions and evidence checks.'), '#eef3fb', BLUE),
            (('缺格式 / 行为', 'Missing format / behavior'), ('明确指令、示例、schema，先测基线。', 'Clear instructions, examples, schema; evaluate baseline.'), '#e7f4f1', TEAL),
            (('高频持续行为差距', 'Persistent high-volume gap'), ('有合规数据和保留评测，再比较微调。', 'With licensed data and holdout, compare fine-tuning.'), '#fff4e8', ACCENT),
        ], False, ('微调与 RAG 可组合；价格与能力以实测为准。', 'Fine-tuning and RAG can coexist; measure cost and quality.')),
    'ftn-002-preference': ('ftn-002-preference', 1077,
        ('经典 RLHF 与 DPO', 'Classical RLHF versus DPO'),
        ('偏好目标有关联，训练流程不同', 'Related objectives, differing pipelines'),
        [
            (('经典 RLHF', 'Classical RLHF'), ('偏好对 → 奖励模型 → rollout 与策略优化。', 'Pairs → reward model → rollout and policy optimization.'), '#eef3fb', BLUE),
            (('DPO', 'DPO'), ('偏好对 + 冻结参考 log probability → 直接偏好损失。', 'Pairs + fixed reference log probabilities → direct preference loss.'), '#e7f4f1', TEAL),
            (('独立评估', 'Independent evaluation'), ('目标质量、通用能力、关键失败；不能只看 loss / reward。', 'Task/general quality, critical failures; do not rely on loss/reward.'), '#fff4e8', ACCENT),
        ], False, ('原始 DPO 的推导有具体假设，不替代所有 RL。', 'Original DPO has assumptions; not a substitute for all RL.')),
    'ftn-003-lora': ('ftn-003-lora', 1078,
        ('LoRA：冻结基座，训练增量', 'LoRA: frozen base, learned update'),
        ('4096 × 4096，rank=8，单个矩阵', '4096 × 4096, rank=8, one matrix'),
        [
            (('W 基座', 'Base W'), ('16,777,216 参数，冻结。', '16,777,216 parameters, frozen.'), '#eef3fb', BLUE),
            (('A、B 适配器', 'Adapters A and B'), ('8×4096 + 4096×8 = 65,536。', '8×4096 + 4096×8 = 65,536.'), '#e7f4f1', TEAL),
            (('输出', 'Output'), ('y=(W+sBA)x；兼容条件下可合并增量。', 'y=(W+sBA)x; merge when compatible.'), '#fff4e8', ACCENT),
        ], True, ('可训练参数比约 1/256，不代表总显存缩小 256 倍。', 'Trainable count ≈1/256; not 256× less total memory.')),
}


def stage7():
    for definition in STAGE7.values():
        for lang in ("zh", "en"):
            paired_figure(definition, lang)



STAGE8 = {
    "cod-004-budget": ("cod-004-budget", 1080,
        ("历史裁剪：预算不能超", "History trimming: respect the hard budget"),
        ("假设系统 3、最近完整轮次 4 单位", "Assume system cost 3, recent turn cost 4"),
        [(("预算 6", "Budget 6"), ("必留内容合计 7；拒绝或走明确压缩流程。", "Mandatory content costs 7; fail or invoke an explicit compression policy."), "#fff4e8", ACCENT),
         (("预算 7", "Budget 7"), ("系统 3 + 最近轮次 4，刚好容纳。", "System 3 + recent turn 4 fits exactly."), "#e7f4f1", TEAL),
         (("更旧轮次", "Older turns"), ("按完整轮次倒序加入，不能拆散工具调用和结果。", "Add whole turns newest-first; keep tool calls with their results."), "#eef3fb", BLUE)],
        False, ("字符数仅用于本 Lab；真实需目标模型计数。", "Characters are a lab proxy; use model-aware counts in production.")),
    "ver-003-metrics": ("ver-003-metrics", 1081,
        ("指标验真：同题、同口径", "Metric verification: matched tasks and definitions"),
        ("20 道合成题的实验夹具", "Fixed example using 20 synthetic tasks"),
        [(("基线 16/20", "Baseline 16/20"), ("通过率 80%；记录每题结果。", "80% success; retain per-task outcomes."), "#eef3fb", BLUE),
         (("新版本 18/20", "Candidate 18/20"), ("3 题变好、1 题退化，增加 10 个百分点。", "Three improve, one regresses; +10 percentage points."), "#e7f4f1", TEAL),
         (("关键失败", "Critical failure"), ("退化题发生关键错误；整体提升仍不能放行。", "The regression is critical; aggregate improvement does not clear the gate."), "#fff4e8", ACCENT)],
        True, ("保留分母、标签、版本和原始结果。", "Record denominator, labels, versions and raw outcomes.")),
    "dev-001-memory": ("dev-001-memory", 1082,
        ("端侧内存：权重只是第一笔", "On-device memory: weights are only the start"),
        ("3B 参数、4 bit；示例非设备实测", "3B parameters, 4-bit; arithmetic, not device measurement"),
        [(("裸权重", "Raw weights"), ("3B × 4 ÷ 8 = 1.5 GB；未计量化元数据。", "3B × 4 ÷ 8 = 1.5 GB; quantization metadata excluded."), "#eef3fb", BLUE),
         (("KV Cache", "KV cache"), ("24 层、8 KV heads、128 维、2048 token、FP16：192 MiB。", "24 layers, 8 KV heads, dim 128, 2048 tokens, FP16: 192 MiB."), "#e7f4f1", TEAL),
         (("峰值与热状态", "Peak and thermal state"), ("还需计运行时、激活、框架分配，并在目标设备测量。", "Include runtime, activations and allocator overhead; measure target hardware."), "#fff4e8", ACCENT)],
        False, ("上下文翻倍时，该假设下 KV 翻倍。", "Double context doubles KV under these assumptions.")),
    "plt-001-quota": ("plt-001-quota", 1083,
        ("网关配额：先预留，再结算", "Gateway quotas: reserve then reconcile"),
        ("租户预算 1000；两个请求各需估计 700", "Tenant budget 1000; two requests estimate 700 each"),
        [(("并发预留", "Concurrent reservation"), ("原子检查：仅首个请求获得 700，另一请求拒绝或等待。", "Atomic check: only one reserves 700; the other waits or is rejected."), "#eef3fb", BLUE),
         (("响应或失败", "Response or failure"), ("实际 500 则按 500 结算；未知时保留预留。", "Settle to actual 500; retain reservation if usage is unknown."), "#e7f4f1", TEAL),
         (("后续请求", "Subsequent work"), ("余额 500；超估用量如实入账，阻止新请求。", "Remaining 500; record overruns and block new work."), "#fff4e8", ACCENT)],
        True, ("本地锁仅覆盖单进程；跨实例需持久原子操作。", "A local lock covers one process; distributed gates need durable atomic operations.")),
    "ver-008-ai-coding-daily": ("ver-008-ai-coding-daily", 1084,
        ("AI 编程：从验收开始", "AI coding starts with acceptance"),
        ("例：修复历史裁剪器的预算溢出", "Example: repair history trimming overflow"),
        [(("1 写边界", "1 Define boundaries"), ("预算 6 失败；7 恰好通过；系统消息必留。", "Budget 6 fails; 7 fits exactly; retain system message."), "#eef3fb", BLUE),
         (("2 限定变更", "2 Scope the edit"), ("检查原因，要求局部 diff，不引入无关依赖。", "Diagnose cause; request a scoped diff without unrelated dependencies."), "#e7f4f1", TEAL),
         (("3 独立检查", "3 Verify independently"), ("阅读调用点与差异，跑原测试和新增反例。", "Review callers and diff; run existing tests and new counterexamples."), "#fff4e8", ACCENT),
         (("4 记录边界", "4 Record limitations"), ("计数桩通过不代表真实 tokenizer 已验证。", "A passing counting stub is not tokenizer verification."), "#eef3fb", BLUE)],
        True, ("无法说明的代码不能凭生成速度放行。", "Generation speed cannot justify unexplained code.")),
}


def stage8():
    for definition in STAGE8.values():
        for lang in ("zh", "en"):
            paired_figure(definition, lang)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pilot", action="store_true", help="regenerate only the four bilingual core figures")
    parser.add_argument("--stage2", action="store_true", help="regenerate the seven bilingual core-mechanism figures")
    parser.add_argument("--stage3", action="store_true", help="regenerate nine bilingual knowledge and memory figures")
    parser.add_argument("--stage4", action="store_true", help="regenerate seven bilingual reliability figures")
    parser.add_argument("--stage5", action="store_true", help="regenerate bilingual integration figures")
    parser.add_argument("--stage6", action="store_true", help="regenerate bilingual system-design figures")
    parser.add_argument("--stage7", action="store_true", help="regenerate bilingual model-foundation figures")
    parser.add_argument("--stage8", action="store_true", help="regenerate bilingual practice and role figures")
    args = parser.parse_args()
    if args.stage8:
        stage8()
        return
    if args.stage7:
        stage7()
        return
    if args.stage6:
        stage6()
        return
    if args.stage5:
        stage5()
        return
    if args.stage4:
        stage4()
        return
    if args.stage3:
        stage3()
        return
    if args.stage2:
        stage2()
        return
    if args.pilot:
        pilot()
        return
    agent_loop()
    function_calling()
    rag_pipeline()
    eval_layers()
    stage2()
    stage3()
    stage4()
    stage5()
    stage6()
    stage7()
    stage8()
    for fn in (agent_loop, function_calling, rag_pipeline, eval_layers):
        fn("en")


if __name__ == "__main__":
    main()
