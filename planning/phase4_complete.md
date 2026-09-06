# Phase 4 Completion — Services Page

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** created together with this artifact (Phase 4 commit)

## What was implemented

The complete production `/services/` page (spec §16–§22) in the exact spec
order: Hero → Custom Business Systems → Process & Workflow Automation →
Technical & Engineering Software → Existing System Improvement →
Focused-service qualification → Free consultation. All copy is the final
approved spec copy, verbatim, supplied as structured context from
`core/views.py` and rendered through reusable Phase 2/3 components. The
Phase 1 placeholder content is fully removed. Page title uses the spec §51
value. No homepage, shell, token, URL, model or migration changes.

## Sections implemented

1. **Hero (§16)** — eyebrow `SERVICES`, spec H1 (single H1), two-paragraph
   approved body, primary CTA `Book a free consultation` → `/contact/`.
   Restrained `py-12 md:py-24` composition (no homepage-style min-height /
   vertical centring). Per owner approval, the H1 uses the same corrected
   size curve as the Phase 3 hero refinement
   (`text-[clamp(3rem,4.8vw,4.5rem)] leading-[1.02] tracking-[-0.02em]`):
   69.12px at 1440px, matching the homepage hero (69.12px).
2. **Four service sections (§17–§20)** — editorial layout (not generic
   cards): full-width sections separated by 1px hairlines; 12-col desktop
   grid with monospace accent number + H2 in the left column, description /
   suitable-for / typical situation / what-Eugene-provides in a
   reading-width right column. Suitable-for lists: 2-column grid from `sm`,
   hairline-separated items. Exact approved copy for all 4 descriptions,
   all 31 suitable-for items, all situations and all provides blocks.
   Canonical anchors: `#business-systems`, `#automation`,
   `#technical-software`, `#existing-systems` (each `id` exactly once, with
   `scroll-mt-20`).
3. **Focused service (§21)** — deliberately quiet: white `bg-surface` band
   between hairlines, `text-h3`-scale H2, reading-width copy, no eyebrow,
   no CTA. Qualifies enquiries without dominating; introduces no new
   services.
4. **Free consultation (§22)** — reusable dark CTA partial (`on-dark
   bg-dark`), eyebrow `START HERE`, exact H2 + four approved paragraphs,
   CTA → `/contact/`. Verified the only major dark full-width section in
   `main` (bg-dark count = consultation + footer only).

## Canonical anchors

`business-systems`, `automation`, `technical-software`, `existing-systems`
— all present exactly once, all reachable directly (see browser checks).
Sticky-header-safe navigation is CSS-only: `scroll-mt-20` (80px > 64px
header) on each section; no JavaScript.

## Key files changed/created

- Changed: `templates/core/services.html` (full rewrite),
  `core/views.py` (added `SERVICES_PAGE` structured spec context; extended
  `services()` view — no other views/URLs touched).
- Created: `templates/partials/components/service-section.html`,
  `core/tests/test_services.py`.
- Untouched: homepage and all other templates, `static/src/app.css`
  (zero design-system changes; `scroll-mt-20` is a stock Tailwind
  utility), `planning/` (verified untouched), models/migrations/URLs,
  contact app.

## Components reused/extended

Reused as-is: `eyebrow.html`, `button.html`, `cta.html` (dark variant),
`container-page`, `.section`, `.eyebrow`, global focus/reduced-motion
system. Created one page-scope component (`service-section.html`) so the
template loops over four context dicts.

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **96 passed** (76 prior + 20 new Phase 4 tests) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | success (37ms) |

New tests (`core/tests/test_services.py`) cover: 200; spec §51 title;
single H1 with exact copy; all markers in spec order; exact anchor
openings with `scroll-mt-20`, each id unique; four H2s in order with mono
01–04 labels; full approved per-service copy (description, every
suitable-for item, situation, provides); scannable two-column suitable-for
lists (×4); business-problem-before-technology ordering; focused-service
section copy; consultation copy + CTA; one dark section; homepage →
anchor cross-page resolution; no placeholders; no `<img>`/`<svg>`; no
external URLs; unique aria-labelledby targets; no generic service
headings (heading-scoped, since §21 body legitimately mentions "IT
support provider" in qualifying copy). Existing homepage anchor-link test
(`test_home.py`) passes untouched.

## Responsive / accessibility / browser checks actually performed

Playwright + Chromium against `manage.py runserver` (script
`/tmp/pwtest/validate_p4.js`, screenshots `/tmp/pwtest/shots/p4-*.png`):

- No horizontal overflow (`scrollWidth == clientWidth`) at **360, 390,
  768, 1024, 1440, 1920px** on `/services/`; full-page screenshots.
- Services H1 at 1440px = 69.12px (owner-approved corrected curve; equal
  to homepage hero).
- Direct navigation to each `/services/#anchor`: computed
  `scroll-margin-top` = 80px on all four sections; every section heading
  lands well clear of the sticky header (heading top ≈244px vs header
  bottom 65px).
- Homepage → services click-through: each of the four service-card links
  navigates to the corresponding section with the heading unobscured.
- Homepage non-regression: H1 69.12px unchanged, zero hairlines in main,
  full-page screenshot captured.
- Keyboard: first tab stop is the skip link; tabbed links show a visible
  2px accent `:focus-visible` outline (rgb(49,92,76)); both main CTAs are
  full-height touch targets.
- JS disabled (real no-JS context at 390px): H1, all four anchors and the
  dark consultation section all present — page fully usable.
- Console: no errors/page errors; **zero external requests** across the
  run; zero gradients/box-shadows in main at all widths.
- Heading hierarchy coherent (one h1 → five h2 sections → h3 sub-labels).

## Homepage → Services anchor confirmation

Verified two ways: `test_home.py::test_service_cards_with_phase4_anchor_links`
(all four `href="/services/#…"` links) + new cross-page test asserting
each anchor resolves on the Services page + real-browser click-through of
each homepage card (all land with headings clear of the sticky header).
Homepage file itself required **no changes**.

## Deviations and assumptions

1. **Services H1 uses the homepage-corrected size curve** rather than the
   full `--text-h1` token — explicitly requested by the owner at approval
   ("the same correction as the Phase 3 correction"). Shared token in
   `static/src/app.css` untouched.
2. **Consultation section uses the dark CTA variant** — the site's
   established treatment for the free-consultation conversion moment;
   approved in the plan.
3. **Heading-scoped forbidden-service test** rather than whole-page: the
   approved §21 qualifying copy legitimately says "I do not position
   myself as a general IT support provider…" in body text, so "IT
   support" etc. are only forbidden as headings.
4. `scroll-mt-20` (80px) assumed sufficient for the 64px header — verified
   in-browser at 1440px for all four anchors and every homepage
   click-through.

## Remaining risks / deferred items

- Pixel-level aesthetic judgement remains the owner's call; computed-style
  and geometry checks plus full-page screenshots at all six widths were
  used in place of visual rendering (`/tmp/pwtest/shots/p4-*.png`).
- Firefox/WebKit untested (Phase 12 gate requires Chromium + Firefox).
- Services page SEO/description metadata beyond the §51 title is Phase 10.
- Playwright/Chromium remains an ad-hoc `/tmp` validation install, not a
  project dependency.