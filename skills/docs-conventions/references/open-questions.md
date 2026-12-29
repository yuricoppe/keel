# docs/OPEN-QUESTIONS.md

Separates what the owner decided from what was assumed on the owner's behalf, so each assumption can be undone knowing what it drags along.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Decisões e suposições

Modo de decisão: {perguntar | assumir com registro}, definido pelo dono em YYYY-MM-DD (ver `AGENTS.md`).

## Decididas pelo dono

- **{Decision}** (YYYY-MM-DD): {what was decided, one or two lines}. {Link to ADR, round or spec.}

## Assumidas em nome do dono

1. **{Assumption.}** (YYYY-MM-DD)
   Se estiver errada: {what changes, which slices or files it drags}.

## Em aberto

- {Question waiting for the owner, and what is blocked by it.}
```

## Rules

- **"Decididas pelo dono" holds only what has no other home**: a decision that is not written into the glossary, a UX file, an ADR or a spec, or one that reverses an assumption. A decision written elsewhere carries its own `[dono: YYYY-MM-DD]` trace there and gets no entry here.

- In **ask** mode, the "Assumidas" section only receives assumptions the owner explicitly let stand ("assume and move on" for that question).
- In **assume** mode, the agent decides open questions, records them under "Assumidas" with the "Se estiver errada" line, and carries on. Irreversible steps (merge, release, publishing, secrets, deleting data, spending money) are never assumed: they stay under "Em aberto" until the owner answers.
- When the owner confirms or reverses an assumption, move it to "Decididas pelo dono", keep its number in a note ("antes suposição 4"), and fix whatever it dragged.
- Assumption numbers are never reused.
