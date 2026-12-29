# docs/specs/<slug>.md

Adapted from the spec template in mattpocock/skills `to-spec` (MIT), with a UX section added.

One feature per spec. The spec says **what** and **why**; it never carries status (that lives in the issues) and never names source-code paths or pastes code, which go stale. Links to docs are fine. Exception: a prototype snippet that encodes a decision more precisely than prose (a state machine, a reducer, a schema) may be inlined, trimmed to the decision, and marked as coming from the prototype.

## Template

Headings in pt-BR; write them in the docs language.

```md
# {Feature}

Spec escrita em YYYY-MM-DD. Issue pai: #{N} (preenchido por to-tickets). Origem: {grill session, idea I-NN, round N, research doc}.

## Problema

{The problem from the user's point of view.}

## Solução

{The solution from the user's point of view.}

## Histórias de usuário

1. Como {persona}, quero {capability}, para {benefit}. [job: Jn]

{A long, numbered list covering every aspect of the feature, including the unhappy paths: what the user can do when it fails, is empty, is slow, is offline.}

## UX

**Origem do design:** {Figma: <node links> | handoff: docs/ux/handoffs/... | protótipo: branch prototype/<name> | nenhuma}

**Fluxos:** {link to the flow in docs/ux/flows.md, or the state machine inline if the flow is new: states, events, transitions, what each state shows}

**Matriz de estados:** one row per interactive element or screen region:

| Elemento | Estados necessários | Fonte |
| --- | --- | --- |
| {element} | {default, hover, focus, pressed, disabled, loading, error, success, empty, as relevant to its role} | {Figma node, handoff file, prototype variant, or "a desenhar"} |

**Casos de borda:** {from the edge-case catalog: long text, empty data, partial data, double submit, invalid input, offline, timeout, expired session, concurrent change, limits. Each with the expected behaviour.}

**Acessibilidade:** {the WAI-ARIA pattern for each complex widget; the keyboard path for the main task; what a screen reader announces at each state change; non-drag alternative for any drag; target size; anything beyond the project bar in docs/ux/accessibility.md}

**Microcopy:** {buttons, errors, empty states, confirmations, written to docs/ux/voice.md}

**Design de interação:** one row per element or region, decided with the ux-modeling skill's `references/craft.md`:

| Elemento | Prioridade | Quando aparece | Componente | Por quê |
| --- | --- | --- | --- | --- |
| {element} | {principal / secundário / sob demanda} | {sempre / sob condição: <condição> / quando pedido: <gatilho>} | {the component, from the craft table} | {what it rests on: persona, job, principle, craft section} |

An icon-only control is named here with its tooltip text.

## Decisões de implementação

- {Modules built or changed, their interfaces, schema changes, API contracts, architectural decisions, specific interactions. No file paths.}

## Seams e testes

- **Seams:** {the public interfaces tests will go through, each with one line on what it catches and what it misses. Prefer existing seams; the highest seam possible; ideally one.}
- **Precisa de:** {infrastructure a seam relies on that does not exist yet (a scheduled job, a fixture service); each becomes an enabling ticket in to-tickets}
- **O que torna um teste bom aqui:** {behaviour through the seam, not implementation}
- **Testes de UI:** {the states and keyboard paths that get an end-to-end test}
- **Referências:** {similar tests that already exist}

## Fora de escopo

- {What this spec deliberately does not cover.}

## Notas

{Anything else. Assumptions taken on the owner's behalf link to docs/OPEN-QUESTIONS.md.}
```
