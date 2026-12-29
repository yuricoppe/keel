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

**Fixes / Part of.** `Fixes #N` when the pull request completes the whole issue. Evidence that exists as a CI artifact counts as complete; images that could not be attached do not keep the issue open.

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

- Before and after for each state the change touches, by the evidence rule below.
- The states built (the rows of the state matrix) and how each was reached.
- The keyboard path checked, what the accessibility tree and axe checks covered, and anything that still needs a person with assistive technology (say so plainly when the change builds custom accessibility).
- Differences from the design source, and which are deliberate.

Write "No interface change." otherwise.

**Verification.** What ran and where (local, CI, preview), and what did not run and why. A check that did not run is never reported as passed. Name the review that ran: which code-review axes, or a self-review and why.

**Merge danger.**

- **Door**: *one-way* (destructive migrations, data format changes, published APIs, anything hard to walk back) or *two-way* (cheap to revert).
- **Blast radius**: one word, then what could break: layout shift, consumers of an API, mobile, assistive technology users, data.

Last, list any departure from a SHOULD rule in `AGENTS.md` with the reason, and any assumption recorded in `docs/OPEN-QUESTIONS.md` during the work.

## Evidence rule

Interface changes show each state they touch, before and after. Use the first source available, and say which:

1. **Screenshots from the preview deployment** of this branch, attached to the body.
2. **The Playwright captures from CI**: the e2e run saves a screenshot of each state it reaches, uploaded as a workflow artifact. Link the run and the artifact, and list which capture shows which state. This is the normal source when previews are protected by a login, or when images cannot be attached from the command line.
3. **Captures of a local production build**, labelled "local build, not preview", when no deployment exists yet.

A pull request that changes a flow with two or more states adds a journey of the flow, before and after (the journey-review skill), as a CI or local artifact linked from the body.

Share links or bypass secrets for a protected preview never go into a pull request, an issue or a log.

