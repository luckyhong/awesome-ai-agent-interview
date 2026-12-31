"""Repository integrity checks beyond lesson-pair validation.

Checks actual repo Markdown inline links/anchors (not a general GFM parser),
reciprocal language links, matched external citations, lab and figure inventory.
No network calls. Content correctness and real-model behavior require review.
"""
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from check_pilot import BILINGUAL, CHAPTER_DIRS
from question_metadata import parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent
INLINE_LINK = re.compile(r"\]\(([^)\s]+)\)")


def prose(text):
    return re.sub(r"(?ms)^\x60\x60\x60.*?^\x60\x60\x60[^\n]*", "", text)


def anchors(text):
    result = set()
    counts = Counter()
    text = prose(text)
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*$", text, re.M):
        heading = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", heading).lower()
        slug = re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")
        n = counts[slug]
        counts[slug] += 1
        result.add(slug if not n else f"{slug}-{n}")
    result.update(re.findall(r'<a\s+(?:name|id)="([^"]+)"', text))
    return result


def check_links(root):
    errors, checked = [], 0
    cache = {}
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        for raw in INLINE_LINK.findall(prose(path.read_text(encoding="utf-8"))):
            if urlsplit(raw).scheme:
                continue
            checked += 1
            target, _, frag = raw.partition("#")
            dest = (path.parent / unquote(target)).resolve() if target else path
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                errors.append(f"{path.relative_to(root)}: missing/escaping path {raw}")
                continue
            if dest.is_dir():
                dest = dest / "README.md"
            if frag and dest.is_file() and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors(dest.read_text(encoding="utf-8"))
                if unquote(frag) not in cache[dest]:
                    errors.append(f"{path.relative_to(root)}: missing heading anchor {raw}")
    return errors, checked


def citation_urls(text):
    return {u for u in INLINE_LINK.findall(prose(text)) if u.startswith(("https://", "http://"))}


def check_inventory(root):
    errors = []
    labs = set()
    for rel in BILINGUAL:
        zh_path, en_path = root / "questions" / rel, root / "questions-en" / rel
        if not zh_path.exists() or not en_path.exists():
            errors.append(f"{rel}: missing language file")
            continue
        zh, en = zh_path.read_text(encoding="utf-8"), en_path.read_text(encoding="utf-8")
        if f"../../questions-en/{rel}" not in zh or f"../../questions/{rel}" not in en:
            errors.append(f"{rel}: missing reciprocal language link")
        if citation_urls(zh) != citation_urls(en):
            errors.append(f"{rel}: bilingual external citations differ")
        fm = parse_frontmatter(zh)
        if fm and fm.get("lab"):
            labs.add(fm["lab"])
    all_labs = {p.relative_to(root).as_posix() for p in (root / "labs").glob("*/lab.py")}
    standalone = {"labs/integration-capstone/lab.py"}
    if all_labs != labs | standalone:
        errors.append(f"Lab inventory mismatch: {sorted(all_labs ^ (labs | standalone))}")
    for lab in sorted(all_labs):
        if not (root / lab).with_name("test_lab.py").exists():
            errors.append(f"{lab}: missing tests")
    for folder in CHAPTER_DIRS:
        for tree in ("questions", "questions-en"):
            path = root / tree / folder / "README.md"
            if not path.exists():
                errors.append(f"{tree}/{folder}: missing index")
                continue
            indexed = set(INLINE_LINK.findall(path.read_text(encoding="utf-8")))
            expected = {Path(rel).name for rel in BILINGUAL if rel.startswith(folder + "/")}
            actual = {link for link in indexed if re.fullmatch(r"[0-9][0-9]-[\w-]+\.md", link)}
            if expected != actual:
                errors.append(f"{tree}/{folder}: index differs from question set")
    figures = {v for v in BILINGUAL.values() if v}
    for lang in ("", "en"):
        base = root / "assets/diagrams" / lang
        for suffix in (".png", ".excalidraw"):
            actual = {p.stem for p in base.glob("*" + suffix)}
            if actual != figures:
                errors.append(f"{base.relative_to(root)}: figure inventory differs for {suffix}")
        for image in base.glob("*.png"):
            with image.open("rb") as f:
                if f.read(8) != b"\x89PNG\r\n\x1a\n":
                    errors.append(f"{image.relative_to(root)}: invalid PNG signature")
    return errors


if __name__ == "__main__":
    errors, checked = check_links(ROOT)
    errors += check_inventory(ROOT)
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print(f"Release integrity: {checked} local inline links, reciprocal language links, "
          f"matched citations, complete lab and figure inventory.")
