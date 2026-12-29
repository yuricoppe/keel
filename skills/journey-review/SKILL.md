---
name: journey-review
description: Turn a built flow into an interactive journey map of real screenshots, with branches, errors and retries, from the flow's state machine and fresh captures. Use when the owner should see a whole flow at once, for a UX round on a build, as before/after evidence for a pull request that changes a flow with two or more states, or as the design record when a product has no design source.
---

# Journey review

Built on [OffloopHQ/ui-journey-review](https://github.com/OffloopHQ/ui-journey-review) (MIT); the vendored viewer, builder and layout live in `scripts/`, with keel's patches listed in [UPSTREAM.md](UPSTREAM.md).

A **journey** is one flow drawn as a canvas: each state is a card with a real screenshot, each event is a labelled edge, failures and retries are branches. It shows what was actually built, so it is evidence, never a mockup: every card is a capture of a real build, with its provenance.

## 1. Pick the flow and the build

- **The flow**: one section of `docs/ux/flows.md` (`F2 - ...`). Its states become cards; its happy path is the main spine; every unhappy state (error, empty, offline, limit) becomes a branch from the state it leaves.
- **The build**: a commit, a preview URL or a local production build. Record it exactly. A journey is about one build.
- **The themes** the product actually has: one, or both. A product with one theme has one capture per card.

## 2. Capture every state

Write a `states.json` (format in the header of [scripts/capture.cjs](scripts/capture.cjs)) with one entry per state of the flow, and a setup module for each state the page does not open in (fill a form, click, fail a request with `page.route`, go offline). Then, from the project root:

```sh
node <skill dir>/scripts/capture.cjs --states <states.json> --out <journey dir> [--themes light,dark] [--browser <chrome>] [--header x-vercel-protection-bypass=VERCEL_AUTOMATION_BYPASS_SECRET]
```

It writes `assets/<state>-<theme>.png` and `capture-manifest.json` with each capture's checksum and provenance. A state the setup cannot reach is a finding: write it down as "not captured" with the reason, never draw it some other way.

## 3. Lay it out and build

Write `spec.json` from the flow: `screens` (one per state, `variants` with only the themes captured), `nodes` for the main spine with `nextLabel` as the event, `branches` for the unhappy states with `action` as their trigger, and `defaultProvenance` from the capture manifest. The full format is in [references/format.md](references/format.md). Then:

```sh
python3 <skill dir>/scripts/layout.py spec.json --output journey.json --build site
```

The builder refuses missing files, checksum mismatches and screens with no capture.

## 4. Read it

Open `site/index.html` (serve the folder: `python3 <skill dir>/scripts/build.py journey.json --serve`) and check, at a wide and a narrow window: the main path in order, every branch expanded, each screenshot enlarged. Then review the journey as a whole, which a single screen cannot show: whether each step's entry and exit are clear, whether loading, empty and error states share one pattern across the flow, whether the way back after an error keeps what the user did. Findings use the lenses and severity of the ux-review skill.

## 5. Keep it where it belongs

- **For a UX round, or as the design record of a product with no design source**: commit the journey folder (`spec.json`, `journey.json`, `assets/`, `capture-manifest.json`, and a `README.md` with the build, the date and what is not captured) under `docs/ux/journeys/YYYY-MM-DD-<flow>/`. The built `site/` is not committed; anyone rebuilds it with the command above.
- **As pull request evidence**: build it in CI or locally and attach it as an artifact; link it from the pull request. Pull request journeys are not committed.

Captures may show personal data. Use fixtures, or check every capture before it is committed.
