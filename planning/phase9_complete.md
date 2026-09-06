# Phase 9 Completion — Privacy, Retention and Anti-Spam

**Status:** Complete (all achievable green criteria verified)
**Date:** 2026-09-06
**Implementation commit:** see git log immediately following this artifact's parent commit (artifact committed separately, per Phase 6/7 precedent)

## What was implemented

### Privacy page (`/privacy/`, spec §58)

- Full eleven-section production policy replacing the Phase 1 placeholder, preserving the approved professional/plain-language tone and §58 wording.
- Effective date displayed as "Last updated: 1 September 2026", derived in `core.views.privacy` by parsing the canonical `PRIVACY_NOTICE_VERSION` (`2026-09-01`) as a date — the displayed date can never disagree with the version recorded on new submissions.
- Linked from the contact form (existing Phase 6 checkbox label link) and the footer (existing `core:privacy` route); both verified live.
- No cookie banner (§56); no analytics/tracking claims or scripts; no processors claimed that are not in use; no email address invented.
- **Public privacy/contact email: still missing** — spec §58.1/§78 require a real address *before launch*. Nothing in the repository provides one, so the page uses the spec's "contact details provided on this website" wording. **⚠ This is an unresolved pre-production requirement and must be resolved before release** (spec explicitly treats it as a before-launch item, so Phase 9 remains locally green).

### Phase-8-deferred notification wording (documented deviation)

Spec §58.5's draft ("a private notification **may be sent** through a notification service") would misrepresent current behaviour — Phase 8 is deferred and nothing sends notifications. Smallest truthful adjustment, applied to §5:

> "When you submit the contact form, your enquiry is stored securely in the website's database and reviewed through a private administration interface. **No automated notification is currently sent when an enquiry arrives.** The database record remains the primary copy of your enquiry. If a notification service is enabled in future, this policy will be reviewed and updated first."

§7 Sharing omits "notification infrastructure" from the processor list (none in use). §2/§4 were extended to describe what abuse prevention actually stores (one-way hashed IP — raw IP never stored — plus user-agent; rate-limit records deleted within about an hour). **This section must be reviewed again when Phase 8 is implemented.** No ntfy calls, tokens, endpoints or notification side effects exist; `notification_sent`/`notification_sent_at` remain dormant and admin read-only.

### Privacy versioning

