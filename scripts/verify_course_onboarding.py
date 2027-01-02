"""Exercise the documented ZIP route with no Git on the learner's PATH.

This is a maintainer walkthrough, not a human learning study. Archive creation
requires Git on the CI host; the extracted learner commands do not.
"""
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parent.parent
COURSE = Path("projects/knowledge-action-agent")


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def run(folder, *args, env, code=0):
    result = subprocess.run(
        [sys.executable, *args], cwd=folder, env=env,
        capture_output=True, encoding="utf-8", timeout=90,
    )
    if result.returncode != code:
        raise RuntimeError(f"{args} exited {result.returncode}, expected {code}\n"
                           f"{result.stdout}\n{result.stderr}")
    return result


def main():
    with tempfile.TemporaryDirectory(prefix="ZIP learner audit ") as directory:
        base = Path(directory)
        archive = base / "course.zip"
        # Use the actual tracked release candidate, including documentation.
        subprocess.run(
            ["git", "archive", "--format=zip",
             "--prefix=awesome-ai-agent-interview-main/", "-o", str(archive), "HEAD"],
            cwd=ROOT, check=True,
        )
        first = base / "First download"
        second = base / "New download"
        with zipfile.ZipFile(archive) as source:
            source.extractall(first)
            source.extractall(second)
        first /= "awesome-ai-agent-interview-main"
        second /= "awesome-ai-agent-interview-main"
        empty_path = base / "No executables"
        empty_path.mkdir()
        env = {**os.environ, "PATH": str(empty_path), "PYTHONUTF8": "1",
               "PYTHONIOENCODING": "utf-8"}
        for key in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
            env.pop(key, None)
        require(shutil.which("git", path=env["PATH"]) is None,
                "Git unexpectedly on learner PATH")
        require(not (first / ".git").exists(), "ZIP contains Git metadata")
        # Both home pages lead to the same first Lab command, then the course.
        run(first, "scripts/run_labs.py", "agt-002", "--smoke", env=env)
        starter = first.parent / "my-academy-agent"
        run(first / COURSE, "course.py", "start", "../../../my-academy-agent", env=env)
        require((starter / "academy_agent/contracts.py").is_file(),
                "Learner workspace not beside extracted repository")
        progress = starter / "progress.md"
        rows = re.findall(r"^\| (D\d\d) \|", progress.read_text(encoding="utf-8"), re.M)
        require(rows == [f"D{n:02d}" for n in range(1, 31)], "Study log must cover all 30 units")
        unfinished = run(starter, "check.py", "D01", env=env, code=1)
        require("NOT YET" in unfinished.stdout and "NotImplementedError" in unfinished.stderr,
                "First check did not expose the documented TODO failure")
        original = (starter / "academy_agent/contracts.py").read_bytes()
        run(first / COURSE, "course.py", "start", "../../../my-academy-agent", env=env, code=2)
        require((starter / "academy_agent/contracts.py").read_bytes() == original,
                "Repeated start changed learner code")
        # Use a clearly labelled reference only to exercise the upgrade tool.
        # Not a claim that a real learner completed the first week.
        reference = first.parent / "Reference week one"
        run(first / COURSE, "course.py", "checkpoint", "D05", str(reference), env=env)
        run(reference, "check.py", "D05", env=env)
        marker = reference / "progress.md"
        marker.write_text("My local progress marker\n", encoding="utf-8")
        code_file = reference / "academy_agent/contracts.py"
        with code_file.open("a", encoding="utf-8") as out:
            out.write("\n# local learner marker\n")
        before = code_file.read_bytes()
        run(second / COURSE, "course.py", "upgrade", str(reference), env=env)
        require(code_file.read_bytes() == before and marker.read_text(encoding="utf-8")
                == "My local progress marker\n", "Upgrade changed saved work")
        (reference / "academy_agent/stage.txt").write_text("6\n", encoding="utf-8")
        unfinished = run(reference, "check.py", "D06", env=env, code=1)
        require("NOT YET" in unfinished.stdout and "NotImplementedError" in unfinished.stderr,
                "Upgrade failed to leave a genuine D06 exercise")
    print("ZIP onboarding: first Lab, separate starter, expected D01 failure, 30 log rows, "
          "non-overwrite and separate source snapshot upgrade passed; no Git or model key used "
          "by learner commands.")


if __name__ == "__main__":
    main()
