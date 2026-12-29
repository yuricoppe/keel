---
name: grill
description: A relentless interview that sharpens an idea, a product or a feature, and writes the glossary, ADRs, UX foundations, ideas and open questions as it goes.
disable-model-invocation: true
---

# Grill

Adapted from mattpocock/skills `grill-with-docs` (MIT).

Call the Skill tool three times, for "keel:grilling", "keel:domain-modeling" and "keel:ux-modeling". Then run the interview they describe, in this repository, with these additions.

## Before the first round

- Read `AGENTS.md` (`## This repository`): docs language, decision mode, design source.
- Read `GLOSSARY.md`, `docs/README.md`, `docs/OPEN-QUESTIONS.md`, `docs/IDEAS.md`, and the `docs/ux/` files the topic touches. Collect every pending marker in them: on a new product, those markers are the design tree; on a feature, the ones the feature touches are.
- If `AGENTS.md` has no keel block, tell the owner to run `/keel:setup` first and stop.

## During the rounds

- **Facts are yours.** A question that needs the codebase, the design file or a doc in the repo gets looked up, not asked. A question that needs outside reading (a library's behaviour, a platform's rule, a competitor's flow) goes to the Skill tool with "keel:research", which runs in the background; only the questions that depend on its answer wait for it.
- **A question that needs something runnable** (does this state model hold up; which of these layouts) gets a prototype: call the Skill tool with "keel:prototype". The question that waits on it moves to a later round.
- **Decision mode.** In `ask` mode every product decision goes to the owner. In `assume` mode you may answer a product decision yourself when the owner is not there to ask: record it in `docs/OPEN-QUESTIONS.md` with what changes if it is wrong, and say so in the round. Irreversible steps are never assumed.
- **Write inline, once.** Each answer goes where it is used: terms to `GLOSSARY.md`, hard decisions to `docs/adr/`, UX answers to `docs/ux/` (replacing their pending markers), new ideas to `docs/IDEAS.md` with origin `dono`, each line traced `[dono: YYYY-MM-DD]`. `docs/OPEN-QUESTIONS.md` gets only what has no other home or reverses an assumption. Do not batch.
- **Defer on purpose.** A question that belongs to a later step (the stack, design-system details for the first slice) becomes a deferred marker naming the skill that settles it, `> Pendente (to-spec): ...`, and the owner hears that it was deferred and where.
- **Research that lands before the personas.** A teardown started while personas and jobs are still pending ties its opportunities to provisional names. When the personas and jobs settle, update the research doc's names in one edit and note it at its top.

## Ending

The session ends when the frontier is empty and the owner confirms the shared understanding. Then:

1. List what was written (files and sections) and the pending markers still open, if any were out of scope.
2. Commit the doc changes on a branch (`docs/<topic>`) with a message in English. Do not push or open a pull request unless the owner asks; usually the next step, `/keel:to-spec`, continues on the same branch in the same context.
3. Name the next step: `/keel:to-spec` for a feature ready to build; another `/keel:grill` round on a different area; or nothing, if the session was exploration.
