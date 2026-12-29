# docs/ux/ foundations

Twelve files that hold what the product is for and how it should behave for people. `setup` creates all of them with their headings; `grill` (through `ux-modeling`) fills them. Every file always exists: an unknown section carries a **pending marker** instead of being left out.

## Pending marker

```md
> Pendente: {the question whose answer fills this section}
```

One marker per unanswered section, written in the docs language. `ux-modeling` treats every marker as an open branch of the design tree. Replacing a marker with content is how a section gets written; a marker leaves only by being replaced.

- **Deferred marker.** A section deliberately left for a later skill names it: `> Pendente (to-spec): {question}`. That skill settles it (see `to-spec`), and nothing earlier asks it again.
- **Open-ended marker** ("quais outros princípios?"). Once the section has content, the marker becomes a narrower question, or closes when the owner says the list is complete for now.

## Traceability

Every decision in these files names what it rests on, in the bracket forms of the docs-conventions skill's Traceability rule, `[dono: YYYY-MM-DD]` included.

## The weight decides the files

A `light` project keeps 5 of the files below and folds three others into them as sections (see Project weight in the docs-conventions skill): jobs go into `personas.md`, the screen table into `flows.md`, the definition of done into `accessibility.md`. `standard` and `full` projects keep all 12.

## The files

Headings below are in pt-BR; write them in the docs language.

### `principles.md`: Princípios

3 to 7 principles that settle trade-offs ("a caneta nunca sai do Canvas"; "a taxa aparece antes do botão de pagar"). Each: the principle, one line of why, one example of a decision it settled.

### `personas.md`: Personas

Per persona: name, context, goals, frustrations, how they use the product today, accessibility needs that change the design (keyboard only, screen reader, low vision, motor), and **status**: `hipótese` or `validada` with the research that validated it.

### `jobs.md`: Jobs to be done

Numbered `J1`, `J2`. Each: "Quando {situation}, quero {motivation}, para {outcome}", the persona, how it is done today, and the success measure.

### `journeys.md`: Jornadas

Per job, the end-to-end journey: stages, what the person does, thinks and feels at each, the touchpoints, and the pain points. Mark which stages the product covers.

### `information-architecture.md`: Arquitetura de informação

Navigation model, top-level sections, the object model the user sees (using glossary names), what lives where and what is reachable from where.

### `flows.md`: Fluxos críticos

One section per critical flow, written as a **state machine**, never as a list of screens:

```md
## F1 - {Flow name} [job: J2]

Estados: Vazio, Carregando, Pronto, Enviando, Sucesso, Erro, Offline

| De | Evento | Para | O que a tela mostra |
| --- | --- | --- | --- |
| Vazio | escolhe arquivo | Carregando | barra de progresso, botão cancelar |
| Carregando | falha de rede | Offline | aviso, dado preservado, tentar de novo |
| ... | ... | ... | ... |

Casos de borda considerados: {list, from the edge-case catalog in ux-modeling}
```

The unhappy states (empty, loading, partial, error, offline, expired session, limit reached, concurrent change) are part of the flow, not an appendix.

A flow that starts from or returns to another flow's state names it as `F1:Pronto` in the De or Para column, and says so in a line under the heading: `Entra por F1:Pronto; sai para F1:Pronto.`

### `screens.md`: Inventário de telas

Table: screen, purpose, flows that use it, states it must show, design source (Figma node link, handoff path, prototype branch, or `nenhuma`).

### `design-system.md`: Fundamentos do design system

Where the design system lives (Figma library link, or code only), token collections and how they reach the code (the generated file and the command that regenerates it), component inventory with the code component each maps to, and the rules (spacing scale, type scale, colour roles, motion). Contrast pairs that are allowed for text.

### `voice.md`: Voz e microcopy

Tone, vocabulary (link to the glossary), how to write buttons, errors, empty states and confirmations, with before/after examples. Errors say what happened and what to do next.

### `accessibility.md`: Acessibilidade

The bar (WCAG 2.2 AA by default), the assistive technologies and input methods the product supports, the standard interaction pattern chosen for each complex widget (WAI-ARIA Authoring Practices), and for each core task how a keyboard user, a screen-reader user and a magnifier user complete it.

### `validation.md`: Pesquisa e validação

What is validated and what is still hypothesis, the research plan (interviews, tests), and a log of each study with date, method, participants and findings linked to the docs they changed.

### `definition-of-done.md`: Definição de pronto de UX

The checklist a UI change passes before it is done: every state in the flow drawn and built, copy follows `voice.md`, keyboard path works, screen-reader names and announcements, contrast and target size, reduced motion, text at 200%, empty and error states reachable in a test, evidence in the PR.

## README

`docs/ux/README.md` lists the twelve files with one line each and the date each was last revised.
