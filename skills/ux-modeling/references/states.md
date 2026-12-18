# States and edge cases

Two tools: the **state matrix** (which states an element needs, by its role) and the **edge-case catalog** (what the happy-path design assumed would never happen). Both are prompts for thinking, not checklists to dump: a state or case that does not apply to this element or flow is skipped, and one that does apply is never skipped because the design looks mature. Mature designs hide second-order gaps: button-level loading and error, partial failures, volume, context switches.

## State matrix

Decide an element's role before its states:

- Focusable or clickable? Then hover, focus and pressed are likely relevant.
- Can the product disable it (a submit before validation)? Then disabled.
- Does it start async work (fetch, submit, save, upload)? Then loading, and the success and error that follow.
- Does it take or validate input? Then error/invalid and success.
- Is it purely informative? Then most states do not apply; do not invent them.

| Archetype | Usually needs | Usually not |
|---|---|---|
| Action button | hover, focus, pressed, disabled, loading | error (only if the action can fail visibly on the button itself) |
| Text input, textarea | focus, disabled, error/invalid, success, filled | pressed |
| Select, combobox | hover, focus, open, disabled, error/invalid, loading (async options), no results | success (rare) |
| Checkbox, radio, switch | hover, focus, pressed, checked, disabled, error (required groups) | loading, success |
| Clickable card | hover, focus, pressed, disabled | loading, error, success |
| Informative card | (check for any real interaction first) | everything else |
| Tab | hover, focus, selected, disabled | loading, error, success |
| Dialog (the container) | loading (async content), open/closing | hover, pressed, disabled (they belong to elements inside) |
| Chip, badge | hover, pressed, disabled (only if removable or clickable) | loading, error, success, unless the chip is a validation status |
| List, table, feed | empty (first use), empty (no results), loading, partial, error, many items | |
| Screen region with async data | loading, empty, partial, error, offline, stale | |

Text that can vary in length also needs **long text** (truncate with ellipsis, or wrap, and what happens to the layout on two lines) and **very short or empty text**.

Every focusable state includes a visible focus indicator with 3:1 contrast that is not hidden by other UI (WCAG 2.4.7, 2.4.11).

## Edge-case catalog

Walk the four categories in order, per flow or screen. Walking by category, not by element, is what catches the case the element-by-element pass forgets (the search field's "no results" is remembered; its loading and invalid-character states are not).

### 1. Data and empty states

- **First use:** what does the screen show before the user has any data? An empty state with guidance and an action, or a blank that looks broken? "You have not created anything yet" and "there is nothing here right now" are different messages.
- **Loading:** what shows between the action and the response? Skeleton, spinner, progress, or a frozen screen?
- **Partial data:** text arrived, images did not; some items failed. Is that drawn?
- **No results:** search or filter with no match: is it designed, distinguishable from a bug, with a way out (clear filters, try another term)?

### 2. User input and behaviour

- **Text stress:** a very long name, email, file name or title; does it wrap or truncate, and does the layout survive? And a one-character or empty value?
- **Repeated actions:** a double click on submit, save or pay. Does the control go to loading and disabled? Without it, duplicate orders and payments: almost always high severity on money or record creation.
- **Invalid input:** special characters, leading or trailing spaces, wrong formats, text pasted into a number field, a date in an unexpected format. Inline validation per field, or one generic error at the top?

### 3. System and network failures

- **Offline:** connection lost mid-form or mid-transaction. Is it said? Is what was typed kept? Does it retry when the connection comes back?
- **Server error and timeout:** a feedback component that explains without breaking the layout, with an action (try again). Are 404, 403, 500 and timeout told apart where it matters to the user?
- **Expired session:** the token expires during a long form. Is the work kept and re-authentication offered, or is everything lost on the way to the login screen?

### 4. Business and logistics rules

- **Time:** dates in the past, a slot taken by someone else between loading and clicking (concurrency), a cart, reservation or offer that expires while the user is on the page.
- **Limits and volume:** a list of 3 that becomes 500 (pagination, infinite scroll, a fixed scrolling container?); plan or quota limits and the "limit reached" state; counters that reach "99+".
- **Permissions:** what the user sees when they may see but not change something, or lose access mid-task.

When a case depends on an assumption about the backend or a business rule ("if the API paginates"), write the assumption next to it, so whoever prioritises knows what it rests on.
