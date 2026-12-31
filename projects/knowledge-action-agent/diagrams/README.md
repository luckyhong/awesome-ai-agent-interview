# 课程图解 · Course diagrams

[项目设计](../README.md) · [Project design](../README.en.md) · [第一周](../START.md) · [Week one](../START.en.md)

这些手绘线稿风格的 SVG 只放在能帮助理解机制的单元，目标架构与已实现架构分开。源文件使用不规则矢量笔触、开放式箭头和手写体轮廓；不依赖浏览器字体或在线渲染。蓝色表示反馈、允许或主路径，红色表示拒绝、等待或错误，虚线表示可选路径。深浅主题使用相同布局。

These whiteboard-style SVGs appear only where they help explain the mechanism. Target and implemented architectures are separate. Irregular vector strokes, open arrowheads and outlined lettering need neither reader-installed fonts nor online rendering. Blue marks feedback, permission or the main path; red marks denial, waiting or error; dashed lines mark optional paths. Both color themes share the layout.

| 图解 / Figure | 中文 | English | 对应内容 / Lesson |
| --- | --- | --- | --- |
| 目标架构 · Target | [SVG](target-architecture.svg) | [SVG](target-architecture.en.svg) | [设计](../README.md) / [Design](../README.en.md) |
| 第一周收尾 · Week one | [SVG](week-one.svg) | [SVG](week-one.en.svg) | [第一周](../START.md) / [Week one](../START.en.md) |
| 模型输出校验 · Output validation | [SVG](d03-validation.svg) | [SVG](d03-validation.en.svg) | [D03](../curriculum/D03.md) / [D03 EN](../curriculum/D03.en.md) |
| 第三周收尾 · Week three | [SVG](week-three.svg) | [SVG](week-three.en.svg) | [第三周](../WEEK3.md) / [Week three](../WEEK3.en.md) |
| 上下文裁剪 · Context groups | [SVG](d14-context-groups.svg) | [SVG](d14-context-groups.en.svg) | [D14](../curriculum/D14.md) / [D14 EN](../curriculum/D14.en.md) |
| 第二周收尾 · Week two | [SVG](week-two.svg) | [SVG](week-two.en.svg) | [第二周](../WEEK2.md) / [Week two](../WEEK2.en.md) |
| 切块偏移 · Chunk offsets | [SVG](d07-chunk-offsets.svg) | [SVG](d07-chunk-offsets.en.svg) | [D07](../curriculum/D07.md) / [D07 EN](../curriculum/D07.en.md) |
| 有限重试 · Bounded retry | [SVG](d04-retry.svg) | [SVG](d04-retry.en.svg) | [D04](../curriculum/D04.md) / [D04 EN](../curriculum/D04.en.md) |

可编辑源： [scripts/render_course_diagrams.py](../../../scripts/render_course_diagrams.py)，同一源定义双语标签、几何坐标和箭头。字体使用 LXGW WenKai Regular 和 Caveat Regular（SIL OFL 1.1）；不随仓库分发字体。安装 FontTools 仅用于图解再生成，不是学习工程的依赖。字体来源见源文件及 [README 图解脚本](../../../scripts/render_readme_diagram.py)。

Editable source: [scripts/render_course_diagrams.py](../../../scripts/render_course_diagrams.py) defines both languages, geometry and arrows. Lettering uses LXGW WenKai Regular and Caveat Regular (SIL OFL 1.1); no fonts are bundled. FontTools is needed only for regeneration, not to study or run the project. The font sources are in the renderer and [README diagram script](../../../scripts/render_readme_diagram.py).

```bash
python scripts/render_course_diagrams.py /path/to/WenKai.ttf /path/to/Caveat.ttf
```

从仓库根目录执行；修改图解时同步检查对应代码契约、两个语言和窄屏显示。后续各周完成后再补架构演进图，不预先展示未实现功能为实测。

Run from the repository root. When updating, review the code contract, both languages and narrow rendering. Add the next architecture checkpoints as each week becomes runnable rather than presenting planned functionality as verified.
