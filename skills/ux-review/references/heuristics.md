# Lens 1: usability heuristics

Jakob Nielsen's ten heuristics. Sweep **by heuristic, not by element**: it is what catches the less obvious ones (user control, flexibility). For each, ask the warning questions about the actual screen and point at the literal element ("the Confirm button at the bottom right of the payment dialog"), never "the buttons".

Some heuristics pull against each other (7 flexibility against 8 minimalism). When a finding sits on that tension, name the trade-off instead of treating one heuristic as absolute.

## 1. Visibility of system status

The product keeps people informed about what is happening, with timely feedback.

- After an action (click, submit, upload), is there visible confirmation that something happened?
- Do slow operations show progress, or does the screen freeze?
- Is the current state visible (signed in, items in the cart, filters active), or must the person remember it?

## 2. Match between the system and the real world

The product speaks the user's language, with familiar words and concepts, not internal jargon.

- Any technical terms, codes, table names or abbreviations a regular person would not know?
- Do icons and metaphors mean what they look like?
- Does the information follow the natural order of the task?

## 3. User control and freedom

People need a clearly marked way out of unwanted states, and undo.

- Is there a visible way out of every dialog, long form and multi-step flow?
- Can destructive actions be undone, or at least confirmed with their consequence stated?
- Can the person go back a step without starting over?

## 4. Consistency and standards

The same thing looks and behaves the same everywhere, and follows platform conventions.

- Same action, same look and place on every screen? Same data, same format?
- Do controls behave like the platform's own controls (Escape closes, Enter submits)?
- Do names match the glossary everywhere?

## 5. Error prevention

Better than a good error message is a design that prevents the error.

- Are constraints shown before input (formats, limits), not only after a failed submit?
- Do destructive or costly actions ask for confirmation?
- Do fields refuse impossible values (negative quantities, past dates where they make no sense)?

## 6. Recognition rather than recall

Options and information are visible when needed; people should not have to remember things from one screen to the next.

- Must the person remember a value shown on an earlier screen to confirm this one?
- Do search and inputs offer suggestions, history or defaults?
- Are instructions visible where they are needed, not hidden in a hard-to-reach tooltip?

## 7. Flexibility and efficiency of use

Accelerators for frequent users that novices do not have to see.

- Keyboard shortcuts in tools used intensively? Can single-key shortcuts be turned off or remapped (WCAG 2.1.4)?
- Defaults, favourites or recents in repeated flows?
- Can already-completed steps be skipped?

## 8. Aesthetic and minimalist design

Every extra element competes with the relevant ones.

- Is anything on screen irrelevant to the task at hand?
- Is there one clear visual hierarchy, or several elements competing for attention?
- Is long help text always visible where it could be on demand?

## 9. Help users recognize, diagnose and recover from errors

Error messages in plain language, saying exactly what went wrong and what to do.

- Does every error say what happened and what to do next, in the user's words?
- Is the failing field marked by more than colour, with the message next to it?
- Is what the person typed kept after an error?

## 10. Help and documentation

Help is easy to find, focused on the task, and gives concrete steps.

- Do complex features have contextual help?
- Is help searchable and task-oriented ("how do I"), not only descriptive ("what is")?

## Severity

Nielsen's scale maps onto keel's: 4 (catastrophe) and 3 (major) are **high**, 2 (minor) is **medium**, 1 (cosmetic) is **low**, 0 is not reported. Judge by frequency, impact and persistence: a problem on a core task that every user hits every time is high even if the fix is one line.
