#!/usr/bin/env python3
"""Render the bilingual README sketch as self-contained SVG.

Requires fonttools and two OFL fonts (no fonts are bundled):
  LXGW WenKai Regular 1.531: https://github.com/lxgw/LxgwWenKai
  Caveat Regular: https://github.com/google/fonts/tree/main/ofl/caveat
Usage: python scripts/render_readme_diagram.py /path/to/WenKai.ttf /path/to/Caveat.ttf

The text is converted to vector outlines for consistent rendering on GitHub;
edit the label strings and hand-drawn pen paths here to regenerate.
"""
from __future__ import annotations

import sys
from html import escape
from pathlib import Path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]

STYLE = """
  .pen { fill:none; stroke:#354b56; stroke-width:2.8; stroke-linecap:round; stroke-linejoin:round; }
  .echo { fill:none; stroke:#354b56; stroke-width:1.05; stroke-linecap:round; opacity:.34; }
  .accent { fill:none; stroke:#176f81; stroke-width:3; stroke-linecap:round; stroke-linejoin:round; }
  .stop { fill:none; stroke:#a74d35; stroke-width:2.7; stroke-linecap:round; stroke-linejoin:round; }
  .ink { fill:#263741; }
  .blue { fill:#176f81; }
  .red { fill:#a74d35; }
  .note { fill:#53626a; }
  @media (prefers-color-scheme: dark) {
    .pen,.echo { stroke:#bbcbd3; }
    .accent { stroke:#75c9d6; }
    .stop { stroke:#eea38a; }
    .ink { fill:#e5edf1; }
    .blue { fill:#8ad3df; }
    .red { fill:#f3ab93; }
    .note { fill:#b5c5ca; }
  }
"""

# Individual strokes have deliberately irregular hand-drawn curves, open
# arrowheads and a few overlapping pen marks. No grid, panel, shadow or gradient.
STROKES = """
<!-- request and response -->
<path class="pen" d="M183 65 Q181 83 184 102 M176 94 L184 103 192 94"/>
<path class="pen" d="M214 102 Q217 86 214 65 M206 74 L214 64 222 72"/>
<!-- runtime -->
<path class="accent" d="M65 111 Q145 106 230 111 T347 109 L351 181 Q270 185 192 181 T64 182 Q67 148 65 111"/>
<path class="echo" d="M68 114 Q201 110 344 113 M66 180 Q200 184 345 179"/>
<!-- model -->
<path class="pen" d="M511 108 C558 104 590 122 590 147 C589 178 551 188 514 185 C466 188 439 168 440 145 C440 122 475 110 511 108"/>
<path class="echo" d="M447 143 C454 118 485 112 510 111"/>
<path class="pen" d="M355 139 Q392 136 435 139 M427 132 L436 139 427 146 M436 155 Q395 158 355 155 M364 147 L354 155 364 163"/>
<!-- tool request -->
<path class="pen" d="M206 185 Q201 206 206 240 M197 230 L206 241 215 231"/>
<!-- application gate -->
<path class="pen" d="M66 250 Q153 246 235 249 T350 248 L347 322 Q259 319 180 323 T66 320 Q64 283 66 250"/>
<path class="echo" d="M69 253 Q202 249 346 251"/>
<!-- blocked branch: always ends here -->
<path class="stop" d="M351 282 Q393 278 433 283 M423 275 L434 283 422 291"/>
<path class="stop" d="M463 312 Q511 309 560 311"/>
<!-- allowed branch -->
<path class="accent" d="M206 325 Q210 346 206 371 M198 360 L206 372 215 362"/>
<!-- execution -->
<path class="pen" d="M65 378 Q133 374 210 377 T348 377 L350 431 Q227 434 65 429 Q67 404 65 378"/>
<!-- return observed result -->
<path class="accent" d="M64 406 C45 410 35 402 36 379 L37 211 Q34 151 64 151 M53 143 L64 151 53 160"/>
<!-- trace note bracket -->
<path class="echo" d="M70 466 Q310 462 548 465"/>
"""

