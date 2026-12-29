---
name: setup
description: Configure a repository for keel: agent rules, docs layout, issue tracker, labels, CI and contribution files. Run once per repo, and again to update the keel rules.
disable-model-invocation: true
---

# Setup

Scaffold what every other keel skill assumes. Explore first, present what you found, ask the open sections one at a time, show the drafts, then write. Adapted in part from mattpocock/skills `setup-matt-pocock-skills` (MIT).

Call the Skill tool with "keel:docs-conventions" before writing any doc: it holds the layout and every format.

## 1. Explore

Read what exists; assume nothing.

- `git remote -v`: GitHub? Which repo? Public or private (`gh repo view --json visibility,defaultBranchRef`)?
- `AGENTS.md`, `CLAUDE.md`: do they exist? Does `AGENTS.md` already carry a keel block (`<!-- keel:agents:start`)? Which version?
- The stack: `package.json` (scripts, package manager from the lockfile, `.nvmrc`), `Cargo.toml` and `rust-toolchain.toml`, `playwright.config.*`, framework configs, `vercel.json`. Write down the real commands for install, dev, typecheck, lint, test, e2e, build.
- Existing docs: `docs/`, `GLOSSARY.md` (or a legacy `CONTEXT.md`), ADRs anywhere, `ROADMAP`/`IDEAS`-like files, UX docs. Existing docs are kept and moved into the layout, never overwritten.
- Design: Figma links in the repo or the conversation, handoff folders, a token export.
- `.github/`: workflows, templates, dependabot.
- An empty repo is fine: everything gets created.

**Done when** you can fill every line of `templates/this-repository.md` either from evidence or as an open question.

## 2. Present and ask

Summarise what is present and missing in a few lines. Then take the open sections **one at a time**, leading with the recommended answer so the owner can accept it in a word. Skip any section exploration already settled.

- **A. Issue tracker.** GitHub Issues on this repo (recommended when there is a GitHub remote), or local markdown under `.scratch/<feature>/issues/` for a repo without one. With GitHub, `gh repo view` must work from this directory before going on.
- **B. Docs language.** `pt-BR` by default. Any language works; paths stay in English.
- **C. Decision mode.** `ask` (recommended): open product decisions go to the owner. `assume`: the agent decides, records each assumption in `docs/OPEN-QUESTIONS.md` with what changes if it is wrong, and carries on. Irreversible steps are never assumed in either mode.
- **D. Commands.** Show the commands found; confirm or correct. If a command is missing (no e2e yet), record it as missing rather than inventing one.
- **E. Design source.** A Figma file URL, handoffs under `docs/ux/handoffs/`, or none. Figma is optional: software can be designed in prototypes and specs alone.
- **F. Deploy.** Vercel with a preview per pull request (recommended for web projects), another target, or none yet.
- **G. Public contributions.** Yes when the repo is public: adds `CONTRIBUTING.md`, `SECURITY.md`, issue templates and triage labels.

## 3. Show the drafts

Before writing, show the owner:

- the `## This repository` section, filled from `templates/this-repository.md`;
- the list of files that will be created, and of existing files that will move or change;
- the CI workflow, adapted from `templates/github/workflows/ci-node.yml` or `ci-rust.yml` (or both, for a mixed repo), with the project's real commands;
- the repository settings you propose to change (step 5), each named.

Let the owner edit before anything is written.

## 4. Write

Work on a branch (`chore/keel-setup`), never on the default branch. In an empty repository, the first commit can only be the initial one: say so and ask before pushing it.

`<skill dir>` below is this skill's base directory, shown when the skill loads; the keel version is in `<skill dir>/../../.claude-plugin/plugin.json`.

1. **AGENTS.md.** Install the shared block with its hash:
   `python3 <skill dir>/scripts/agents_block.py write <skill dir>/templates/agents-block.md AGENTS.md --version <keel version>`
   Then replace the placeholder under `## This repository` with the approved section. Never edit the text between the markers; `check` proves it was not:
   `python3 <skill dir>/scripts/agents_block.py check AGENTS.md`
2. **CLAUDE.md** contains `@AGENTS.md`. If one exists with other content, keep only what is specific to Claude Code and move the rest into `## This repository`.
3. **Docs scaffold**, in the docs language, following docs-conventions:
   - `GLOSSARY.md` with the project's one-line description and the terms already known;
   - `docs/README.md` with the index and the authority order;
   - the twelve `docs/ux/` foundation files with their headings and a pending marker in every section not yet known, plus `docs/ux/README.md`;
   - `docs/ROADMAP.md`, `docs/IDEAS.md`, `docs/OPEN-QUESTIONS.md` (recording the decision mode), `docs/MAINTENANCE.md`, `CHANGELOG.md`;
   - empty folders get a `.gitkeep`: `docs/research/`, `docs/adr/`, `docs/specs/`, `docs/ux/rounds/`, `docs/ux/handoffs/`, `docs/audits/`.
4. **GitHub files** from `templates/github/`: `ci.yml`, `pull_request_template.md`, `dependabot.yml` (only the ecosystems in use), and with public contributions the two issue forms. Contribution files in the docs language: `CONTRIBUTING.md` and `SECURITY.md` from `templates/`.
5. **.gitattributes** with `* text=auto eol=lf`, so hashes and fixtures agree on every OS.
6. **Labels** (GitHub only), created if missing: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`, `ux`, `accessibility`, `security`.
7. Commit, push the branch, open a pull request (call the Skill tool with "keel:pr" for its body). The owner merges.

## 5. Repository settings (ask first, each one)

These change the repository, not a file, so each needs the owner's explicit yes. Recommend all of them:

- **Branch protection** on the default branch: pull request required, the `ci` checks required.
- **Private vulnerability reporting** on (public repos).
- **Secret scanning and push protection** on.
- **Dependabot alerts and security updates** on.
- **Vercel**: installing the Vercel GitHub app and linking the project is the owner's step. Call the Skill tool with "keel:wizard" to walk them through it, including making sure a push to the default branch does not reach users by itself (release promotes a tested deployment instead; see the release skill's `references/vercel.md`).

## 6. Done

Tell the owner what was created and what is still pending (settings declined, commands missing, pending markers in `docs/ux/`). The next step is usually `/keel:grill` to start filling the foundations.

## Re-running

Re-run to update the keel block after a new keel version: rewrite the block with `agents_block.py write` (the `## This repository` section is kept as is), show the owner the diff of the rules, and open a pull request with only that change. Re-run also to switch tracker or design source; edit only the lines that change.
