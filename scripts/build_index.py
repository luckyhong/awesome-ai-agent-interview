#!/usr/bin/env python3
"""
扫描 questions/ 下的所有题目文件，自动生成：
  1. 每个分类目录下的 README.md（题目列表表格）
  2. 根目录 README.md 中 <!-- INDEX_START/END --> 和 <!-- STATS_START/END --> 之间的内容

用法：python3 scripts/build_index.py
"""
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_DIR = ROOT / "questions"
ROOT_README = ROOT / "README.md"

CATEGORY_TITLES = {
    "01-llm-fundamentals": "LLM 基础必备",
    "02-prompt-engineering": "Prompt 工程",
    "03-agent-fundamentals": "Agent 核心架构",
    "04-agent-memory": "Agent 记忆机制",
    "05-tool-use-function-calling": "工具调用 / Function Calling",
    "06-multi-agent-systems": "多智能体协作系统",
    "07-rag": "检索增强生成 RAG",
    "08-mcp-protocol": "MCP 协议与生态",
    "09-agent-frameworks": "主流 Agent 框架",
    "10-context-engineering": "上下文工程 Context Engineering",
    "11-evaluation-observability": "评估与可观测性",
    "12-vector-db-embedding": "向量数据库与 Embedding",
    "13-fine-tuning-alignment": "微调与对齐",
    "14-system-design": "开放性系统设计题",
    "15-safety-security": "Agent 安全与红队",
    "16-coding-challenges": "手写代码题",
    "17-backend-foundations": "后端地基",
    "18-transition": "转型卷",
    "19-verification": "验真卷",
    "20-role-tracks": "分轨卷",
}

TITLE_RE = re.compile(r"^#\s*(Q\d+\.\s*.+)$", re.MULTILINE)
META_RE = re.compile(
    r"`难度`\s*(?P<diff>[^\s`]+)\s*·\s*`标签`\s*(?P<tags>.+?)\s*·\s*`更新`\s*(?P<date>[\d-]+)"
)
V2_META_RE = re.compile(
    r"`难度`\s*(?P<diff>⭐+)\s*·\s*`轨道`\s*(?P<tracks>.+?)\s*·\s*`证据`\s*(?P<evidence>.+?)\s*·\s*`保质期`\s*(?P<date>[\d-]+)"
)
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)


def _strip_comment(value: str) -> str:
    value = value.strip()
    if value.startswith('"') or value.startswith("'"):
        return value
    return value.split(" #")[0].strip()


def parse_frontmatter(text: str) -> dict:
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}
    fm = {}
    nested_key = None
    nested = {}
    for line in match.group(1).splitlines():
        if nested_key and (line.startswith("  ") or line.startswith("\t")):
            item = re.match(r"^\s+([\w-]+):\s*(.*)$", line)
            if item:
                nested[item.group(1)] = _strip_comment(item.group(2)).strip("\"'")
            continue
        if nested_key:
            fm[nested_key] = nested
            nested_key = None
            nested = {}
        item = re.match(r"^([\w-]+):\s*(.*)$", line)
        if not item:
            continue
        key, raw = item.group(1), item.group(2)
        if key == "china_hot" and raw.strip() in ("", "|", ">"):
            nested_key = "china_hot"
            nested = {}
            continue
        fm[key] = _strip_comment(raw)
    if nested_key:
        fm[nested_key] = nested
    return fm


def stars(difficulty) -> str:
    try:
        n = int(str(difficulty).strip())
    except (TypeError, ValueError):
        text = str(difficulty or "")
        return text if "⭐" in text else ""
    n = max(1, min(5, n))
    return "⭐" * n


def parse_question_file(path: Path):
    text = path.read_text(encoding="utf-8")
    title_match = TITLE_RE.search(text)
    title = title_match.group(1).strip() if title_match else path.stem
    fm = parse_frontmatter(text)
    meta_match = META_RE.search(text)
    v2_match = V2_META_RE.search(text)

    difficulty = ""
    tags = ""
    date = ""
    if fm.get("difficulty"):
        difficulty = stars(fm["difficulty"])
    elif v2_match:
        difficulty = v2_match.group("diff")
    elif meta_match:
        difficulty = meta_match.group("diff")

    if fm.get("tracks"):
        tags = fm["tracks"].strip("[]")
    elif v2_match:
        tags = v2_match.group("tracks")
    elif meta_match:
        tags = meta_match.group("tags")

    if fm.get("verified_at"):
        date = fm["verified_at"]
    elif v2_match:
        date = v2_match.group("date")
    elif meta_match:
        date = meta_match.group("date")

    china_hot = ""
    hot = fm.get("china_hot")
    if isinstance(hot, dict) and hot.get("tier"):
        china_hot = hot["tier"]

    return {
        "file": path.name,
        "title": title,
        "difficulty": difficulty,
        "tags": tags,
        "date": date,
        "china_hot": china_hot,
    }


