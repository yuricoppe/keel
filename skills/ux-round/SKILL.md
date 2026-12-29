---
name: ux-round
description: Run a UX round after the owner used a build: their evidence plus the UX lenses on the same build, written as a dated round, with new ideas and decisions recorded.
disable-model-invocation: true
---

# UX round

The loop that keeps the product honest after it meets its owner: the owner uses a build, says what bothered them, the analysis looks at the same build through the UX lenses, and the design changes, or deliberately does not, with the reason written down.

Call the Skill tool with "keel:docs-conventions" and use `references/ux-round.md` from it. Write the round in the docs language.

## 1. Pin the build and gather the evidence

- **The build**: a preview URL, a release version or a commit. Record it exactly; the round is about that build and no other.
- **The owner's evidence**: notes in the conversation, screenshots, screen recordings, session logs. If the project records test sessions in the repo (for example `tests/sessions/<date-time>/` with a log and marked screenshots), read them in time order. Ask for anything referenced but not provided.
- **The journey**: for a flow with two or more states, build its journey first (call the Skill tool with "keel:journey-review") so the owner and the analysis look at the whole flow on the same build.
- **The area**: which screens, flows or modes this round covers. Read the previous round for this area, the `docs/ux/` files it touches, and the specs of what was built.

## 2. The owner's points

For each point the owner raised, in their terms:

1. Reproduce it on the pinned build.
2. Find the **cause**: read the code and the design source. A cause is investigated, not guessed; if you cannot find it, write what you checked.
3. Propose **what changes**, resting on a principle, persona, job, reference or heuristic. When a point contradicts an earlier decision (an ADR, an earlier round, `OPEN-QUESTIONS.md`), say which, and that it is the owner's call to reverse it.

## 3. The analysis

Call the Skill tool with "keel:ux-review" on the same build, scoped to this round's area, through all its lenses. Keep only findings the owner did not already raise; they go to "O que a análise encontrou além disso" with their lens and severity.

## 4. References

Where a reference product or research bears on the area (`docs/research/`, the products named in `docs/ux/principles.md` or the ADRs), say what it does, with the source. If a reference cannot be read directly, say so and say what was used instead. Copy no text, assets or code from another product; describe behaviour in your own words.

## 5. Settle it with the owner

Present the round as a draft: the owner's points with cause and proposed change, the analysis findings, and what you propose to leave unchanged and why. Ask the owner to decide the open ones (in ask mode); in assume mode, decide, and record each as an assumption with what changes if it is wrong.

## 6. Write it down

- `docs/ux/rounds/YYYY-MM-DD-round-N.md` with the final table.
- Owner decisions to `docs/OPEN-QUESTIONS.md` (decided by the owner, with the date and a link to the round).
- New ideas to `docs/IDEAS.md` with origin `rodada N`.
- Changes to the foundations (`flows.md`, `screens.md`, `voice.md` ...) in the same change, each pointing back to the round.
- A hard-to-reverse decision becomes an ADR (call the Skill tool with "keel:domain-modeling").

Commit on a `docs/ux-round-N` branch and open a pull request (call the Skill tool with "keel:pr"). Then name the next step: the changes that are small and clear go to `/keel:to-tickets`; anything that needs design or a new flow goes to `/keel:grill` or `/keel:to-spec`.
