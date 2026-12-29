# docs/ROADMAP.md

The order of the work. Each slice is a tracer bullet: a narrow but complete path through every layer that lets the user do something new, end to end.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Roadmap

Cada slice deixa {the primary persona} fazer algo novo de ponta a ponta. Os termos em maiúscula estão em [GLOSSARY.md](../GLOSSARY.md); as decisões que moldam a ordem estão em [docs/adr/](./adr/).

Toda slice termina com: {the project's definition of done: checks green, UX definition of done met, preview reviewed}.

## Ordem de trabalho

{Phases or ordering principles, each with what it rests on.}

| # | Slice | {Persona} passa a conseguir | Depende de | Issue |
| --- | --- | --- | --- | --- |
| 1 | {name} | {outcome in the user's words} | — | #12 |
| 2 | {name} | {outcome} | 1 | #13 |

## Preparação

Enabling tickets: no visible outcome for {persona}, they unblock slices.

| # | Ticket | Destrava | Quem | Issue |
| --- | --- | --- | --- | --- |
| P1 | {scaffold, CI, owner step, design ticket, infrastructure} | {slice numbers} | {agente / dono} | #10 |

## Fora de escopo

- {What the product will not do, with the ADR or decision behind it.}
```

## Rules

- **No status column, no checkboxes.** Whether a slice is open or done is in its issue. A reader who wants status follows the link.
- "Passa a conseguir" is written as something the user can now do, never as a layer ("API de upload"). Work with no user-visible outcome goes in the Preparação table, numbered `P1`, `P2`.
- "Depende de" lists slice numbers that genuinely gate this one.
- A slice is added here by `to-tickets` at the same time its issue is created, so the two never drift.
- Reordering is allowed; renumbering is not. A dropped slice stays with its row struck through and a reason.
