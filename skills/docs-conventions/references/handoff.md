# docs/ux/handoffs/YYYY-MM-DD-<slug>/

A handoff is a design package that did not come from Figma, or a frozen copy of one that did: screens exported from a design tool, an HTML prototype, data files describing layout, motion or slots. It is a **primary source**: it is kept as delivered and never edited to match the code.

## Layout

```
docs/ux/handoffs/2026-11-19-shell/
├── README.md        ← required
├── images/          ← one image per screen or state, named "<section>.<nn> <Area> - <what it shows>.png"
├── screens/         ← HTML or other source per screen, same numbering
├── prototype/       ← an interactive prototype, if any
└── data/            ← machine-readable specs: layout.json, motion.json, tokens.json ...
```

Only `README.md` is required; keep whichever folders the package has.

## README.md

```md
# Handoff: {what it covers} (YYYY-MM-DD)

Origem: {tool or person, and how it was exported}. Substitui: {earlier handoff, if any}.

## O que está aqui

| Seção | Telas | Arquivos |
| --- | --- | --- |

## Decisões que este handoff fecha

- {decision} [persona/job/ADR/round]

## O que ficou de fora ou em aberto

- {item}
```

Headings in pt-BR; write them in the docs language. File names inside the package keep whatever names the export produced; do not rename delivered files.

Specs and `docs/ux/screens.md` link to the handoff file that is the design source for each screen.
