---
name: docs-conventions
description: The single source of truth for a keel project's documentation layout, file formats, authority order and severity scale. Use before creating or editing any file under docs/, GLOSSARY.md, CHANGELOG.md or AGENTS.md, and when another skill needs a doc format.
---

# Docs conventions

Every keel skill that writes documentation reads the format from here and nowhere else. If a format changes, it changes in this skill's `references/`, once.

## Language

Read `AGENTS.md`, section `## This repository`, line `Docs language:`. Write the **content** of every file in this skill's layout in that language, including headings (translate the template headings, keep their order).

Two things stay in English whatever the docs language, because skills and tools find them by name:

- **Paths and file names**: `docs/IDEAS.md`, `docs/ux/rounds/`, never translated.
- **Stable identifiers**: ADR numbers, idea IDs (`I-07`), finding IDs (`D-03`), issue references (`#12`).

Agent-facing files (`AGENTS.md`, `CLAUDE.md`) are in English. Issues, pull requests, commits, branch names and code are in English.

## keel terms

keel's own words, the same in every project. In docs written in another language, the words in **bold** stay in English; the rest are translated.

| Term | Means |
|---|---|
| **spec** | One feature, in `docs/specs/`. A spec is cut into slices; it is never itself called a slice. |
| **slice** | One tracer-bullet ticket: an issue that lets the user do something new end to end. Numbered in `ROADMAP.md`. |
| enabling ticket | An issue with no user-visible outcome that unblocks slices: scaffold, CI, an owner step, infrastructure a seam needs. Listed in the roadmap's preparation table, never as a slice. |
| design ticket | An enabling ticket that produces a design source (a prototype or a handoff) for states the spec marks `a desenhar`. |
| round | One UX round, in `docs/ux/rounds/`. |
| **issue**, **pull request**, **commit**, **ADR**, **token** | As in GitHub and design systems. |

## Project weight

`AGENTS.md`, `## This repository`, line `Weight:`, sets how much ceremony the project gets. Skills read it and follow this table; nothing else defines it.

| | light | standard | full |
|---|---|---|---|
| For | A small tool: one or two screens, one person, no accounts or payments | A product with several flows | Accounts, money, personal data, many contributors |
| `docs/ux/` | 5 files: `principles.md`, `personas.md` (with the jobs as a section), `flows.md` (with the screen table as a section), `voice.md`, `accessibility.md` (with the definition of done as a section) | All 12 files | All 12 files |
| Research | Only when the owner asks | When a decision needs outside facts | Also a competitor teardown when a product starts |
| Code review | The relevant axes in one subagent | The relevant axes in parallel subagents | Every axis in parallel subagents |
| Release verifier | First release and package publications | Every release | Every release, plus a UX pass on the staged artifact |

When the weight changes, the missing foundation files are created with pending markers; extra ones are kept.

## Layout

| Path | What it holds | Format |
|---|---|---|
| `AGENTS.md` | The shared keel block (between markers, never edited by hand) + `## This repository` | written by `setup` |
| `CLAUDE.md` | `@AGENTS.md` and nothing else, unless a rule is specific to Claude Code | written by `setup` |
| `GLOSSARY.md` | The project's language: one name per thing | [glossary.md](references/glossary.md) |
| `CHANGELOG.md` | What each released version changed, for users | [changelog.md](references/changelog.md) |
| `docs/README.md` | Index of `docs/` and the authority order below | [readme.md](references/readme.md) |
| `docs/research/<slug>.md` | One investigation, every claim sourced | [research.md](references/research.md) |
| `docs/ux/*.md` | UX foundations: principles, personas, jobs, journeys, flows, screens and the rest | [ux-foundations.md](references/ux-foundations.md) |
| `docs/ux/rounds/YYYY-MM-DD-round-N.md` | One UX round after the owner used a build | [ux-round.md](references/ux-round.md) |
| `docs/ux/handoffs/YYYY-MM-DD-<slug>/` | A design handoff that did not come from Figma | [handoff.md](references/handoff.md) |
| `docs/adr/NNNN-<slug>.md` | One hard-to-reverse decision | [adr.md](references/adr.md) |
| `docs/specs/<slug>.md` | One feature: problem, stories, UX, decisions, seams | [spec.md](references/spec.md) |
| `docs/ROADMAP.md` | Slices in order, what each lets the user do, what blocks it, its issue | [roadmap.md](references/roadmap.md) |
| `docs/IDEAS.md` | Every idea with its origin and state | [ideas.md](references/ideas.md) |
| `docs/OPEN-QUESTIONS.md` | Decided by the owner vs assumed for the owner | [open-questions.md](references/open-questions.md) |
| `docs/MAINTENANCE.md` | Recurring upkeep: dependencies, upstreams, external data | [maintenance.md](references/maintenance.md) |
| `docs/audits/YYYY-MM-DD-<slug>.md` | A dated snapshot of divergences | [audit.md](references/audit.md) |

Read only the reference for the file you are about to write.

## Authority order

When two sources disagree, this order decides which one yields. Copy it into `docs/README.md` at setup; a project may reorder it there, and the project's copy wins.

1. **Merged code** is the truth about what the software does today.
2. **ADRs** say why; an accepted ADR beats a spec or a UX doc that contradicts it.
3. **Specs and acceptance criteria** say what a feature must do; they beat the UX foundations for that feature.
4. **UX foundations** (`docs/ux/`) beat screens and prototypes.
5. **Figma** (or a handoff) is the source of **visual intent and the design system**: tokens, components, layout. Tokens reach the code only through a generated file that is never edited by hand.
6. **Issues** hold execution state only (who, status, acceptance checkboxes). They never override a doc.

A divergence between sources is a finding to record (`docs/audits/`, or a note in the PR), never something to fix silently on whichever side is closer.

## Two rules every doc obeys

- **Status lives in one place.** Execution status (open, in progress, done) lives in the issue tracker. `ROADMAP.md` and specs link to issues and never carry a status column or live checkboxes.
- **Traceability.** Every design or copy decision in `docs/ux/`, `ROADMAP.md` or a spec names what it rests on, in brackets at the end of the line: `[persona: Bia]`, `[job: J2]`, `[ADR 0004]`, `[research: <slug>]`, `[round 3]`, or `[dono: YYYY-MM-DD]` when the owner decided it in a session. A decision that rests on none of these is an assumption and goes to `OPEN-QUESTIONS.md`.
- **One home per fact.** A decision is written once, where it is used (the glossary, a UX file, an ADR, a spec). Other files link to it instead of restating it.

## Severity scale

One scale for every finding keel produces (reviews, audits, UX rounds, research risks):

| Severity | Meaning |
|---|---|
| **high** | Blocks a task, loses data or money, excludes a group of users (an accessibility barrier on a core task), or ships a security hole. |
| **medium** | Degrades the experience or confuses, but the user can get around it. Fix before the affected slice ships. |
| **low** | Cosmetic or rare. Fix when the file is touched. |

Judge by the risk to the user and the business, not by how easy the fix is. When a finding rests on an assumption (about the backend, the data, the audience), write the assumption next to it.

## Dates and IDs

- Dates are `YYYY-MM-DD`.
- IDs are never reused: scan the file or folder for the highest one and increment.
- A dated file is a snapshot: it is never rewritten to look current. A later file supersedes it and links back.
