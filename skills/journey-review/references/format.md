<!-- Adapted from OffloopHQ/ui-journey-review references/journey-format.md (MIT). -->

# Journey format

The builder's `validate` function in `scripts/build.py` is the executable contract; this guide explains authoring.

## Root and graph

Use `schemaVersion: 2`, nonempty `id` and `title`, optional `subtitle`, optional `install` (one-click copy command in the header), optional `repo` (`https://` repository link in the header), optional `platform` (`desktop-web` or `mobile`, the default for every screen), a `screens` object, and a `graph` with positive `width`/`height`, nonempty `nodes`, and `edges`.

Nodes have a unique CSS-safe `id` (start with a letter; then letters, digits, `_`, or `-`), `kind` (`screen`, `decision`, or `text`), `title`, nonnegative `x`/`y`, optional positive `width`, and optional `state`. A screen node also references a key in `screens` via `screen`, and may set `platform` to override that screen's card shape.

Main-graph nodes may carry `lane`, a nonnegative integer counting lanes from the top; set it on every main node or on none. In a laned journey the viewer moves the lanes below an expanded branch out of its way and routes main edges between lanes around it. When you author `lane` by hand, keep each lane one row of cards with its branches below it, and keep branch edges inside their lane; routes do not avoid stacked cards within a lane. Without `lane`, main nodes always stay at their authored coordinates.

Edges have `from`, `to`, and at least two `[x, y]` route points. Optional `label` requires `labelAt: [x, y]`. `tone` is `neutral` by default or `error` for an explicit failure/refusal. Coordinates are authored in canvas units; connectors do not automatically route around nodes.

## Screens and provenance

Each screen uses a `title` and `variants` for the themes the product has: `light`, `dark`, or both (keel patch: upstream requires both). Optional `historical: true` and `versionLabel` identify old captures. Optional `platform` (`desktop-web` or `mobile`) overrides the journey's; with neither, a portrait light capture (taller than wide) is `mobile` and anything else is `desktop-web`. The platform sets the card shape: desktop web captures get 16px corners, mobile captures 32px, and in the screenshot detail only a mobile card scales its corners with the enlarged image. Both use smooth corners where the browser supports `corner-shape`. Each variant has:

| Field | Meaning |
| --- | --- |
| `src` | Local relative path beginning with `assets/`; PNG, JPEG, or WebP |
| `width`, `height` | Original image dimensions, before viewer scaling |
| `sha256` | SHA-256 of the actual file bytes |
| `provenance.sourceRevision` | Actual captured source/build identifier |
| `provenance.device` | Device or browser viewport description |
| `provenance.runtime` | Browser, simulator, or app runtime version |
| `provenance.locale` | Actual product locale |
| `provenance.captureDate` | Actual capture date, preferably with time zone |
| `provenance.fixture` | Boolean: whether this is fixture evidence |
| `provenance.theme` | Exactly the containing variant's theme |

External URLs, absolute image paths, traversal, missing assets, and checksum mismatches are rejected. The builder does not inspect pixels, verify image dimensions, authenticate provenance, or judge whether a screenshot actually depicts the declared state. Check these before export. Do not put private absolute paths or account identifiers into public provenance.

## Optional branches

Each `branches[]` entry has a unique `id`, `from` referencing a main-graph **screen** node, nonempty `title` and `action`, `bounds: {x, y, width, height}`, nonempty `nodes`, and `edges`.

Branch nodes use global canvas coordinates. Branch edges can reference their own nodes or main nodes, but cannot depend on another collapsed branch. Main edges cannot refer to hidden branch nodes. An optional `hotspot: [x, y, width, height]` uses percentages within the source screenshot, stays within 0–100, and corresponds to a real action region; omit it when no such region exists.

`nodeAliases` optionally maps old links or short names to actual node IDs. `?node=ID` locates a node, fitting it to the available window, and expands its containing branch when needed. `?detail=ID` opens that screenshot enlarged.

## Concise layout spec (`scripts/layout.py`)

Instead of hand-computing PNG/JPEG/WebP dimensions, SHA-256 hashes, pixel coordinates, and branch bounds, you can author a concise spec JSON and run `python3 "<skill dir>/scripts/layout.py" spec.json --output journey.json --build site`:

