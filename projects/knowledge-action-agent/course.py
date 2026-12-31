"""Initialize a learner workspace or inspect a reference checkpoint.

The same test command works on Python 3.11+ on Linux, macOS and Windows.
No package install, network, shell-specific syntax or credentials are required.
"""
import argparse
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
DAY_FILES = {
    1: {"__init__.py", "__main__.py", "stage.py", "contracts.py", "cli.py"},
    2: {"models.py", "service.py", "preview.py"},
    3: {"validation.py"},
    4: {"retry.py", "live.py"},
    5: {"evaluation.py"},
}


def prepare(dest, *, day=None):
    dest = Path(dest).expanduser().resolve()
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise ValueError("Destination must be a new or empty directory. Existing work is never overwritten.")
    dest.mkdir(parents=True, exist_ok=True)
    package = dest / "academy_agent"
    package.mkdir()
    if day is None:
        source = ROOT / "starter" / "academy_agent"
        names = {p.name for p in source.glob("*.py")}
    else:
        source = ROOT / "reference" / "academy_agent"
        names = set().union(*(DAY_FILES[n] for n in range(1, day+1)))
    for name in sorted(names):
        shutil.copyfile(source / name, package / name)
    (package / "stage.txt").write_text(f"{day or 1}\n", encoding="utf-8")
    shutil.copytree(ROOT / "tests", dest / "tests", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copytree(ROOT / "fixtures", dest / "fixtures")
    shutil.copyfile(ROOT / "check.py", dest / "check.py")
    (dest / ".gitignore").write_text("__pycache__/\n*.pyc\n.venv/\n.env\n.env.*\nprogress.md\n", encoding="utf-8")
    shutil.copyfile(ROOT / "portfolio" / "PROGRESS.md", dest / "progress.md")
    (dest / "ORIGIN.txt").write_text(
        "learner starter; implement TODOs yourself\n" if day is None else
        f"reference checkpoint D{day:02d}; not learner-authored work\n", encoding="utf-8")
    return dest


def run_check(workspace, day):
    return subprocess.run([sys.executable, "check.py", f"D{day:02d}"], cwd=workspace,
                          capture_output=True, encoding="utf-8",
                          env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"},
                          timeout=180)


def verify_materials():
    """Keep the bilingual roadmap and published week-one contracts aligned."""
    def read(name):
        return (ROOT / name).read_text(encoding="utf-8")

    def roadmap(name):
        text = read(name)
        rows = []
        for line in text.splitlines():
            match = re.match(r"^\| (?:\[(D\d{2})\]\([^)]+\)|(D\d{2})) \|(.+)$", line)
            if match:
                ids = re.findall(r"\[([A-Z]+-\d{3})\]\(", match[3])
                rows.append((match[1] or match[2], ids))
        return rows

    zh, en = roadmap("CURRICULUM.md"), roadmap("CURRICULUM.en.md")
    if zh != en or [row[0] for row in zh] != [f"D{i:02d}" for i in range(1,31)]:
        raise ValueError("Bilingual curriculum mismatch")
    if len({qid for _, ids in zh for qid in ids}) != 57:
        raise ValueError("Question mapping changed; review the approved curriculum")

    def ids(name, pattern):
        return set(re.findall(pattern, read(name)))

    test_ids = {m for n in range(1,5)
                for m in re.findall(r"def test_(P0[1-4]_\d{2})_", read(f"tests/test_d{n:02d}.py"))}
    test_ids = {m.replace("_", "-") for m in test_ids}
    fixture_ids = {case["id"] for case in json.loads(read("fixtures/week1_eval.json"))["cases"]}
    for lang in ("", ".en"):
        if ids(f"PILOT{lang}.md", r"\bP0[1-4]-\d{2}\b") != test_ids:
            raise ValueError("Pilot test IDs and public test methods diverge")
        if ids(f"PILOT{lang}.md", r"\bW1-\d{2}\b") != fixture_ids:
            raise ValueError("Pilot baseline case IDs diverge")
        if ids(f"README{lang}.md", r"\bE2E-\d{2}\b") != {f"E2E-{i:02d}" for i in range(1,9)}:
            raise ValueError("Planned E2E contracts diverge")
        for day, expected in zh[:5]:
            if ids(f"curriculum/{day}{lang}.md", r"\[([A-Z]+-\d{3})\]\(") != set(expected):
                raise ValueError(f"{day} reading links diverge from the roadmap")
    print("Materials: 30 paired units, 57 mapped questions, 16 detailed pilot IDs, 8 baseline IDs.")


def verify():
    """Verify reference checkpoints and starter behavior from temporary folders."""
    verify_materials()
    with tempfile.TemporaryDirectory(prefix="academy course ") as tmp:
        tmp = Path(tmp)
        starter = prepare(tmp / "starter")
        result = run_check(starter, 1)
        if result.returncode != 1 or "NOT YET" not in result.stdout or "NotImplementedError" not in result.stderr:
            print("Incomplete starter did not fail as intended.", result.stdout, result.stderr)
            return 1
        print("Starter: unfinished D01 correctly fails.")
        try:
            prepare(starter)
        except ValueError:
            print("Starter: existing workspace cannot be overwritten.")
        else:
            print("ERROR: nonempty workspace accepted.")
            return 1
        for day in range(1, 6):
            checkpoint = prepare(tmp / f"day {day}", day=day)
            result = run_check(checkpoint, day)
            if result.returncode != 0:
                print(result.stdout, result.stderr)
                return 1
            print(f"D{day:02d} clean reference checkpoint: PASS (cumulative public tests).")
        # Maintain a second workspace through all five changes, not five
        # independent final-state demos. The maintainer supplies its own
        # reference changes here; this is not an independent human trial.
        incremental = prepare(tmp / "incremental learner")
        marker = incremental / "progress.md"
        marker.write_text("local learner marker\n", encoding="utf-8")
        changes = {1: ("contracts.py",),
                   2: ("models.py", "service.py"),
                   3: ("validation.py",),
                   4: ("retry.py",),
                   5: ("evaluation.py",)}
        for day, filenames in changes.items():
            for name in filenames:
                shutil.copyfile(ROOT / "reference" / "academy_agent" / name,
                                incremental / "academy_agent" / name)
            (incremental / "academy_agent" / "stage.txt").write_text(
                f"{day}\n", encoding="utf-8")
            result = run_check(incremental, day)
            if result.returncode != 0:
                print(result.stdout, result.stderr)
                return 1
            if marker.read_text(encoding="utf-8") != "local learner marker\n":
                print("ERROR: learner progress was overwritten.")
                return 1
        print("Single workspace D01–D05: PASS, progress log retained.")
        # Test the final user's documented command and report from the workspace.
        final = subprocess.run([sys.executable, "-m", "academy_agent", "evaluate", "--json"],
                               cwd=incremental, capture_output=True, encoding="utf-8",
                               env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"},
                               timeout=30)
        if final.returncode != 0:
            print(final.stdout, final.stderr)
            return 1
        report = json.loads(final.stdout)
        if (report["passed"], report["total"], report["live"]) != (8, 8, "not_run"):
            print("Evaluation gate failed.", report)
            return 1
        print("Final CLI: frozen fixture evaluation 8/8; live model not run.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    start = sub.add_parser("start", help="create an unfinished learner workspace")
    start.add_argument("destination")
    cp = sub.add_parser("checkpoint", help="copy a reference into a separate workspace")
    cp.add_argument("day", choices=[f"D{i:02d}" for i in range(1,6)])
    cp.add_argument("destination")
    sub.add_parser("verify", help="maintainer acceptance on clean temporary directories")
    args = parser.parse_args()
    try:
        if args.command == "verify":
            return verify()
        dest = prepare(args.destination, day=int(args.day[1:]) if args.command == "checkpoint" else None)
        print(f"Workspace: {dest}")
        print("Reference only; not learner-authored." if args.command == "checkpoint"
              else "Starter is intentionally unfinished. Follow D01.")
        return 0
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
