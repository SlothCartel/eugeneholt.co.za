# Phase 5 Completion — Selected Work

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** created together with this artifact (Phase 5 commit)

## What was implemented

- **`/work/` (spec §23):** eyebrow `SELECTED WORK`, exact H1
  *"Examples of systems built around real business processes."*, exact intro
  copy, spec §51 page title (`Selected Software Engineering Work | Eugene
  Holt`). Exactly the two launch case studies, stacked vertically
  (`max-w-3xl`), reusing the approved `case-study-card` component
  (§13 card copy). No screenshots, frames or tech-first presentation.
- **`/work/engineering-document-workflow-system/` (spec §24):** complete —
  category `ENGINEERING / INTERNAL BUSINESS SYSTEM`, H1, summary, Context,
  The Problem, The Solution, Key Capabilities (7 items), My Involvement
  (full-lifecycle ownership verbatim), Outcome, Technical Note
  (`Python / Django / PostgreSQL / HTMX / Docker / Linux`), CTA
  *"Have a similar internal process?"* → **Discuss it with me** → `/contact/`.
- **`/work/sales-engineering-platform/` (spec §25):** complete — category
  `ENGINEERING / SALES & TECHNICAL PLATFORM`, H1, summary, all sections, Key
  Capabilities (9 items), My Involvement, Outcome, Technical Note
  (`Python / Django / PostgreSQL / HTMX / Docker / Linux / Nginx`), CTA
  **Discuss a similar system** → `/contact/` (spec defines a label only; no
  heading invented).
- All copy is the final approved spec wording, verbatim, held as structured
  context in `core/views.py` (same pattern as the Phase 3/4 page contexts).
- Phase 3 placeholder template deleted; both canonical Phase 3 URLs and URL
  names preserved and now served by a real shared view. No migrations, no
  models, no CMS, no new dependencies, no JavaScript added.

## Reusable case-study structure

- One shared template, `templates/core/case_study.html`, driven by a
  per-study data dict (`slug, category, title, summary, sections[],
  capabilities[], tech_note, cta{}`) looked up by slug in a single
  `case_study()` view (unknown slug → 404). A future case study = one new
  dict + one URL line; no redesign. Version-controlled data, no CMS.
- Reused as-is: `eyebrow.html`, `button.html`, `case-study-card.html`,
  `.container-page`, `.section` rhythm, `.reading-width`, hairline lists
  (service-section treatment), global focus/reduced-motion system. No
  design-system (`static/src/app.css`) changes.

## Key files changed/created

- Changed: `templates/core/work.html` (rewrite), `core/views.py`
  (WORK_PAGE + two case-study dicts + `case_study()` view; placeholder
  factory removed), `core/urls.py` (canonical routes → shared view, names
  unchanged), `core/tests/test_home.py` (stale `Placeholder` class/test
  names renamed only; assertions unchanged).
- Created: `templates/core/case_study.html`, `core/tests/test_work.py`
  (38 tests).
- Deleted: `templates/core/case_study_placeholder.html`.
- Untouched: homepage, services, shell/nav/footer, `static/src/app.css`,
  `app.js`, contact app, models/migrations, all `planning/` files
  (verified: zero-diff `git diff -- planning/`).

## Confidentiality / anonymity validation

- The client name appears **only** in `planning/spec.md` (protected, never
  rendered); it was not propagated into any code, template, test, metadata
  or URL. Case Study 2 describes only "the business/organisation" per the
  approved wording — no client name, identifying URLs, branding, pricing,
  internal names, dates or metrics.
- Automated guard: `FORBIDDEN_CLIENT_TOKENS` (`FanMovement`,
  `Fan Movement`) asserted absent from both case-study pages and the work
  index; real-browser sweep asserted absence from the rendered HTML of all
  six public pages.
- No fake metrics, percentages, user counts, testimonials or dates anywhere.

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **134 passed** (96 prior + 38 new Phase 5) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | success (37ms) |

New tests cover: `/work/` + both case studies 200; single exact H1 per
page; §51 index title; exactly two launch cards with §13 card copy and
correct hrefs; case-study section headings present in spec order; verbatim
summary/section paragraphs; all 7 + 9 capabilities; involvement/outcome
copy; technical note present and rendered as a small monospace paragraph
(never an h1/h2); CTAs → `/contact/`; route names canonical; homepage and
work-index links resolve cross-page; placeholder copy absent; anonymity
tokens absent; no `<img>`/`<svg>` in main; no external URLs; unique
aria-labelledby target; nav `aria-current` intact.

## Responsive / accessibility / browser checks actually performed

Playwright + Chromium against `manage.py runserver`
(`/tmp/pwtest/validate_p5.js`, screenshots `/tmp/pwtest/shots/p5-*.png`):

- No horizontal overflow (`scrollWidth == clientWidth`) at **360, 390,
  768, 1024, 1440, 1920px** on `/work/` and both case studies; full-page
  screenshots captured.
- H1 69.12px at 1440px on all three pages (owner-approved corrected curve,
  matching homepage/services heroes); IBM Plex Sans headings.
- Zero gradients/box-shadows in main; heading hierarchy coherent
  (one h1; case studies: 5–6 h2 sections, mono h3 labels for capabilities
  and technical note).
- Technical note measured 14px JetBrains Mono vs 69.12px H1 — visibly
  subordinate, exactly once per page, never a heading.
- Keyboard: skip link first tab stop, Enter → `#main-content`; all 7 tab
  stops show a visible 2px outline. Mobile menu opens/closes correctly
  (Phase 2 behaviour preserved).
- Navigation click-throughs: homepage → both case studies, `/work/` → both
  case studies, case study → `/contact/` — all land on the correct pages.
- JS disabled (real no-JS context, 390px): all three pages render complete
  (H1, sections, capability lists, CTA where specified).
- Console: no errors/page errors on any page/width; **zero external
  network requests**.
- Homepage/Services non-regression sweep: no overflow, no console errors
  at 360/768/1440/1920px; screenshots captured (`p5-nonreg-*.png`).

## Deviations and assumptions

1. **`/work/` and case-study H1s use the owner-approved corrected size
   curve** (`text-[clamp(3rem,4.8vw,4.5rem)]`, per the Phase 3 correction
   and Phase 4 precedent) rather than the raw `--text-h1` token. Shared
   token untouched.
2. **Index cards stacked vertically at `max-w-3xl`** — spec §23 says
   "vertically"; card component reused unchanged (mission: reuse existing
   card/design language).
3. **Case Study 2 CTA renders button-only** (no heading) — the spec
   defines a label only; no heading was invented.
4. **Small "← Selected work" back-link** added at the top of each
   case-study header — navigational affordance only, approved in the plan.
5. **`test_home.py` placeholder-route tests renamed** (class and one test
   method) to drop stale "placeholder" naming; assertions unchanged.

## Remaining risks / deferred items

- Pixel-level aesthetic judgement remains the owner's call; computed-style
  and geometry checks plus full-page screenshots at all six widths were
  used in place of visual rendering.
- Firefox/WebKit untested (Phase 12 gate requires Chromium + Firefox).
- SEO metadata beyond the §51 work-index title (descriptions, canonical
  tags, OG) is Phase 10, per the task's out-of-scope list.
- Only two case studies exist by design (spec §26 allows 4–6 over time).