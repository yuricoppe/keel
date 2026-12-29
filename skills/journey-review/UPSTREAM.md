# Upstream

Vendored from [OffloopHQ/ui-journey-review](https://github.com/OffloopHQ/ui-journey-review), commit `1564934` (2026-12-20), MIT licence, copyright (c) 2026 BIAsia. The licence notice is in keel's `NOTICE`.

Files taken: `skills/ui-journey-review/scripts/build.py`, `layout.py`, `journey.js`, `journey.css`. Format guidance in `references/format.md` is adapted from `references/journey-format.md` and `references/capture-and-review.md`. `capture.cjs` and `test_journey.py` are keel's.

## keel patches

Each patch is marked `keel patch` in the code.

1. **One theme is enough.** Upstream requires a light and a dark capture of every screen. keel accepts one or both (`build.py` validation, `layout.py` hydration), and the viewer shows the one theme and hides the theme switch when every screen has a single theme (`journey.js`).
2. **No bundled font.** The Mona Sans font file is not vendored; the viewer uses the system font stack (`journey.css`), and the builder no longer copies or preloads a font (`build.py`). The export still makes no remote requests.
3. **No middle dots** in strings the viewer shows, replaced by hyphens.

## Updating

Copy the four files from a newer upstream commit, re-apply the patches above (search for `keel patch`), run `python3 -m unittest test_journey` in `scripts/`, and update the commit here.
