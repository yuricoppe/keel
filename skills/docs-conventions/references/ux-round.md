# docs/ux/rounds/YYYY-MM-DD-round-N.md

A UX round records one pass of: the owner used a build, the analysis looked at the same build, and the design changed (or deliberately did not). Rounds are numbered across the project; scan the folder for the highest N.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Rodada de UX {N}: {area} (YYYY-MM-DD)

Build analisada: {commit SHA, preview URL or version}. Evidência: {paths under tests/sessions/, screenshots, notes, recordings}. Rodada anterior: [{N-1}](./{file}).

## Referências

{What the reference products or research say about this area, each with its source. If a reference could not be read, say so and say what was used instead (for example, the owner's screenshots).}

## O que o dono apontou

| # | Problema | Causa | O que muda |
| --- | --- | --- | --- |
| A1 | {what the owner saw, in their terms} | {the cause, found in the code or design} | {the change, or "nada" with the reason in the last section} |

## O que a análise encontrou além disso

| # | Achado | Lente | Severidade | O que muda |
| --- | --- | --- | --- | --- |
| R1 | {specific element and state} | {heurística N / WCAG x.y.z / estado / microcopy} | {high, medium, low} | {change} |

## O que não mudou, e por quê

- {Point raised or found that was kept as is, with the reason and what it rests on.}

## Decisões e próximos passos

- Decidido pelo dono: {decision} (also recorded in `docs/OPEN-QUESTIONS.md`).
- Ideias novas: {I-NN, ...} (recorded in `docs/IDEAS.md` with origin "round N").
- Slices sugeridas: {short list; they become issues through to-tickets}.
```

## Rules

- The owner's points come first and are never rephrased into something else: keep their meaning, translate only if needed.
- Every analysis finding points at a specific element in a specific state, and names its lens.
- "Causa" is investigated, not guessed: read the code or the design before filling it. If the cause is not found, write `não encontrada` and what was checked.
- Previous rounds are not edited. A point that reverses an earlier decision says so and links the earlier round.
