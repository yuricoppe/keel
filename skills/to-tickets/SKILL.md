---
name: to-tickets
description: Cut a spec into tracer-bullet slices and enabling tickets, each an issue with acceptance criteria and blocking edges, and add them to the roadmap.
disable-model-invocation: true
---

# To tickets

Adapted from mattpocock/skills `to-tickets` (MIT).

Break a spec into **tickets**, published to the issue tracker named in `AGENTS.md` and listed in `docs/ROADMAP.md`. Two kinds (the keel terms in the docs-conventions skill):

- **Slices**: tracer-bullet vertical slices; each lets the user do something new end to end.
- **Enabling tickets**: no user-visible outcome; they unblock slices (prefactoring, scaffold, CI, an owner step, a design ticket, infrastructure a seam needs).

Each ticket declares the tickets that **block** it.

## 1. Gather

Work from the conversation. If the owner passes a spec path or an issue, read it in full, comments included. Read `GLOSSARY.md`, the ADRs in the area and `docs/ROADMAP.md` (existing slice and preparation numbers).

Explore the code the spec touches. Look for prefactoring that makes the work easier ("make the change easy, then make the easy change"): it becomes the first enabling ticket.

## 2. Draft

**Slices:**

- Each cuts a narrow but **complete** path through every layer it needs (data, logic, interface, tests). Never a horizontal slice of one layer.
- Each is demoable on its own. Write what the user can do when it is done as "passa a conseguir", in the user's words.
- Each fits one fresh context window.
- Each that touches the interface carries **its** part of the spec's UX section: the state-matrix rows it builds, the edge cases it handles, the keyboard path and announcements it makes work.

**Enabling tickets**, from the spec:

- **Design ticket** whenever the spec's state matrix has `a desenhar` rows: one ticket that produces a design source for them, blocking every slice that builds those rows. With no Figma, its body says the owner runs `/keel:design-direction #N`; with a designer delivering in Figma or a handoff, it waits for that delivery.
- **Infrastructure** for each item under the spec's "Precisa de".
- **Owner steps** (linking a deployment, creating a secret): `ready-for-human`, with the wizard that helps, if there is one.

**Wide refactors** (one mechanical change that breaks many call sites) are sequenced as expand, migrate in batches sized by blast radius, contract. Each batch is its own ticket blocked by the expand; the contract is blocked by every batch.

### Check every acceptance criterion before the quiz

- **Against the agreed seams.** A criterion that names a test must test through a seam the spec agreed. Rewrite one that asks for a test at a seam the owner rejected.
- **Against what will exist.** A criterion must be satisfiable once this ticket's blockers are done. A criterion that needs a later ticket's feature moves to that ticket.

## 3. Quiz the owner

Present the breakdown as a numbered list. For each: kind, title, blocked by, what the user can do when it is done (slices), and the states and accessibility criteria it carries (UI slices). Ask:

- Is the granularity right (too coarse, too fine)?
- Are the blocking edges right: does each ticket depend only on what genuinely gates it?
- Should any be merged or split?

Iterate until the owner approves.

## 4. Publish

**GitHub Issues** (the default). Publish blockers first, so edges reference real numbers. A body that mentions a ticket not yet published names it by title; patch in the number once it exists.

1. A parent issue for the spec: title `Spec: <feature>`, body linking `docs/specs/<slug>.md`.
2. One issue per ticket, in English, from the template for its kind, labelled `ready-for-agent` or `ready-for-human`, plus `ux` when it touches the interface.
3. Link each to the parent and to its blockers. Both endpoints take the issue's database `id`, not its number:
   ```sh
   id() { gh api repos/<owner>/<repo>/issues/$1 --jq .id; }
   gh api -X POST repos/<owner>/<repo>/issues/<parent>/sub_issues -F sub_issue_id=$(id <child>)
   gh api -X POST repos/<owner>/<repo>/issues/<ticket>/dependencies/blocked_by -F issue_id=$(id <blocker>)
   ```
   Always also list "Blocked by" in the body, so the edges survive in any view.
4. Do not close or modify the parent beyond linking.

**Local markdown**: one file per ticket under `.scratch/<feature>/issues/NN-<slug>.md`, numbered in dependency order, same templates.

Bodies name no source-code paths and paste no code: they go stale. Links to docs are fine. A prototype snippet that encodes a decision (state machine, schema) may be inlined, trimmed, and marked as coming from the prototype.

<slice-template>

## What to build

The end-to-end behaviour this slice makes work, from the user's point of view. Not a layer-by-layer list.

Spec: `docs/specs/<slug>.md`. Design source: <Figma node, handoff path, prototype branch, or none>.

## Acceptance criteria

- [ ] <behaviour>
- [ ] States: <the state-matrix rows this slice builds, each reachable in a test>
- [ ] Edge cases: <the cases this slice handles and the expected behaviour>
- [ ] Accessibility: <keyboard path, names and announcements, contrast and targets, per the spec>
- [ ] Evidence: before/after for each state, by the evidence rule of the pr skill

## Blocked by

- #<N> <title>, or "None, can start immediately".

</slice-template>

<enabling-template>

## What this unblocks

<the slices, and why they need it>

## Done when

- [ ] <the concrete outcome>
- [ ] Evidence: <by kind: **CI**: a run triggered by the pull request itself, then a manual run after merge; **owner step**: the owner confirms on this issue; **design**: the design source linked from the spec; **scaffold or infrastructure**: the checks it adds pass>

<For a CI ticket: what runs, when, with which permissions.>
<For an owner step: "Owner step." and the wizard or the exact place in the dashboard.>

## Blocked by

- #<N> <title>, or "None, can start immediately".

</enabling-template>

## 5. Roadmap and ideas

In the same change: one row per slice in `docs/ROADMAP.md`, and one row per enabling ticket in its Preparação table (no status column in either); the spec's "Issue pai"; and the idea's state in `docs/IDEAS.md` set to the slice numbers. Commit on the docs branch, push it, and open a pull request for the docs (call the Skill tool with "keel:pr"). Tell the owner the frontier: the tickets with no open blockers, ready for `/keel:implement #N`.
