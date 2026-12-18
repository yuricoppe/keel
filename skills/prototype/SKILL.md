---
name: prototype
description: Build a throwaway prototype that answers one design question, either several radically different UI variants switchable on one route, or a single shareable HTML file that drives a state model. Use when a layout, screen, flow or state model is hard to settle on paper, or when the user wants to see options before committing.
---

# Prototype

Adapted from mattpocock/skills `prototype` (MIT).

A prototype is **throwaway code that answers a question**. The question decides the shape. In keel a winning prototype is also a **design source**: software can be designed here without Figma.

## Pick a branch

- **"Does this logic or state model hold up?"** → read [LOGIC.md](LOGIC.md).
- **"What should this look like?"** → read [UI.md](UI.md).

If the question is ambiguous and the owner is not reachable, pick the branch that matches the surrounding code (a module → logic; a page or component → UI) and state the assumption at the top of the prototype.

## Rules for both

1. **Throwaway, and visibly so.** Put it next to where it will be used, named so a reader sees it is a prototype. Follow the project's routing convention; invent no new top-level structure.
2. **Trivial to run.** One command for a UI prototype; a double-click for a logic demo.
3. **No persistence** unless persistence is the question; then a scratch store named "PROTOTYPE, wipe me".
4. **Skip the polish**: no tests, no error handling beyond what keeps it running, no abstractions.
5. **Surface the state** after every action or variant switch.
6. **Real words.** Labels and copy use `GLOSSARY.md` terms and follow `docs/ux/voice.md`, so the prototype tests the real language, not lorem ipsum.
7. **Read the foundations first**: the personas, jobs and flow this prototype serves (`docs/ux/`). A variant that ignores a principle in `principles.md` must say so.

## Capture the answer

When the question is answered:

1. **Record the verdict** where it belongs: the winning variant and why (with what it rests on) in `docs/ux/screens.md` or `docs/ux/flows.md`, and in the spec's "Origem do design" as `protótipo: branch prototype/<name>, variante <X>`. An idea that came up goes to `docs/IDEAS.md`.
2. **Keep the prototype as a primary source** on a `prototype/<name>` branch, never merged into the default branch. The default branch keeps only the validated decision.
3. **Fold the decision into real code later**, through `implement`, rewritten properly: prototype code was written without tests or error handling.
4. **Figma only on request.** If the owner wants the winner in Figma, ask for explicit authorization for that file, then use the Figma skills (`figma:figma-generate-design`). Never write to Figma unasked.
