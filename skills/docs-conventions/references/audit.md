# docs/audits/YYYY-MM-DD-<slug>.md

An audit is a dated snapshot of where sources that should agree do not. **It never fixes anything**: the fix goes to the source that must yield, and only the finding's status changes here.

## Template

Headings in pt-BR; write them in the docs language.

```md
# Auditoria: {subject} (YYYY-MM-DD)

| Campo | Valor |
| --- | --- |
| Autor | {who ran it} |
| Escopo | {what was compared} |
| Commit auditado | {full SHA} |
| Status | aberta |
| Reavaliar | {when} |

> Limitação: {what was not checked, and why}. Omit only if everything in scope was checked.

## Achados

### D-01 - {short title} ({high | medium | low})

- **Onde:** {file and line or symbol, Figma node, issue}
- **O que diverge:** {one or two sentences, no adjectives}
- **Quem cede:** {which side yields, from the authority order in docs/README.md; if the order does not settle it, the options}
- **Status:** aberto

## Fora de escopo

- {What was not audited.}

## Histórico

- YYYY-MM-DD: aberta com {n} achados.
```

## Rules

- Finding IDs are unique across all audits of the repo: scan `docs/audits/` for the highest.
- Every finding points at a locatable place. A suspicion without evidence becomes a question to the owner, not a finding.
- `docs/audits/README.md` keeps one line per audit: date, subject, open findings count.
