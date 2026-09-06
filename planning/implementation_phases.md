Phase 1: Project foundation
Goal

Create the Django project, establish the code structure, and get the development environment working.

Scope
Create Git repository
Create Python environment
Install Django 5.2 LTS
Create project and apps
Configure:
core
contact
Create settings split:
base.py
local.py
production.py
Configure SQLite
Configure templates
Configure static files
Install Tailwind CSS
Create base stylesheet
Add pytest + pytest-django
Add Ruff
Create .env.example
Create .gitignore
Create initial migrations
Create initial superuser for local development
Set up basic URL structure

Routes should exist for:

/
/services/
/work/
/contact/
/privacy/
/admin/

At this point they can return placeholders.

Green criteria

Do not move on until all are true:

Django development server starts without warnings or errors
All planned routes return HTTP 200
SQLite database is created successfully
Django admin login works locally
Tailwind CSS compiles successfully
Compiled stylesheet loads in the browser
pytest executes successfully
Ruff executes successfully
python manage.py check returns no issues
Project structure matches the agreed architecture
Initial repository state is clean and committed

Phase 2: Design system and global shell
Goal

Build the visual foundation before writing individual pages.

This phase should determine whether the site actually feels like the site described in the spec.

Scope

Implement the fixed visual system:

Colours
Background: #F6F5F1
Surface: #FFFFFF
Primary text: #171816
Secondary text: #62645F
Border: #D8D8D2
Dark surface: #1B211E
Dark text: #F6F5F1
Accent: #315C4C
Accent hover: #26493C
Light accent: #E5ECE8
Error: #A63A36
Success: #356747
Typography

Primary:

IBM Plex Sans

Secondary:

JetBrains Mono

Self-host both.

Define:

H1
H2
H3
body
large body
small text
eyebrow labels
links
buttons
Global layout

Build:

page container
section spacing
reading-width container
12-column desktop grid conventions
responsive spacing system
Components

Create reusable partials/components for:

navigation
mobile navigation
buttons
eyebrow label
section heading
service card
case-study card
footer
CTA section
form field
error state
Global shell

Implement:

base template
header
navigation
footer
skip-to-content link
responsive mobile menu
Green criteria
Fonts are served locally
No runtime calls to Google Fonts or other font CDNs
All brand colours are defined centrally
Navigation works at desktop, tablet and mobile widths
Mobile menu is keyboard accessible
Focus states are clearly visible
Header becomes sticky correctly
Buttons and links have consistent hover/focus behaviour
Footer is complete
No horizontal scrolling at common mobile widths
No generic Tailwind visual defaults remain unintentionally
Design visibly matches the intended restrained consultancy aesthetic
No gradients, giant rounded cards, terminal elements or decorative developer clichés are present

This is a visual checkpoint.

If the global shell feels wrong here, fix it before building page content.

Phase 3: Homepage
Goal

Build the complete homepage and establish the site's commercial messaging.

Scope

Implement every homepage section in final order.

Hero
eyebrow
final H1
supporting copy
primary CTA
secondary CTA
reassurance copy
Services overview

Four cards:

Custom Business Systems
Process Automation
Technical Software
Existing System Improvement
Free consultation section
dark background
final copy
CTA
no-obligation reassurance
How I Work

Five stages:

Understand
Evaluate
Design
Build
Deploy & Support
Selected Work preview

Two case-study cards:

Engineering Document & Workflow System
Sales & Engineering Platform
About
final biography copy
optional portrait placeholder structure
Final CTA
final heading
supporting copy
contact button
Green criteria
Every homepage section exists
All final approved copy from the spec is implemented
CTA hierarchy is obvious
Primary CTA consistently leads to /contact/
Secondary CTA leads to /services/
Selected work links resolve correctly
Homepage is fully responsive
Visual hierarchy is clear without screenshots or decorative imagery
No section feels unnecessarily dense
Hero clearly communicates what you do within the first screen
Free consultation is prominent without looking like a discount promotion
Homepage works with JavaScript disabled except for mobile-menu enhancement
Keyboard navigation works through the full page
No placeholder text remains

At the end of this phase, you should be able to show somebody only the homepage and ask:

What does this person do?

If they cannot answer accurately within a few seconds, the homepage is not green.

Phase 4: Services page
Goal

Build the most commercially important page in full.

Scope

Implement:

Services hero
final headline
positioning copy
consultation CTA
Custom Business Systems

Include:

description
suitable-for list
typical situation
what Eugene provides
Process & Workflow Automation

Same structure.

Technical & Engineering Software

Same structure.

Existing System Improvement

Same structure.

Focused service section

Implement:

A focused service, not generic IT outsourcing.

Free consultation section

Explain:

up to one hour
exploratory
no obligation
existing solutions may be recommended instead

Add section anchors:

/services/#business-systems
/services/#automation
/services/#technical-software
/services/#existing-systems
Green criteria
All four services are fully written and implemented
Each service explains the business problem before the technical solution
Anchor links work
Homepage service links land at the correct section
No generic services such as “web development” or “API development” have crept in
Page clearly differentiates custom systems, automation, technical software and existing-system work
Free consultation appears naturally rather than as a repeated banner
Page is responsive and accessible
No placeholder copy remains
No section relies on screenshots or technology logos

Phase 5: Selected Work
Goal

Build credibility without turning the site into a visual portfolio.

Scope

Create:

/work/

with final introductory copy and two case-study cards.

Create individual pages:

/work/engineering-document-workflow-system/
/work/sales-engineering-platform/

Implement the full content structure for each:

category
title
summary
context
problem
solution
key capabilities
involvement
outcome
restrained technical note
CTA

Ensure the second case study remains client-anonymous.

Green criteria
Selected Work index is complete
Both case studies are complete
No client is named without explicit permission
No screenshots are required for the pages to feel finished
Case studies focus on business context and outcomes
Technology is visibly secondary
Each case study clearly communicates your level of ownership
CTA returns naturally to the contact process
Layout remains strong on long-form content
Case-study design is reusable for future additions
No fake metrics or unverified claims are present

Phase 6: Contact form and enquiry workflow
Goal

Build the entire lead-capture system locally.

This phase should be fully functional before any deployment work begins.

Scope

Create ContactSubmission model with:

name
company
email
company description
problem
current tools
timestamps
IP hash
user agent
privacy notice version
privacy acknowledgement timestamp
status
internal notes
notification flags

Implement statuses:

New
Reviewed
Replied
Qualified
Not a Fit
Converted
Closed

Build form fields exactly as specified.

Implement:

validation
maximum lengths
helper text
privacy checkbox
Post/Redirect/Get
success page

Create:

/contact/
/contact/thanks/

Do not implement ntfy yet in this phase unless you want to; the core requirement is reliable persistence.

Green criteria
Valid enquiries save successfully
Invalid submissions show useful field-level errors
Required fields are enforced server-side
Email validation works
Maximum lengths are enforced
Privacy acknowledgement is mandatory
Form values survive validation errors
Successful submission redirects to /contact/thanks/
Refreshing the success page does not resubmit the form
Raw IP address is not stored permanently
Database contains the full enquiry
Contact form works without JavaScript
Automated tests exist for all major form paths

Phase 7: Django admin and lead management
Goal

Make enquiries practical to manage.

Scope

Configure Django admin for ContactSubmission.

List view:

created
name
company
email
status
notification status

Filters:

status
date
notification status

Search:

name
company
email
enquiry text

Detail page:

submitted fields
timestamps
privacy version
IP hash
status
internal notes
notification metadata

Make original submitted content read-only.

Editable:

status
internal notes
Green criteria
Admin can list all enquiries
Search works
Filters work
Default ordering is newest first
Original enquiry content cannot accidentally be altered
Status can be changed
Internal notes can be recorded
Admin has no public navigation link
Anonymous users cannot access admin
Admin tests pass

Phase 8: ntfy integration
Goal

Notify you when a new enquiry arrives without relying on email infrastructure.

Scope

Implement server-side ntfy service.

Environment variables:

NTFY_URL
NTFY_TOPIC
NTFY_TOKEN

On successful database save:

commit submission
attempt ntfy notification
record success/failure
never fail the user submission because ntfy failed

Notification includes:

name
company
email
short excerpt
admin link

Implement:

timeout
exception handling
logging
notification timestamps
Green criteria
Real test submission reaches ntfy
Notification contains useful but not excessive detail
ntfy token never appears client-side
ntfy failure does not lose enquiry
notification status is recorded
timeout is bounded
failed calls are logged
automated tests cover:
success
timeout
HTTP failure
persistence despite notification failure

Phase 9: Privacy, retention and anti-spam
Goal

Complete the site's handling of personal data and abuse before production.

Scope
Privacy page

Implement:

/privacy/

using the final privacy content.