LABELS = [
    (205, 51, 35, "ink", -1.0, "用户请求 / 回答", "Request / answer"),
    (207, 143, 34, "blue", -0.8, "Agent 运行时", "Agent runtime"),
    (207, 170, 25, "note", 0.7, "组织状态与证据", "State + evidence"),
    (515, 157, 32, "ink", -1.8, "语言模型", "Model"),
    (280, 225, 26, "note", 1.0, "工具请求", "Tool request"),
    (207, 280, 33, "ink", -0.9, "执行前校验", "Tool gate"),
    (207, 308, 25, "note", 0.6, "参数 · 权限 · 审批", "Args · access · approval"),
    (518, 275, 26, "red", -1.2, "待确认 / 拒绝", "Ask / deny"),
    (518, 301, 25, "red", 0.8, "不调用工具", "No tool call"),
    (265, 354, 26, "blue", -1.0, "已授权", "Allowed"),
    (207, 414, 33, "ink", -0.8, "调用获准工具", "Execute tool"),
    (23, 287, 22, "blue", -90, "返回实际结果", "Tool result"),
    (310, 493, 26, "note", -0.7, "全链路：Trace 记录 · Eval 验证", "Trace + evaluation throughout"),
]

TITLES = ("Agent 执行链路", "Agent execution loop")
DESCS = (
    "用户与运行时交换请求和回答。运行时组织状态与证据、调用模型。工具请求经过参数、权限和审批检查；获准则执行工具并回填结果，否则要求确认或拒绝。追踪与评估贯穿流程。",
    "The user exchanges a request and answer with the runtime. The runtime reads state and evidence and consults the model. Tool requests are checked for parameters, permissions and approval. Authorized tools return observed results; otherwise ask or deny. Trace and evaluation span the workflow.",
)

def render(index: int, font_path: str) -> str:
    face = TTFont(font_path)
    glyphs = face.getGlyphSet()
    cmap = face.getBestCmap()
    units = face["head"].unitsPerEm
    defs = {}
    rows = []

    for x, y, size, color, angle, zh, en in LABELS:
        label = (zh, en)[index]
        # Caveat has a small x-height; increase its nominal size.
        scale = (size * (1.24 if index else 1)) / units
        names = [cmap[ord(c)] for c in label]
        widths = [glyphs[n].width for n in names]
        offset = -sum(widths) / 2
        uses = []
        for char, name, width in zip(label, names, widths):
            if not char.isspace():
                gid = f"g{face.getGlyphID(name)}"
                if gid not in defs:
                    pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.0f}")
                    glyphs[name].draw(pen)
                    defs[gid] = pen.getCommands()
                uses.append(f'<use href="#{gid}" xlink:href="#{gid}" x="{offset:.1f}"/>')
            offset += width
        rows.append(f'<g class="{color}" aria-label="{escape(label)}" transform="translate({x} {y}) rotate({angle}) scale({scale:.6f} {-scale:.6f})"><title>{escape(label)}</title>{"".join(uses)}</g>')
    glyph_defs = "\n".join(f'<path id="{gid}" d="{data}"/>' for gid, data in defs.items())
    label_groups = "\n".join(rows)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="680" height="570" viewBox="0 0 620 520" role="img" aria-labelledby="title desc">
<title id="title">{TITLES[index]}</title>
<desc id="desc">{DESCS[index]}</desc>
<!-- Editable layout and text: scripts/render_readme_diagram.py.
     Lettering: {"Caveat" if index else "LXGW WenKai"}, SIL Open Font License 1.1. -->
<style>{STYLE}</style>
<defs>
{glyph_defs}
</defs>
{STROKES}
{label_groups}
</svg>
'''

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    for i, path in enumerate(sys.argv[1:]):
        name = ("agent-runtime.svg", "agent-runtime.en.svg")[i]
        (ROOT / "assets" / name).write_text(render(i, path), encoding="utf-8")
