---
name: to-spec
description: Turn the current conversation into a spec in docs/specs, with its UX section and test seams. No interview, just synthesis of what was already discussed.
disable-model-invocation: true
---

# To spec

Adapted from mattpocock/skills `to-spec` (MIT).

Synthesize what the conversation and the repository already know into `docs/specs/<slug>.md`. Do **not** interview the owner: the grilling already happened. The one exception is step 4. Where something is missing, write it under "Notas" as an open question (ask mode) or as a recorded assumption (assume mode), never as an invented decision.

Call the Skill tool with "keel:docs-conventions" and use `references/spec.md` from it. Write in the docs language.

## Process

### 1. Gather

- The conversation so far, and any spec, issue, idea (`I-NN`), research doc or UX round the owner points to.
- `GLOSSARY.md`, the ADRs in the area, `docs/ux/` (principles, personas, jobs, the flows and screens the feature touches, `voice.md`, `accessibility.md`, `definition-of-done.md`).
- The code the feature touches, enough to know its current shape and its existing seams.
- The design source: a Figma node, a handoff folder, a prototype branch, or none.

### 2. Work out the UX section

Call the Skill tool with "keel:ux-modeling" and use its `references/states.md` and `references/craft.md`.

- **Flows**: link the flow in `docs/ux/flows.md`, or write the new state machine inline (and add it to `flows.md` in the same change).
- **State matrix**: one row per interactive element or region, with only the states its role needs, and where each state's design comes from. A state with no design source is marked `a desenhar`: that is a design task, and it must be settled before the slice that builds it.
- **Edge cases**: walk the four categories of the catalog for this feature and write the expected behaviour of each case that applies.
- **Accessibility**: the WAI-ARIA pattern for each complex widget, the keyboard path of the main task, the announcements, the non-drag alternatives.
- **Microcopy**: the actual words, following `voice.md`.
- **Interaction design**: for each element and region, priority, when it appears and the component, with the reason, from the ux-modeling skill's `references/craft.md`.

Every line rests on something (persona, job, ADR, research, round, the owner's words in this conversation). What rests on nothing goes to "Notas" as open.

### 3. Sketch the seams

Propose where the feature will be tested: existing seams first, the highest seam possible, as few as possible (ideally one), each with one line on what it catches and what it misses. UI states and keyboard paths that need an end-to-end test are named here too. Call the Skill tool with "keel:codebase-design" if the shape of an interface is itself in question.

When a seam relies on infrastructure that does not exist yet (a scheduled job, a fixture service, a deployment), list it under "Precisa de" instead of describing it as if it existed; `to-tickets` turns each one into an enabling ticket.

### 4. Settle what was deferred here

Collect every `> Pendente (to-spec): ...` marker and every `proposed` ADR the grill left for this spec. For each, propose an answer with its reason. Hard-to-reverse ones become ADRs (call the Skill tool with "keel:domain-modeling").

Put the seams and these decisions to the owner **together, in one round**: they are the only questions this skill asks. In assume mode, decide the deferred ones yourself and record them in `docs/OPEN-QUESTIONS.md`; the seams still go to the owner. Then write each answer where it belongs, traced `[dono: YYYY-MM-DD]`, replacing its marker.

### 5. Write and commit

Write `docs/specs/<slug>.md`. Update `docs/ux/flows.md` or `screens.md` if the spec added a flow or screen, and `docs/IDEAS.md` (the idea's state becomes `spec: <slug>`). Commit on the current docs branch, or on `docs/spec-<slug>` if there is none, with an English message.

Then tell the owner the next step is `/keel:to-tickets`, in this same context.
