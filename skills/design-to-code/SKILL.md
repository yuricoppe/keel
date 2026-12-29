---
name: design-to-code
description: Build interface code from its design source, which can be a Figma file, a handoff folder, a winning prototype or the spec alone, using the project's components and tokens, every state in the matrix and the specified accessibility pattern. Use when implementing a screen, component or flow, when tokens or components need to reach code from Figma, or when checking built UI against its design.
---

# Design to code

Software here can be designed with or without Figma. This skill takes whatever the spec names as **Origem do design** and turns it into code that matches it, in every state, for every user.

## 1. Read before building

- The ticket's acceptance criteria and the spec's UX section: flows, state matrix, edge cases, accessibility pattern, microcopy.
- `docs/ux/design-system.md`: where components and tokens live, and the command that regenerates the token file.
- The project's existing components: search the code for a component that already does the job before writing one. Reuse beats re-creation.

## 2. Read the design source

**Figma.** Load Figma's own design-to-code skill first: call the Skill tool with "figma-design-to-code" under whatever prefix the Figma plugin or server installed it (`figma:` or `Figma:`), before any `get_design_context` call. Then read the nodes the spec links: `get_design_context` (structure, props, reference code to *adapt*, not paste), `get_variable_defs` (token names and resolved values), `get_screenshot` (each state), and Code Connect mappings if the project has them. **Read only.** You must not write to the Figma file unless the owner explicitly authorizes that specific change.

**Handoff folder** (`docs/ux/handoffs/<date>-<slug>/`). Read its `README.md`, then the images per screen and state, the `data/` files (layout, motion, tokens) as the precise values, and the prototype for interaction. Do not edit the handoff.

**Prototype.** Check out the `prototype/<name>` branch the spec names, run it, and read the winning variant. Its code was written without tests or error handling: rebuild it properly, do not copy it in.

**None.** The spec's UX section and the design system are the design. Use existing components and tokens only. If the spec leaves a visual decision open, it is a product decision: ask (ask mode) or decide, record in `docs/OPEN-QUESTIONS.md`, and flag it in the pull request (assume mode).

## 3. Tokens

Tokens reach the code only through a **generated file** that is never edited by hand. The source of truth is the design system:

- **An export** (Figma variables to a committed JSON): commit both the export and the generated file; CI regenerates and fails on any difference.
- **Tokens written in code** (no design file): commit the token source; the generated file is gitignored and produced by the `dev` and `build` pre-scripts. If a value you need is not a token, that is a finding: use the nearest token and record the gap, or ask. A hard-coded colour, size or spacing in a component is a defect.

## 4. Build

- **Every state in the matrix**, each reachable: the visual change, the trigger (`:hover`, `:focus-visible`, `aria-disabled`, `aria-busy`, `aria-invalid`), and the copy.
- **The accessibility pattern the spec names**, following the WAI-ARIA Authoring Practices: native elements first (a `button` before a `div` with a role); roles, names starting with the visible label, states; the keyboard model; focus moved with real focus, never a painted highlight; Escape returns focus to where it came from; changes away from focus announced in a live region; drag interactions with a non-drag alternative; targets at least 24 by 24 CSS pixels.
- **Edge cases** from the spec: long text (wrap or truncate as specified), empty, loading, error, offline, many items.
- **Respect user settings**: reduced motion, text at 200%, forced colours or high contrast where the platform has them.
- **Microcopy** exactly as the spec writes it.

## 5. Compare against the source

Run the build and capture each state at the spec's viewports: call the Skill tool with "keel:ux-review" and use its capture script. Serve the build on a free port and stop the server when done. Put each capture next to the design source's image for the same state and list the differences: layout, spacing, type, colour, missing states. With design source **none**, compare against the spec instead: every state-matrix row is reachable and looks as described, and every string matches the spec's microcopy. Fix the ones that are defects; list the ones that are deliberate (a token that differs from a hard-coded Figma value, a state the design did not draw) in the pull request under "UX and accessibility". Differences are reported, never hidden.