def build_category_readme(cat_dir: Path, title: str, items):
    lines = [
        f"# {title}",
        "",
        f"[← 返回总目录](../../README.md)",
        "",
        f"共 **{len(items)}** 题。持续更新中——按 [CONTRIBUTING.md](../../CONTRIBUTING.md) 的模板即可新增。",
        "",
        "| # | 题目 | 难度 | 轨道 | 国内高频 | 核验日期 |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for i, item in enumerate(items, 1):
        q_title = item["title"].split(".", 1)[-1].strip() if "." in item["title"] else item["title"]
        hot = item.get("china_hot") or "—"
        lines.append(
            f"| {i} | [{q_title}]({item['file']}) | {item['difficulty']} | {item['tags']} | {hot} | {item['date']} |"
        )
    lines.append("")
    (cat_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")


def build_root_index(all_items_by_cat):
    total = sum(len(v) for v in all_items_by_cat.values())
    dates = [item["date"] for items in all_items_by_cat.values() for item in items if item["date"]]
    last_verified = max(dates, default="unknown")
    badge_date = last_verified.replace("-", "--")  # Shields static badge escapes literal hyphens.
    stats_lines = [
        f"![Questions](https://img.shields.io/badge/题目总数-{total}-blueviolet)",
        f"![Categories](https://img.shields.io/badge/分类-{len(CATEGORY_TITLES)}-blue)",
        f"![Last Update](https://img.shields.io/badge/最近更新-{badge_date}-green)",
    ]

    index_lines = []
    for cat_key, cat_title in CATEGORY_TITLES.items():
        items = all_items_by_cat.get(cat_key, [])
        index_lines.append(f"| [{cat_title}](questions/{cat_key}/) | {len(items)} |")

    readme_text = ROOT_README.read_text(encoding="utf-8")

    def replace_block(text, start_marker, end_marker, new_content):
        pattern = re.compile(
            re.escape(start_marker) + r".*?" + re.escape(end_marker), re.DOTALL
        )
        replacement = f"{start_marker}\n{new_content}\n{end_marker}"
        return pattern.sub(replacement, text)

    readme_text = replace_block(
        readme_text, "<!-- STATS_START -->", "<!-- STATS_END -->", "\n".join(stats_lines)
    )
    table_header = "| 分类 | 题目数 |\n| --- | --- |\n"
    readme_text = replace_block(
        readme_text, "<!-- INDEX_START -->", "<!-- INDEX_END -->", table_header + "\n".join(index_lines)
    )
    lab_count = len(list((ROOT / "labs").glob("*/test_lab.py")))
    readme_text = re.sub(
        r"(!\[Labs\]\(https://img\.shields\.io/badge/可运行_Lab-)\d+(-teal\))",
        rf"\g<1>{lab_count}\g<2>", readme_text,
    )
    ROOT_README.write_text(readme_text, encoding="utf-8")

    english = ROOT / "README.en.md"
    if english.exists():
        en_text = english.read_text(encoding="utf-8")
        en_stats = [
            f"![Questions](https://img.shields.io/badge/questions-{total}-blueviolet)",
            f"![Categories](https://img.shields.io/badge/categories-{len(CATEGORY_TITLES)}-blue)",
            f"![Last Update](https://img.shields.io/badge/last_verified-{badge_date}-green)",
        ]
        en_text = replace_block(en_text, "<!-- STATS_START -->", "<!-- STATS_END -->", "\n".join(en_stats))
        en_text = re.sub(r"(!\[Labs\]\(https://img\.shields\.io/badge/(?:可运行_Lab|runnable_labs)-)\d+(-teal\))",
                         rf"\g<1>{lab_count}\g<2>", en_text)
        en_text = en_text.replace("badge/可运行_Lab-", "badge/runnable_labs-")
        english.write_text(en_text, encoding="utf-8")

    architecture = ROOT / "assets/architecture.svg"
    if architecture.exists():
        svg = architecture.read_text(encoding="utf-8")
        svg = re.sub(r"\d+ 题 · \d+ 分类 · \d+ Lab", f"{total} 题 · {len(CATEGORY_TITLES)} 分类 · {lab_count} Lab", svg)
        svg = re.sub(r"\d+ 题核心路径", f"{total} 题核心路径", svg)
        architecture.write_text(svg, encoding="utf-8")


def main():
    all_items_by_cat = defaultdict(list)
    for cat_key, cat_title in CATEGORY_TITLES.items():
        cat_dir = QUESTIONS_DIR / cat_key
        if not cat_dir.exists():
            continue
        files = sorted(f for f in cat_dir.glob("*.md") if f.name != "README.md")
        items = [parse_question_file(f) for f in files]
        all_items_by_cat[cat_key] = items
        build_category_readme(cat_dir, cat_title, items)

    build_root_index(all_items_by_cat)
    total = sum(len(v) for v in all_items_by_cat.values())
    print(f"索引已刷新：共 {total} 道题，{len(CATEGORY_TITLES)} 个分类。")


if __name__ == "__main__":
    main()
