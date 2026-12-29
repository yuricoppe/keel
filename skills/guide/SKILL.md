---
name: guide
description: Ask which keel skill or flow fits where you are now. A map of every keel skill and how they connect.
disable-model-invocation: true
---

# Guide

Adapted from mattpocock/skills `ask-matt` (MIT).

You don't remember every skill, so ask. Before saying what a skill does or recommending that a step be skipped, read that skill's SKILL.md: the summaries here are for orientation only.

A **flow** is a path through the skills. Most work travels one **main flow**; a few **on-ramps** merge onto it; a **UX loop** runs after every build the owner uses.

## Precondition

**`/keel:setup`** once per repo: agent rules, docs layout, tracker, labels, CI. Every other skill assumes it ran. If `AGENTS.md` has no keel block, start there.

## The main flow: idea → shipped

1. **`/keel:grill`** sharpens the idea by interview and writes as it goes: `GLOSSARY.md`, ADRs, the UX foundations in `docs/ux/`, `docs/IDEAS.md`, `docs/OPEN-QUESTIONS.md`. On a new product it fills the foundations from their pending markers; on a feature it works the parts the feature touches.
   - A question that needs reading (a library, a platform, a competitor) → the agent runs **`research`** in the background and the answer lands in `docs/research/`.
   - A question that needs something runnable (does this state model hold, what should this screen look like) → **`prototype`**. The winning variant or model becomes a design source.
2. **`/keel:to-spec`** turns the thread into `docs/specs/<slug>.md`, with the UX section (flows, state matrix, edge cases, accessibility pattern, microcopy, design source) and the test seams. No interview: it synthesises.
3. **`/keel:to-tickets`** cuts the spec into tracer-bullet slices and enabling tickets, each an issue with acceptance criteria and blocking edges, and adds them to `docs/ROADMAP.md`. When the spec has states with no design yet, one enabling ticket is a design ticket: with no Figma, **`/keel:design-direction #N`** settles the direction in question rounds, builds two or three high-fidelity directions on the real screen, and records the one the owner picks as the design source.
4. **`/keel:implement #N`** builds one slice: checks nobody else is on it, claims it, drives **`tdd`** at the agreed seams, uses **`design-to-code`** for interface work, runs the checks, then **`code-review`** (Standards, Spec, UX, Security: the axes the diff touches, each in a fresh context) and opens the pull request with **`pr`**. Clear the context between slices: each run needs only its issue and the spec.
5. The owner reviews and merges. Merging is never the agent's call.
6. **`/keel:release`** cuts a version: pins the candidate, smoke-tests the exact deployment, gets the owner's sign-off plus an independent verifier's, promotes without rebuilding, tags, and checks publication.

Keep steps 1 to 3 in one unbroken context so the grilling, spec and tickets build on the same thinking.

## The UX loop

After the owner uses a build (a preview or a release): **`/keel:ux-round`** takes their evidence (notes, screenshots, session recordings), runs the UX lenses on the same build, and writes `docs/ux/rounds/YYYY-MM-DD-round-N.md`. New ideas go to `docs/IDEAS.md`; the ones worth doing go back into the main flow at `/keel:to-spec` or `/keel:to-tickets`.

## Standalone, model-invoked

The agent reaches for these on its own; you can also call them directly.

- **`ux-review`**: five lenses (heuristics, accessibility WCAG 2.2 AA, states and edge cases, microcopy, craft) on a running app, a Figma frame or screenshots. Works outside a repo too (client work): the result is a doc you can export.
- **`research`**: a sourced investigation in `docs/research/`, including competitor teardowns.
- **`prototype`**: throwaway code that answers one design question.
- **`design-to-code`**: Figma, a handoff or a prototype into components and tokens.
- **`journey-review`**: a flow as an interactive map of real screenshots, with branches, errors and retries; used in UX rounds, as pull request evidence for flow changes, and as the design record when there is no design source.
- **`code-review`**: the review of any branch against a fixed point, on the axes the diff touches.
- **`wizard`**: a script that walks you through steps only a human can do (accounts, secrets, DNS, the Vercel link).

## Vocabulary underneath

- **`docs-conventions`**: every doc format and the authority order. The single source.
- **`domain-modeling`**: the project's words (`GLOSSARY.md`) and its hard decisions (ADRs).
- **`ux-modeling`**: the UX foundations, flows as state machines, the state matrix and the edge-case catalog, traceability of every design decision.
- **`codebase-design`**: deep modules, seams, adapters.
- **`grilling`**: the interview primitive: rounds, the frontier, facts are the agent's job, decisions are yours.
- **`writing-for-agents`**: how to write skills and `AGENTS.md`.

## Coming in the next wave

Not installed yet: `wayfinder` (efforts too big for one session), `implement-spec` (a whole spec in parallel), `triage` (outside issues and pull requests), `diagnose` (hard bugs), `maintain` (the `docs/MAINTENANCE.md` routines), `audit-docs`, `improve-architecture`, `retro`. Until then: hard bugs get a failing test first through `tdd`; outside issues get the `needs-triage` label and a human read.

## Phase boundaries

A **phase** is a chunk of work inside a session (the grilling, one slice, a UX round). At the boundary between two phases, pick in this order; the first yes wins. Read [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md) for the reasoning.

1. **Continue** if the next phase needs this one as a primary source and there is room left.
2. **Clear** if nothing here matters to what comes next.
3. **Hand off** (a written summary) only when moving to another tool, directory or person.
4. **Subagent** if the next task can run without you (a review, a research question).
5. **Compact** otherwise, with an instruction saying what the next phase needs.
