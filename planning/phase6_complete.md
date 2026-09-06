# Phase 6 Completion — Contact Form and Enquiry Workflow

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** `758ca3e` (artifact committed separately immediately after)

## What was implemented

- **`ContactSubmission` model (spec §33):** all specified fields — `name`(120),
  `company`(160), `email`(254), `company_description`, `problem`,
  `current_tools`, `created_at`/`updated_at` (auto), `ip_hash`(64),
  `user_agent`, `privacy_notice_version`, `privacy_acknowledged_at`, `status`,
  `internal_notes`, `notification_sent`, `notification_sent_at`. Statuses New/
  Reviewed/Replied/Qualified/Not a Fit/Converted/Closed via `TextChoices`,
  default `New`. Optional text fields carry `MaxLengthValidator` (1000/5000/
  1500) so model-level `full_clean` enforces the spec maxima. `Meta.ordering`
  newest-first (anticipates §37 admin). `__str__`: name — company (date).
- **Contact form (spec §28):** `ContactForm` with exact keys, labels, helper
  text and maxima; email via Django `EmailField` validation; mandatory privacy
  checkbox with the exact acknowledgement sentence and `Privacy Policy` →
  `/privacy/`; no marketing consent/subscription. All validation server-side;
  native HTML `required` only (no custom JS). Widgets use the Phase 2 `.field`
  class; labels above fields; errors via the existing `form-field`/`form-error`
  components (Django `aria-invalid`/`aria-describedby` wiring intact).
- **Contact page (`/contact/`, spec §27):** eyebrow `FREE INITIAL CONSULTATION`,
  exact H1 and §27 body (established Phase 3/4 hero treatment, owner-approved
  corrected H1 curve), submit button `Request a free consultation` with the §29
  support line beneath. Form one column at all widths. §51 page title.
- **Post/Redirect/Get:** valid POST persists exactly one `ContactSubmission`
  (with metadata) then 302 → `/contact/thanks/`; invalid POST re-renders with
  field-level errors and preserved values.
- **Success page (`/contact/thanks/`, spec §30):** GET-only (`require_GET`,
  non-GET → 405), exact H1/body, `Return home` → `/`; no writes, no personal
  data shown; refresh cannot resubmit. Title `Enquiry received | Eugene Holt`
  (assumption — spec defines no success-page title; noindex is Phase 10).
