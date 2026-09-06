# Phase 7 Completion — Django Admin Lead Management

**Status:** Complete (all green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** see git log immediately following `fdc4835` (artifact committed separately after)

## What was implemented

- **`ContactSubmissionAdmin`** (`@admin.register`, replacing Phase 6's bare
  `admin.site.register`) — conventional Django-native `ModelAdmin`
  configuration only; no templates, CSS, JS or theme dependencies.
- **Changelist:** exactly `created_at, name, company, email, status,
  notification_sent` (no computed columns, no enquiry text in the list, no
  raw IP — none is stored). `ordering = ("-created_at",)` explicit.
- **Filters:** `list_filter = ("status", "created_at", "notification_sent")`
  — Django-native status facets, `DateFieldListFilter` (Today / Past 7 days /
  This month / This year), and the notification boolean.
- **Search:** `search_fields = ("name", "company", "email", "problem")` —
  spec §37's concrete field list (the phase-plan's generic "enquiry text" is
  `problem`); no metadata/internal-field search.
- **Detail/change page — four fieldsets:** Enquiry (all submitted fields) /
  Submission metadata (created_at, updated_at, privacy_notice_version,
  privacy_acknowledged_at, ip_hash, user_agent) / Lead management (status,
  internal_notes) / Notification metadata (notification_sent,
  notification_sent_at). All enquiry content and metadata readable.

## Read-only protection approach

Every field except `status` and `internal_notes` is in `readonly_fields`
(name, company, email, company_description, problem, current_tools,
created_at, updated_at, privacy_notice_version, privacy_acknowledged_at,
ip_hash, user_agent, notification_sent, notification_sent_at). This is
Django's server-side mechanism: protected fields are excluded from the change
form entirely, so **crafted POSTs containing tampered protected values are
discarded, not merely hidden**. Verified twice: automated test (every
protected field byte-identical after a tampered POST, operational fields
applied) and a live-server tamper POST (name/company/email/problem/ip_hash/
user_agent/privacy_version/notification_* all unchanged; status/notes
applied). Note: `updated_at` advances via model `auto_now` on any save — it
is never admin-editable (form-excluded); tests assert this distinction.

## Editable fields

`status` (existing seven `SubmissionStatus` choices only — no new statuses)
and `internal_notes`. Both update individually and together; changes persist;
protected originals remain identical.

## Add / delete behaviour decision

- **Add disabled:** `has_add_permission` returns `False`. A
  `ContactSubmission` is an original public enquiry with submission metadata
  (ip_hash, user_agent, privacy acknowledgement) that cannot be legitimately
  fabricated in admin. Tested: superuser GET/POST on the add URL → 403
  `PermissionDenied`; nothing can be created; Add button hidden in UI.
- **Delete unchanged:** normal Django delete behaviour preserved (Delete
  button present; no bulk destructive actions). Retention/purge is Phase 9.

## Access control validation

- Anonymous GET of admin index, changelist, change page and add URL → 302 to
  `/admin/login/?next=…` (automated tests + live server after logout).
- Superuser/staff login reaches changelist and change pages (200).
- CSRF enforced end-to-end (public form POSTs without the token → 403).
- No admin link anywhere in `templates/` (grep: zero occurrences); covered by
  a regression test over all templates.
- No session/CSRF/auth weakening; Cloudflare Access intentionally deferred
  (Phase 16); admin relies on Django authentication locally.

## Key files changed/created

- Modified: `contact/admin.py` (dedicated `ContactSubmissionAdmin`),
  `contact/tests/test_admin.py` (4 auth tests retained + 31 new Phase 7
  tests).
- Created: `planning/phase7_complete.md` (this artifact).
- Untouched: models, migrations, forms, views, URLs, settings, all public
  templates/CSS/JS, all prior `planning/` files (zero-diff verified).

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **263 passed** (232 prior + 31 new) |
| Targeted admin tests | `uv run pytest contact/tests/test_admin.py` | 35 passed |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | no issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Tailwind build | `npm run build:css` | Done (38ms) |

New tests cover: registration (registry holds `ContactSubmissionAdmin`),
anonymous access to index/changelist/change/add, superuser changelist/change
access, exact `list_display`/`list_filter`/`search_fields`/`ordering`,
newest-first changelist, no enquiry text in list, functional search by
name/company/email/problem, functional status/date/notification filters,
readonly superset, editable-fields exclusion, change page renders no inputs
for protected fields, metadata visible read-only, crafted-POST tamper
resistance (with and without operational fields), status/notes edits (each,
both, persistence, originals untouched), add disabled (permission + 403 +
no-create), and no-admin-link-in-templates.

