---
name: pr
description: The shape of a pull request body, in English. Use whenever writing or updating a pull request description.
metadata:
  credits:
    adapted_from: mattpocock/skills pr (MIT), itself credited to Dex Horthy / HumanLayer show-me
---

# Pull request body

Short, true, and in this order. The repository's `.github/pull_request_template.md` has the same sections; fill it, do not add others. Use the project's words from `GLOSSARY.md`. Skip preambles.

```markdown
<First line: what the user gains. "Upload shows progress and survives a dropped connection.">

Fixes #N.            (or "Part of #N." and what is left)

## What the user saw
## Cause
## What changed
## Test
## UX and accessibility
## Verification
## Merge danger
```

## Sections

**First line.** The user's gain, not the code's ("Fees show before the pay button", not "Refactor FeeCard").

**Fixes / Part of.** `Fixes #N` only when the pull request completes the whole issue.

**What the user saw.** The problem or missing capability, as the user met it. For a feature: what they could not do.

**Cause.** For a fix, the confirmed cause in the code. For a feature, one line on why it did not exist.

**What changed**, and why the change is this wide and no wider. Show it with the **smallest visual** that makes the point; pick one or two, never all:

- pseudocode for logic; a call tree for control flow; a component tree (with the state that matters) for UI structure; a shallow file tree for a refactor; a Mermaid sequence for interactions;
- a `diff` of the shape when the point is what changed in an existing structure:

```diff
 <CheckoutPage>
   <FeeSummary>
+    <FeeBreakdown />
   <PayButton>
+    loading, disabled while paying
```

**Test.** The test's name and the invariant it guards. Say that it fails with the change reverted, and that you saw it fail.

**UX and accessibility.** For interface changes:

- Before and after for each state the change touches, from the preview deployment of this branch. Screenshots are best; if you cannot attach images, link the preview URL with the path and state, and the CI artifact with the Playwright captures, and say so.
- The states built (the rows of the state matrix) and how each was reached.
- The keyboard path checked, what the accessibility tree and axe checks covered, and anything that still needs a person with assistive technology (say so plainly when the change builds custom accessibility).
- Differences from the design source, and which are deliberate.

Write "No interface change." otherwise.

**Verification.** What ran and where (local, CI, preview), and what did not run and why. A check that did not run is never reported as passed.

**Merge danger.**

- **Door**: *one-way* (destructive migrations, data format changes, published APIs, anything hard to walk back) or *two-way* (cheap to revert).
- **Blast radius**: one word, then what could break: layout shift, consumers of an API, mobile, assistive technology users, data.

Last, list any departure from a SHOULD rule in `AGENTS.md` with the reason, and any assumption recorded in `docs/OPEN-QUESTIONS.md` during the work.
