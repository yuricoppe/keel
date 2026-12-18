# Lens 2: accessibility (WCAG 2.2 AA)

The bar is WCAG 2.2 level AA unless `docs/ux/accessibility.md` sets a higher one. Exact where there is maths (contrast, target size: use `scripts/wcag.py`), specific where there is judgement. An automated scan (axe, in `scripts/inspect.cjs`) finds a fraction of the problems: the keyboard walk and the accessibility tree are always read too.

Some checks need the running app (keyboard, focus, names, announcements). On Figma or screenshots, review what can be seen and list the rest under "not checked".

## Seeing

| Criterion | Check | How |
|---|---|---|
| 1.4.3 Contrast (minimum) | Text 4.5:1; large text (24 px, or 18.66 px bold) 3:1 | `wcag.py contrast fg bg [--kind large]` with real values; axe `color-contrast` on the running app |
| 1.4.11 Non-text contrast | Input borders, icons that carry meaning, focus indicators, chart parts: 3:1 against adjacent colours | `wcag.py contrast ... --kind ui` |
| 1.4.1 Use of colour | Colour never the only signal: errors, links in text, status dots, chart series | View in greyscale: is the information still there? |
| 1.4.4 Resize text, 1.4.10 Reflow | Text at 200% without loss; no horizontal scroll at 320 CSS px wide | Zoom the running app; capture at 320 px |
| 1.4.12 Text spacing | Larger line, letter and word spacing do not clip text | Apply the spacing override and look |
| 1.4.13 Content on hover or focus | Tooltips and popovers dismissible (Escape), hoverable, persistent | Hover, then press Escape |

Disabled controls, decorative text and logos are exempt from contrast. A placeholder that is the only instruction is a finding under labels, not contrast.

## Operating

| Criterion | Check | How |
|---|---|---|
| 2.1.1 Keyboard, 2.1.2 No trap | Every action by keyboard; focus can always leave a component | `tab-walk.json`: every interactive element appears; distinct stops do not loop early |
| 2.4.3 Focus order | Order follows the visual and logical order | Compare the walk with the screenshot |
| 2.4.7 Focus visible | Every stop has a visible indicator | `focusIndicator.visible` in the walk; look at the screenshot of focused states |
| 2.4.11 Focus not obscured | The focused element is not hidden behind sticky headers, footers, banners | `obscured: true` in the walk |
| 2.5.7 Dragging movements | Anything done by dragging has a single-pointer alternative | List every drag interaction and its alternative |
| 2.5.8 Target size | Pointer targets at least 24x24 CSS px, or enough spacing | `targets.json`, then `wcag.py target w h [--spacing-ok]`; inline links in a sentence are exempt |
| 2.2.1 Timing adjustable | Time limits can be extended or turned off | Look for session or offer timers |
| 2.3.1, 2.3.3 Motion | Nothing flashes more than 3 times a second; motion respects reduced-motion | Capture with `--reduced-motion` |
| 2.1.4 Character key shortcuts | Single-key shortcuts can be turned off or remapped | Product settings |

## Understanding

| Criterion | Check | How |
|---|---|---|
| 3.3.1 Error identification, 3.3.3 Error suggestion | Errors named in text, next to the field, with how to fix | Drive the error state (`--setup`) and read |
| 3.3.2 Labels or instructions | Every field has a visible label; format and limits stated up front | Screenshot plus tree |
| 3.3.7 Redundant entry | Information already given is not asked again in the same process | Walk the flow |
| 3.3.8 Accessible authentication | No cognitive test (memorising, transcribing) to sign in; paste and password managers allowed | Try the sign-in |
| 3.2.6 Consistent help | Help is in the same place on every page that has it | Compare screens |
| 3.1.1 Language of page | `lang` set correctly | Tree or source |

## Robust

| Criterion | Check | How |
|---|---|---|
| 4.1.2 Name, role, value | Every control has the right role, a name, and its state (checked, expanded, selected, disabled, invalid) | `aria.yml`: compare with the spec's accessibility section |
| 2.5.3 Label in name | The accessible name starts with the visible label | `aria.yml` against the screenshot |
| 1.3.1 Info and relationships | Headings are headings, lists are lists, tables have headers, fields are tied to their labels | `aria.yml` |
| 4.1.3 Status messages | "Saved", result counts, errors and progress away from focus are announced (live region) | The tree after the action, or the code |
| 1.1.1 Non-text content | Meaningful images have alternative text; decorative ones are hidden from the tree | `aria.yml` |

## Severity

- **high**: a keyboard or screen-reader user cannot complete a core task (open, enter, submit, pay, save, navigate, use a dialog); an error or required instruction fails contrast or is colour-only; a target under 24 px is the only way to act.
- **medium**: the task is possible but hard (confusing order, ambiguous names, secondary text below contrast, a focus indicator below 3:1).
- **low**: passes AA but could be clearer; AAA gaps.

Tree checks and scans do not prove that it "works with screen readers". When a change builds custom accessibility (a canvas, a drawn list, its own focus handling), say that a test with a real screen reader is still needed.
