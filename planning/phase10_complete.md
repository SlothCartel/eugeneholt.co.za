# Phase 10 Completion — SEO, Metadata and Public-Site Polish

**Status:** Complete (all achievable green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** see git log immediately following this artifact's parent commit (artifact committed separately, per Phase 6/7/9 precedent)

## What was implemented

### Metadata architecture (`core/seo.py` + context processor)

- Single source of truth `core/seo.py`: `PAGE_META` (route name → title/description), `case_study_meta()` (title/description derived from the approved case-study dicts), `SITEMAP_PATHS`, `ROBOTS_TXT`, `structured_data()`/`JSON_LD`.
- `core.context_processors.site` resolves the current page's meta by resolved URL name (case studies via the resolver slug + `CASE_STUDIES_BY_SLUG`), and exposes `SITE_ORIGIN`, `CANONICAL_URL` (= `SITE_ORIGIN` + exact `request.path`; request Host never trusted), `OG_IMAGE_URL` and `JSON_LD`. Templates contain no metadata literals.
- `base.html` renders description/canonical/OG/Twitter from `meta` inside an overridable `{% block seo %}`; a `{% block robots %}` override point carries noindex metas. Non-indexable pages (contact success, 404, 500) simply have no `meta` context → no SEO tags at all.

### Canonical origin

- `SITE_ORIGIN = "https://eugeneholt.co.za"` in `config/settings/base.py` (env-overridable `DJANGO_SITE_ORIGIN`); apex, HTTPS, no `www`. Every canonical/OG/JSON-LD/sitemap/robots URL derives from it. `ADMIN_URL` was moved from an inline env read in `config/urls.py` into settings (same env var, same default) so the URL config and the noindex middleware share one value — behaviour preserved.

### Titles / descriptions (all unique, all derived from approved copy)

| Page | Title | Description basis |
|---|---|---|
| `/` | spec §51 title | spec §51 homepage description (verbatim) |
| `/services/` | spec §51 title | approved services-page hero (four service categories, free consultation) |
| `/work/` | spec §51 title | approved §23 intro (problem/system/involvement, full lifecycle) |
| both case studies | existing unique `{{ study.title }} \| Eugene Holt` | approved public summaries (verbatim) |
| `/contact/` | spec §51 title | approved §27 copy (free consultation, up to one hour) |
| `/privacy/` | existing "Privacy Policy \| Eugene Holt" | approved §58 processing summary |
| `/contact/thanks/`, 404, 500 | own titles | none — non-indexable |

No keyword stuffing; no geography beyond the already-approved "South Africa"; no placeholder text; no private details.

### Open Graph / Twitter-X

- `og:title/description/type/url/site_name/image` + `og:image:width/height/alt` on every indexable page; `og:type = website` everywhere — **including case studies**, because no publication dates exist, so `article` is not semantically justified (documented decision per Phase 10 spec).
- `twitter:card = summary_large_image` + title/description/image. **No `twitter:site`/`twitter:creator` handle — none exists, none invented.**
- All image URLs absolute HTTPS pointing at the committed OG image.

### Structured data

- Global JSON-LD in `base.html` (`<script type="application/ld+json">`, serialised once with deterministic key order): `@graph` with **Person** (name, `@id`, site URL, `jobTitle: "Software Engineer"`, `addressCountry: "ZA"` only) and **ProfessionalService** (name, URL, description, `areaServed: South Africa`, `founder` → Person `@id`, `hasOfferCatalog` with the four approved service categories).
- **Placement justified:** the site is a single-person professional service; every supported fact is identical site-wide, so both entities are global — one serialisation, tested once, can never contradict page content.
- Excluded by design: telephone, street address, sameAs/social profiles, reviews, ratings, price, opening hours, client names.

### Sitemap / robots

- `/sitemap.xml` (core view, `application/xml`): the seven intended indexable public URLs in navigation order from `SITE_ORIGIN`; **no `<lastmod>`** (no fake dates); `/admin/`, `/contact/thanks/` and error pages excluded by construction; future case studies are one list entry.
- `/robots.txt` (core view, `text/plain`): `User-agent: *` + `Allow: /` + `Sitemap: https://eugeneholt.co.za/sitemap.xml`. Nothing public disallowed; the admin path is deliberately **not** listed (robots.txt is not access control and would only advertise the route).

### Noindex

- `core.middleware.NoindexMiddleware` sets `X-Robots-Tag: noindex, nofollow` on the configured admin prefix (from `settings.ADMIN_URL`) and `/contact/thanks/` — header mechanism, no admin template overrides, **no change to Django auth/security** (admin login/redirect behaviour untouched and tested).
- `/contact/thanks/`, 404 and 500 templates additionally carry `<meta name="robots" content="noindex">`. Public pages asserted free of any noindex marker (meta and header). Success page emits no canonical/OG (no `meta` context) to avoid mixed signals with its noindex.

### Favicon / EH monogram (spec §69)

- `static/images/favicon.svg`: geometric EH built entirely from rectangles (no font, no brackets, no terminal symbols) on a `#315C4C` rounded square, off-white `#F6F5F1` letters — visually verified against spec.
- `favicon-32.png` (32×32) and `apple-touch-icon.png` (180×180) generated one-time from the SVG via `rsvg-convert`; committed outputs. Wired into `base.html` (SVG icon, PNG fallback, apple-touch-icon). No runtime dependencies added.

### Open Graph image (spec §54)

- `static/images/og-image.png`, exactly **1200 × 630** (PNG-verified), generated by the committed one-time tool `tools/generate_og_image.py`: renders an HTML composition using the site's own self-hosted IBM Plex Sans / JetBrains Mono woff2 files and site palette, captured with local headless Chromium (file:// only — no network, no CDN, no runtime dependency). Content: "BUSINESS SYSTEMS & AUTOMATION" eyebrow / **Eugene Holt** / Software Engineer / eugeneholt.co.za, in site colours — visually verified for legibility, colours and no clipping.

### 404 / 500

- **Finding:** no `handler404`/`handler500` had ever been registered — `templates/errors/*.html` were unreachable dead templates. Registered in `config/urls.py` → `core.views.page_not_found` / `server_error`.
- Both pages recomposed in the approved design system (established heading treatment, muted body, button-component actions) while keeping the approved final copy verbatim. Real HTTP 404 verified under `DEBUG=False` conditions; 500 view returns 500 with no debug/exception/stack content. Both marked noindex and emit no canonical/OG.

### Semantic / link polish

- Verified across all public pages: exactly one H1, coherent heading order, header/nav/main/footer landmarks intact (existing Phase 2 shell untouched apart from the head), meaningful link/button labels, no empty links, no duplicate IDs, `lang="en"`, no dead internal links (automated resolver check), no placeholder copy. No approved commercial copy was rewritten.

## Key files changed/created

- Created: `core/seo.py`, `core/middleware.py`, `core/tests/test_seo.py` (45 tests), `static/images/{favicon.svg,favicon-32.png,apple-touch-icon.png,og-image.png}`, `tools/generate_og_image.py`.
- Changed: `config/settings/base.py` (`SITE_ORIGIN`, `ADMIN_URL`, middleware registration), `config/urls.py` (handlers, settings-based admin path), `core/urls.py` (sitemap/robots), `core/views.py` (handlers, sitemap, robots), `core/context_processors.py`, `templates/base.html` (head), page templates (title literals removed — rendered titles unchanged), `templates/contact/thanks.html` (noindex), `templates/errors/{404,500}.html` (final design + noindex).
- Minimal, documented test updates: seven Phase 1–9 tests asserted "no `https://` anywhere in HTML" as a proxy for "no third-party assets". Phase 10's required first-party canonical/OG/JSON-LD URLs make that assertion impossible, so they now strip `settings.SITE_ORIGIN` and the `https://schema.org` context before asserting — still forbidding every external host.
- Untouched: contact persistence/anti-spam/retention logic, admin, privacy wording, ntfy (none exists), all historical `planning/` files (`git diff -- planning/` empty until this artifact).

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **363 passed** (320 prior + 45 new Phase 10, −2 old tests superseded by 7 updated ones within the same files) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | No issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | Done (39 ms) |

New Phase 10 tests cover: unique titles/descriptions across all indexable pages incl. case studies; spec titles verbatim; apex canonicals; full OG + Twitter fields; no invented handle; no placeholder metadata; JSON-LD parses with both types, supported fields only, no fabricated properties, no client leakage, present on every page; sitemap (200, content type, 7 URLs, exclusions, no lastmod, apex only); robots (200, text/plain, sitemap line, no Disallow, no admin path); noindex (thanks meta + header, admin header, public pages clean); assets (links present, files exist, favicon 32² / apple 180² / OG exactly 1200×630 via PNG header parse, no external asset URLs); errors (real 404 with final copy + noindex + no canonical; 500 handler renders final copy, status 500, no debug markers; handlers registered); semantics (single H1, no duplicate IDs, landmarks, all internal links resolve); regression (no analytics/tracking, no ntfy claims, thanks page title unchanged).

## Manual/browser validation actually performed

- Live `runserver`: all seven public pages + sitemap + robots returned 200 with correct content types; every page's source inspected for title/description/canonical/OG/Twitter (rendered exactly as specified, `&` correctly escaped).
- Rendered JSON-LD parsed with `json.loads` (`Person` + `ProfessionalService`).
- `DEBUG=False` validation run (temporary local settings variant, deleted afterwards): unknown URL returned **real 404** with final approved copy, noindex meta, **no** canonical tag, no traceback; `/contact/thanks/` noindex meta + `X-Robots-Tag`; `/admin/login/` noindex header; home page contains zero "noindex" occurrences. (A live 500 was not triggered against the running server — that would require intentionally breaking the application; the 500 handler was exercised directly and asserted in tests instead. Reported here plainly.)
- Playwright + Chromium: 8 routes checked — single H1 each, no duplicate IDs, no empty links, 404 route returns 404 in-browser; 404 page screenshot visually consistent (header/footer/buttons match the site); no horizontal overflow at 360/390/768/1024/1920 on the changed templates; zero console errors on valid pages (only the expected 404 resource errors from the deliberately nonexistent URL); **zero external network requests**.
- Favicon assets and OG image fetched directly: all 200; OG image visually inspected (1200×630, legible at preview size, correct site colours, no clipping); monogram visually inspected against spec §69.
- Canonical paths manually verified against `https://eugeneholt.co.za` (apex, exact public paths).
- `git status`/`git diff`: Phase 10 files only; historical `planning/` untouched.

## Deviations and skipped checks

- **Canonical on `/contact/thanks/`:** chosen to *omit* (mission permitted either). Noindex + canonical together send mixed signals; the page is unreachable except via the PRG redirect. Noindex only.
- **`og:type`:** `website` for case studies (no publication dates → `article` not semantically justified), as permitted by the Phase 10 spec.
- **Test-assertion updates** to the seven "no external URL" tests (documented above) — the first Phase 1–9 assertion change this phase required; all external-host protection retained.
- **Live 500 not triggered on a running server** (see above); handler verified directly + in tests.
- Browser-tab favicon rendering not directly observable headlessly; the SVG/PNG assets, their HTTP 200 responses and their `<link>` wiring are all verified.
- `db.sqlite3` is git-ignored local data; no schema changes and no data migrations were made.

## Unresolved pre-production reminders

- **Public privacy/contact email still missing** (spec §58.1/§78) — must exist before launch; deliberately not invented here, hence no `email` field in the `Person` JSON-LD.
- **Phase 8 (ntfy) remains deferred** — no notification behaviour was introduced; privacy §5/§7 truthful wording untouched and must be re-reviewed when Phase 8 lands.

## Remaining Phase 11/12/production risks

- Phase 11 (accessibility/responsive QA) and Phase 12 (Lighthouse/performance gate) still outstanding; error pages only spot-checked at representative widths here, full matrix is Phase 11's.
- OG image rendering depends on locally available Chromium at regeneration time only; the committed PNG is the served asset, so runtime is unaffected.
- Production DNS/Cloudflare/TLS/deployment (Phase 13+) must guarantee the apex `SITE_ORIGIN` and the `www` → apex redirect assumed by all metadata.