Insert real contact/privacy email before release.

Privacy versioning

Define a version string such as:

2026-09-01

Record it with each submission.

Retention

Implement:

python manage.py purge_old_contact_submissions

Support:

--dry-run

Rules:

closed/non-client leads older than 12 months are eligible
converted/client records are excluded automatically
Anti-spam

Implement:

honeypot
signed form timestamp
minimum plausible completion time
rate limiting
hashed IP
clear rejection behaviour
Green criteria
Privacy policy matches actual application behaviour
Privacy version is stored with every enquiry
Honeypot catches simulated bot submissions
Time trap works
Rate limiting works
Raw IP address is not stored in the application database
Purge command works in dry-run mode
Purge command deletes only eligible records
Converted enquiries are preserved
Privacy page is linked from form and footer
No analytics or tracking scripts are present

Phase 10: SEO, metadata and public-site polish
Goal

Make the local site production-complete from the visitor's perspective.

Scope

Implement page titles and descriptions.

Add:

canonical URLs
Open Graph metadata
Twitter/X card metadata
JSON-LD
sitemap
robots.txt
favicon
EH monogram
Open Graph image
noindex on:
admin
contact success

Build:

custom 404
custom 500

Add semantic landmarks.

Review:

heading hierarchy
links
button labels
page descriptions
alt text if portrait exists
Green criteria
Every public page has unique title and description
Canonical tags are correct
Sitemap contains intended public pages
Robots file is valid
Admin and success page are not indexed
Structured data validates
Favicon works
Social preview image renders correctly
404 returns actual 404
Error pages visually match site
No dead links
No placeholder metadata remains

Phase 11: Accessibility and responsive QA
Goal

Treat accessibility and responsive behaviour as release requirements rather than cleanup.

Scope

Test at minimum:

360px
390px
768px
1024px
1440px
1920px

Review:

keyboard-only navigation
focus order
mobile menu
forms
validation messages
contrast
headings
touch targets
reduced motion
screen-reader labels
skip link
long case-study text
unusual form input lengths
Green criteria
No horizontal overflow
Navigation works at every tested width
Contact form is usable entirely by keyboard
Every interactive element has visible focus
Form errors are programmatically associated with fields
Colour contrast meets WCAG AA
Page hierarchy remains coherent on mobile
Reduced-motion preference is respected
Accessibility audit scores 95+
No serious accessibility issues remain

Phase 12: Performance and local release QA
Goal

Reach a finished local release before any VPS work.

This is the major gate between development and deployment.

Scope

Run:

complete automated test suite
Ruff
Django system checks
production-style local build
Tailwind production compilation
dependency review
Lighthouse
manual content review
browser testing

Test at least:

Chromium
Firefox

Prefer Safari/WebKit testing if convenient.

Verify no unexpected external network requests.

Green criteria

This phase must be fully green before deployment starts.

All tests pass
Ruff passes
manage.py check passes
No uncommitted migrations
Production CSS builds successfully
No debug toolbar or development-only dependencies leak into production
No console errors
No broken links
No placeholder content
No client confidentiality issue
No secrets committed
No unnecessary external requests
Lighthouse:
Performance 95+
Accessibility 95+
Best Practices 95+
SEO 95+
Site is visually approved by you
Contact workflow works end-to-end locally
Admin workflow works end-to-end locally
ntfy flow works
Privacy behaviour matches policy

At this point, tag the build:

v1.0.0-rc1

Only now begin VPS work.

Phase 13: Production infrastructure preparation
Goal

Prepare the VPS without exposing the site publicly yet.

Scope

Create production directory:

/opt/eugeneholt/

Create:

application directory
persistent data directory
backup directory
environment file

Prepare:

Dockerfile
compose.prod.yaml
Gunicorn
health endpoint
production Django settings
static collection
Nginx virtual host configuration

Configure filesystem permissions.

Green criteria
Production image builds on VPS
Container starts
Django can read/write SQLite persistent volume
/health/ returns OK locally on the VPS
Static assets load through Nginx
migrations execute cleanly
production settings use DEBUG=False
secrets exist only in server environment
restarting the container does not lose database data
application is reachable locally/on an unpublished host binding

Phase 14: Backups and operational safeguards
Goal

Make the server recoverable before exposing it to the internet.

Scope

Configure SQLite-safe backups.

Retention:

7 daily
4 weekly
3 monthly

Configure offsite copy.

Set up:

backup script
scheduled execution
logs
failure alert

