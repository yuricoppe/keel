# Craft

The senior designer's eye, written down: what makes an interface feel considered rather than merely correct. Used to **decide** (the spec's interaction design, a design direction) and to **judge** (ux-review's craft lens). Correctness (states, flows, accessibility) is elsewhere; this is about hierarchy, disclosure, timing, component fit, density and identity.

Every decision here is a trade-off; name the one you made and what it rests on.

## 1. The answer first

- Each view has **one job**. Name the thing the person came for; it is the largest, highest-contrast element, and it is where the eye lands first.
- A **verdict is visual**: colour, icon and word together, at the size of the answer, not only a word in a table cell. Pass and fail must look different at a glance.
- **One primary action** per view, visibly primary. Secondary actions look secondary. Destructive actions sit apart from the primary one.
- Check the **scan path**: what does a person get in one second, in five, in thirty? If the one-second answer is "a form", the hierarchy is upside down.
- Repetition is noise: a value repeated in every row ("mínimo 4,5:1" five times) moves to a header, a legend or a detail on demand.

## 2. What to hide

- Show what most people need for the **common case**. Put the rest behind a labelled control ("Ajustar", "Mais opções"), never behind an unlabelled icon.
- Decide by **frequency and consequence**: rare and low-impact goes behind disclosure; rare but high-impact stays out of the way until it matters, then appears.
- A **changed** hidden setting shows that it changed (a badge, a summary line), so the person is never surprised by a setting they cannot see.
- Never hide what the person needs to understand the current state.
- Settings come **after** the result they change, not before it.

## 3. When it appears

- A region appears **when it has something to say**: the fix only when something fails, the success summary only after success. An always-visible region that is usually empty is clutter.
- **Errors** appear when the person leaves the field or submits, not on every keystroke and never before they had a chance to type.
- **Feedback timing**: direct manipulation answers within 100 ms; a loading indicator waits about 300 ms before showing (no flash on fast responses); work longer than a second gets a skeleton or progress.
- For a **reversible** action, act and offer undo; keep confirmation dialogs for what cannot be undone.
- **Reserve space** for content that appears later, so nothing jumps under the pointer.
- **Motion** explains change (where something came from, where it went), lasts 150 to 250 ms, and is replaced by an instant change under reduced motion.

## 4. The right component

| The person needs to | Prefer | Rather than |
|---|---|---|
| Pick one of 2 to 5 short options, all worth seeing | Segmented control or radio group | A select that hides the options |
| Pick one of many options, or long labels | Select or combobox with search | A long radio list |
| Turn something on with immediate effect | Switch | Checkbox plus a save button |
| Choose several filters | Chips or toggle buttons | A multi-select dropdown that hides what is on |
| Compare a few items on a few attributes | Table | Cards |
| See one item's many attributes | List of label and value pairs | A one-row table |
| Browse items with images | Cards | A table |
| Enter a precise number in a range | Field with stepper, slider only alongside a field | A slider alone |
| Enter a colour | Swatch plus text field (hex), picker as a secondary way | A picker alone |
| Reorder a list | Drag handle plus "move up/down" or "move to" | Drag alone |
| Copy a value | Button that changes to "Copiado" for about 2 s, announced | A silent copy |
| Make a blocking decision | Dialog | A toast |
| Learn a status that needs no action | Inline status or toast in a live region | A dialog |
| Fix an error | Inline message at the field | A toast that disappears |
| Get a short explanation | Help text under the field, or a disclosure | A tooltip on text |
| Name an icon-only control | Accessible name plus a tooltip on hover and focus | An icon with no name |
| Move between sibling views | Tabs | Separate pages |
| Follow ordered steps | Stepper with the current step named | Unlabelled dots |

## 5. Density and layout

- **Per breakpoint.** Narrow: one column, the answer near the top, primary actions within thumb reach. Wide: use the width (input and controls in one region, the result in another); a single 1000 px column on a wide screen wastes it.
- Lines of text stay between about 60 and 75 characters.
- One **spacing scale**; group by proximity; whitespace separates groups, lines and boxes separate only what proximity cannot.
- Touch-first products give targets 44 px even though AA asks for 24.
- Dense is fine for experts who scan; sparse is fine for first use. Pick for the personas, and say which.

## 6. Consistency and identity

- The same thing looks and behaves the same everywhere: one icon set, one radius scale, one pattern for loading, empty and error across the flow.
- **Colour roles**: one accent for action, semantic colours only for status, neutrals for structure. Status colour never carries meaning alone.
- An **identity**: a type choice with character for headings, a distinctive accent, one memorable detail. The default look of a component library (system grey and default font) is a choice only when the product is deliberately neutral; say so in `principles.md` if it is.

## 7. Smells

Quick checks for a review. Each one points back to a section above.

- Pass and fail look the same at a glance (1).
- Everything has the same visual weight (1).
- The same value or caption repeated in every row (1).
- Settings shown before the result they change (2).
- A region that is usually empty but always visible (3).
- A spinner that flashes on fast responses; content that jumps when something loads (3).
- A select for three options; a slider without a field; drag as the only way to reorder (4).
- An icon-only control with no tooltip or no accessible name (4).
- One narrow column on a wide screen; full-width text lines (5).
- Three different loading or error patterns in one flow (6).
- The library's default look with no reason given (6).

## Severity

- **high**: the hierarchy hides the answer to the core task, or a component choice makes people err (a hidden setting changes the result unseen; a destructive action sits where the primary one is expected).
- **medium**: the person gets there but slower or less sure (settings before results, repeated noise, the wrong component for the choice).
- **low**: polish (spacing, a weak identity, motion that could explain more).
