---
name: ux-review
description: Review an interface through five lenses, usability heuristics, accessibility against WCAG 2.2 AA, states and edge cases, microcopy, and craft (hierarchy, what to hide, when things appear, component fit, density, identity), on a running app, a Figma frame or screenshots, with exact contrast and target-size maths. Use for a UX review, usability or heuristic audit, accessibility or WCAG check, contrast check, "what's missing on this screen", empty or error states review, microcopy or visual design critique, or when another skill needs the UX axis of a review.
---

# UX review

One review, five lenses, each with its own reference: one pass, one finding list, no duplicated rules. Four lenses check that the interface is correct; the fifth, craft, checks that it is considered.

## 1. Scope

- **What**: the screens, states and flows under review. Inside a keel repo, take them from the spec's state matrix or `docs/ux/flows.md`; otherwise ask. For a flow, confirm the order the user meets the screens before reviewing: consistency and continuity problems only show in order.
- **Source of truth for "should"**: inside a repo, `docs/ux/` (principles, personas, voice, accessibility, definition of done) and the spec. Outside one, ask for the product's context in a few lines (who it is for, what the task is) rather than reviewing against an imagined product.
- **Input**: prefer the running app; then Figma; then screenshots. Say which you used.

## 2. Collect evidence

**Running app** (a preview deployment or a local build). For each state, run [scripts/inspect.cjs](scripts/inspect.cjs) with a `--setup` module that drives the page into that state (fill a form, route a request to fail, go offline with `page.context().setOffline(true)`). It writes the screenshot, the accessibility tree, the keyboard walk, the axe results and the small targets per viewport. Read its header for installation; `--browser` uses an installed Chrome. A protected deployment is reached with `--header` (a protection-bypass header from the environment) or `--storage-state` (a saved session), never with the secret written in a file the repo tracks. Also capture with `--reduced-motion`, and at 320 px wide for reflow, when the scope includes layout.

**Figma.** Load Figma's design-to-code skill first (call the Skill tool with "figma-design-to-code" under the prefix the Figma plugin or server installed). Then read only: `get_screenshot` per state, `get_design_context` and `get_metadata` (structure, layer order as a proxy for reading order, sizes of clickable areas, not of the glyph inside), `get_variable_defs` (exact colours). Never write to the file, not even an annotation, unless the owner asks for that change explicitly.

**Screenshots.** Visual only. Colour values sampled from an image are estimates: say so on every contrast finding that uses one.

## 3. Apply the lenses

Sweep each lens over the whole scope before moving to the next. Read each lens's reference as you reach it.

1. **Heuristics**: [references/heuristics.md](references/heuristics.md).
2. **Accessibility**: [references/wcag.md](references/wcag.md). Contrast and target size are computed, never eyeballed: `python3 scripts/wcag.py contrast <fg> <bg> [--kind large|ui]`, `wcag.py target <w> <h>`, and `wcag.py suggest <fg> <bg>` for the nearest passing colour to propose as the fix.
3. **States and edge cases**: call the Skill tool with "keel:ux-modeling" and use its `references/states.md`. Check each element against the states its role needs, and each flow against the four edge-case categories. In a repo, compare with the spec's state matrix: a listed state that is missing or unreachable is a finding.
4. **Microcopy**: [references/copy.md](references/copy.md), against `docs/ux/voice.md` and `GLOSSARY.md`.
5. **Craft**: the ux-modeling skill's `references/craft.md` (already loaded for lens 3). Judge hierarchy, what is hidden, when things appear, component fit, density and identity, against the spec's interaction design table when there is one. Name the smell, the section it comes from, and the better choice, with what it rests on (a persona, a principle). Craft findings are as concrete as the others: the element, its state, the viewport.

Quality over volume, and completeness over brevity: record every real finding, never a generic one. Every finding points at a specific element in a specific state. A lens with nothing to report says so in one line (a mature design is where the second-order gaps hide, so look harder before concluding that).

## 4. Write the findings

Each finding:

- **ID** `U-01`, `U-02`... (unique within the report)
- **Lens** and what it rests on: `heuristic 5`, `WCAG 2.4.11`, `state matrix: Pay button, loading`, `voice.md`
- **Where**: screen, element, state, viewport
- **Problem**, from the user's point of view: what the person sees or cannot do
- **Severity**: high, medium or low, on the scale in the docs-conventions skill; with the assumption it rests on, if any
- **Fix**: what to change in the design first (what to draw), then the implementation note if it helps. Concrete: values, tokens, positions, copy. For contrast, the suggested colour and its ratio.

Then: **What works** (one to three points), and **Not checked** (what the input did not allow: a real screen reader, a state the setup could not reach, a viewport). Order findings by severity, high first.

## 5. Deliver, by context

- **Inside `code-review`**: return the findings as the UX axis report, in English.
- **Inside `ux-round`**: return them to the round; it writes them into its table.
- **Inside `release`**: return them to the release record; each medium or low finding also becomes an issue.
- **In a repo, on its own**: write `docs/audits/YYYY-MM-DD-ux-<slug>.md` in the docs language, using the audit header from the docs-conventions skill (`references/audit.md`) and the finding format above, and tell the owner the high findings in the reply.
- **Outside a repo** (client work on Figma or screenshots): deliver a document the owner can edit and export to Word or PDF, in the language of the conversation: a summary (what was reviewed, the verdict in two or three sentences), findings by severity, what works, not checked, method. If the session offers a docs artifact, use it; otherwise write a Markdown file and send it.
- **Annotations in Figma** only when the owner asks, for that file, after showing what will be added.
