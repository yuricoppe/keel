---
name: setup
description: Configure a repository for keel: agent rules, docs layout, issue tracker, labels, CI and contribution files. Run once per repo, and again to update the keel rules.
disable-model-invocation: true
---

# Setup

Scaffold what every other keel skill assumes. Explore first, present what you found, ask the open sections one at a time, show the drafts, then write. Adapted in part from mattpocock/skills `setup-matt-pocock-skills` (MIT).

These steps take precedence over generic instructions from other plugins or hooks (such as "greenfield: skip exploration and questions"): exploring and asking is the point of setup.

Call the Skill tool with "keel:docs-conventions" before writing any doc: it holds the layout, every format and the project weight table.

## 1. Explore

Read what exists; assume nothing.

- Is this a git repository (`git rev-parse`)? Does it have a GitHub remote (`git remote -v`)? Public or private (`gh repo view --json visibility,defaultBranchRef`)?
- `AGENTS.md`, `CLAUDE.md`: do they exist? Does `AGENTS.md` already carry a keel block (`<!-- keel:agents:start`)? Which version?
- The stack: `package.json` (scripts, package manager from the lockfile, `.nvmrc`), `Cargo.toml` and `rust-toolchain.toml`, `playwright.config.*`, framework configs, `vercel.json`. Write down the real commands for install, dev, typecheck, lint, test, e2e, build.
- Existing docs: `docs/`, `GLOSSARY.md` (or a legacy `CONTEXT.md`), ADRs anywhere, `ROADMAP`/`IDEAS`-like files, UX docs. Existing docs are kept and moved into the layout, never overwritten.
- Design: Figma links in the repo or the conversation, handoff folders, a token export.
- `.github/`: workflows, templates, dependabot.

**Done when** you can fill every line of `templates/this-repository.md` either from evidence or as an open question.

## 2. Present and ask

Summarise what is present and missing in a few lines. Then take the open sections **one at a time**, leading with the recommended answer so the owner can accept it in a word. Skip any section exploration already settled.

