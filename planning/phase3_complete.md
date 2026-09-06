# Phase 3 Completion — Homepage

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** created together with this artifact (Phase 3 commit)

## What was implemented

The complete production homepage at `/` (spec §9–§15), in the exact section
order: Hero → Services overview → Free initial consultation (dark) →
How I Work → Selected Work preview → About → Final CTA. All copy is the final
approved spec copy, supplied as structured context from `core/views.py` and
rendered through the reusable Phase 2 components. All Phase 2
placeholder/demo homepage content removed. Page title uses the spec §51
homepage title. Canonical case-study routes
(`/work/engineering-document-workflow-system/`,
`/work/sales-engineering-platform/`) were added as minimal shell placeholders
so homepage links resolve; full content remains Phase 5.

## Homepage sections

1. **Hero** — eyebrow, spec H1 (single H1 on the page), supporting copy,
   primary CTA → `/contact/`, secondary CTA → `/services/`, reassurance line.
   CSS-only motif: three 1px hairlines (`bg-line`), `lg`-only, `aria-hidden`.
   Desktop hero height verified at 79% (1024px) / 79% (1440px) / 80% (1920px)
   of the first viewport (spec band 75–85%); mobile H1 + primary CTA sit
   within the first viewport (CTA bottom 769px/844 at 360px, 721px/844 at
   390px).
2. **Services overview** — four `service-card` instances with monospace
   `01 / BUSINESS SYSTEMS` … `04 / EXISTING SYSTEMS` identifiers, linking to
   the Phase 4 anchors (`/services/#business-systems|#automation|
   #technical-software|#existing-systems`).
3. **Free initial consultation** — reusable dark CTA section (`on-dark
   bg-dark`) with the three-paragraph §11 body, `Discuss your process` →
   `/contact/`, no-obligation support line. Verified the only major dark
   full-width section in `main` (computed `bg-dark` count = consultation +
   footer only).
4. **How I Work** — ordered list of the five spec stages with exact copy;
   strong accent monospace numbers; hairline top borders; no icons. Columns:
   1 (mobile) / 2 (sm–md) / 3 (lg, 1024px) / 5 (xl, 1440px+).
5. **Selected Work preview** — two `case-study-card`s (category, title,
   summary, capability tags) with canonical Phase 5 destinations, plus
   `View all selected work →` → `/work/`.
6. **About** — the four-paragraph §14 biography at reading width. No
   portrait: no approved portrait asset exists; section complete without one.
7. **Final CTA** — light-surface CTA (new `variant="light"` in `cta.html`;
   dark remains reserved for §11), `Book a free consultation` → `/contact/`.

## Key files changed/created

- Changed: `templates/core/home.html` (full rewrite), `core/views.py`
  (structured homepage context; demo `caps` removed; case-study placeholder
  view factory), `core/urls.py` (two canonical case-study placeholder
  routes), `templates/partials/cta.html`, `templates/partials/components/
  section-heading.html`.
- Created: `templates/core/case_study_placeholder.html`,
  `core/tests/test_home.py` (21 tests).
- Untouched: all `planning/` files (verified via `git diff`), shell/nav/
  footer/mobile-nav, `static/src/app.css` (no changes needed), `app.js`,
  contact app, models/migrations.

## Reusable components reused/extended

- Reused as-is: `button.html`, `eyebrow.html`, `service-card.html`,
  `case-study-card.html`, `.container-page`, `.section`, `.card`, `.tag`,
  `.on-dark` system, focus/reduced-motion behaviour.
- Extended (backward-compatible, existing component tests unchanged):
  `cta.html` gained `copy_paragraphs` (multi-paragraph body), `heading_id`
  (unique H2 ids — the partial is used twice on the page), and
  `variant="light"`; `section-heading.html` gained optional `heading_id` for
  `aria-labelledby` targets.

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **76 passed** (55 prior + 21 new) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | success (minified) |
| Routes | curl | `/` `/services/` `/work/` `/work/engineering-document-workflow-system/` `/work/sales-engineering-platform/` `/contact/` `/privacy/` all 200 |

New homepage tests cover: 200; single H1 with exact copy; spec §51 title;
all eyebrows/H2s present in document order; exact hero/support/reassurance,
consultation, stage, case-study and biography copy; all four service anchors;
all CTA destinations; canonical work URLs; one dark section; no
`<img`/`<svg>` in main; no placeholder/demo text; no external URLs; unique
`aria-labelledby` targets; placeholder routes resolve with a single H1.

## Responsive / accessibility / browser checks actually performed

Playwright + Chromium against `manage.py runserver` (script
`/tmp/pwtest/validate_p3.js`, screenshots `/tmp/pwtest/shots/p3-home-*.png`):

- No horizontal overflow (`scrollWidth == clientWidth`) at **360, 390, 768,
  1024, 1440, 1920px** on `/` and both case-study routes; full-page
  screenshots captured.
- Hero: H1 + both CTAs fully within the first viewport at 1440×900; hero
  height 79% at 1024/1440, 80% at 1920; mobile primary CTA visible above the
  fold at 360/390px.
- Computed styles: zero gradients and zero box-shadows in main/header;
  exactly one dark section, `#1B211E`; H1 IBM Plex Sans 86.4px at 1440;
  eyebrows JetBrains Mono; three 1px hairlines render desktop-only.
- Keyboard: skip link is the first tab stop; Enter moves focus to
  `#main-content`; all 16 tab stops show a visible outline.
- Mobile menu unchanged: collapsed on load, opens via toggle with correct
  `aria-expanded` (Phase 2 behaviour preserved).
- JS disabled: H1 present, mobile panel rendered open, all 7 sections
  present.
- Console: no errors/page errors anywhere in the sweep; zero external
  network requests.
- Stage grid columns verified: 1/2/3/5/5 at 360/768/1024/1440/1920.

## Deviations and assumptions

1. **Canonical case-study placeholder routes added** (200, shell + title
   only) so homepage links do not dead-end; content is Phase 5. Explicitly
   permitted by the Phase 3 criteria.
2. **Homepage `<title>`** set to the spec §51 value; no further SEO work
   (Phase 10).
3. **How I Work uses lg:grid-cols-3 → xl:grid-cols-5** (not lg:5): spec says
   five columns "where practical"; at 1024px five columns measured cramped,
   1440px+ renders five.
4. **Hero desktop height tuned to the 75–85% band** via a `max-w-[60rem]`
   heading measure (single homepage composition class; no design-system
   change) and mobile hero padding `py-14` so the primary CTA clears the
   mobile fold with margin.
5. **No portrait added** — no approved portrait asset exists.

## Remaining risks / deferred items

- Pixel-level aesthetic review of the captured screenshots is the owner's
  call (agent cannot visually render images); design criteria verified via
  computed styles and geometry.
- Firefox/WebKit not tested (Phase 12 gate).
- Case-study placeholder pages intentionally minimal; replaced in Phase 5.