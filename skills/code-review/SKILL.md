---
name: code-review
description: Review the changes since a fixed point (commit, branch, tag or merge-base) on up to four separate axes, Standards, Spec, UX and Security, chosen by what the diff touches and run in fresh subagents, reported side by side. Use when the user wants to review a branch, a pull request or work in progress, or asks to review since X.
---

# Code review

Adapted from mattpocock/skills `code-review` (MIT), with two axes added.

Up to four axes, each reviewed in a fresh context so no axis pollutes another:

- **Standards**: does the code follow this repo's rules and a baseline of code smells?
- **Spec**: does it do what the issue and spec asked, no more, no less?
- **UX**: does the interface meet the spec's UX section, the project's UX foundations and WCAG 2.2 AA?
- **Security**: does it open a hole, leak a secret, trust untrusted input, or weaken the supply chain?

The axes are reported separately and never merged or reranked: a change can pass one and fail another, and a single ranking hides that.

## 1. Pin the fixed point

Whatever the owner named (a SHA, `main`, a tag, `HEAD~3`). If they named nothing and you are on a feature branch, use the merge-base with the default branch and say so. Confirm it resolves (`git rev-parse`) and the diff is not empty before spawning anything.

The diff is `git diff --merge-base <fixed-point>` plus untracked files (`git ls-files --others --exclude-standard`). Commits: `git log <fixed-point>..HEAD --oneline`.

## 2. Choose the axes

Pick the axes the diff touches; write the choice down, because the pull request reports which review ran.

| Axis | Runs when the diff touches |
|---|---|
| Standards | any production code |
| Spec | anything an issue or spec asked for |
| UX | components, styles, copy, routes, anything the user sees or hears |
| Security | input handling, authentication or authorization, dependencies or lockfiles, CI, headers, deployment config |

**No production code** (tests, test config, docs, comments): review the diff yourself against the issue's criteria, with no subagents, and say so. The `Weight:` line in `AGENTS.md` decides the rest, per the Project weight table in the docs-conventions skill: `light` runs the chosen axes in **one** subagent, one section per axis; `standard` runs each chosen axis in its own subagent, in parallel; `full` runs all four in parallel whatever the diff.

## 3. Prepare once

You, not the axes, run anything that builds, serves or tests:

- Run the project's checks from `AGENTS.md` (type check, lint, unit tests) and keep the output for the axes.
- If the UX axis runs: build once, copy the output to a directory nothing else writes to, serve that copy on a free port, and pass its URL. Use the pull request's preview deployment instead when it exists and is reachable. Stop the server when the review ends.

The axes read code and the URL you give them. They never build, serve, or run e2e suites, because a second build under a running server changes what the UX axis is looking at.

## 4. Find the sources

- **Spec**: issue references in commits or the branch name (fetch the issue and its spec in `docs/specs/`), a path the owner passed, or ask. If there is none, the Spec axis reports "no spec available".
- **Standards**: `AGENTS.md` (the keel block and `## This repository`), `CODING_STANDARDS.md` or `CONTRIBUTING.md` if present, and any other file that documents how code is written here.
- **UX**: the spec's UX section, `docs/ux/` (principles, voice, accessibility, definition of done), and the URL from step 3.
- **Security**: the diff, the dependency manifests and lockfiles in it, and `.github/workflows/` if touched.

## 5. Spawn the reviewers

Issue the calls in one go, in the foreground, and wait for all of them. Each prompt carries the diff commands, the commit list, the check output from step 3, and only its own sources and brief:

**Standards.** The standards files found, plus [smells.md](smells.md) pasted in full. Brief: "Report per file or hunk (a) every place the diff breaks a documented rule, citing the file and the rule, and (b) any baseline smell, named, with the hunk quoted. Documented rules can be hard violations; smells are always judgement calls, and a documented rule overrides the baseline. Skip what tooling already enforces."

**Spec.** The issue and spec contents. Brief: "Report (a) requirements asked for that are missing or partial, (b) behaviour in the diff nobody asked for, (c) requirements that look implemented but wrongly. Quote the spec line for each. Check the acceptance criteria one by one, including the states, edge cases and accessibility criteria."

**UX.** The URL from step 3, the spec's UX section and the `docs/ux/` files, pasted. Brief: "Call the Skill tool with 'keel:ux-review' and review the states, flows and screens this diff touches, through all its lenses, on the URL given. Do not build or start a server. Check every row of the state matrix the ticket builds is reachable and matches its design source. Report findings with lens, element, state and severity."

**Security.** [security.md](security.md) pasted in full. Brief: "Review the diff against the checklist. Report each finding with the file and hunk, what an attacker could do, and severity. Say which checklist areas did not apply."

In `light`, one subagent gets every chosen brief and answers in one section per axis.

## 6. Aggregate

Present the reports under `## Standards`, `## Spec`, `## UX`, `## Security` (only the axes that ran; name the ones skipped and why), verbatim or lightly cleaned, in English. End with one line: findings per axis and the worst finding within each axis. No single winner across axes.

When the review runs inside `implement`, the implementer fixes the real findings and lists, in the pull request, any it judged not to be a defect, with why.
