#!/usr/bin/env python3
"""Mechanical checks for the keel repository. Run before every pull request:

    python3 scripts/check.py

Checks:
  - every skill folder has a SKILL.md whose frontmatter name matches the folder
  - descriptions exist and stay within 1024 characters
  - .claude-plugin/plugin.json lists exactly the skill folders and holds the
    only version; the marketplace entry declares none
  - the feedback issue form offers exactly those skills
  - Skill tool calls name "keel:<model-invoked skill>" or an allowed external one
  - relative Markdown links resolve
  - no middle dot (U+00B7) anywhere
  - the scripts' unit tests pass
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
EXTERNAL_SKILLS = {"figma-design-to-code", "figma:figma-design-to-code", "Figma:figma-design-to-code",
                   "figma:figma-generate-design", "Figma:figma-generate-design"}
TEXT_SUFFIXES = {".md", ".py", ".cjs", ".js", ".json", ".yml", ".yaml", ".sh", ".txt", ""}

errors = []


def err(msg):
    errors.append(msg)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip()
    return fields


def check_skills():
    user_invoked, model_invoked = set(), set()
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        skill = d / "SKILL.md"
        if not skill.exists():
            err(f"{d.relative_to(ROOT)}: no SKILL.md")
            continue
        fm = frontmatter(skill)
        if fm is None:
            err(f"{skill.relative_to(ROOT)}: missing or malformed frontmatter")
            continue
        if fm.get("name") != d.name:
            err(f"{skill.relative_to(ROOT)}: name '{fm.get('name')}' does not match folder '{d.name}'")
        desc = fm.get("description", "")
        if not desc:
            err(f"{skill.relative_to(ROOT)}: empty description")
        if len(desc) > 1024:
            err(f"{skill.relative_to(ROOT)}: description is {len(desc)} characters (max 1024)")
        if fm.get("disable-model-invocation") == "true":
            user_invoked.add(d.name)
        else:
            model_invoked.add(d.name)
    return user_invoked, model_invoked


def check_manifest():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    listed = {Path(p).name for p in plugin["skills"]}
    present = {p.name for p in SKILLS.iterdir() if p.is_dir()}
    if listed != present:
        err(f"plugin.json skills differ from skills/: only listed {sorted(listed - present)}, only present {sorted(present - listed)}")
    # The version lives only in plugin.json: Claude Code reads it first and
    # ignores a second copy in the marketplace entry without warning.
    for entry in market["plugins"]:
        if "version" in entry:
            err(f"marketplace.json entry '{entry['name']}' declares a version; keep it only in plugin.json")
    if not plugin.get("version"):
        err("plugin.json has no version")
    # The feedback form's skill dropdown must offer exactly the plugin's skills.
    form = ROOT / ".github/ISSUE_TEMPLATE/skill-feedback.yml"
    if form.exists():
        text = form.read_text(encoding="utf-8")
        block = re.search(r"id: skill\n(.*?)\n  - type:", text, flags=re.S)
        options = set(re.findall(r"^        - (\S+)$", block.group(1), flags=re.M)) if block else set()
        if options != listed:
            err(f"skill-feedback.yml dropdown differs from plugin.json: missing {sorted(listed - options)}, extra {sorted(options - listed)}")


def check_skill_calls(user_invoked, model_invoked):
    """Every Skill tool call names keel:<model-invoked skill> or an allowed
    external skill. Unqualified names collide with other installed plugins."""
    quoted = re.compile(r'["\']([A-Za-z][\w:-]*)["\']')
    for md in SKILLS.rglob("*.md"):
        for n, line in enumerate(md.read_text(encoding="utf-8").split("\n"), 1):
            if "Skill tool" not in line:
                continue
            for name in quoted.findall(line):
                if name in EXTERNAL_SKILLS:
                    continue
                if name.startswith("keel:"):
                    bare = name[5:]
                    if bare in user_invoked:
                        err(f"{md.relative_to(ROOT)}:{n}: calls user-invoked skill '{name}' through the Skill tool")
                    elif bare not in model_invoked:
                        err(f"{md.relative_to(ROOT)}:{n}: calls unknown skill '{name}'")
                elif name in user_invoked or name in model_invoked:
                    err(f"{md.relative_to(ROOT)}:{n}: unqualified skill name '{name}'; write 'keel:{name}'")


def check_links():
    link = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        # Ignore links inside fenced code blocks: they are templates.
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in link.findall(text):
            if re.match(r"^(https?:|mailto:|#)", target) or "{" in target or "<" in target:
                continue
            path = (md.parent / target.split("#")[0]).resolve()
            if not path.exists():
                err(f"{md.relative_to(ROOT)}: broken link {target}")


def check_middle_dot():
    for f in ROOT.rglob("*"):
        if ".git" in f.parts or not f.is_file() or f.suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if "\u00b7" in text:
            err(f"{f.relative_to(ROOT)}: contains a middle dot; use a hyphen")


def run_tests():
    for test in sorted(SKILLS.rglob("test_*.py")):
        r = subprocess.run([sys.executable, "-m", "unittest", "-q", test.stem],
                           cwd=test.parent, capture_output=True, text=True)
        if r.returncode != 0:
            err(f"{test.relative_to(ROOT)} failed:\n{r.stderr[-2000:]}")


def main():
    user_invoked, model_invoked = check_skills()
    check_manifest()
    check_skill_calls(user_invoked, model_invoked)
    check_links()
    check_middle_dot()
    run_tests()
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s)")
        return 1
    print(f"ok: {len(user_invoked)} user-invoked and {len(model_invoked)} model-invoked skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
