#!/usr/bin/env python3
"""Mechanical checks for the five bilingual pilot lessons.

These checks establish file/metadata integrity, not translation quality,
factual accuracy, or whether a reader can answer the interview questions.
"""
from pathlib import Path
import json
import re

from validate_format import parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent

PILOT = {
    "03-agent-fundamentals/07-what-is-an-agent.md": None,
    "03-agent-fundamentals/02-agent-loop-state-machine.md": "agt-002-agent-loop",
    "05-tool-use-function-calling/01-function-calling-mechanism.md": "tol-001-function-calling",
    "07-rag/01-rag-pipeline-overview.md": "rag-001-pipeline",
    "11-evaluation-observability/01-how-to-evaluate-agents.md": "evl-001-three-layers",
}


def check(root=ROOT):
    errors = []
    for rel, diagram in PILOT.items():
        paths = [root / "questions" / rel, root / "questions-en" / rel]
        if not all(p.is_file() for p in paths):
            errors.append(f"{rel}: missing Chinese or English question")
            continue
        zh, en = (p.read_text(encoding="utf-8") for p in paths)
        fm_zh, fm_en = parse_frontmatter(zh), parse_frontmatter(en)
        if not fm_zh or not fm_en:
            errors.append(f"{rel}: missing metadata")
            continue
        for field in ("id", "difficulty", "evidence_level", "verified_at", "half_life_days",
                      "lab", "asked_in_interviews", "china_hot"):
            if fm_zh.get(field) != fm_en.get(field):
                errors.append(f"{rel}: language metadata mismatch at {field}")
        if fm_en.get("source") != f"questions/{rel}":
            errors.append(f"{rel}: English source path mismatch")
        for heading in ("30-second answer", "Principle", "Follow-ups", "Common pitfalls",
                        "Evidence and sources", "Pass criteria"):
            if not re.search(r"^## " + re.escape(heading) + r"$", en, re.M):
                errors.append(f"{rel}: missing English heading {heading}")
        if fm_zh.get("lab") and ("## 可运行 Lab" not in zh or "## Runnable Lab" not in en):
            errors.append(f"{rel}: missing runnable lab section")
        for lang, path, text in zip(("zh", "en"), paths, (zh, en)):
            for level in ("L1", "L2", "L3"):
                if not re.search(r"\*\*" + level + r"\s*[(（]", text):
                    errors.append(f"{rel}: missing {lang} {level}")
            if fm_zh.get("lab") and not (root / fm_zh["lab"]).is_file():
                errors.append(f"{rel}: missing lab file")
            # A simple check for actual Markdown links, excluding fenced code.
            prose = re.sub(r"(?ms)^\x60\x60\x60.*?^\x60\x60\x60[^\n]*", "", text)
            for raw in re.findall(r"\]\(([^)\s]+)\)", prose):
                target = raw.split("#", 1)[0]
                if target and not re.match(r"^[\w-]+:", target) and not (path.parent / target).exists():
                    errors.append(f"{rel}: broken {lang} path {target}")
            if diagram:
                directory = root / "assets/diagrams" / ("en" if lang == "en" else "")
                for suffix in (".png", ".excalidraw"):
                    asset = directory / (diagram + suffix)
                    if not asset.is_file() or asset.name not in text:
                        errors.append(f"{rel}: missing {lang} {suffix} link or file")
                source = directory / (diagram + ".excalidraw")
                if source.is_file():
                    try:
                        payload = json.loads(source.read_text(encoding="utf-8"))
                        if payload.get("type") != "excalidraw" or not payload.get("elements"):
                            errors.append(f"{rel}: invalid {lang} diagram source")
                    except ValueError:
                        errors.append(f"{rel}: malformed {lang} diagram source")
                expected = f"../../assets/diagrams/{'en/' if lang == 'en' else ''}{diagram}.png"
                if expected not in text:
                    errors.append(f"{rel}: wrong {lang} diagram locale")
    return errors


if __name__ == "__main__":
    problems = check()
    if problems:
        print("\n".join(problems))
        raise SystemExit(1)
    print(f"Pilot integrity checks passed ({len(PILOT)} Chinese/English pairs).")
