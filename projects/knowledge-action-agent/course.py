"""Initialize a learner workspace or inspect a reference checkpoint.

The same test command works on Python 3.11+ on Linux, macOS and Windows.
No package install, network, shell-specific syntax or credentials are required.
"""
import argparse
import hashlib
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
    6: {"documents.py", "knowledge.py"},
    7: {"chunks.py"},
    8: {"lexical.py"},
    9: {"vectors.py"},
    10: {"evidence.py", "retrieval_eval.py"},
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
        names = set().union(*(DAY_FILES[n] for n in range(1, 6)))
    else:
        source = ROOT / "reference" / "academy_agent"
        names = set().union(*(DAY_FILES[n] for n in range(1, day+1)))
    for name in sorted(names):
        shutil.copyfile(source / name, package / name)
    (package / "stage.txt").write_text(f"{day or 1}\n", encoding="utf-8")
    (dest / "tests").mkdir()
    (dest / "fixtures").mkdir()
    for n in range(1, (day or 5)+1):
        name = f"test_d{n:02d}.py"
        shutil.copyfile(ROOT / "tests" / name, dest / "tests" / name)
    for source in (ROOT / "fixtures").glob("*.json"):
        if not source.name.startswith("week2_") or (day is not None and day >= 6):
            shutil.copyfile(source, dest / "fixtures" / source.name)
    shutil.copyfile(ROOT / "check.py", dest / "check.py")
    (dest / ".gitignore").write_text("__pycache__/\n*.pyc\n.venv/\n.env\n.env.*\nprogress.md\n", encoding="utf-8")
    shutil.copyfile(ROOT / "portfolio" / "PROGRESS.md", dest / "progress.md")
    (dest / "ORIGIN.txt").write_text(
        "learner starter; implement TODOs yourself\n" if day is None else
        f"reference checkpoint D{day:02d}; not learner-authored work\n", encoding="utf-8")
    return dest


# The byte hash of the published 11B checker, normalized for CRLF.
OLD_CHECK = "e3fb966e08d0d63604ae326fd3f872cd8466458f8a2184737b9f0c5a2923a606"


def upgrade(dest):
    """Add week-two exercises without changing learner code or progress."""
    dest = Path(dest).expanduser().resolve()
    package = dest / "academy_agent"
    if (package / "stage.txt").read_text(encoding="utf-8").strip() != "5":
        raise ValueError("Finish D05 before adding week two.")
    checker = dest / "check.py"
    current = checker.read_text(encoding="utf-8")
    new = (ROOT / "check.py").read_text(encoding="utf-8")
    if current != new and hashlib.sha256(current.encode("utf-8")).hexdigest() != OLD_CHECK:
        raise ValueError("Your checker was edited; compare and update it manually. Nothing copied.")
    additions = {}
    for n in range(6,11):
        for name in DAY_FILES[n]:
            additions[package / name] = ROOT / "starter" / "academy_agent" / name
        name = f"test_d{n:02d}.py"
        additions[dest / "tests" / name] = ROOT / "tests" / name
    for source in (ROOT / "fixtures").glob("week2_*.json"):
        additions[dest / "fixtures" / source.name] = source
    # Preflight every target. A repeat is safe only for byte-identical files.
    for target, source in additions.items():
        if target.exists() and (not target.is_file() or target.read_bytes() != source.read_bytes()):
            raise ValueError(f"Conflicting learner file: {target.name}. Nothing copied.")
    if run_check(dest,5).returncode:
        raise ValueError("D05 regression failed; fix it before upgrading. Nothing copied.")
    for target, source in additions.items():
        if not target.exists():
            with target.open("xb") as output:
                output.write(source.read_bytes())
    if current != new:
        checker.write_text(new, encoding="utf-8")
    return dest


def run_check(workspace, day):
    return subprocess.run([sys.executable, "check.py", f"D{day:02d}"], cwd=workspace,
                          capture_output=True, encoding="utf-8",
                          env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"},
                          timeout=180)