## Manual admin workflow checks actually performed

`runserver` + local dev superuser; three submissions created **through the
real public form over HTTP** (GET → CSRF token → POST → 302
`/contact/thanks/`; PRG intact):

- Changelist shows all six columns; rows ordered newest first (3,2,1
  verified in row order).
- Each filter exercised: status facets narrow correctly; notification filter
  (0 sent → empty result, as expected pre-Phase 8); Today date filter returns
  today's three submissions only.
- Search: by name (all 3), company ("Manual Co 2" → row 2), email
  (manual3@… → row 3), problem text ("quotation process 2" → row 2); no
  false matches on a non-existent term.
- Detail page: enquiry text, user agent, privacy version (2026-09-01), 64-char
  ip_hash, timestamps all visible read-only; only `status` and
  `internal_notes` render as inputs; all four fieldset headings present.
- Changed status (`new` → `replied`) and added internal notes in one save
  (302); both persisted; name/company/email/problem/ip_hash/user_agent/
  privacy metadata unchanged.
- Crafted tamper POST (altered name/company/email/problem/ip_hash/
  user_agent/privacy_notice_version/notification_sent/notification_sent_at)
  → all protected values unchanged; status/notes applied.
- Notification metadata cannot be manually falsified (not in the form; POSTed
  values discarded — stayed `False`/`None`).
- Add URL → 403 for superuser; Add button absent from changelist.
- Delete button present (normal Django behaviour preserved).
- Logged out; anonymous GET of index/changelist/change page → 302 to login.
- Public pages (`/`, `/services/`, `/work/`, `/contact/`, `/privacy/`,
  `/contact/thanks/`) all 200; no admin occurrence in any template.
- Manual test rows removed from the dev database afterwards (local dev data
  only, Phase 6 precedent; the 4 pre-existing Phase 6 rows left as found).
- `git status`: only `contact/admin.py` and `contact/tests/test_admin.py`
  modified; `git diff -- planning/` empty.

## Public contact workflow confirmation

Unchanged: same form, same PRG redirect, same persistence (three live HTTP
submissions succeeded mid-validation), all 232 Phase 6 tests pass untouched.
No public-form, view, URL, template or design-system changes.

## Deviations and skipped checks

1. **Changelist `status` column shows the stored value, not the choice
   label** — native `list_display` behaviour; the spec asks for the plain
   status column and no computed columns. (In the change form the choice
   label renders normally.)
2. **No `date_hierarchy`** — the spec asks for a created_at *filter*, which
   `list_filter` provides; date_hierarchy would be extra UI not requested.
3. **`updated_at` advances on operational saves** — model `auto_now`
   semantics, not an admin edit; asserted read-only in the form and excluded
   from byte-equality snapshots with an explicit comment/test.
4. **Browser console/visual inspection of admin** — the stock Django admin
   was exercised via HTTP (no JS/theme changes exist to check); no browser
   session was run against the admin UI. Public pages were not re-run in
   Playwright because no frontend file changed and all public-page tests plus
   live GETs pass. Reported as unavailable rather than claimed.
5. During manual validation the initial superuser login POST failed (200 with
   login error) because of a password-setup mismatch in the throwaway dev
   credential; the password was reset via `set_password` and login then
   succeeded. Test/environment issue only — no product behaviour involved.

## Assumptions

- Spec §37's concrete search list (`problem`) supersedes the phase plan's
  generic "enquiry text"; `company_description`/`current_tools` are not
  searched (no inspection evidence of a need).
- Add-disable applies to all staff including superusers; the data-safety
  rationale doesn't distinguish.
- Plain display of `notification_sent`/`notification_sent_at` (no custom
  badges/columns) until Phase 8 gives them real semantics.

## Remaining risks / deferred items

- **Phase 8:** ntfy delivery; programmatic setting of
  `notification_sent`/`notification_sent_at` (read-only today by design).
- **Phase 9:** retention/purge policy and any delete-workflow refinement;
  privacy-notice version finalisation.
- **Phase 16:** Cloudflare Access in front of `/admin/*`, production
  `ADMIN_URL` override, proxy/IP-trust chain review (`ip_hash` uses
  `REMOTE_ADDR` per Phase 6 decision).
- Admin authentication strength (unique strong password) is a deployment
  concern (Phase 16); locally a dev superuser suffices.