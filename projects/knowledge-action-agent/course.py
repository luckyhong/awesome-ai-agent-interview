"""Initialize a learner workspace or inspect a reference checkpoint.

The same test command works on Python 3.11+ on Linux, macOS and Windows.
D01–D20 need only the standard library. Full verification through D30 requires
requirements-web.txt installed first; runtime needs no internet or credentials.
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
    11: {"tools.py", "action.py"},
    12: {"routing.py"},
    13: {"agent_loop.py"},
    14: {"history.py"},
    15: {"loop_guard.py", "loop_eval.py"},
    16: {"authorization.py"},
    17: {"storage.py", "report.py"},
    18: {"approval.py"},
    19: {"commit_report.py", "crash_probe.py"},
    20: {"report_eval.py"},
    21: {"web_auth.py","web_api.py","serve.py","web_client.py"},
    22: {"web_ui.py","web.html","web.js","web.css"},
    23: {"queue.py","worker.py"},
    24: {"events.py"},
    25: {"web_eval.py"},
    26: {"interop.py","mcp_stdio.py"},
    27: {"telemetry.py","release_eval.py","live_planner.py"},
    28: {"container_entry.py"},
    29: {"migration_contract.py"},
    30: {"graduation.py"},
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
        if source.name.startswith("week2_") and (day is None or day < 6):
            continue
        if source.name.startswith("week3_") and (day is None or day < 11):
            continue
        if source.name.startswith("week4_") and (day is None or day < 16):
            continue
        if source.name.startswith("week5_") and (day is None or day < 21):
            continue
        if source.name.startswith("week6_") and (day is None or day < 26):
            continue
        shutil.copyfile(source, dest / "fixtures" / source.name)
    if day is not None and day>=21:
        shutil.copyfile(ROOT / "requirements-web.txt", dest / "requirements-web.txt")
    if day is not None and day>=26:
        shutil.copyfile(ROOT / "requirements-mcp.txt", dest / "requirements-mcp.txt")
    if day is not None and day>=28:
        for name in ("Dockerfile","compose.yaml",".dockerignore"):
            shutil.copyfile(ROOT / "deployment" / name, dest / name)
    shutil.copyfile(ROOT / "check.py", dest / "check.py")
    (dest / ".gitignore").write_text("__pycache__/\n*.pyc\n.venv/\n.env\n.env.*\nprogress.md\n*.sqlite3\n*.sqlite3-*\n", encoding="utf-8")
    shutil.copyfile(ROOT / "portfolio" / "PROGRESS.md", dest / "progress.md")
    (dest / "ORIGIN.txt").write_text(
        "learner starter; implement TODOs yourself\n" if day is None else
        f"reference checkpoint D{day:02d}; not learner-authored work\n", encoding="utf-8")
    return dest


# The byte hash of the published 11B checker, normalized for CRLF.
OLD_CHECK = "e3fb966e08d0d63604ae326fd3f872cd8466458f8a2184737b9f0c5a2923a606"
WEEK2_CHECK = "2bb959bba312e2ff1bdb9838c8cef9e02c35e175a0c8edeabef61b13ec63cb80"


WEEK3_CHECK = "47abad3bbc77a2759f9e91a41092938164945a1b47b6f53e2d28cce804d0dd72"


WEEK4_CHECK = "0d53e84a75b341895c96068cf9d9476f7e79e9110aed04cdc84e2c1844ce6cc0"


WEEK5_CHECK = "9186e0306ef44274b21855471e77de6c04b72f152f28743270260c8bdd1f5efb"

def upgrade(dest):
    """Add the next week at D05, D10, D15, D20 or D25 without overwriting learner work."""
    dest = Path(dest).expanduser().resolve()
    package = dest / "academy_agent"
    stage = (package / "stage.txt").read_text(encoding="utf-8").strip()
    if stage not in {"5", "10", "15", "20", "25"}:
        raise ValueError("Finish D05, D10, D15, D20 or D25 before adding the next week.")
    previous = int(stage)
    week = previous // 5 + 1
    checker = dest / "check.py"
    current = checker.read_text(encoding="utf-8")
    new = (ROOT / "check.py").read_text(encoding="utf-8")
    accepted = {5: {OLD_CHECK, WEEK2_CHECK, WEEK3_CHECK, WEEK4_CHECK, WEEK5_CHECK},
                10: {WEEK2_CHECK, WEEK3_CHECK, WEEK4_CHECK, WEEK5_CHECK}, 15: {WEEK3_CHECK, WEEK4_CHECK, WEEK5_CHECK},
                20: {WEEK4_CHECK,WEEK5_CHECK}, 25: {WEEK5_CHECK}}[previous]
    if current != new and hashlib.sha256(current.encode("utf-8")).hexdigest() not in accepted:
        raise ValueError("Your checker was edited; compare and update it manually. Nothing copied.")
    additions = {}
    for n in range(previous+1,previous+6):
        for name in DAY_FILES[n]:
            additions[package / name] = ROOT / "starter" / "academy_agent" / name
        name = f"test_d{n:02d}.py"
        additions[dest / "tests" / name] = ROOT / "tests" / name
    for source in (ROOT / "fixtures").glob(f"week{week}_*.json"):
        additions[dest / "fixtures" / source.name] = source
    if previous==20:
        additions[dest / "requirements-web.txt"] = ROOT / "requirements-web.txt"
    if previous==25:
        additions[dest / "requirements-mcp.txt"] = ROOT / "requirements-mcp.txt"
        for name in ("Dockerfile","compose.yaml",".dockerignore"):
            additions[dest / name] = ROOT / "deployment" / name
    # Preflight every target. A repeat is safe only for byte-identical files.
    for target, source in additions.items():
        if target.exists() and (not target.is_file() or target.read_bytes() != source.read_bytes()):
            raise ValueError(f"Conflicting learner file: {target.name}. Nothing copied.")
    if run_check(dest,previous).returncode:
        raise ValueError(f"D{previous:02d} regression failed; fix it before upgrading. Nothing copied.")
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
                          timeout=300)


def verify_materials():
    """Keep the bilingual roadmap and published week-one through six contracts aligned."""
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
    week3_ids = [row["id"] for row in json.loads(read("fixtures/week3_eval.json"))["cases"]]
    if week3_ids != [f"W3-{i:02d}" for i in range(1,17)]:
        raise ValueError("Week-three baseline case IDs diverge")
    week4_ids = [row["id"] for row in json.loads(read("fixtures/week4_eval.json"))["cases"]]
    if week4_ids != [f"W4-{i:02d}" for i in range(1,17)]:
        raise ValueError("Week-four baseline case IDs diverge")
    week5_ids = [row["id"] for row in json.loads(read("fixtures/week5_eval.json"))["cases"]]
    if week5_ids != [f"W5-{i:02d}" for i in range(1,13)]:
        raise ValueError("Week-five baseline case IDs diverge")
    week6 = json.loads(read("fixtures/week6_eval.json"))
    develop = [c["id"] for c in week6["development"]]
    release = [c["id"] for c in week6["release"]]
    if (len(develop)!=20 or len(release)!=10 or len(set(develop+release))!=30
            or set(develop+release)!=set(week4_ids+week5_ids+["W6-01","W6-02"])):
        raise ValueError("Week-six fixed sets diverge")
    for lang in ("", ".en"):
        if ids(f"PILOT{lang}.md", r"\bP0[1-4]-\d{2}\b") != test_ids:
            raise ValueError("Pilot test IDs and public test methods diverge")
        if ids(f"PILOT{lang}.md", r"\bW1-\d{2}\b") != fixture_ids:
            raise ValueError("Pilot baseline case IDs diverge")
        if ids(f"README{lang}.md", r"\bE2E-\d{2}\b") != {f"E2E-{i:02d}" for i in range(1,9)}:
            raise ValueError("Planned E2E contracts diverge")
        if ids(f"VERIFICATION-W4{lang}.md", r"\bW4-\d{2}\b") != set(week4_ids):
            raise ValueError("Week-four verification record diverges")
        if ids(f"VERIFICATION-W5{lang}.md", r"\bW5-\d{2}\b") != set(week5_ids):
            raise ValueError("Week-five verification record diverges")
        if ids(f"VERIFICATION-W6{lang}.md",r"\bW[456]-\d{2}\b") != set(release):
            raise ValueError("Week-six release IDs diverge")
        for day, expected in zh:
            if ids(f"curriculum/{day}{lang}.md", r"\[([A-Z]+-\d{3})\]\(") != set(expected):
                raise ValueError(f"{day} reading links diverge from the roadmap")
    print("Materials: 30 paired units, 57 mapped questions, 16 detailed pilot IDs, 8 W1 + 8 W2 + 16 W3 + 16 W4 + 12 W5 baseline IDs; W6 20 development / 10 release cases.")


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
        for day in range(1, 31):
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
        old_checker = checker.read_text(encoding="utf-8").replace("range(1, 31)", "range(1, 6)").replace("STAGE <= 30", "STAGE <= 5").replace("through 30", "through 5")
        if hashlib.sha256(old_checker.encode("utf-8")).hexdigest() != OLD_CHECK:
            raise ValueError("Old checker fixture no longer matches 11B")
        checker.write_text(old_checker,encoding="utf-8")
        old_cli.write_text(old_cli.read_text(encoding="utf-8").replace("STAGE <= 30","STAGE <= 5"),encoding="utf-8")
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
        # Rehearse upgrading from the already published D10 checker and entry points.
        w2_checker = checker.read_text(encoding="utf-8").replace("range(1, 31)", "range(1, 11)").replace("STAGE <= 30", "STAGE <= 10").replace("through 30", "through 10")
        if hashlib.sha256(w2_checker.encode("utf-8")).hexdigest() != WEEK2_CHECK:
            raise ValueError("Old checker no longer matches 11C")
        checker.write_text(w2_checker, encoding="utf-8")
        knowledge = incremental / "academy_agent" / "knowledge.py"
        knowledge.write_text(knowledge.read_text(encoding="utf-8").replace("STAGE <= 30","STAGE <= 10"),encoding="utf-8")
        preserved = {p: p.read_bytes() for p in (old_cli, knowledge, marker, incremental / "academy_agent" / "evidence.py")}
        upgrade(incremental)
        upgrade(incremental)
        if any(p.read_bytes() != content for p,content in preserved.items()):
            raise ValueError("Week-three upgrade overwrote learner work")
        # Learner manually extends earlier entry-point caps on D11.
        for p in (old_cli,knowledge):
            p.write_text(p.read_text(encoding="utf-8").replace("STAGE <= 10","STAGE <= 15"),encoding="utf-8")
        (incremental / "academy_agent" / "stage.txt").write_text("11\n",encoding="utf-8")
        unfinished = run_check(incremental,11)
        if unfinished.returncode != 1 or "NotImplementedError" not in unfinished.stderr:
            raise ValueError("D11 starter was not unfinished")
        for day in range(11,16):
            for name in DAY_FILES[day]:
                shutil.copyfile(ROOT / "reference" / "academy_agent" / name, incremental / "academy_agent" / name)
            (incremental / "academy_agent" / "stage.txt").write_text(f"{day}\n",encoding="utf-8")
            result = run_check(incremental,day)
            if result.returncode:
                print(result.stdout,result.stderr)
                return 1
        if marker.read_text(encoding="utf-8") != "local learner marker\n":
            raise ValueError("Progress overwritten")
        print("Single workspace D01–D15: PASS; D10 upgrade, unfinished D11 and learner files preserved.")
        third = subprocess.run([sys.executable,"-m","academy_agent.action","evaluate"],
                               cwd=incremental,capture_output=True,encoding="utf-8",
                               env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"},timeout=30)
        if third.returncode:
            print(third.stdout,third.stderr)
            return 1
        report3 = json.loads(third.stdout)
        if (report3["passed"],report3["total"],report3["live"]) != (16,16,"not_run"):
            raise ValueError("Week-three evaluation gate failed")
        print("Week-three CLI: 16/16 scripted behavior gates; live model not run.")
        # Rehearse the published D15 checker and a learner's own prior files.
        w3_checker = checker.read_text(encoding="utf-8").replace("range(1, 31)", "range(1, 16)").replace("STAGE <= 30", "STAGE <= 15").replace("through 30", "through 15")
        if hashlib.sha256(w3_checker.encode("utf-8")).hexdigest() != WEEK3_CHECK:
            raise ValueError("Old checker no longer matches 11D")
        checker.write_text(w3_checker, encoding="utf-8")
        action = incremental / "academy_agent" / "action.py"
        action.write_text(action.read_text(encoding="utf-8").replace("STAGE <= 30","STAGE <= 15"),encoding="utf-8")
        preserved = {p: p.read_bytes() for p in (old_cli, knowledge, action, marker, incremental / "academy_agent" / "agent_loop.py")}
        collision = incremental / "academy_agent" / "authorization.py"
        collision.write_text("# learner file",encoding="utf-8")
        try:
            upgrade(incremental)
        except ValueError:
            if collision.read_text(encoding="utf-8") != "# learner file" or checker.read_text(encoding="utf-8") != w3_checker:
                raise ValueError("Week-four collision modified learner files")
        else:
            raise ValueError("Week-four collision accepted")
        collision.unlink()
        upgrade(incremental)
        upgrade(incremental)
        if any(p.read_bytes() != value for p,value in preserved.items()):
            raise ValueError("Week-four upgrade altered learner work")
        for p in (old_cli,knowledge,action):
            p.write_text(p.read_text(encoding="utf-8").replace("STAGE <= 15","STAGE <= 20"),encoding="utf-8")
        (incremental / "academy_agent" / "stage.txt").write_text("16\n",encoding="utf-8")
        unfinished = run_check(incremental,16)
        if unfinished.returncode != 1 or "NotImplementedError" not in unfinished.stderr:
            raise ValueError("D16 starter was not unfinished")
        for day in range(16,21):
            for name in DAY_FILES[day]:
                shutil.copyfile(ROOT / "reference" / "academy_agent" / name, incremental / "academy_agent" / name)
            (incremental / "academy_agent" / "stage.txt").write_text(f"{day}\n",encoding="utf-8")
            result=run_check(incremental,day)
            if result.returncode:
                print(result.stdout,result.stderr)
                return 1
        if marker.read_text(encoding="utf-8") != "local learner marker\n":
            raise ValueError("Progress overwritten")
        print("Single workspace D01–D20: PASS; D15 upgrade, unfinished D16 and learner files preserved.")
        fourth = subprocess.run([sys.executable,"-m","academy_agent.report","evaluate"],
                                cwd=incremental,capture_output=True,encoding="utf-8",timeout=60,
                                env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        if fourth.returncode or (json.loads(fourth.stdout)["passed"],json.loads(fourth.stdout)["total"]) != (16,16):
            raise ValueError("Week-four evaluation gate failed")
        print("Week-four CLI: 16/16 local SQLite gates, including two process exit boundaries.")
        w4_checker = checker.read_text(encoding="utf-8").replace("range(1, 31)", "range(1, 21)").replace("STAGE <= 30", "STAGE <= 20").replace("through 30", "through 20")
        if hashlib.sha256(w4_checker.encode("utf-8")).hexdigest() != WEEK4_CHECK:
            raise ValueError("Old checker no longer matches 11E")
        checker.write_text(w4_checker,encoding="utf-8")
        report_cli=incremental/"academy_agent"/"report.py"
        report_cli.write_text(report_cli.read_text(encoding="utf-8").replace("STAGE <= 30","STAGE <= 20"),encoding="utf-8")
        preserved={p:p.read_bytes() for p in (old_cli,knowledge,action,report_cli,marker,incremental/"academy_agent"/"commit_report.py")}
        conflict=incremental/"requirements-web.txt"
        conflict.write_text("# learner requirements",encoding="utf-8")
        try:
            upgrade(incremental)
        except ValueError:
            if conflict.read_text(encoding="utf-8")!="# learner requirements" or checker.read_text(encoding="utf-8")!=w4_checker:
                raise ValueError("Week-five collision changed files")
        else:
            raise ValueError("Week-five collision accepted")
        conflict.unlink()
        upgrade(incremental)
        upgrade(incremental)
        if any(p.read_bytes()!=v for p,v in preserved.items()):
            raise ValueError("Week-five upgrade changed learner code")
        for p in (old_cli,knowledge,action,report_cli):
            p.write_text(p.read_text(encoding="utf-8").replace("STAGE <= 20","STAGE <= 25"),encoding="utf-8")
        (incremental/"academy_agent"/"stage.txt").write_text("21\n",encoding="utf-8")
        unfinished=run_check(incremental,21)
        if unfinished.returncode!=1 or "NotImplementedError" not in unfinished.stderr:
            raise ValueError("D21 starter was not unfinished")
        for day in range(21,26):
            for name in DAY_FILES[day]:
                shutil.copyfile(ROOT/"reference"/"academy_agent"/name,incremental/"academy_agent"/name)
            (incremental/"academy_agent"/"stage.txt").write_text(f"{day}\n",encoding="utf-8")
            result=run_check(incremental,day)
            if result.returncode:
                print(result.stdout,result.stderr)
                return 1
        if marker.read_text(encoding="utf-8")!="local learner marker\n":
            raise ValueError("Progress overwritten")
        print("Single workspace D01–D25: PASS; D20 upgrade, unfinished D21 and learner files preserved.")
        fifth=subprocess.run([sys.executable,"-m","academy_agent.web_eval"],cwd=incremental,capture_output=True,encoding="utf-8",timeout=60,
                             env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        if fifth.returncode or (json.loads(fifth.stdout)["passed"],json.loads(fifth.stdout)["total"])!=(12,12):
            raise ValueError("Week-five evaluation gate failed")
        print("Week-five gate: 12/12 local ASGI behavior cases.")
        w5_checker = checker.read_text(encoding="utf-8").replace("range(1, 31)", "range(1, 26)").replace("STAGE <= 30", "STAGE <= 25").replace("through 30", "through 25")
        if hashlib.sha256(w5_checker.encode("utf-8")).hexdigest() != WEEK5_CHECK:
            raise ValueError("Old checker no longer matches 11F")
        checker.write_text(w5_checker,encoding="utf-8")
        preserved={p:p.read_bytes() for p in (old_cli,knowledge,action,report_cli,marker,incremental/"academy_agent"/"web_api.py")}
        conflict=incremental/"Dockerfile"
        conflict.write_text("# learner Dockerfile",encoding="utf-8")
        try:
            upgrade(incremental)
        except ValueError:
            if conflict.read_text(encoding="utf-8")!="# learner Dockerfile" or checker.read_text(encoding="utf-8")!=w5_checker:
                raise ValueError("Week-six collision changed files")
        else:
            raise ValueError("Week-six collision accepted")
        conflict.unlink()
        upgrade(incremental)
        upgrade(incremental)
        if any(p.read_bytes()!=v for p,v in preserved.items()):
            raise ValueError("Week-six upgrade changed learner code")
        for p in (old_cli,knowledge,action,report_cli):
            p.write_text(p.read_text(encoding="utf-8").replace("STAGE <= 25","STAGE <= 30"),encoding="utf-8")
        (incremental/"academy_agent"/"stage.txt").write_text("26\n",encoding="utf-8")
        unfinished=run_check(incremental,26)
        if unfinished.returncode!=1 or "NotImplementedError" not in unfinished.stderr:
            raise ValueError("D26 starter was not unfinished")
        for day in range(26,31):
            for name in DAY_FILES[day]:
                shutil.copyfile(ROOT/"reference"/"academy_agent"/name,incremental/"academy_agent"/name)
            (incremental/"academy_agent"/"stage.txt").write_text(f"{day}\n",encoding="utf-8")
            result=run_check(incremental,day)
            if result.returncode:
                print(result.stdout,result.stderr)
                return 1
        if marker.read_text(encoding="utf-8")!="local learner marker\n":
            raise ValueError("Progress overwritten")
        print("Single workspace D01–D30: PASS; D25 upgrade, unfinished D26 and learner files preserved.")
        sixth=subprocess.run([sys.executable,"-m","academy_agent.graduation"],cwd=incremental,capture_output=True,encoding="utf-8",timeout=120,
                             env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        if sixth.returncode or len(json.loads(sixth.stdout)["contracts"])!=8:
            print(sixth.stdout,sixth.stderr)
            raise ValueError("Graduation gate failed")
        print("Week-six gate: 20/20 development, 10/10 release, eight E2E contracts, no human assessment.")
        fourth=subprocess.run([sys.executable,"-m","academy_agent.report","evaluate"],cwd=incremental,capture_output=True,encoding="utf-8",timeout=60,
                              env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        if fourth.returncode or json.loads(fourth.stdout)["passed"]!=16:
            raise ValueError("Week-four regression after D25")
        third = subprocess.run([sys.executable,"-m","academy_agent.action","evaluate"],cwd=incremental,capture_output=True,encoding="utf-8",timeout=30,
                               env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        if third.returncode or json.loads(third.stdout)["passed"] != 16:
            raise ValueError("Week-three regression after D25")

        second = subprocess.run([sys.executable,"-m","academy_agent.knowledge","evaluate","--k","1"],
                                cwd=incremental,capture_output=True,encoding="utf-8",timeout=30,
                                env={**os.environ,"PYTHONUTF8":"1","PYTHONIOENCODING":"utf-8"})
        if second.returncode or json.loads(second.stdout)["passed"] != 8:
            raise ValueError("Week-two regression after D25")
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
    cp.add_argument("day", choices=[f"D{i:02d}" for i in range(1,31)])
    cp.add_argument("destination")
    up = sub.add_parser("upgrade", help="add next-week TODOs to a D05, D10, D15, D20 or D25 workspace")
    up.add_argument("destination")
    sub.add_parser("verify", help="maintainer acceptance on clean temporary directories")
    args = parser.parse_args()
    try:
        if args.command == "verify":
            return verify()
        if args.command == "upgrade":
            print(f"Next-week exercises added: {upgrade(args.destination)}")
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
