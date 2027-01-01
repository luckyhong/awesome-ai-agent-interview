"""Copy into a learner workspace; run public per-day and cumulative checks."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", choices=[f"D{i:02d}" for i in range(1, 26)])
    args = parser.parse_args()
    day = int(args.day[1:])
    from academy_agent.stage import STAGE
    if type(STAGE) is not int or not day <= STAGE <= 25:
        print(f"Set academy_agent/stage.txt to a number from {day} through 25 after implementing this unit.")
        return 1
    all_ok = True
    for n in range(1, day+1):
        print(f"--- D{n:02d} ---", flush=True)
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests",
             "-p", f"test_d{n:02d}.py", "-v"], cwd=ROOT)
        all_ok &= result.returncode == 0
    print("PASS: public regression checks" if all_ok else
          "NOT YET: fix the failed checks (TODO means an exercise is not implemented).")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
