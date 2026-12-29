# docs/IDEAS.md

Every idea raised for the project, with where it came from and what became of it. An idea enters here before it becomes a slice. This file records; the plans and research explain.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Ideias

Toda ideia fica aqui com a origem e o estado. Uma ideia nova entra aqui antes de virar slice.

Origens: **dono** (pedido do dono), **rodada N** ([link](./ux/rounds/...)), **pesquisa** ([link](./research/...)), **spec** ([link](./specs/...)), **contribuição** (issue #N de fora).

## {Area}

| # | Ideia | Origem | Estado |
| --- | --- | --- | --- |
| I-01 | {the idea in one line} | dono | slice 3 (#14) |
| I-02 | {idea} | rodada 2 | anotada |
| I-03 | {idea} | pesquisa | descartada: {reason} |
```

## Rules

- IDs are `I-NN`, never reused, numbered across the whole file (not per area).
- **Estado** is one of: `anotada` (kept, nothing decided), `anotada (depende de I-NN)`, `decidida: {link}` (already decided in a doc, no slice yet), `spec: {slug}` (in a spec, not yet cut), `slice N (#issue)`, `descartada: {reason}`.
- When an idea is executed or dropped, update its state in the same change that does it.
- Duplicate ideas are merged into the older ID; the newer row is removed and its origin added to the older one.
