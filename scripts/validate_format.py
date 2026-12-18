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
TITLE_RE = re.compile(r"^#\s*Q\d+\.\s*.+$", re.MULTILINE)
META_RE = re.compile(r"`难度`\s*.+?\s*·\s*`标签`\s*.+?\s*·\s*`更新`\s*\d{4}-\d{2}-\d{2}")


def parse_frontmatter(text):
    """解析文件头 YAML frontmatter（简单 key: value），无则返回 None。"""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fm = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).split(" #")[0].strip()  # 去掉行内注释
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
