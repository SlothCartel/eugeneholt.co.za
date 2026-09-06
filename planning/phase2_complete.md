# Phase 2 Completion — Design System and Global Shell

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** recorded at the end of this file (created with the Phase 2 commit)

## What was implemented

- Central design-token system in `static/src/app.css` (Tailwind 4 CSS-first
  `@theme`): all spec §43 colours, both font families, containers
  (`max-w-content` 1280px, `max-w-reading` 768px), the full §46 type scale,
  and radii (cards 8px, buttons 6px). No one-off colour values elsewhere.
- Self-hosted fonts: IBM Plex Sans 400/500/600 and JetBrains Mono 400/500
  (latin-subset woff2) under `static/fonts/`, loaded via `@font-face` with
  `font-display: swap`. Zero runtime font-CDN requests (verified in a real
  browser network log). Both OFL licences vendored alongside the files.
- Component classes in `@layer components`: `.container-page` (20/24/32/48px
  padding), `.reading-width`, `.section` (72/96/120px rhythm), `.eyebrow`,
  `.btn` + `.btn-primary`/`.btn-secondary` (12px 18px, ≤200ms transitions,
  hover translate 1px, disabled states), `.link-text`, `.card`, `.tag`,
  `.field` + `.field-error` (48px min height, 140px textarea, 2px accent
  focus ring), `.nav-link`, sticky header treatment, `.skip-link`.
- Global focus state: 2px accent `:focus-visible` outline with a light
  variant on dark surfaces; transitions disabled under
  `prefers-reduced-motion: reduce`.
- Completed `templates/base.html` shell: skip link (first focusable
  element) → sticky header (wordmark + desktop nav + mobile nav) →
  `<main id="main-content" tabindex="-1">` → footer → deferred
  `static/src/app.js`.
- Responsive desktop/mobile navigation with `aria-current="page"` state;
  mobile panel (Home/Services/Selected Work/Contact/Free Consultation) with
  `aria-expanded`/`aria-controls`, rendered open without JS and managed by
  JS when available (Escape closes and returns focus; no focus trap).
- Minimal vanilla JS (`static/src/app.js`, no dependencies): menu toggle and
  `.is-scrolled` sticky treatment (1px border + backdrop blur after
  scrolling past 8px).
- Placeholder pages updated only to exercise the shell (container/section/
  eyebrow/heading conventions; the home placeholder demonstrates the
  service-card, case-study-card and CTA components with placeholder-safe
  text). No Phase 3–5 content implemented.

## Reusable components created

`templates/partials/nav.html`, `mobile-nav.html`, `footer.html`, `cta.html`
and `partials/components/`: `button.html`, `eyebrow.html`,
`section-heading.html`, `service-card.html`, `case-study-card.html`,
`form-field.html`, `form-error.html`.

## Key files changed/created

- Changed: `static/src/app.css`, `templates/base.html`,
  `templates/core/{home,services,work,privacy}.html`,
  `templates/contact/contact.html`, `core/views.py` (one-line demo
  capability list for the placeholder card component).
- Created: `static/fonts/` (5 woff2 + 2 OFL licences), `static/src/app.js`,
  all `templates/partials/**`, `core/tests/test_shell.py`,
  `core/tests/test_components.py`.
- Untouched: `templates/errors/*.html` (already compatible with the shell),
  all existing `planning/` files, models/migrations/settings/URLs.

## Font implementation/source details

- Source: `@fontsource` npm-distribution woff2 builds of the official
  open-licensed families (`@fontsource/ibm-plex-sans@5.3.0`,
  `@fontsource/jetbrains-mono@5.2.8`), downloaded once and vendored in Git.
  Both are SIL OFL 1.1 (IBM Plex © IBM Corp.; JetBrains Mono © JetBrains);
  licence texts are committed in `static/fonts/`.
- Only latin subsets are shipped (site is English): ~114KB total for
  5 weights.
- Assumption: JetBrains Mono weights 400 + 500 (spec gives weights only for
  IBM Plex Sans); mono is limited to eyebrows/numbering/metadata per §42.

## Responsive / accessibility validation performed (real browser)

All checks below were executed with Playwright + Chromium against
`manage.py runserver`, not assumed:

- Viewport sweep at **360, 390, 768, 1024, 1440, 1920px** across all five
  public routes: `document.scrollWidth <= clientWidth` at every combination
  (no horizontal overflow); full-page screenshots captured.
