# Which tests earn their place

Written in our own words after the ideas in the Craft testing standard (storytold/craft-contrib). The burden is on keeping a test, not on cutting it: a test that fails the keep rule costs run time and maintenance and guards nothing.

Two exceptions keep a test while you are unsure: a regression test for saving or loading user data, and one for security. They stay until someone has written the three lines for them.

## Reasons not to write a test (or to cut one)

Name the reason when you cut or decline a test.

| Code | Reason | Example | Not this |
|---|---|---|---|
| **R1 Readable** | The code under test is a few lines with at most one branch and no state carried between calls; a reviewer verifies it by reading. | A function that swaps width and height. A limit enforced by one comparison. | A loop that carries state, interacting branches, arithmetic whose result is not obvious (rounding, layout, geometry). |
| **R2 Wiring** | The test only shows an input reaches a function: a key calls a handler, a button runs its command, a prop is passed through. | "Pressing Delete calls `removeItem`." | Routing logic that decides *which* receiver gets the input (focus, priority): that has rules that can break. |
| **R3 Constant** | It asserts a default, a constant, a getter, or one entry of a table, with no logic in between. | "A new document is 72 dpi" where the constructor just sets it. | A default computed from other inputs; a property of the whole table that code relies on (sorted, complete, no duplicates). |
| **R4 Type-checked** | The compiler would already fail if the property were false. | "The builder returns a `Config`." | A runtime property the types do not express. |
| **R5 Library** | Pass or fail is decided by a dependency; our code only calls it. | "JSON round-trips a plain object." | Our own adapter logic around the library: a custom parser, a migration, error mapping with branches. |
| **R6 Duplicate** | Another test that stays already fails on the same breaking change. Find it and confirm before citing it. | A model test covered by the component test that drives the same function. | A test that reaches a branch the other does not; then trim only the overlapping checks. |
| **R7 Same branch** | One of several tests that differ only in input values and go through the same branches. Keep one per branch. | Five unit conversions through the same multiply. | Values that land in different branches: zero, negative, empty, overflow, the edge of a clamp. |
| **R8 No real check** | It runs code and asserts nothing a regression would change ("renders without crashing"). | Mounting a component and checking only that it mounted. | "Never crashes on hostile input" for a parser: there, not crashing *is* the invariant. |

## Reasons to rewrite a test

A test worth keeping that falls in one of these gets rewritten, then judged again.

| Code | Problem | Rewrite |
|---|---|---|
| **W1 Exact value** | Asserts exact pixels, colours, strings, floats or bytes that are our own design choice. | Assert the relation that matters: inside, wider than, changed, visible, same as before. A value fixed outside our code (a file format's bytes, a standard's reference values, another program's output) is a specification and stays exact. |
| **W2 Timing** | Depends on the wall clock, `sleep`, or machine speed. | Drive time by hand (fake timers, a manual clock), give random tests a fixed seed, assert the order of events rather than durations. A test about speed never gates a merge. |
| **W3 Platform** | Passes on one OS or locale and fails on another without the code being platform-specific. | Build paths with the path API; pin line endings in `.gitattributes`; set the locale and timezone; compare floats with a tolerance. |
| **W4 Unbudgeted** | Loops over many generated cases or huge inputs without a shared case budget. | Use the property-test or sweep budget so pull requests run a fraction and a scheduled run does all; test a limit with a small limit value instead of a huge input. |
| **W5 Slow** | A unit test over about 0.1 s or an integration test over about 1 s with no comment saying why. | Make it smaller, or build the expensive setup once and share it. |
| **W6 Not code** | Checks the repository (a manifest field, a file listing) instead of running code. | Move it into a lint script. |

## Where tests go

- **One invariant per test**, named as a sentence about it: `an_expired_session_keeps_the_draft`, not `test_session_3`.
- **Test a shared mechanism once**, where it is defined; each caller's use of it is wiring.
- **Test behaviour through the component the user meets**, not the helper it calls.
- **A storage or format migration** gets a test that each value the old version wrote survives.
- **A failing generated case** (property test, fuzzer) becomes a named regression test.
- **Fixtures** are small, real-format, our own or clearly licensed, with their origin recorded. A crash regression uses a minimal synthetic input.
- **A test that needs something missing** (a GPU, a corpus, a browser) skips with a reason the run prints, never silently.

## Judging existing tests

Only when an issue asks for it, and only in a pull request of its own that lists every removed or trimmed test, one line each: path, test name, verdict (`CUT R2`, `TRIM R6 -> keep the ordering check`, `REWRITE W1`, or `KEEP guards: <invariant>; breaks if: <change>`). Start from the code: list what could plausibly break unnoticed, then map each test to one of those or to a reason above.
