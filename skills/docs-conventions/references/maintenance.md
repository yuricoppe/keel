# docs/MAINTENANCE.md

The upkeep the project needs on a schedule, so that each round of it costs hours, not weeks.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Manutenção

{One paragraph: the main maintenance risk for this project.}

## Rotinas

| Rotina | Cadência | Como | Última vez |
| --- | --- | --- | --- |
| Dependências | {semanal via Dependabot} | {one PR per update; a major version is its own PR with the changelog read} | {date or PR} |
| Dados externos | {mensal} | {e.g. platform fees: re-read each source, update the data file, link the research doc} | |
| Upstream | {a cada release} | {merge procedure, divergence register} | |

## Dados externos

| Dado | Arquivo | Fonte | Lido em |
| --- | --- | --- | --- |

## Divergências de upstream

{Only for forks: every line changed in an upstream file, with the reason. Empty otherwise.}
```

## Rules

- "Última vez" is the only live field allowed outside the issue tracker, because the routine itself has no issue. Update it in the PR that performs the routine.
- External data that the product shows to users (prices, fees, limits) always has a source and a read date, and is re-read on its cadence.
