---
name: tdd
description: Test-driven development with a red-green loop, and the rule for which tests earn their place. Use when building a feature or fixing a bug test-first, writing or judging tests, adding interface state or accessibility tests, or when the user mentions red-green or TDD.
---

# Test-driven development

Adapted from mattpocock/skills `tdd` (MIT). The rule for which tests earn their place is written after the ideas in the Craft testing standard (storytold/craft-contrib).

TDD is the red → green loop. This skill makes the loop produce tests worth keeping. Read `GLOSSARY.md` first, so test names and interfaces use the project's words.

## What a good test is

A test states one **invariant**: something that must stay true however the code changes. It checks behaviour through a public interface, reads like a specification ("an expired session keeps the draft"), and survives refactors. See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for where mocks belong.

## The keep rule

Before writing a test, write three lines (in your head or in the commit message):

1. **Invariant:** what it guards, in one line.
2. **Breaking change:** a plausible change someone could make while fixing or extending this code that breaks it (a reordered step, an off-by-one, a dropped case, a changed default). Deleting the function does not count.
3. **Only this test:** no other test would fail on that change.

If you cannot write all three, do not write the test. [testing-rules.md](testing-rules.md) lists the common reasons a test fails the rule (and how to rewrite one that is worth keeping but badly shaped). Read it before writing tests beyond the obvious, and whenever you judge existing tests.

## Seams: where tests go

A **seam** is the public boundary you test at. **Test only at pre-agreed seams**: the spec names them; if it does not, propose them to the owner with one line each on what they catch and miss, and wait. When the shape of an interface is itself in question, call the Skill tool with "keel:codebase-design".

## Interface tests

For interface work, the spec's state matrix and accessibility section are the specification:

- Each state the ticket builds is **reachable in a test** (empty, loading, error, offline, disabled ... as listed), driven through the interface the user meets, with the data or network condition that causes it.
- The keyboard path of the main task is a test: tab order, activation, Escape returning focus, focus never lost or trapped.
- Names, roles and states come from the accessibility tree (Playwright `getByRole` locators, `toMatchAriaSnapshot`), not from CSS selectors.
- An automated accessibility scan (axe) runs on each state the test reaches. It catches some problems, not all: it never replaces the keyboard test.
- A test that drives a timer behind a CSS transition emulates reduced motion (`emulateMedia({ reducedMotion: 'reduce' })`): fake clocks drive timers, not transitions. One separate test checks the transition itself.
- Visual checks assert relations ("the error is visible", "the label is not truncated at 200% text"), not pixel-exact snapshots of our own design choices.

## Hostile input

Parsers, decoders and request handlers must return an error on any input, never crash or hang. Each one gets a sweep of damaged inputs (truncated, bit-flipped, oversized, wrong type), run under a case budget so pull requests run a fraction and a scheduled job runs all. The budget is an environment variable the test reads (`<AREA>_CASES`), with a small default and a clear error when it cannot be parsed, never a silent fallback; the scheduled workflow that sets it to the full count is an enabling ticket of its own. A crash fix adds the crashing input to the sweep.

## Rules of the loop

- **Red before green.** Write the failing test, watch it fail for the right reason, then write only enough code to pass. Leave the red visible: commit the failing test on its own (`test: ... (red)`), or name the failure you saw in the pull request's Test section.
- **Already green?** A test for behaviour that already exists cannot start red. Break the property it guards on purpose (remove the attribute, change the boundary, swap the unit), watch the test fail, restore, and say in the pull request what you broke.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle. Writing all tests first tests imagined behaviour.
- **A bug fix starts with a test that fails on the bug**, unless the fix is a few lines with at most one branch that a reviewer can verify by reading.
- **Never weaken a test to pass.** No deleting, skipping, loosening or ignoring. A flaky test gets an issue with the failing log; it is never rerun until it passes.
- **Refactoring is not part of the loop.** It belongs to review.
