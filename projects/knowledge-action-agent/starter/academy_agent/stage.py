"""Read the learner's current unit without stale Python bytecode caching."""
from pathlib import Path

try:
    STAGE = int(Path(__file__).with_name("stage.txt").read_text(encoding="utf-8").strip())
except (OSError, ValueError):
    STAGE = 0