- Canonical Phase 9 value: **`2026-09-01`** — retained because spec §59 names this exact string, it is the established Phase 6 development value, and it remains current (notice authored 2026-09-06; the version marks notice publication). `DJANGO_PRIVACY_NOTICE_VERSION` env override retained (justified: production parity without code changes).
- Every new valid submission records the active version; historical rows are never mutated (tested: a version change mid-suite leaves the original row's version untouched).

### Retention — `python manage.py purge_old_contact_submissions`

- **Eligibility rule (documented interpretation, conservative):** eligible = status in `{not_a_fit, closed}` AND `created_at` older than 12 months (`CONTACT_RETENTION_DAYS = 365`). Spec §59 says "closed/non-client"; `Converted` is explicitly client and excluded; pipeline statuses (`new/reviewed/replied/qualified`) may still become clients, so old-age alone never triggers their deletion — they are preserved for manual admin review, per spec §59's "requires manual review for records relating to active/former clients". This interpretation is the narrowest one that satisfies "closed/non-client" without risking client-related data.
- `--dry-run` reports the count and cutoff, modifies nothing. Actual run deletes only the eligible queryset in one pass, reports the count, is repeat-safe (second run: "No eligible submissions"). Output/logs contain counts and status labels only — never names, companies, emails or enquiry text (§62). No scheduler configured (production infrastructure work).

### Anti-spam (spec §61) — `contact/antispam.py`

- **Honeypot:** hidden `website` field, off-screen positioned (`-left-[9999px]`), `aria-hidden="true"`, `tabindex="-1"`, `autocomplete="off"`, labelled "Leave this field empty" — invisible to keyboard/screen-reader users (verified in-browser: bounding box off-screen, not tabbable). Populated → rejected, no row, value never persisted.
- **Signed form timestamp:** `django.core.signing.TimestampSigner(salt="contact.form.timing")` signs the render timestamp **concatenated with the client's `hash_ip()` identity**, rendered as hidden `form_token`. Server-side validation catches missing, tampered, foreign-IP and expired tokens; a plain client timestamp cannot bypass anything (signature required).
- **Minimum completion time:** 2.0 s (`CONTACT_MIN_SUBMISSION_SECONDS`, spec §61's "under approximately 2 seconds" example), measured server-side from the signed render timestamp. **Token expiry is intentional and documented:** `CONTACT_FORM_TOKEN_MAX_AGE_SECONDS = 43200` (12 h) — a form open longer must be reloaded; the rejection message tells the user exactly that. Verified live both directions (submitted at ~2.5 s → accepted; immediately → rejected).
- **Rate limiting:** per `hash_ip()` identity — **max 5 successful submissions / rolling 3600 s window; max 15 POST attempts / window**. Exactly one `ContactAttempt` ledger row is written per contact POST (all outcomes); blocked/rejected/invalid POSTs count toward the attempt limit; successes count as attempts by construction. Boundaries exact and tested (attempts 1–15 allowed/16th blocked; successes 1–5 allowed/6th blocked); separate hashes never share limits; expired rows pruned on each POST. Verified live: 16th attempt → 429; after window expiry → allowed again; 6th success → 429.
- **Rejection matrix (deterministic, tested, no 500s):** honeypot → 200 + generic message; token missing/invalid/foreign → 200; token expired → 200 with reload guidance; too-fast → 200; either rate limit → **429** (Phase 16 Cloudflare can key on it). All rejections render the form with a plain-language non-field error, preserve entered values, create **no** `ContactSubmission`, and record the attempt. Ordinary field errors remain field-level (Phase 6 unchanged).

### Rate-limit storage architecture

Durable shared table `contact_contactattempt` (migration `0003`): `ip_hash` (64-char Phase 6 HMAC — **the only** abuse-identity mechanism, no competing implementation), `attempted_at` (auto, indexed), `successful` (bool), composite index. **Why schema-based:** the spec's multi-Gunicorn-worker deployment makes process-local caches (including Django's default LocMemCache) inconsistent as sole enforcement; SQLite is the deliberate shared store (spec §34); no third-party rate-limit dependency is justified for a two-counter ledger. **Cleanup:** rows older than the window are deleted at the start of each contact POST — the table holds ≤ ~1 h of rows. **Privacy:** hashed IP + timestamp + boolean only; no raw IP, no form content, no user agent; disclosed in the privacy policy. Concurrency note: under extreme simultaneous POSTs the write-serialised SQLite count-then-insert can overshoot the attempt cap by at most one (accepted; fail-open by one row is harmless).

### Raw-IP / logging

Raw IPs are read from `REMOTE_ADDR` only, hashed immediately, never persisted anywhere (verified in submissions, ledger rows and logs); forwarded headers remain untrusted (Phase 16). New logs record rejection category + hashed IP only; no payloads, tokens, names, emails or raw IPs appear in logs (scanned live log).

## Key files changed/created

- Created: `contact/antispam.py`, `contact/management/` (+ command `purge_old_contact_submissions.py`), `contact/migrations/0003_contactattempt.py`, `contact/tests/test_antispam.py`, `contact/tests/test_privacy.py`, `contact/tests/test_retention.py`.
- Changed: `contact/views.py` (anti-spam pipeline), `contact/models.py` (`ContactAttempt`), `config/settings/base.py` (five documented `CONTACT_*` settings, env-overridable), `core/views.py` (privacy effective-date context), `templates/core/privacy.html` (placeholder → production policy), `templates/contact/contact.html` (honeypot, `form_token`, non-field error block), `contact/tests/test_views.py` (valid-POST helpers mint a signed token; assertions otherwise unchanged).
- Untouched: admin, URLs, other public pages, design system, all historical `planning/` files (`git diff -- planning/` empty until this artifact).

## Automated validation (actual results)

| Check | Command | Result |
|---|---|---|
| Full test suite | `uv run pytest` | **320 passed** (263 prior + 57 new Phase 9) |
| Lint | `uv run ruff check .` | All checks passed |
| System checks | `uv run manage.py check` | No issues |
| Migration drift | `uv run manage.py makemigrations --check --dry-run` | No changes detected |
| Fresh SQLite | `DATABASE_PATH=/tmp/… migrate` | All migrations incl. 0003 applied, clean |
| Tailwind build | `npm run build:css` | Done (39 ms) |

New tests cover: privacy route/sections/effective date/links/no-ntfy-claim/no-analytics/no-cookie-banner; version recording + historical immutability; honeypot (hidden markup, accept/reject/no-persistence/attempt-counted); token (render, valid-after-threshold, too-fast, missing, tampered, foreign-IP, expired via backdated signing clock, malformed, plain-timestamp bypass refused); rate limits (5/15 boundaries, 6th/16th blocked, invalid-POST counting, successes-as-attempts, IP isolation, window expiry, pruning, no raw IP, no enquiry on blocks, 429-not-500); retention (dry-run no-op, exact eligible deletion, Converted/pipeline/recent preserved, boundary ages, repeat safety, output privacy); contact + admin regression via untouched Phase 6/7 suites.

## Manual/browser validation actually performed

- Live server (runserver) + curl/Python clients: honeypot populated → 200 generic rejection, no row; too-fast → correct message; tampered token → rejected; missing token → rejected; valid submission after 2.5 s → 302 `/contact/thanks/`, exactly one row, privacy version `2026-09-01`, 64-char `ip_hash`; **no raw IP in any row**.
- Rate limits exercised live: 8 honeypot POSTs to reach 15 attempts → 16th valid POST → **429**; window backdated → valid POST accepted again; successes pushed to 5 → 6th → **429**. Blocked requests created no rows.
- Purge run live against controlled fixtures: dry-run reported 2 eligible, changed nothing; actual run deleted exactly the 2 eligible old not-a-fit/closed records; old Converted/New/Replied and recent Closed preserved; repeat run deleted 0.
- Playwright + Chromium (`/tmp/pwtest/validate_p9.js`): **26/26 checks passed, zero console errors, zero external network requests** — privacy content/wording/date; footer + form privacy links navigate correctly; `form_token` present and signed; honeypot off-screen/aria-hidden/non-tabbable; valid JS submission → thanks; PRG refresh safe; **no horizontal overflow on /privacy/ and /contact/ at 360/390/768/1024/1440/1920 px** (screenshots captured); **JavaScript-disabled submission succeeds** end-to-end.
- Log inspection: only rejection categories + hashed IPs logged. All manual test rows removed afterwards; dev DB restored to its four pre-existing Phase 6/7 rows.
- `git status`: Phase 9 files only; `planning/` untouched before the artifact.

## Deviations and skipped checks

1. **§5/§7 privacy wording adjusted** as described above (spec draft would misrepresent current notification behaviour); to be re-reviewed at Phase 8.
2. **Retention eligibility interpretation** `{not_a_fit, closed}` (conservative reading of "closed/non-client") — flagged and justified, not guessed silently.
3. **`.env.example` not updated** — same tooling refusal as Phase 6; the new `DJANGO_CONTACT_*` variables should be documented there before deployment.
4. **Firefox/WebKit untested** (Chromium only, per prior phases' precedent).
5. **12-month boundary uses `created_at`** ("older than 12 months" measured from submission creation; "last relevant communication" is not modelled in data — the status workflow is the proxy). Consistent with spec §59's command-level rule.

## Public privacy-email readiness

**Not ready.** No real public privacy/contact email exists in the repository or environment; none was invented. The page ships with the §58.1 wording; **the real address is an unresolved before-launch requirement** (spec §58.1 and §78 launch checklist).

## Remaining deferred work

- **Phase 8:** ntfy integration — notification fields remain dormant; §5/§7 privacy wording re-review when implemented.
- **Production scheduler:** cron/systemd timer for the retention command (deployment infrastructure).
- **Phase 16:** proxy/IP-trust review, Cloudflare security/rate-limit rules (the 429 rate-limit response is designed to be visible to those controls), Cloudflare Access, production `DJANGO_PRIVACY_NOTICE_VERSION` / `DJANGO_IP_HASH_SALT` / `DJANGO_CONTACT_*` env values.

## Remaining risks

- Extreme-concurrency attempt-cap overshoot by ≤1 (documented; SQLite write-serialisation makes it negligible at this site's write volume).
- Token expiry at 12 h is a UX trade-off (long-open form must reload); message makes recovery obvious.
- Old pipeline-status records (`new/reviewed/replied/qualified`) accumulate indefinitely by design — manual admin review or a future policy decision is needed if they pile up.
- Spam scoring is deliberately minimal (no CAPTCHA/Turnstile per spec §61); Cloudflare controls (Phase 16) are the next layer.