- `schemaVersion` may be omitted in `spec.json` (`layout.py` always emits `schemaVersion: 2`).
- Put shared capture metadata under top-level `defaultProvenance` (everything except `theme`, which is filled automatically for each variant present); `layout.py` merges it into every variant and strips `defaultProvenance` from the emitted v2 `journey.json`.
- Under `screens.<key>.variants.{light,dark}`, provide only `src` (and optional per-variant `provenance` overrides); `width`, `height`, and `sha256` are computed automatically from disk.
- Put main-spine nodes in top-level `nodes` without `x`/`y`, optionally using `nextLabel` on a node to label the auto-routed edge to the next spine node (or supply `edges` without `points`).
- For **multi-lane journeys** (for example Desktop, Web, and iOS tracks in one review), supply `lanes: [...]` instead of top-level `nodes`. Each lane accepts `nodes` (required) and optional `id`, `title`, `state`, `headerId`, `headerWidth`, `platform` (`desktop-web` or `mobile`; the default for the lane's screens without their own), `edges`, and `branches`.
  - A lane with a `title` gets a left-side header node aligned to its spine, with the ID `headerId`, else `<id>-header`, else `lane-<n>-header`; it must be a CSS-safe node ID.
  - Top-level `branches` go to the lane that owns `from`. Branch edges without `points` must stay inside that lane.
  - Top-level `edges` between lanes are routed through the space between lanes and around the cards of any lane they skip. `--lane-gap` (default 104) is the minimum space; it grows when those edges and their labels need more. A top-level edge between consecutive nodes of one lane replaces their automatic link; any other edge inside a lane is drawn straight and may pass behind the cards between its ends.
  - `layout.py` writes each main node's `lane`, so lower lanes move down when an upper lane's branch expands.
- Put branches in `branches[]` without `bounds`, node `x`/`y`, or edge `points`; `layout.py` places sibling branches below the spine with guaranteed zero horizontal overlap. When a branch omits `edges`, `layout.py` connects `from` to its first node and chains consecutive branch nodes (honoring `nextLabel` on branch nodes and stripping it from emitted JSON).

```json
{
  "id": "checkout-flow",
  "title": "Checkout Flow Review",
  "subtitle": "Light & Dark captures",
  "platform": "desktop-web",
  "defaultProvenance": {
    "sourceRevision": "abc1234",
    "device": "Chrome 1280x820",
    "runtime": "Chromium 135",
    "locale": "en",
    "captureDate": "2026-12-15T12:00:00Z",
    "fixture": false
  },
  "screens": {
    "cart": {
      "title": "Cart",
      "variants": {
        "light": { "src": "assets/cart-light.png" },
        "dark": { "src": "assets/cart-dark.png" }
      }
    },
    "confirm": {
      "title": "Order confirmed",
      "variants": {
        "light": { "src": "assets/confirm-light.png" },
        "dark": { "src": "assets/confirm-dark.png" }
      }
    },
    "declined": {
      "title": "Card declined",
      "variants": {
        "light": { "src": "assets/declined-light.png" },
        "dark": { "src": "assets/declined-dark.png" }
      }
    }
  },
  "nodes": [
    { "id": "cart", "kind": "screen", "screen": "cart", "title": "Review cart", "nextLabel": "Pay" },
    { "id": "confirm", "kind": "screen", "screen": "confirm", "title": "Confirmed" }
  ],
  "branches": [
    {
      "id": "payment-error",
      "from": "cart",
      "title": "Payment error & retry",
      "action": "Card declined",
      "nodes": [
        { "id": "declined", "kind": "screen", "screen": "declined", "title": "Declined", "nextLabel": "Retry" },
        { "id": "retry-ok", "kind": "text", "title": "Retry succeeds", "state": "Returns to confirmation" }
      ]
    }
  ]
}
```

## Mapping a keel flow

| `docs/ux/flows.md` | Journey |
| --- | --- |
| A state on the happy path | A main-spine `screen` node, in order |
| The event between two happy-path states | `nextLabel` on the earlier node |
| An unhappy state (error, empty, offline, limit) | A `branch` from the state it leaves, `action` = the event, `tone: error` on failure edges |
| A retry or "back to" transition | A branch edge back to the main node |
| A state that is a decision, not a screen | A `decision` node |
| A state not captured | A `text` node titled "Not captured", with the reason in `state` |