- **Privacy metadata:** `PRIVACY_NOTICE_VERSION` (env-overridable
  `DJANGO_PRIVACY_NOTICE_VERSION`, documented dev value `2026-09-01` per spec
  §59's anticipated versioning; final value set in Phase 9) recorded on every
  valid submission, plus `privacy_acknowledged_at = now()` (TZ-aware).
- **IP handling:** `contact/services.py` `hash_ip()` = salted HMAC-SHA256 hex.
  Salt from `settings.IP_HASH_SALT` (env `DJANGO_IP_HASH_SALT`, added to base
  settings; local fallback derives from `SECRET_KEY` — never a hard-coded
  public value). View reads `REMOTE_ADDR` only; forwarded headers are not
  trusted until the production proxy chain is reviewed (Phase 16). **No raw IP
  field exists and no raw IP is persisted anywhere** (verified in tests and in
  real submitted rows).
- **Deferred by design:** ntfy untouched (fields dormant; absence cannot affect
  submission); admin is a bare `admin.site.register` only (Phase 7); no
  honeypot/time-trap/rate limiting/retention/CAPTCHA/email (Phases 8–9).
- No JavaScript added; no design-system CSS changes; no dependencies added.

## Key files changed/created

- Created: `contact/models.py`, `contact/forms.py`, `contact/services.py`,
  `contact/migrations/0001_initial.py`,
  `contact/migrations/0002_alter_contactsubmission_*` (MaxLengthValidator
  tracking — normal follow-up after applying 0001),
  `templates/contact/thanks.html`, `contact/tests/test_models.py`,
  `contact/tests/test_forms.py`, `contact/tests/test_views.py`.
- Changed: `contact/views.py` (placeholder → PRG workflow), `contact/urls.py`
  (`thanks/` route added; `contact:contact` name preserved),
  `contact/admin.py` (minimal registration), `templates/contact/contact.html`
  (placeholder → final page), `config/settings/base.py` (privacy version +
  IP-hash salt).
- Untouched: all other public pages, shell, components, `static/src/app.css`,
  all `planning/` files (zero-diff `git diff -- planning/` verified).

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **232 passed** (134 prior + 98 new Phase 6) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Fresh SQLite apply | `DATABASE_PATH=/tmp/... manage.py migrate` | all applied OK, drift-clean |
| Tailwind build | `npm run build:css` | success (42ms) |

New tests cover: model creation/defaults/timestamps/`__str__`/max-length
boundaries (incl. model-level validators)/no-raw-IP-field; GET rendering
(exact fields, labels, helpers, privacy text/link, hero copy, internal fields
not exposed); valid POST (exactly one row, all values, privacy version +
acknowledgement time + user agent + `ip_hash == hash_ip("127.0.0.1")` ≠ raw
IP, defaults `New`/unsent, redirect target, no email); invalid POST (each
missing required field, invalid email, whitespace-only values, all six maxima
exceeded + boundary-valid, values preserved, errors tied to fields via
`_error` ids/`aria-describedby`); workflow (thanks GET creates nothing,
refresh no resubmit, POST/PUT/DELETE → 405, CSRF-enforced client → 403, empty
POST rejected, `mail.outbox` empty).

## Browser / accessibility / manual checks actually performed

Playwright + Chromium against `manage.py runserver` (`/tmp/pwtest/
validate_p6.js`, screenshots `/tmp/pwtest/shots/p6-*.png`): **62/62 checks
passed, zero console errors, zero external network requests.**

- No horizontal overflow on `/contact/` and `/contact/thanks/` at **360, 390,
  768, 1024, 1440, 1920px**; full-page screenshots captured.
- Single H1 per page with exact spec text; eyebrow; hero body; §29 button +
  support line; thanks H1/body/CTA verified.
- Every form field: exact label above field, exact helper text, input height
  ≥48px (measured 53.19px), textarea ≥140px (297.88px), 2px visible focus
  ring; `.field` styling and error (`aria-invalid` + error border) treatment.
- Keyboard-only: full tab sequence from skip link through header, all 7 form
  controls, privacy link, submit — visible focus at every stop.
- Invalid submission (required fields empty, `noValidate` bypass to reach the
  server): stays on `/contact/`, field-level errors under the correct fields,
  `aria-invalid`/`aria-describedby` wired, **all entered values preserved**
  (name, email, company description verified in rendered inputs).
- Invalid email → "Enter a valid email address." under the email field.
- Max-length rejection verified end-to-end by writing 121 chars into `name`
  (bypassing the native `maxlength`) → server-side error rendered.
- Valid browser submission → 302 to `/contact/thanks/`; page refresh kept one
  row (verified in SQLite: exactly one row for that enquiry; no duplicate).
- No-JS context (390px, JavaScript disabled): page renders complete and a real
  submission persisted successfully → thanks page.
- DB rows inspected: full enquiry data, `privacy_notice_version`='2026-09-01',
  acknowledgement timestamp, real browser user agent, 64-char `ip_hash`
  (identical for same IP, different across IPs), status `new`,
  `notification_sent=0`, `notification_sent_at` NULL — **no raw IP anywhere in
  any row**. Test rows deleted after verification.
- Privacy link → `/privacy/` confirmed; rendered HTML contains no
  `ip_hash`/`internal_notes`/`notification_*`/`privacy_acknowledged_at`/
  status controls.
- Non-regression: `/`, `/services/`, `/work/` overflow-free at 360/768/1440/
  1920px, no console errors.

## Deviations and skipped checks

1. **`.env.example` not updated** — the editing tooling refused the `.env*`
   path (safety policy). The settings are functional without it; the two new
   environment variables (`DJANGO_PRIVACY_NOTICE_VERSION`,
   `DJANGO_IP_HASH_SALT`) should be documented there before deployment
   (e.g. Phase 13/16 environment preparation). No code impact.
2. **Migration is two files** (0001 initial + 0002 validator alteration)
   because Django's autodetector tracks `MaxLengthValidator` additions after
   0001 was applied; `--check --dry-run` is clean and a fresh DB applies both.
3. **Native browser validation intercepts empty-required submits** before the
   server — the server-side error path was verified in-browser via a
   `noValidate` bypass and exhaustively via automated tests; this is the
   intended progressive-enhancement behaviour, not a defect.

## Assumptions

- Privacy notice version `2026-09-01` (spec §59's anticipated string) as the
  documented development value; production value set via env in Phase 9.
- Success-page title `Enquiry received | Eugene Holt` (spec defines none).
- Contact hero uses the owner-approved corrected H1 curve (Phase 3/4 precedent).
- Forwarded headers ignored until Phase 16 reviews the real proxy chain.

## Remaining risks / deferred items

- Phase 7: admin list/detail customisation, filters, search, read-only rules.
- Phase 8: ntfy integration (model fields dormant by design).
- Phase 9: final privacy page, version finalisation, retention purge,
  honeypot/time-trap/rate limiting (uses `hash_ip`).
- Phase 10: noindex on the success page; SEO metadata.
- Phase 11/12: Firefox/WebKit untested (Chromium only, per prior phases).
- Human pixel-level aesthetic judgement remains the owner's call; computed-
  style/geometry checks and screenshots used instead.
- `.env.example` documentation of the two new variables (see deviations).