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

REQUIRED_HEADINGS = ["## 30 秒速答", "## 详细解析", "## 参考资料"]
TITLE_RE = re.compile(r"^#\s*Q\d+\.\s*.+$", re.MULTILINE)
META_RE = re.compile(r"`难度`\s*.+?\s*·\s*`标签`\s*.+?\s*·\s*`更新`\s*\d{4}-\d{2}-\d{2}")


def validate_file(path: Path):
    errors = []
    text = path.read_text(encoding="utf-8")
    if not TITLE_RE.search(text):
        errors.append("缺少 `# Q<N>. 标题` 格式的一级标题")
    if not META_RE.search(text):
        errors.append("元信息行缺失或格式不对，应为 `难度` ... · `标签` ... · `更新` YYYY-MM-DD")
    for heading in REQUIRED_HEADINGS:
        if heading not in text:
            errors.append(f"缺少必需章节：{heading}")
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
