#!/usr/bin/env python3
"""
给 questions/ 和 questions-en/ 下每道题（不含各分类 README.md）加 YAML frontmatter（v2 训练系统数据模型）。

用法：python3 scripts/migrate_frontmatter.py [--dry-run]
幂等：已有隐藏元数据的文件跳过；旧式可见 YAML 原样包进 HTML 注释。
存量题未逐题核源，evidence_level 诚实标 inference；verified_at 取文件现有 `更新` 日期。
"""
import re
import sys
from pathlib import Path
from question_metadata import hide_metadata, has_hidden_metadata, parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_DIR = ROOT / "questions"

# 分类目录 -> (id 缩写, 卷, 章节中文名, tracks, half_life_days)
# 卷映射：01/02/03/04/05/07/12/16→地基卷；10/11/14/15→区分卷；06/08/09/13→分轨卷
# 半衰期：原理类（01/03/12）365；框架类（09）90；协议类（08）180；其余 180
CATEGORIES = {
    "01-llm-fundamentals":        ("LLM", "地基卷", "LLM 基础必备", ["agent", "应用"], 365),
    "02-prompt-engineering":      ("PRM", "地基卷", "Prompt 工程", ["agent", "应用"], 180),
    "03-agent-fundamentals":      ("AGT", "地基卷", "Agent 核心架构", ["agent", "应用"], 365),
    "04-agent-memory":            ("MEM", "地基卷", "Agent 记忆机制", ["agent", "应用"], 180),
    "05-tool-use-function-calling": ("TOL", "地基卷", "工具调用 / Function Calling", ["agent", "应用"], 180),
    "06-multi-agent-systems":     ("MAS", "分轨卷", "多智能体协作系统", ["agent", "应用"], 180),
    "07-rag":                     ("RAG", "地基卷", "检索增强生成 RAG", ["agent", "应用"], 180),
    "08-mcp-protocol":            ("MCP", "分轨卷", "MCP 协议与生态", ["agent", "应用"], 180),
    "09-agent-frameworks":        ("FRM", "分轨卷", "主流 Agent 框架", ["agent", "应用"], 90),
    "10-context-engineering":     ("CTX", "区分卷", "上下文工程 Context Engineering", ["agent", "应用"], 180),
    "11-evaluation-observability": ("EVL", "区分卷", "评估与可观测性", ["agent", "应用", "fde", "平台"], 180),
    "12-vector-db-embedding":     ("VDB", "地基卷", "向量数据库与 Embedding", ["agent", "应用"], 365),
    "13-fine-tuning-alignment":   ("FTN", "分轨卷", "微调与对齐", ["agent", "应用", "平台"], 180),
    "14-system-design":           ("SYS", "区分卷", "开放性系统设计题", ["agent", "应用", "fde", "平台", "端侧"], 180),
    "15-safety-security":         ("SEC", "区分卷", "Agent 安全与红队", ["agent", "应用", "平台"], 180),
    "16-coding-challenges":       ("COD", "地基卷", "手写代码题", ["agent", "应用"], 180),
}

DIFF_RE = re.compile(r"`难度`\s*(⭐+)")
DATE_RE = re.compile(r"`更新`\s*(\d{4}-\d{2}-\d{2})")
NUM_RE = re.compile(r"^(\d+)-")


def build_frontmatter(cat: str, filename: str, text: str) -> str:
    prefix, volume, chapter, tracks, half_life = CATEGORIES[cat]
    num_match = NUM_RE.match(filename)
    num = int(num_match.group(1)) if num_match else 0
    diff_match = DIFF_RE.search(text)
    difficulty = len(diff_match.group(1)) if diff_match else 3
    date_match = DATE_RE.search(text)
    verified_at = date_match.group(1) if date_match else "2026-09-02"
    tracks_yaml = "[" + ", ".join(tracks) + "]"
    return (
        "---\n"
        f"id: {prefix}-{num:03d}\n"
        f"volume: {volume}\n"
        f"chapter: {chapter}\n"
        f"tracks: {tracks_yaml}\n"
        f"difficulty: {difficulty}\n"
        "evidence_level: inference\n"
        f"verified_at: {verified_at}\n"
        f"half_life_days: {half_life}\n"
        "asked_in_interviews: 0\n"
        "---\n\n"
    )


def main():
    dry_run = "--dry-run" in sys.argv
    migrated = skipped = 0
    unknown = []
    for cat_dir in sorted(QUESTIONS_DIR.iterdir()):
        if not cat_dir.is_dir():
            continue
        for f in sorted(cat_dir.glob("*.md")):
            if f.name == "README.md":
                continue
            text = f.read_text(encoding="utf-8")
            if has_hidden_metadata(text):
                skipped += 1
                continue
            if parse_frontmatter(text) is not None:
                updated = hide_metadata(text)
            elif text.startswith(("<!-- question-metadata", "---")):
                raise ValueError(f"损坏的题目元数据：{f}")
            elif cat_dir.name in CATEGORIES:
                updated = hide_metadata(build_frontmatter(cat_dir.name, f.name, text) + text)
            else:
                unknown.append(cat_dir.name)
                continue
            if not dry_run:
                f.write_text(updated, encoding="utf-8")
            migrated += 1
    for f in sorted((ROOT / "questions-en").glob("*/*.md")):
        if f.name == "README.md":
            continue
        text = f.read_text(encoding="utf-8")
        if has_hidden_metadata(text):
            skipped += 1
            continue
        updated = hide_metadata(text)
        if not dry_run:
            f.write_text(updated, encoding="utf-8")
        migrated += 1
    verb = "将迁移" if dry_run else "已迁移"
    print(f"{verb} {migrated} 题，跳过（已有 frontmatter）{skipped} 题。")
    if unknown:
        print(f"警告：未在映射表中的分类目录：{unknown}")


if __name__ == "__main__":
    main()
