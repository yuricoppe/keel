---
name: implement
description: Build one ticket end to end: check and claim it, test-first at the agreed seams, interface from the design source, checks, four-axis review, pull request.
disable-model-invocation: true
---

# Implement

Adapted from mattpocock/skills `implement` (MIT).

Build the work one ticket describes. The owner passes an issue (`#12`) or a local ticket path. If the reference is ambiguous, ask.

## 1. Read

- The issue in full, comments included, and its spec (`docs/specs/<slug>.md`). State the issue's title before starting.
- `AGENTS.md`: the rules, the commands, the decision mode, the design source.
- `GLOSSARY.md`, the ADRs in the area, and the `docs/ux/` files the ticket touches.
- The blockers: if any blocking issue is still open, say so and stop.

## 2. Check and claim

- Search open and closed pull requests for `#N` and for the files and functions the ticket touches, and recent commits on the default branch in those files. If the work is done or in progress elsewhere, say so and stop.
- If someone else claimed the issue less than 24 hours ago, or has an open pull request on it, stop and tell the owner.
- Claim it with a comment on the issue: `Working on this.`
- Create a branch from the up-to-date default branch: `<feat|fix|chore>/<N>-<slug>`.

## 3. Build

- Call the Skill tool with "keel:tdd" and work red-green at the **seams the spec agreed**, one vertical slice at a time. No test at an unagreed seam.
- For interface work, call the Skill tool with "keel:design-to-code": it builds from the design source (Figma, handoff, prototype or the spec alone) using the project's components and tokens, every state in the ticket's acceptance criteria, and the accessibility pattern the spec names.
- Run the type check and single test files often; the full suite and the e2e suite once at the end. Use the commands in `AGENTS.md`.
- When a product decision comes up that the spec does not settle: in ask mode, ask the owner; in assume mode, decide, record it in `docs/OPEN-QUESTIONS.md` with what changes if it is wrong, and mention it in the pull request.
- If two different fixes for the same failing check have not worked, stop: commit what you have, open the pull request as a draft saying what fails and what you tried, and tell the owner.

## 4. Review

Commit with English messages. Then call the Skill tool with "keel:code-review", with the default branch's merge-base as the fixed point and the issue as the spec source. Fix every real finding, commit the fixes on top, and note in the pull request any finding you judged not to be a defect, with why.

## 5. Open the pull request

- Re-check for duplicate pull requests on `#N` right before opening.
- Call the Skill tool with "keel:pr" for the body. Interface changes need before and after evidence from the preview deployment of this branch.
- Open it ready for review if every check you could run passed; as a draft otherwise. Say in the body what ran and what did not.
- Never merge. Tell the owner the pull request is ready, and which tickets it unblocks.
