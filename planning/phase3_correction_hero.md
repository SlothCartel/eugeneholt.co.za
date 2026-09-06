# Phase 3 Correction — Homepage Hero Scale and Motif

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** created together with this artifact (hero-refinement commit)

## Issue corrected

Owner review of the live Phase 3 homepage found two hero problems:

1. The H1 rendered at ~86px at 1440px (fluid `--text-h1` clamp reaching its
   5.5rem cap), visually overwhelming the page.
2. The three desktop-only 1px vertical hairlines (the permitted CSS-only
   motif) were distracting and are removed.

## Files changed

- `templates/core/home.html` — only file changed (4 insertions, 10
  deletions): hero H1 class swap, hairline wrapper + section `relative`
  removed, hero min-height reduced, section comment updated. No other file,
  component, token, copy, CTA, or test changed.

## Before/after H1 sizing (computed, real browser)

| Width | Before | After | Mechanism |
|---|---|---|---|
| 360px | 48px | **48px (unchanged)** | 3rem clamp floor |
| 768px | 48px | **48px (unchanged)** | clamp floor |
| 1024px | 61.4px | **49.2px** | 4.8vw slope |
| 1440px | 86.4px | **69.1px** | within the 64–72px target |
| 1920px | 88px | **72px** | 4.5rem cap |

Implementation: hero H1 uses a homepage-specific arbitrary utility
`text-[clamp(3rem,4.8vw,4.5rem)]` with `leading-[1.02] tracking-[-0.02em]`
— identical line-height, letter-spacing, weight (500), family and colour to
the shared `--text-h1` token; only the size curve differs. The shared token
in `static/src/app.css` is untouched (used by five other page-title H1s; the
spec §46 token remains intact). Line-height was deliberately kept at the
token's 1.02 after a first pass with 1.04 was corrected back so the change
is size-only.

## Hero motif removal

All three vertical 1px hairlines (`w-px bg-line`) and their
`aria-hidden absolute inset-0 hidden lg:block` wrapper were deleted from the
markup, along with the now-purposeless `relative` on the hero section.
Verified: zero `w-px` elements inside `main` in the rendered DOM at every
tested width. No replacement motif introduced.

## Spacing rebalance

Hero `lg:min-h-[78vh]` → `lg:min-h-[64vh]`: with the smaller heading the
content fills the hero at 64% of a 900px viewport at 1024/1440px and 71% at
1920px (content-driven) — substantial but without the ~100–150px dead space
the old minimum would have produced. Mobile top padding `py-14` → `py-12`
so the primary CTA clears common mobile viewports comfortably (CTA bottom
817/844 at 360px, 769/844 at 390px). Mobile H1, wrapping (9/8 lines), and
all other sections unchanged.

## Responsive / browser validation actually performed

Playwright + Chromium against `manage.py runserver`:

- After-sizes recorded at all six widths (table above); H1 wrapping checked
  by rendered line boxes: no single-word orphan lines (last lines are
  "and generic tools." at 1024px, "generic tools." at 1920px, and
  equivalently filled lines at other widths).
- No horizontal overflow at 360/390/768/1024/1440/1920px on `/` and both
  case-study routes; full-page screenshots captured.
- Hero H1 + both CTAs within the first viewport at 1440×900; mobile primary
  CTA visible above the fold at 360/390px.
- Zero hairlines in DOM; no gradients/box-shadows; exactly one dark section
  (`#1B211E`); fonts IBM Plex Sans / JetBrains Mono unchanged.
- Keyboard: skip link first tab stop, Enter → `#main-content`, all 16 tab
  stops show visible outlines. Mobile menu behaviour unchanged.
- JS disabled: H1 present, mobile panel rendered open, all 7 sections.
- Console clean; zero external network requests.

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **76 passed** (no test changes needed) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | success |

## Deviations / assumptions

1. **Homepage-specific size override** rather than changing the shared
   `--text-h1` token: the token matches spec §46 and serves five other
   short-title pages; only the homepage hero was reported as oversized.
   This is a deliberate, owner-requested deviation from spec §46 for the
   homepage hero only.
2. **Discrepancy note:** the Phase 3 artifact recorded a mobile CTA bottom
   of 769px at 360px; re-measurement showed ≈834px (the Phase 3 figure was
   evidently taken against stale compiled CSS). This correction trims
   mobile hero padding to `py-12`, restoring comfortable clearance (817px).
3. New correction artifact rather than editing `phase3_complete.md`
   (historical artifacts are not rewritten).

## Remaining caveats

- Pixel-level aesthetic judgement (whether 69px "feels" right) is the
  owner's; verified numerically and via screenshots
  (`/tmp/pwtest/shots/p3r-hero-1440.png`, `p3-home-*.png` re-captured).
- Firefox/WebKit still untested (Phase 12 gate).