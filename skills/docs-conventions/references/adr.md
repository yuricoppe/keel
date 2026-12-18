# ADR

Adapted from mattpocock/skills `domain-modeling/ADR-FORMAT.md` (MIT).

ADRs live in `docs/adr/`, numbered `0001-<slug>.md`, `0002-<slug>.md`. Scan for the highest number and add one. The slug is in the docs language.

## When to write one

All three must hold:

1. **Hard to reverse**: changing your mind later costs real work.
2. **Surprising without context**: a future reader would ask "why on earth this way?".
3. **A real trade-off**: there were genuine alternatives and one was picked for reasons.

UX decisions qualify as often as technical ones: a navigation model, a reference product, a decision to support only pen input, a scope cut ("assets, never scenes").

## Template

```md
---
status: accepted
---

# {Short title of the decision}

{1 to 3 sentences: context, what was decided, by whom and when, and why.}

## Considered Options

- **{Option}**: {why it was rejected}.

## Consequences

- {A non-obvious downstream effect.}
```

`status` is `proposed`, `accepted` or `superseded by NNNN`. The two sections are optional: include them only when they add something.

## When a decision changes

Write a new ADR, list the old approach in its Considered Options ("we did X and dropped it because Y"), and mark the old one `superseded by NNNN` with a link. Do not edit the old ADR's reasoning.