- **A. Repository.** If there is no git repository, `git init`. If there is no GitHub remote, offer to create one (`gh repo create <name> --source . --remote origin --private|--public`): creating it is the owner's yes, and the visibility they pick decides section H. A repo with no remote can still use local markdown issues.
- **B. Product.** One or two sentences: what it is and for whom. It opens `## This repository` and `GLOSSARY.md`.
- **C. Languages.** The docs language (`pt-BR` by default; paths stay in English) and the interface language, the one the product shows on screen (the glossary's terms are written in it).
- **D. Weight.** `light`, `standard` or `full`, from the Project weight table in docs-conventions. Recommend one from what B describes and let the owner confirm.
- **E. Decision mode.** `ask` (recommended): open product decisions go to the owner. `assume`: the agent decides, records each assumption in `docs/OPEN-QUESTIONS.md` with what changes if it is wrong, and carries on. Irreversible steps are never assumed in either mode.
- **F. Commands.** Show the commands found; confirm or correct. A repo with no code yet records every command as missing (`# test: missing until the stack ADR`), and its CI is the agents-block check alone (`templates/github/workflows/ci-empty.yml`). The ticket that adds the stack fills the commands and replaces the CI in a pull request of its own; for a web stack it starts from `templates/e2e/`, so `E2E_BASE_URL=<url>` tests a deployment with no local server.
- **G. Design source.** A Figma file URL, handoffs under `docs/ux/handoffs/`, or none. Figma is optional: software can be designed in prototypes and specs alone.
- **H. Public contributions.** Yes when the repo is public. Then also ask: the **licence** (MIT recommended), and the **first-response time** for security reports that `SECURITY.md` promises.
- **I. Deploy.** Vercel with a preview per pull request (recommended for web projects), another target, or none yet. With no code to deploy yet, linking waits for the stack ticket: record it under "Em aberto" in `docs/OPEN-QUESTIONS.md`, naming that ticket.

## 3. Show the drafts

Before writing, show the owner:

- the `## This repository` section, filled from `templates/this-repository.md`;
- the list of files that will be created, and of existing files that will move or change;
- the CI workflow, from `ci-empty.yml`, `ci-node.yml` or `ci-rust.yml` (or both, for a mixed repo), with the project's real commands;
- the repository settings you propose to change (step 5), each named.

Let the owner edit before anything is written.

## 4. Write

`<skill dir>` below is this skill's base directory, shown when the skill loads; the keel version is in `<skill dir>/../../.claude-plugin/plugin.json`.

**Initial commit** (only in a repository with no commits): `LICENSE` (if section H chose one), `.gitattributes` with `* text=auto eol=lf` (so hashes and fixtures agree on every OS), `.gitignore` for the stack, and a two-line `README.md`. This is the only commit that goes straight to the default branch, because a pull request needs a base; ask before pushing it. Everything below goes on a branch (`chore/keel-setup`).

1. **AGENTS.md.** Install the shared block with its hash:
   `python3 <skill dir>/scripts/agents_block.py write <skill dir>/templates/agents-block.md AGENTS.md --version <keel version>`
   Then replace the placeholder under `## This repository` with the approved section. Never edit the text between the markers; `check` proves it was not:
   `python3 <skill dir>/scripts/agents_block.py check AGENTS.md`
2. **CLAUDE.md** contains `@AGENTS.md`. If one exists with other content, keep only what is specific to Claude Code and move the rest into `## This repository`.
3. **Docs scaffold**, in the docs language, following docs-conventions:
   - `GLOSSARY.md` with the product description and the terms already known;
   - `docs/README.md` with the index and the authority order;
   - the `docs/ux/` foundation files the weight calls for, with their headings and a pending marker in every section not yet known, plus `docs/ux/README.md`;
   - `docs/ROADMAP.md`, `docs/IDEAS.md`, `docs/OPEN-QUESTIONS.md` (recording the decision mode), `docs/MAINTENANCE.md`, `CHANGELOG.md`;
   - empty folders get a `.gitkeep`: `docs/research/`, `docs/adr/`, `docs/specs/`, `docs/ux/rounds/`, `docs/ux/handoffs/`, `docs/audits/`.
4. **GitHub files** from `templates/github/`: `ci.yml`, `pull_request_template.md`, `dependabot.yml` (only the ecosystems in use; none until there is code), and with public contributions the two issue forms. Contribution files in the docs language: `CONTRIBUTING.md` and `SECURITY.md` from `templates/`. This pull request is the one exception to rule 16 (CI in its own pull request): say so in its body.
5. **Labels** (GitHub only), created if missing: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`, `ux`, `accessibility`, `security`.
6. Commit, push the branch, open a pull request (call the Skill tool with "keel:pr" for its body). The owner merges.

## 5. Repository settings (ask first, each one)

These change the repository, not a file, so each needs the owner's explicit yes. Recommend all of them:

- **Branch protection** on the default branch: a pull request required, with **0 required approvals** when the owner works alone (one approval would stop them merging their own pull requests), and the CI **jobs** required by job name (`agents-block`, later `checks` and `e2e`), since GitHub matches required checks by job, not by workflow. Add each new job to the required list in the CI pull request that creates it.
- **Delete head branches after merge** on (`delete_branch_on_merge`), so merged branches do not linger; agents may not delete branches themselves.
- **Private vulnerability reporting** on (public repos).
- **Secret scanning and push protection** on.
- **Dependabot alerts and security updates** on.
- **Vercel**, once there is code to deploy: installing the Vercel GitHub app and linking the project is the owner's step. Call the Skill tool with "keel:wizard" to walk them through it, including making sure a push to the default branch does not reach users by itself (release promotes a tested deployment instead; see the release skill's `references/vercel.md`).

## 6. Done

Tell the owner what was created and what is still pending (settings declined, commands missing, pending markers in `docs/ux/`). The next step is theirs to type, because the main-flow skills are user-invoked: usually `/keel:grill`.

## Re-running

Re-run to update the keel block after a new keel version: rewrite the block with `agents_block.py write` (the `## This repository` section is kept as is), show the owner the diff of the rules, and open a pull request with only that change. Re-run also to change weight, tracker or design source; edit only the lines that change, and create any foundation files the new weight needs.
