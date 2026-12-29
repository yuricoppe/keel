---
name: design-direction
description: Settle a product's visual and interaction direction in question rounds, then build two or three high-fidelity directions on the real screen and record the chosen one as the design source.
disable-model-invocation: true
---

# Design direction

For a product with no Figma, or a new area of one, this is the design step: it turns a spec's `a desenhar` states into a design source the owner chose. The owner usually runs it on the design ticket that `to-tickets` created (`/keel:design-direction #N`).

Call the Skill tool with "keel:grilling", "keel:ux-modeling" and "keel:docs-conventions". Read `references/craft.md` from ux-modeling before the first round: the directions are judged by it.

## 1. Read

The design ticket, its spec (UX section, interaction design table, state matrix), `docs/ux/principles.md`, `personas.md`, `voice.md`, `accessibility.md` and `design-system.md`, and the code the screen lives in (existing components, the token source). Facts come from here; the rounds ask only what the owner decides.

## 2. Rounds on the direction

Grill the owner in rounds, as the grilling skill describes, with a recommended answer for each question. The design tree, roughly in this order:

1. **The one job** of each screen in scope, and the answer the person must see first.
2. **References**: two or three products or sites the owner thinks get the feeling right, and one that gets it wrong, with what each gets right or wrong. Look them up if they are public; say when you could not.
3. **The feeling** in three adjectives, and the one to avoid.
4. **Density** for these personas: scanning expert or first-time visitor.
5. **Identity appetite**: deliberately neutral, or a distinct character (type with personality, a signature accent, one memorable detail).
6. **Disclosure**: for each element the interaction design table marks secondary or on demand, confirm what hides it and what reveals it.
7. **Constraints**: brand assets, platforms, the accessibility bar, any component the code already has.

The rounds end when every branch is settled. Record each answer where it belongs, traced `[dono: YYYY-MM-DD]`: the job and disclosure in the spec's interaction design table, feeling and identity in `principles.md` and `design-system.md`.

## 3. Build the directions

Call the Skill tool with "keel:prototype" and take its UI branch: two or three directions as variants **on the real route**, switchable as it describes. If a `frontend-design` skill is installed, call it as well for aesthetic guidance.

Each direction is:

- **Distinct**, not a recolour: it differs on at least two of layout model, type, colour strategy, density and the component chosen for the key choice. Name each in two or three words ("editorial calmo", "painel de bancada") with one sentence of intent.
- **High fidelity**: real copy from the spec, real type and colour, real spacing, the actual components. Not wireframes.
- **Complete in the states that matter**: the main state plus the empty, loading and error states of the screen, and the disclosure working (what is hidden opens and closes).
- **At the accessibility bar**: every text and control pair checked with ux-review's `scripts/wcag.py`, focus visible, icon-only controls named with a tooltip. A direction that fails the bar is fixed before it is shown.

## 4. Choose

Show the owner each direction at a narrow and a wide viewport, in the main state and one unhappy state, with captures side by side (call the Skill tool with "keel:journey-review" when the comparison needs the whole flow). Then a round: which direction, what to take from the others, what to change. Iterate on the winner until the owner says it is the one.

## 5. Record

- The spec's "Origem do design" becomes `protótipo: branch prototype/<name>, direção <name>`, and its `a desenhar` rows point at the variant.
- `docs/ux/design-system.md`: the type scale, colour roles, spacing scale, radius and motion of the chosen direction, as decisions traced `[dono: YYYY-MM-DD]`. The token source in code follows them in the first slice that builds the screen.
- `docs/ux/screens.md` (or the screen table in `flows.md` on a light project): the design source of each screen.
- A hard-to-reverse identity choice becomes an ADR (call the Skill tool with "keel:domain-modeling").
- The losing directions stay on the prototype branch as primary sources; ideas worth keeping go to `docs/IDEAS.md`.

Commit the docs on a branch, open a pull request (call the Skill tool with "keel:pr") that closes the design ticket, with the captures of the chosen direction as evidence. Then tell the owner the slices it unblocks, for `/keel:implement #N`.
