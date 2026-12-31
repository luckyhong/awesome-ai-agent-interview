"""Run local labs on any OS using the current Python interpreter."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def run(ids, smoke=False):
    labs = {p.parent.name: p.parent for p in (ROOT / "labs").glob("*/test_lab.py")}
    selection = ids or sorted(labs)
    unknown = sorted(set(selection) - labs.keys())
    if unknown:
        raise ValueError("unknown lab(s): " + ", ".join(unknown))
    if not selection:
        raise ValueError("no labs found")
    errors = []
    cases = 0
    env = dict(os.environ, PYTHONUTF8="1")
    for name in selection:
        directory = labs[name]
        for filename in (("lab.py", "test_lab.py") if smoke else ("test_lab.py",)):
            try:
                result = subprocess.run([sys.executable, filename], cwd=directory,
                                        capture_output=True, text=True, encoding="utf-8",
                                        errors="replace", timeout=30, env=env)
            except subprocess.TimeoutExpired:
                errors.append(f"{name}/{filename}: timeout")
                continue
            print(f"== {name}/{filename} ==")
            print(result.stdout, end="")
            if result.stderr:
                print(result.stderr, file=sys.stderr, end="")
            if result.returncode:
                errors.append(f"{name}/{filename}: exit {result.returncode}")
            elif filename == "test_lab.py":
                passed = sum(line.startswith("✓ ") for line in result.stdout.splitlines())
                if not passed:
                    errors.append(f"{name}: no test cases reported")
                cases += passed
    print(f"{len(selection)} labs, {cases} reported passing test cases, {len(errors)} failures.")
    for error in errors:
        print(error, file=sys.stderr)
    return not errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="Lab IDs; leave empty for all labs")
    parser.add_argument("--smoke", action="store_true", help="also run every lab.py entry point")
    args = parser.parse_args()
    try:
        sys.exit(0 if run(args.ids, args.smoke) else 1)
    except ValueError as exc:
        parser.error(str(exc))
