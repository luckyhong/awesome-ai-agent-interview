# 第五周 · 把 Agent 交给一个真正的用户界面

[English](WEEK5.en.md) · [第四周](WEEK4.md) · [课程地图](CURRICULUM.md)

第四周已经能从命令行保存学习报告。但是用户不会记住一长串摘要，也不会一直保持网络连接。第五周把同一个 Agent 接到 FastAPI 和浏览器，不重写前四周的证据、工具、审批和事务逻辑。

| 单元 | 今天实现 | 实际过关 |
| --- | --- | --- |
| [D21](curriculum/D21.md) | HTTP 与本地教学身份 | 身份由服务端令牌确定；请求错误、缺权限与缺证据分开 |
| [D22](curriculum/D22.md) | 页面、证据与明确审批 | 显示完整预览；没有确认不允许提交；换任务清空确认 |
| [D23](curriculum/D23.md) | 持久队列、租约及取消 | worker 中断后恢复；过期 worker 无权提交；有界重试 |
| [D24](curriculum/D24.md) | SSE、任务事件和重连 | 按任务、主体、游标恢复；区分终态和网络断开 |
| [D25](curriculum/D25.md) | 全路径验收 | 实际 HTTP 连接、断线、重启、恢复回执、越权拒绝；固定评测 |

## 继续自己的工程

在学习目录先运行 `python check.py D20`，备份或提交自己的代码。更新课程仓库后，在本课程目录执行：

```bash
python course.py upgrade ../../../my-academy-agent
```

Git 与 ZIP 读者均可按 [升级说明](START.md#后续每周如何继续) 更新课程源；命令指向原学习目录。

替换为自己的路径。该步只添加新练习、夹具、测试和 requirements-web.txt，更新未改过的检查器。旧代码、学习记录、数据库不覆盖。D21 首次引入外部 Python 依赖；前四周仍不需要安装包。回到学习目录（能看到 requirements-web.txt），按下面方式创建虚拟环境，不要在系统 Python 中安装课程依赖。

<a name="venv"></a>

### 建立 Python 虚拟环境

macOS / Linux：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-web.txt
```

Windows PowerShell（无需修改执行策略）：

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-web.txt
```

确认 Python 版本和安装位置：`python -m pip --version`（Windows 使用上面的虚拟环境解释器）。后续所有 `python` 命令均使用同一个虚拟环境；Windows PowerShell 不激活时，将命令的 `python` 替换为 `.\.venv\Scripts\python.exe`。新开终端时先进入同一工作目录，再激活或指定该解释器。若安装失败，先保留原始错误并检查 Python 版本/网络，不要随意改依赖版本。

固定依赖是课堂复现基线，不称作最新版。官方文档：[FastAPI 测试](https://fastapi.tiangolo.com/tutorial/testing/) · [流式响应](https://fastapi.tiangolo.com/advanced/stream-data/) · [SQLite 事务](https://www.sqlite.org/lang_transaction.html)。

## 先观察完整参考应用

新建独立参考目录（不算自己的实现）：

```bash
python course.py checkpoint D25 ../../../academy-reference-w5
cd ../../../academy-reference-w5
```

在参考目录按 [虚拟环境步骤](#venv) 安装固定依赖，再启动：

```bash
python -m academy_agent.serve
```

服务只监听 `127.0.0.1:8765`，终端生成两份一次启动内有效的教学令牌。用本机浏览器打开 [http://127.0.0.1:8765](http://127.0.0.1:8765)，输入 Alice 令牌、点击 Connect。另开一个终端，在同一参考目录及同一虚拟环境中运行：

```bash
python -m academy_agent.worker
```

两个进程默认共享 workspace 内 academy-web.sqlite3。若使用自定义 `--db`，两端必须指定同一文件。在网页选择 A，Check 查看引用的 v2 和 4/6 进度；Preview 阅读整份报告；Approve 确认对应摘要，Submit 才创建队列任务。观察 queued → running → succeeded、回执和事件 ID。复制页面 task ID；刷新后重新连接（重启服务后用新令牌），填入同一 task ID，再 Recover。正常恢复同一回执，不创建新报告。也可先停止 worker，提交后取消，重启 worker，验证不会新增业务报告。

```bash
python -m academy_agent.web_eval
python check.py D25
```

从一个干净数据库尝试两个身份。Bob 使用 Alice 的 task ID，应得到相同的拒绝结果（与不存在的一样），不能看到 Alice 的事件或回执。

<details>
<summary>查看实际参考界面（桌面预览、手机窄屏回执）</summary>

截图来自本地合成数据实测；一次性任务编号和摘要都不是登录凭证。

![桌面报告预览](screenshots/report-preview-desktop.png)

<img src="screenshots/report-receipt-mobile.png" width="320" alt="手机窄屏深色模式恢复回执和持久任务事件">

</details>

结束时在两个终端分别按 Ctrl+C 停止 worker 和 API。下一单元要读取新的阶段数字与代码，修改后需重新启动对应进程；端口被占用先检查是否仍有上一单元服务。

## 按背景加练

- 开发入门：先手工通过浏览器的正常和拒绝流程，再画四种状态。
- iOS/前端：实现原生客户端的同等会话、确认、请求 generation 和 SSE 游标恢复，不把页面成功提示当作事务成功。
- 后端：验证两个 worker 争同一任务、旧租约到期、取消和重启，实际核对数据库表行。
- QA/数据/平台：设计一个未见过的故障矩阵，分别记录请求、事件、效果与回执。

## 实现边界

本地随机令牌建立合成 Alice/Bob 身份，不是生产登录、TLS 或多租户文件保护。浏览器内存保存令牌，不将其写入本地存储。服务不开放公网、真实模型、支付或外部写入。SSE 传的是 SQLite 任务事件，不是模型 token；事件连接不持有业务事务。队列租约为 10 秒、最多三次领取，适合小型本地任务，不是可扩展分布式队列。继续 [第六周](WEEK6.md)：MCP、观测、容器部署、陌生需求和答辩。

[验收记录](VERIFICATION-W5.md)
