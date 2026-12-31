# 11B 第一周验收记录

[English](VERIFICATION.en.md) · [第一周入口](START.md) · [样板契约](PILOT.md)

日期：2026-12-31。基线为 11A 合并提交 `f9812467cbd5d6619604043c50561c59d39ff9ef`。

这是第一周 11B 的历史验收记录；后续实现见 [第二周验收](VERIFICATION-W2.md)。

## 实际维护者测试

在 Linux / Python 3.12.16 的干净 checkout 中从命令行运行维护者验收。没有模型凭证或付费外部调用。下面是观察结果，不是学习者成功率。

| 验收面 | 实际结果 |
| --- | --- |
| 初始 starter | D01 故意未通过，并提示待实现；第二次复制到非空目录被拒绝 |
| 独立参考 checkpoint | D01、D02、D03、D04、D05 五次从干净临时目录运行，累计测试通过 |
| 同一工程连续学习 | 维护者按日应用对应实现，累计测试通过，进度文件保持；非真人独立试学 |
| D05 全量 unittest | 24 个命名测试方法通过，含多个类型、长度、权限配置和失败的子用例 |
| W1-01..08 基线 | 8/8 通过，fixture=week1-v0.1，live=not_run |
| 故意错误的 evaluator 输入 | 修改 W1-01 的合法预期状态，CLI 退出 1，7/8，gate 失败；恢复后退出 0、8/8 |
| 可选模型适配器 | 模拟 HTTP 交换覆盖请求体、明确限流、配额、超时、拒绝、截断、错误响应与用量；真实服务未调用 |
| 本地检查范围 | 已在 Linux 实跑。GitHub 三系统 Python 3.11 CI 增加相同的 checkpoint 验收步骤；具体结果以对应提交 CI 为准 |

连续学习时发现快速修改同长度 Python stage 文件可能命中旧的字节码缓存，导致已经更新的单元仍被检查器判为旧状态。改为读取独立的 `stage.txt` 纯文本编号，并在同一个学习目录连续执行 D01–D05 作为回归。此测试是维护者按任务链装配参考实现，不代表有五天真实学员经历。

## 复现

从本目录：

```bash
python course.py verify
python course.py checkpoint D05 ../../../academy-verify-week1
cd ../../../academy-verify-week1
python -m unittest discover -s tests -v
python -m academy_agent evaluate --json
```

如果路径已有内容，请选择另一个空目录。Windows 用 `py -3`，macOS/Linux 可用 `python3`。所有代码测试均使用合成数据；测试中模型 transport 注入固定响应，不依赖网络。示例输出：

```text
W1-01 PASS
W1-02 PASS
W1-03 PASS
W1-04 PASS
W1-05 PASS
W1-06 PASS
W1-07 PASS
W1-08 PASS
8/8 passed; fixture=week1-v0.1; live=not_run
```

真实使用量未知时保持 null；模拟结果不产生真实 token 数或费用。8/8 是固定的八个行为用例，不是独立模型效果指标。

## 未验证事项与下一阶段

- 真实模型、地区网络、供应商限流/计费、真实用户完成时间与隔期学习效果：未验证。可选 adapter 仅做本地模拟 HTTP 交换测试，不声称服务兼容或质量实测。
- 在 11B 检查点，D06–D30 的检索、工具、权限、持久化、部署及 8 项 E2E 契约尚未实现。
- 还没有真人试学，11A 制定的学习者反馈门槛仍需后续完成。诚邀不同背景的读者在自己设备独立完成，提交脱敏的失败用例或学习卡点；不上传密钥、评测原始个人信息或实际面经以外的推断数据。

后续可进入 D06–D10 检索与知识库样板，前提是第一周学习路线和三系统 CI 稳定。
