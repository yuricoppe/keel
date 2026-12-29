---
name: to-tickets
description: Cut a spec into tracer-bullet slices, each an issue with acceptance criteria and blocking edges, and add them to the roadmap.
disable-model-invocation: true
---

# To tickets

Adapted from mattpocock/skills `to-tickets` (MIT).

Break a spec into **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it, published to the issue tracker named in `AGENTS.md`, and listed in `docs/ROADMAP.md`.

## 1. Gather

Work from the conversation. If the owner passes a spec path or an issue, read it in full, comments included. Read `GLOSSARY.md`, the ADRs in the area and `docs/ROADMAP.md` (existing slice numbers and dependencies).

Explore the code the spec touches. Look for prefactoring that makes the work easier ("make the change easy, then make the easy change"): it becomes the first ticket.

## 2. Draft vertical slices

- Each slice cuts a narrow but **complete** path through every layer it needs (data, logic, interface, tests). Never a horizontal slice of one layer.
- Each slice is demoable on its own: when it is done, the user can do something they could not do before. Write that as "passa a conseguir", in the user's words.
- Each slice fits one fresh context window.
- Each slice that touches the interface carries **its** part of the spec's UX section: the rows of the state matrix it builds, the edge cases it handles, the keyboard path and announcements it makes work. A state marked `a desenhar` in the spec blocks the slice until it has a design source.
- Prefactoring comes first.

**Wide refactors** (one mechanical change that breaks many call sites at once) are the exception: sequence them as expand, migrate in batches sized by blast radius, contract. Each batch is its own ticket blocked by the expand; the contract is blocked by every batch.

## 3. Quiz the owner

Present the breakdown as a numbered list. For each: title, blocked by, what the user can do when it is done, and (for UI slices) the states and accessibility criteria it carries. Ask:

- Is the granularity right (too coarse, too fine)?
- Are the blocking edges right: does each ticket depend only on what genuinely gates it?
- Should any be merged or split?

Iterate until the owner approves.

## 4. Publish

**GitHub Issues** (the default): publish blockers first, so edges can reference real numbers.

1. A parent issue for the spec: title `Spec: <feature>`, body linking `docs/specs/<slug>.md`.
2. One issue per slice, in English, from the template below, labelled `ready-for-agent` (or `ready-for-human` when the owner said a person must do it) and `ux` when it touches the interface. Make each a sub-issue of the parent and add its blocking relationships where the repository supports them (`gh` or the API); always also list "Blocked by" in the body, so the edges survive in any view.
3. Do not close or modify the parent beyond linking.

**Local markdown**: one file per ticket under `.scratch/<feature>/issues/NN-<slug>.md`, numbered in dependency order, same template.

<issue-template>

## What to build

The end-to-end behaviour this slice makes work, from the user's point of view. Not a layer-by-layer list.

Spec: `docs/specs/<slug>.md`. Design source: <Figma node, handoff path, prototype branch, or none>.

## Acceptance criteria

- [ ] <behaviour>
- [ ] States: <the state-matrix rows this slice builds, each reachable in a test>
- [ ] Edge cases: <the cases this slice handles and the expected behaviour>
- [ ] Accessibility: <keyboard path, names and announcements, contrast and targets, per the spec>
- [ ] Evidence: before/after from the preview deployment in the pull request

## Blocked by

- #<N> <title>, or "None, can start immediately".

</issue-template>

Avoid file paths and code snippets: they go stale. A prototype snippet that encodes a decision (state machine, schema) may be inlined, trimmed, and marked as coming from the prototype.

## 5. Roadmap and ideas

In the same change, add one row per slice to `docs/ROADMAP.md` (number, slice, "passa a conseguir", depends on, issue link; no status column), update the spec's "Issue pai", and set the idea's state in `docs/IDEAS.md` to the slice numbers. Commit on the docs branch, push it, and open a pull request for the docs (call the Skill tool with "keel:pr"). Tell the owner the frontier: the tickets with no open blockers, ready for `/keel:implement #N`.