Perform an actual restoration test.

Configure log rotation.

Green criteria
Backup completes successfully
Backup is stored off the VPS
Scheduled backup exists
Backup failure generates an alert
A fresh SQLite database can be restored successfully from backup
Restored application starts and contains expected data
Nginx logs rotate
application logs do not contain secrets or full form payloads

Do not move on without the restore test.

A backup you have never restored is mostly a spiritual belief.

Phase 15: Domain, Cloudflare and TLS
Goal

Put the application behind the production domain securely.

Scope

Configure DNS for:

eugeneholt.co.za
www.eugeneholt.co.za

Configure:

Cloudflare proxy
origin certificate
Full (strict) SSL
HTTP → HTTPS
www → apex domain
production allowed hosts
trusted CSRF origins
Green criteria
https://eugeneholt.co.za loads correctly
HTTP redirects to HTTPS
www redirects to canonical apex domain
certificate is valid
Cloudflare reports Full (strict)
no mixed-content warnings
contact form works over production HTTPS
CSRF works correctly
canonical URLs point to the apex domain

Phase 16: Production security
Goal

Apply the security controls that are environment-dependent.

Scope

Enable:

secure cookies
SSL redirect
X-Frame-Options
content-type protection
referrer policy
CSP
HSTS initially at one hour
Cloudflare security rules
rate limiting

Protect:

/admin/*

with Cloudflare Access.

Retain Django admin authentication as the second layer.

Green criteria
manage.py check --deploy produces no unresolved critical issues
anonymous admin requests are blocked by Cloudflare Access
authorised requests still require Django authentication
cookies are marked Secure
CSP does not produce unexpected violations
form submission works under CSP
HSTS header is present
CSRF protection works
rate limiting behaves correctly through Cloudflare/proxy headers
app uses the correct client-IP handling and does not blindly trust spoofed headers

Phase 17: Production monitoring and alerts
Goal

Make sure you know when the site breaks.

Scope

Monitor:

HTTP availability
HTTPS
container health
disk utilisation
backup success

Set separate ntfy topic for infrastructure.

Do not reuse contact-enquiry notifications.

Configure sensible alert thresholds.

Green criteria
You receive a test availability alert
You receive a test backup-failure alert
You receive a test disk alert
Health endpoint is monitored
Contact ntfy topic and infrastructure ntfy topic are separate
Monitoring itself does not expose admin or secret endpoints publicly

Phase 18: Production acceptance testing
Goal

Test the real deployed system as a prospective client would use it.

Scope

Perform full browser walkthrough from outside the VPS.

Test:

homepage
services
selected work
both case studies
privacy
contact form
success page
ntfy notification
admin review
mobile layout
metadata
social card
404
rate limiting
HTTPS redirects

Submit a real test enquiry.

Then delete or mark it appropriately.

Green criteria
Production enquiry persists
ntfy alert arrives
admin displays it
you can update its status
all public pages return expected status codes
no development banners/debug output
no secrets in HTML/source
mobile layout is correct
site performs well over an ordinary internet connection
social preview works
privacy policy reflects deployed services
backup runs successfully after production deployment

Phase 19: Launch
Goal

Declare v1 production-ready.

Scope
final content proofread
verify LinkedIn link
verify privacy email
remove test enquiries
final backup
tag release:
v1.0.0
update LinkedIn website URL
optionally update LinkedIn Featured section
start directing prospects to the site
Green criteria
v1.0.0 tagged
production matches tagged commit
all monitoring green
latest backup successful
no test data remains
all contact channels work
LinkedIn points to the correct domain
you are comfortable sending the URL directly to a prospective client

Phase 20: Post-launch review

Do not immediately start adding features.

Give the site time to do its actual job.

After genuine visitors and enquiries begin arriving, review:

which pages prospects mention
which services generate enquiries
whether contact submissions contain enough context
whether people understand the free consultation
whether enquiries are appropriately qualified
whether case studies need more detail
whether another case study would add credibility

Only then consider additions such as:

lightweight analytics
more case studies
consultation scheduling
CRM integration
articles/content marketing
additional service pages

The rule should be:

New functionality must solve an observed acquisition problem.

Not:

The website could technically do this.

The key milestone structure

I would mentally group the phases into four major gates:

Gate 1: Foundation
Phases 1–2

Gate 2: Public website complete
Phases 3–5

Gate 3: Application complete locally
Phases 6–12

Gate 4: Production-ready
Phases 13–19