def verify_materials():
    """Keep the bilingual roadmap and published week-one/two contracts aligned."""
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
    week2_ids = [row["id"] for row in json.loads(read("fixtures/week2_eval.json"))["cases"]]
    if week2_ids != [f"W2-{i:02d}" for i in range(1,9)]:
        raise ValueError("Week-two baseline case IDs diverge")
    for lang in ("", ".en"):
        if ids(f"PILOT{lang}.md", r"\bP0[1-4]-\d{2}\b") != test_ids:
            raise ValueError("Pilot test IDs and public test methods diverge")
        if ids(f"PILOT{lang}.md", r"\bW1-\d{2}\b") != fixture_ids:
            raise ValueError("Pilot baseline case IDs diverge")
        if ids(f"README{lang}.md", r"\bE2E-\d{2}\b") != {f"E2E-{i:02d}" for i in range(1,9)}:
            raise ValueError("Planned E2E contracts diverge")
        for day, expected in zh[:10]:
            if ids(f"curriculum/{day}{lang}.md", r"\[([A-Z]+-\d{3})\]\(") != set(expected):
                raise ValueError(f"{day} reading links diverge from the roadmap")
    print("Materials: 30 paired units, 57 mapped questions, 16 detailed pilot IDs, 8 W1 + 8 W2 baseline IDs.")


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
        for day in range(1, 11):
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
        # Exercise an actual 11B-style upgrade before installing reference solutions.
        old_cli = incremental / "academy_agent" / "cli.py"
        # Reconstruct the published checker only to exercise its exact hash guard.
        checker = incremental / "check.py"
        old_checker = checker.read_text(encoding="utf-8").replace("range(1, 11)", "range(1, 6)").replace("STAGE <= 10", "STAGE <= 5").replace("through 10", "through 5")
        if hashlib.sha256(old_checker.encode("utf-8")).hexdigest() != OLD_CHECK:
            raise ValueError("Old checker fixture no longer matches 11B")
        checker.write_text(old_checker,encoding="utf-8")
        old_cli.write_text(old_cli.read_text(encoding="utf-8").replace("STAGE <= 10","STAGE <= 5"),encoding="utf-8")
        old_bytes = old_cli.read_bytes()
        collision = incremental / "academy_agent" / "documents.py"
        collision.write_text("# my learner code",encoding="utf-8")
        try:
            upgrade(incremental)
        except ValueError:
            if collision.read_text(encoding="utf-8") != "# my learner code" or checker.read_text(encoding="utf-8") != old_checker:
                raise ValueError("Upgrade conflict modified existing work")
        else:
            raise ValueError("Upgrade accepted a conflicting file")
        collision.unlink()
        upgrade(incremental)
        upgrade(incremental)
        if old_cli.read_bytes() != old_bytes or marker.read_text(encoding="utf-8") != "local learner marker\n":
            raise ValueError("Upgrade altered earlier learner work")
        # The learner explicitly adjusts the preexisting CLI cap in D06.
        old_cli.write_text(old_cli.read_text(encoding="utf-8").replace("STAGE <= 5","STAGE <= 10"),encoding="utf-8")
        # The student sees failing D06 TODO tests before implementing.
        (incremental / "academy_agent" / "stage.txt").write_text("6\n",encoding="utf-8")
        unfinished = run_check(incremental,6)
        if unfinished.returncode != 1 or "NotImplementedError" not in unfinished.stderr:
            raise ValueError("D06 starter was not unfinished")
        for day in range(6,11):
            for name in DAY_FILES[day]:
                shutil.copyfile(ROOT / "reference" / "academy_agent" / name,
                                incremental / "academy_agent" / name)
            (incremental / "academy_agent" / "stage.txt").write_text(f"{day}\n",encoding="utf-8")
            result = run_check(incremental,day)
            if result.returncode != 0:
                print(result.stdout, result.stderr)
                return 1
        if marker.read_text(encoding="utf-8") != "local learner marker\n":
            raise ValueError("Progress overwritten")
        print("Single workspace D01–D10: PASS; additive upgrade, unfinished D06 and progress preservation checked.")
        second = subprocess.run([sys.executable,"-m","academy_agent.knowledge","evaluate","--k","1"],
                                cwd=incremental,capture_output=True,encoding="utf-8",
                                env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"},timeout=30)
        if second.returncode:
            print(second.stdout,second.stderr)
            return 1
        report2 = json.loads(second.stdout)
        if (report2["passed"],report2["total"],report2["real_embedding"]) != (8,8,"not_run"):
            raise ValueError("Week-two evaluation gate failed")
        print("Week-two CLI:",json.dumps(report2["metrics"]), "8/8 answer gates; real embedding not run.")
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
    cp.add_argument("day", choices=[f"D{i:02d}" for i in range(1,11)])
    cp.add_argument("destination")
    up = sub.add_parser("upgrade", help="add week-two TODOs to a D05 workspace")
    up.add_argument("destination")
    sub.add_parser("verify", help="maintainer acceptance on clean temporary directories")
    args = parser.parse_args()
    try:
        if args.command == "verify":
            return verify()
        if args.command == "upgrade":
            print(f"Week-two exercises added: {upgrade(args.destination)}")
            return 0
        dest = prepare(args.destination, day=int(args.day[1:]) if args.command == "checkpoint" else None)
        print(f"Workspace: {dest}")
        print("Reference only; not learner-authored." if args.command == "checkpoint"
              else "Starter is intentionally unfinished. Follow D01.")
        return 0
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
