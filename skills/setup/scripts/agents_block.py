#!/usr/bin/env python3
"""Install or verify keel's shared block in a repository's AGENTS.md.

The block sits between two marker lines:

    <!-- keel:agents:start version=0.1.0 sha256=<hex> -->
    ...shared rules...
    <!-- keel:agents:end -->

The sha256 is taken over the exact bytes between the marker lines, each line
followed by a newline. The same digest is reproduced in CI with:

    awk '/<!-- keel:agents:start/{f=1;next} /<!-- keel:agents:end -->/{f=0} f' AGENTS.md | sha256sum

Usage:
    agents_block.py write <block.md> <AGENTS.md> --version 0.1.0
    agents_block.py check <AGENTS.md>
"""

import argparse
import hashlib
import re
import sys
from pathlib import Path

START_RE = re.compile(r"^<!-- keel:agents:start version=(\S+) sha256=([0-9a-f]{64}) -->$")
END = "<!-- keel:agents:end -->"
REPO_SECTION = "## This repository"


def digest(lines):
    return hashlib.sha256("".join(line + "\n" for line in lines).encode("utf-8")).hexdigest()


def split(text):
    """Return (before, version, sha, block_lines, after) or None if no block."""
    lines = text.split("\n")
    start = end = None
    for i, line in enumerate(lines):
        if start is None and START_RE.match(line):
            start = i
        elif start is not None and line == END:
            end = i
            break
    if start is None or end is None:
        return None
    m = START_RE.match(lines[start])
    return lines[:start], m.group(1), m.group(2), lines[start + 1 : end], lines[end + 1 :]


def write(block_path, agents_path, version):
    block = Path(block_path).read_text(encoding="utf-8").rstrip("\n").split("\n")
    marker = f"<!-- keel:agents:start version={version} sha256={digest(block)} -->"
    target = Path(agents_path)
    if target.exists():
        parts = split(target.read_text(encoding="utf-8"))
        if parts:
            before, _, _, _, after = parts
        else:
            before, after = [], [""] + target.read_text(encoding="utf-8").rstrip("\n").split("\n")
    else:
        before, after = [], ["", REPO_SECTION, "", "<!-- Filled in by setup. -->"]
    if not any(line.strip() == REPO_SECTION for line in after):
        after += ["", REPO_SECTION, "", "<!-- Filled in by setup. -->"]
    out = before + [marker] + block + [END] + after
    target.write_text("\n".join(out).rstrip("\n") + "\n", encoding="utf-8")
    print(f"wrote keel block {version} to {agents_path}")


def check(agents_path):
    parts = split(Path(agents_path).read_text(encoding="utf-8"))
    if not parts:
        print(f"{agents_path}: no keel block found", file=sys.stderr)
        return 1
    _, version, recorded, block, after = parts
    actual = digest(block)
    if actual != recorded:
        print(
            f"{agents_path}: keel block {version} was edited by hand "
            f"(recorded {recorded[:12]}, actual {actual[:12]}). "
            "Change the rules in the keel repository and re-run setup.",
            file=sys.stderr,
        )
        return 1
    if not any(line.strip() == REPO_SECTION for line in after):
        print(f"{agents_path}: missing '{REPO_SECTION}' after the keel block", file=sys.stderr)
        return 1
    print(f"{agents_path}: keel block {version} intact")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write")
    w.add_argument("block")
    w.add_argument("agents")
    w.add_argument("--version", required=True)
    c = sub.add_parser("check")
    c.add_argument("agents")
    a = p.parse_args(argv)
    if a.cmd == "write":
        write(a.block, a.agents, a.version)
        return 0
    return check(a.agents)


if __name__ == "__main__":
    sys.exit(main())
