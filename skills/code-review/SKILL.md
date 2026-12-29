---
name: code-review
description: Review the changes since a fixed point (commit, branch, tag or merge-base) on four separate axes, Standards, Spec, UX and Security, each in its own subagent, reported side by side. Use when the user wants to review a branch, a pull request or work in progress, or asks to review since X.
---

# Code review

Adapted from mattpocock/skills `code-review` (MIT), with two axes added.

Four axes, each a **parallel subagent** started with a fresh context window, so no axis pollutes another:

- **Standards**: does the code follow this repo's rules and a baseline of code smells?
- **Spec**: does it do what the issue and spec asked, no more, no less?
- **UX**: does the interface meet the spec's UX section, the project's UX foundations and WCAG 2.2 AA?
- **Security**: does it open a hole, leak a secret, trust untrusted input, or weaken the supply chain?

The axes are reported separately and never merged or reranked: a change can pass one and fail another, and a single ranking hides that.

## 1. Pin the fixed point

Whatever the owner named (a SHA, `main`, a tag, `HEAD~3`). If they named nothing and you are on a feature branch, use the merge-base with the default branch and say so. Confirm it resolves (`git rev-parse`) and the diff is not empty before spawning anything.

The diff is `git diff --merge-base <fixed-point>` plus untracked files (`git ls-files --others --exclude-standard`). Commits: `git log <fixed-point>..HEAD --oneline`.

## 2. Find the sources

- **Spec**: issue references in commits or the branch name (fetch the issue and its spec in `docs/specs/`), a path the owner passed, or ask. If there is none, the Spec axis reports "no spec available".
- **Standards**: `AGENTS.md` (the keel block and `## This repository`), `CODING_STANDARDS.md` or `CONTRIBUTING.md` if present, and any other file that documents how code is written here.
- **UX**: the spec's UX section, `docs/ux/` (principles, voice, accessibility, definition-of-done), and a running build: the pull request's preview deployment URL, or a local build started with the commands in `AGENTS.md`. The UX axis runs only if the diff touches the interface; otherwise it reports "no interface change".
- **Security**: the diff, the dependency manifests and lockfiles in it, and `.github/workflows/` if touched.

## 3. Spawn the four subagents together

Issue all calls in one go, in the foreground, and wait for all four. Each prompt carries the diff commands, the commit list, and only its own sources and brief:

**Standards.** The standards files found, plus [smells.md](smells.md) pasted in full. Brief: "Report per file or hunk (a) every place the diff breaks a documented rule, citing the file and the rule, and (b) any baseline smell, named, with the hunk quoted. Documented rules can be hard violations; smells are always judgement calls, and a documented rule overrides the baseline. Skip what tooling already enforces."

**Spec.** The issue and spec contents. Brief: "Report (a) requirements asked for that are missing or partial, (b) behaviour in the diff nobody asked for, (c) requirements that look implemented but wrongly. Quote the spec line for each. Check the acceptance criteria one by one, including the states, edge cases and accessibility criteria."

**UX.** The running build's URL, the spec's UX section and the `docs/ux/` files, pasted. Brief: "Call the Skill tool with 'keel:ux-review' and review the states, flows and screens this diff touches, through all four lenses, on the running build. Check every row of the state matrix the ticket builds is reachable and matches its design source. Report findings with lens, element, state and severity."

**Security.** [security.md](security.md) pasted in full. Brief: "Review the diff against the checklist. Report each finding with the file and hunk, what an attacker could do, and severity. Say which checklist areas did not apply."

## 4. Aggregate

Present the four reports under `## Standards`, `## Spec`, `## UX`, `## Security`, verbatim or lightly cleaned, in English. End with one line: findings per axis and the worst finding within each axis. No single winner across axes.

When the review runs inside `implement`, the implementer fixes the real findings and lists, in the pull request, any it judged not to be a defect, with why.
