# Working on keel

This repository is the keel plugin itself. Its skills are copied into other people's sessions, so every word costs context there.

- Skills, `AGENTS.md` and anything an agent reads are in **English**. The README and other docs for people are in **pt-BR**.
- Call the Skill tool with "writing-for-agents" before writing or editing a skill. It holds the rules: context pointers, leading words, one meaning in one place, no no-ops.
- A skill is either **user-invoked** (`disable-model-invocation: true`, human-facing one-line description, reachable only by typing `/keel:<name>`) or **model-invoked** (no flag, model-facing description with its trigger branches). A user-invoked skill may call model-invoked skills through the Skill tool, never another user-invoked one: tell the user to run it instead.
- One meaning, one place. Doc formats live only in `skills/docs-conventions/references/`; the state matrix and edge-case catalog only in `skills/ux-modeling/references/states.md`. Other skills point there.
- Every skill folder is listed in `.claude-plugin/plugin.json`, in the skill dropdown of `.github/ISSUE_TEMPLATE/skill-feedback.yml`, and in the README.
- Issues labelled `feedback` are the owner's reports from real sessions. Each fix closes its issue from a pull request (`Fixes #N`).
- The version lives only in `plugin.json`, never in the `marketplace.json` entry. Bump it on every release, because installed copies update only when it changes, and add a `CHANGELOG.md` entry.
- Changing `skills/setup/templates/agents-block.md` changes the rules in every repo that re-runs setup: say what changed in the pull request and bump the minor version.
- Material adapted from mattpocock/skills keeps its credit line and is listed in `NOTICE`. Nothing is copied from storytold/craft-contrib, which has no licence: ideas only, in our own words.
- `skills/journey-review/scripts/` holds vendored code (OffloopHQ/ui-journey-review). Change it only by the procedure in `skills/journey-review/UPSTREAM.md`, keeping every `keel patch` marked.
- Never use the middle dot character; use a hyphen.
- Run `python3 scripts/check.py` before opening a pull request. It checks frontmatter, the manifest, Skill tool calls, links, the middle dot, and runs the scripts' tests.
- Changes go through pull requests; never push to `main`.