- Network log: every `.woff2` request resolved to `/static/fonts/…`; **zero
  non-local requests** across the entire run (no Google Fonts/CDN calls).
- `document.fonts`: IBM Plex Sans 400/500/600 and JetBrains Mono 400/500 all
  load as real web fonts.
- Keyboard: skip link is the first tab stop with a visible 2px outline;
  Enter moves focus to `#main-content`; full desktop tab sequence shows
  visible outlines on every stop.
- Mobile menu (360px, JS on): collapsed on load; toggle visibly focused;
  opens with Enter (`aria-expanded=true`, panel visible); Tab flows into the
  panel; Escape closes it and returns focus to the toggle; pointer
  open/close verified; icon state reflects open/closed.
- JS disabled (real no-JS context): mobile panel renders open in the header
  flow, fully navigable, and links work.
- Sticky header: `position: sticky`; after scrolling, `.is-scrolled` adds a
  1px bottom border and `backdrop-filter: blur(8px)` over a slightly
  translucent background.
- Reduced motion (emulated): button and header transition durations
  resolve to 0s.
- Focus on dark surface (footer link): outline resolves to
  `rgb(246,245,241)` against `#1B211E`.
- Console: no errors or page errors on any route.
- Computed-style design checks: body background/text colours, primary
  button (accent bg, white text, 6px radius, 12px/18px padding, no shadow),
  service card (1px `#D8D8D2` border, 8px radius, white surface, no shadow),
  eyebrow (JetBrains Mono, uppercase, 0.08em tracking), footer/CTA dark
  surface, container paddings 20/24/32/48px at the correct breakpoints,
  section rhythm 72/96/120px, H1 clamp behaviour, and **no gradients or
  box-shadows on any element** on `/` and `/services/`.
- WCAG contrast computed numerically for 13 shell pairs — all ≥ 4.5:1
  (lowest: secondary text 5.49:1; most pairs ≥ 7:1).
- Screenshots saved (not committed): `/tmp/pwtest/shots/home-{360,390,768,
  1024,1440,1920}.png`, `scrolled-1024.png`, `footer-focus.png`.

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **55 passed** (11 Phase 1 + 44 new Phase 2) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | success (v4.3.3, minified) |
| Routes | curl + browser | `/` `/services/` `/work/` `/contact/` `/privacy/` all 200 |

## Deviations and assumptions

1. **Eyebrow size fixed at 0.8125rem** (spec allows 0.75–0.8125rem).
2. **JetBrains Mono weights 400/500** — spec gives weights only for Plex Sans.
3. **Latin-subset woff2 only** — English site; keeps the payload ~114KB.
4. **Footer LinkedIn link omitted** — final URL is explicitly a §78 launch
   checklist item; a dead placeholder link would violate the spec's
   meaningful-link-text rule. Add at launch.
5. **Sticky interpretation**: header is `position: sticky` from the start
   (solid background); the scrolled treatment (1px border + subtle
   translucent/backdrop state) appears after scrolling past 8px. Without JS
   the header is still sticky with a solid background — no broken state.
6. **Mobile menu no-JS fallback**: the panel is rendered open in markup and
   JS collapses it on load. This keeps the site fully navigable without JS
   (required by Phase 3's JS-disabled criterion); the trade-off is a brief
   visible panel on mobile before the deferred script runs.
7. **`core/views.py` home view** gained a one-line demo context (list of
   capability strings) so the case-study-card component is exercised on the
  placeholder home page. No domain behaviour changed.
8. **`supports-[backdrop-filter]:` arbitrary variants inside `@apply` do not
   compile in Tailwind 4.3.3** — replaced with a plain-CSS `@supports`
   wrapper (verified compiled output).

## Remaining risks / deferred concerns

- Human pixel-level aesthetic review: screenshots were captured for every
  breakpoint, but the implementing agent could not visually render images in
  this session; the design criteria were instead verified through computed
  styles (colours, radii, shadows, gradients, spacing, fonts). The owner
  should eyeball the screenshots/pages before Phase 3.
- Playwright/Chromium was installed ad hoc in `/tmp` for validation and is
  not a project dependency; Firefox/WebKit were not tested (Phase 12 gate
  requires Chromium + Firefox).
- Form-field/error-state components are validated through rendering tests
  and a demo form; real contact-form usage arrives in Phase 6.
- Admin pages use Django's default styling; the Phase 2 design system is
  intentionally not applied to the admin.