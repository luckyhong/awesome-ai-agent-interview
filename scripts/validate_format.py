#!/usr/bin/env python3
"""
校验 questions/ 下每道题的格式是否符合 templates/question-template.md 的规范。
用法：python3 scripts/validate_format.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_DIR = ROOT / "questions"

# 每组任一命中即可：存量题用旧标题，v2 训练单元用新标题
REQUIRED_HEADING_GROUPS = [
    ["## 30 秒速答"],
    ["## 详细解析", "## 原理图解"],
    ["## 参考资料", "## 证据与来源"],
]
# v2 frontmatter 必填字段（见 scripts/migrate_frontmatter.py 的数据模型）
REQUIRED_FRONTMATTER = ["id", "volume", "evidence_level", "verified_at", "half_life_days"]
VALID_EVIDENCE_LEVELS = {"official", "interview", "inference"}
VALID_VOLUMES = {"地基卷", "区分卷", "分轨卷", "转型卷", "验真卷"}
VALID_CHINA_HOT_TIERS = {"高", "中", "低", "观察"}
CHINA_HOT_FIELDS = ("tier", "basis", "source", "checked_at")
TITLE_RE = re.compile(r"^#\s*Q\d+\.\s*.+$", re.MULTILINE)
META_RE = re.compile(r"`难度`\s*.+?\s*·\s*`标签`\s*.+?\s*·\s*`更新`\s*\d{4}-\d{2}-\d{2}")
CHINA_HOT_LINE_RE = re.compile(r"^国内高频\s+[高中低观察]", re.MULTILINE)


def _strip_comment(value):
    value = value.strip()
    if value.startswith('"') or value.startswith("'"):
        return value
    return value.split(" #")[0].strip()


def parse_frontmatter(text):
    """解析文件头 YAML frontmatter。支持一层嵌套的 china_hot。无则返回 None。"""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fm = {}
    nested_key = None
    nested = {}
    for line in text[4:end].splitlines():
        if nested_key and (line.startswith("  ") or line.startswith("\t")):
            item = re.match(r"^\s+([\w-]+):\s*(.*)$", line)
            if item:
                nested[item.group(1)] = _strip_comment(item.group(2)).strip("\"'")
            continue
        if nested_key:
            fm[nested_key] = nested
            nested_key = None
            nested = {}
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2)
        if key == "china_hot" and raw.strip() in ("", "|", ">"):
            nested_key = "china_hot"
            nested = {}
            continue
        fm[key] = _strip_comment(raw)
    if nested_key:
        fm[nested_key] = nested
    return fm


def validate_frontmatter(text):
    errors = []
    fm = parse_frontmatter(text)
    if fm is None:
        return ["缺少 YAML frontmatter（可运行 scripts/migrate_frontmatter.py 补齐）"]
    for field in REQUIRED_FRONTMATTER:
        if not fm.get(field):
            errors.append(f"frontmatter 缺少必填字段：{field}")
    if fm.get("evidence_level") and fm["evidence_level"] not in VALID_EVIDENCE_LEVELS:
        errors.append(f"evidence_level 应为 {sorted(VALID_EVIDENCE_LEVELS)} 之一，实际：{fm['evidence_level']}")
    if fm.get("volume") and fm["volume"] not in VALID_VOLUMES:
        errors.append(f"volume 应为 {sorted(VALID_VOLUMES)} 之一，实际：{fm['volume']}")
    if fm.get("verified_at") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm["verified_at"]):
        errors.append(f"verified_at 应为 YYYY-MM-DD，实际：{fm['verified_at']}")
    if fm.get("half_life_days") and not fm["half_life_days"].isdigit():
        errors.append(f"half_life_days 应为整数天数，实际：{fm['half_life_days']}")
    china_hot = fm.get("china_hot")
    if china_hot is not None:
        if not isinstance(china_hot, dict) or not china_hot:
            errors.append("china_hot 应为包含 tier / basis / source / checked_at 的嵌套字段")
        else:
            for field in CHINA_HOT_FIELDS:
                if not china_hot.get(field):
                    errors.append(f"china_hot 缺少字段：{field}")
            tier = china_hot.get("tier")
            if tier and tier not in VALID_CHINA_HOT_TIERS:
                errors.append(f"china_hot.tier 应为 {sorted(VALID_CHINA_HOT_TIERS)} 之一，实际：{tier}")
            checked_at = china_hot.get("checked_at")
            if checked_at and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", checked_at):
                errors.append(f"china_hot.checked_at 应为 YYYY-MM-DD，实际：{checked_at}")
            source = china_hot.get("source", "")
            if source and "interviews/china-hot/SOURCES.md" not in source:
                errors.append("china_hot.source 应指向 interviews/china-hot/SOURCES.md")
    return errors


def validate_file(path: Path):
    errors = []
    text = path.read_text(encoding="utf-8")
    errors.extend(validate_frontmatter(text))
    if not TITLE_RE.search(text):
        errors.append("缺少 `# Q<N>. 标题` 格式的一级标题")
    fm = parse_frontmatter(text)
    # 元信息行与 frontmatter 二选一：v2 题目元数据在 frontmatter 里
    if not META_RE.search(text) and not (fm and fm.get("difficulty")):
        errors.append("元信息行缺失或格式不对，应为 `难度` ... · `标签` ... · `更新` YYYY-MM-DD（或在 frontmatter 提供 difficulty）")
    for group in REQUIRED_HEADING_GROUPS:
        if not any(h in text for h in group):
            errors.append(f"缺少必需章节：{' / '.join(group)}")
    if fm and fm.get("china_hot"):
        if not CHINA_HOT_LINE_RE.search(text):
            errors.append("有 china_hot 字段时，正文标题下应有一行以「国内高频」开头的国内常见问法")
        if "国内常见问法" not in text:
            errors.append("有 china_hot 字段时，正文应写出「国内常见问法」")
    return errors


def main():
    all_errors = {}
    for cat_dir in sorted(QUESTIONS_DIR.iterdir()):
        if not cat_dir.is_dir():
            continue
        for f in sorted(cat_dir.glob("*.md")):
            if f.name == "README.md":
                continue
            errors = validate_file(f)
            if errors:
                all_errors[str(f.relative_to(ROOT))] = errors

    if all_errors:
        print("格式校验未通过：\n")
        for file, errors in all_errors.items():
            print(f"  {file}")
            for e in errors:
                print(f"    - {e}")
        sys.exit(1)

    print("所有题目格式校验通过。")


if __name__ == "__main__":
    main()
