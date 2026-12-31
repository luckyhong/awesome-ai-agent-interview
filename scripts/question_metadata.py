"""Read the YAML subset used by question files, without external dependencies.

Only the question header is recognized. The legacy visible frontmatter is
readable for migration; new questions store the same YAML in an HTML comment.
"""
import re

MARKER = "<!-- question-metadata\n"
CLOSER = "-->\n"
RAW = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
HIDDEN = re.compile(r"^<!-- question-metadata\n---\n(.*?)\n---\n-->\n", re.DOTALL)


def metadata_block(text):
    """Return (YAML text, body) or None for absent/invalid metadata."""
    match = HIDDEN.match(text) if text.startswith(MARKER) else RAW.match(text)
    if not match:
        return None
    yaml = match.group(1)
    if any(token in yaml for token in ("<!--", "-->", "--!>")):
        return None
    return yaml, text[match.end():]


def has_hidden_metadata(text):
    return text.startswith(MARKER) and metadata_block(text) is not None


def hide_metadata(text):
    """Wrap legacy frontmatter verbatim; repeated calls change nothing."""
    if has_hidden_metadata(text):
        return text
    match = RAW.match(text)
    if not match or metadata_block(text) is None:
        raise ValueError("No valid legacy question metadata")
    return MARKER + text[:match.end()] + CLOSER + text[match.end():]


def _strip_comment(value):
    value = value.strip()
    if value.startswith('"') or value.startswith("'"):
        return value
    return value.split(" #")[0].strip()


def parse_frontmatter(text):
    """Return parsed fields (including china_hot), or None if no header."""
    result = metadata_block(text)
    if result is None:
        return None
    block, _ = result
    fm = {}
    nested_key = None
    nested = {}
    for line in block.splitlines():
        if nested_key and (line.startswith("  ") or line.startswith("\t")):
            item = re.match(r"^\s+([\w-]+):\s*(.*)$", line)
            if item:
                nested[item.group(1)] = _strip_comment(item.group(2)).strip("\"'")
            continue
        if nested_key:
            fm[nested_key] = nested
            nested_key = None
            nested = {}
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2)
        if key == "china_hot" and raw.strip() in ("", "|", ">"):
            nested_key = "china_hot"
            nested = {}
            continue
        fm[key] = _strip_comment(raw)
    if nested_key:
        fm[nested_key] = nested
    return fm

