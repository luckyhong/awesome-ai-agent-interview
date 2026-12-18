#!/usr/bin/env python3
"""
保质期检查：扫描 questions/ 下所有题目的 frontmatter，
verified_at + half_life_days < 今天 → 过期。

用法：
  python3 scripts/check_freshness.py              # 有过期退出码 1
  python3 scripts/check_freshness.py --warn-only  # 只报告，退出码 0
输出过期清单、剩余天数（负数=已过期天数），并预警 30 天内将过期的题目。
无 frontmatter 或缺字段的题目单独列出（视为问题，同样影响退出码）。
"""
import re
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS_DIR = ROOT / "questions"
WARN_WITHIN_DAYS = 30


def parse_frontmatter(text: str) -> dict | None:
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


def main():
    warn_only = "--warn-only" in sys.argv
    today = date.today()
    expired, expiring, broken = [], [], []
    total = 0

    for cat_dir in sorted(QUESTIONS_DIR.iterdir()):
        if not cat_dir.is_dir():
            continue
        for f in sorted(cat_dir.glob("*.md")):
            if f.name == "README.md":
                continue
            total += 1
            rel = str(f.relative_to(ROOT))
            fm = parse_frontmatter(f.read_text(encoding="utf-8"))
            if fm is None:
                broken.append((rel, "无 frontmatter"))
                continue
            try:
                verified = date.fromisoformat(fm["verified_at"])
                half_life = int(fm["half_life_days"])
            except (KeyError, ValueError) as e:
                broken.append((rel, f"verified_at/half_life_days 缺失或格式错：{e}"))
                continue
            expiry = verified + timedelta(days=half_life)
            remaining = (expiry - today).days
            entry = (fm.get("id", "?"), rel, verified.isoformat(), half_life, remaining)
            if remaining < 0:
                expired.append(entry)
            elif remaining <= WARN_WITHIN_DAYS:
                expiring.append(entry)

    print(f"保质期检查（{today.isoformat()}）：共 {total} 题，"
          f"过期 {len(expired)} 题，{WARN_WITHIN_DAYS} 天内将过期 {len(expiring)} 题，"
          f"元数据问题 {len(broken)} 题。")

    if expired:
        print("\n❌ 已过期（需复核并更新 verified_at）：")
        for qid, rel, verified, half_life, remaining in sorted(expired, key=lambda x: x[4]):
            print(f"  {qid}  {rel}  核验于 {verified}，半衰期 {half_life} 天，已过期 {-remaining} 天")
    if expiring:
        print(f"\n⚠️  {WARN_WITHIN_DAYS} 天内将过期：")
        for qid, rel, verified, half_life, remaining in sorted(expiring, key=lambda x: x[4]):
            print(f"  {qid}  {rel}  核验于 {verified}，半衰期 {half_life} 天，剩余 {remaining} 天")
    if broken:
        print("\n🔧 元数据问题：")
        for rel, why in broken:
            print(f"  {rel}  {why}")
    if not expired and not broken:
        print("✅ 无过期题目。")

    if (expired or broken) and not warn_only:
        sys.exit(1)


if __name__ == "__main__":
    main()
