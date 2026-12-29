---
name: ux-modeling
description: Build and sharpen a product's UX model in docs/ux: personas, jobs, journeys, flows as state machines, screens, states and edge cases, with every design decision traced to what it rests on. Use when designing or changing how a product behaves for people, when filling or editing docs/ux, when a flow or screen needs its states worked out, or when another skill needs the state matrix, the edge-case catalog or the craft reference.
---

# UX modeling

The UX counterpart of `domain-modeling`. Where that one keeps the project's **words** honest, this one keeps its **behaviour for people** honest: who it is for, what they are trying to get done, what every screen does in every state, and why.

Call the Skill tool with "keel:docs-conventions" for the formats (`references/ux-foundations.md` is the only source for the twelve files). Write in the docs language.

## The pending markers are the frontier

`setup` creates every foundation file with a pending marker (`> Pendente: ...`) in each unknown section. Treat each marker as an open branch of the design tree. When grilling, the markers whose prerequisites are settled (personas before jobs, jobs before journeys, journeys before flows) are the questions to ask now. Replace a marker with content the moment its answer is settled; never delete a marker without content.

## During the session

### Trace every decision

Every design or copy decision names what it rests on: a persona, a job, an ADR, a research doc, a UX round. When the owner states a decision that rests on nothing, ask what it rests on. If the answer is "nothing yet", record it as an assumption in `docs/OPEN-QUESTIONS.md` (in assume mode) or put it to the owner (in ask mode).

### Challenge against the foundations

When a proposal conflicts with what `docs/ux/` already says, say so at once: "principles.md says the fee shows before the pay button, but this flow shows it on the receipt. Which wins?"

### Personas are hypotheses until validated

A persona or job with no research behind it is marked `hipótese`. Decisions that rest only on a hypothesis are flagged as such; they are the first candidates for validation in `validation.md`.

### Write flows as state machines

A flow is states, events and transitions, with what the screen shows in each state. Never a list of screens. Before a flow is done, walk it through the edge-case catalog in [references/states.md](references/states.md): the unhappy states (empty, loading, partial, error, offline, expired session, limit, concurrent change) are part of the flow, not an appendix.

### Build the state matrix

For each interactive element, decide which states its **role** needs, using the archetype table in [references/states.md](references/states.md). Do not list every universal state for every element: a static badge needs none, a submit button needs loading and disabled. The matrix goes into the spec's UX section and drives both design and tests.

### Decide what shows, when, and as what

For each element and region, decide its priority (principal, secondary, on demand), when it appears (always, on a condition, on request) and the component, using [references/craft.md](references/craft.md). Write the choice and its reason in the spec's interaction design table. "It is on the screen because it exists" is not a reason: every always-visible element earns its place against the view's one job.

### Accessibility is designed, not checked later

For each complex widget, name the standard pattern (menu, tabs, dialog, listbox, grid, slider, tree, canvas) and follow its keyboard model and roles from the WAI-ARIA Authoring Practices. For each core task, write how a keyboard user, a screen-reader user and a magnifier user complete it, in `accessibility.md`. A task one of them cannot complete is a high-severity gap.

### Use concrete scenarios

Stress-test with specific people in specific situations: "Marina uploads a 2 GB WAV on a train and the connection drops at 80%. What does she see, and what is kept?"

### Update docs/ux inline

When a section is settled, write it there and then, in the right file. Do not batch. When a decision is hard to reverse, surprising and a real trade-off, call the Skill tool with "keel:domain-modeling" to record it as an ADR.
