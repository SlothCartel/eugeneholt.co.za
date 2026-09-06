# eugeneholt.co.za

## Full Website Design and Technical Specification

**Version:** 1.0
**Purpose:** Client acquisition website for Eugene Holt
**Primary domain:** `eugeneholt.co.za`

---

# 1. Executive Summary

The purpose of `eugeneholt.co.za` is to generate qualified enquiries for custom software development and consulting work.

The website is not a traditional developer portfolio.

It should not primarily attempt to prove that Eugene can program, display a collection of technologies, or impress other developers. LinkedIn already provides the broader professional profile, employment history, education and general background.

The website has a narrower commercial purpose:

1. Explain what Eugene offers.
2. Help prospective clients recognise problems he can solve.
3. Demonstrate relevant commercial experience without overwhelming the visitor.
4. Explain what working with Eugene looks like.
5. Reduce the perceived risk of making first contact.
6. Convert appropriate visitors into consultation enquiries.

The primary proposition is:

> **Custom software for businesses that have outgrown spreadsheets, manual processes and generic tools.**

The underlying service is not simply software development.

The service is Eugene's ability to understand an operational problem, determine whether software is appropriate, design a suitable solution, build it, deploy it and continue supporting it where required.

The website should therefore present Eugene as an experienced software engineer who solves operational business problems through software.

---

# 2. Primary Business Positioning

## 2.1 Core positioning

Eugene builds:

* custom business systems
* internal operational software
* workflow and process automation
* technical and engineering software
* improvements to existing bespoke systems

The strongest initial audience is:

* engineering companies
* technical businesses
* specialist service businesses
* established SMEs with non-trivial internal processes

The website must not restrict Eugene exclusively to those industries.

The positioning should remain broad enough that a suitable company outside engineering can recognise itself in the problems described.

## 2.2 Primary customer problem

The website should repeatedly communicate a recognisable transition:

**Spreadsheets + email + manual admin + generic SaaS**

becomes:

**Software designed around the actual business process**

Typical signals that a prospective client may need Eugene's services include:

* critical processes have become dependent on complicated spreadsheets
* data is repeatedly copied between systems
* reports or documents are manually assembled
* a workflow involves repetitive administrative steps
* existing software does not match the way the company works
* business rules live in people's heads or spreadsheet formulas
* different employees maintain different versions of the same information
* technical calculations are repeated manually
* customer, project or operational information is fragmented
* an existing custom system needs to be extended or repaired
* the company knows a process is inefficient but does not know whether custom software is justified

## 2.3 What Eugene is selling

The site must sell:

> **Expertise, problem solving and implementation capability.**

It must not sell:

> Django development hours.

Technology is supporting evidence, not the product.

---

# 3. Target Audience

## 3.1 Primary audience

Decision makers in small and medium-sized businesses, particularly:

* business owners
* managing directors
* operations managers
* engineering managers
* technical directors
* department heads
* senior staff responsible for internal processes

## 3.2 Secondary audience

Technical staff evaluating whether Eugene is capable of delivering the work, including:

* internal developers
* IT managers
* software leads
* external technical advisers

The site should satisfy this audience through the quality of the case studies, technical competency and delivery process, rather than putting the technology stack at the centre of the message.

---

# 4. Site Goals

## Primary goal

Generate qualified consultation enquiries.

## Secondary goals

Establish that Eugene:

* works professionally with real businesses
* understands operational processes
* has commercial production experience
* can own a project from requirements through production
* understands both application development and deployment
* can work with technical and engineering requirements
* is willing to recommend against custom development when it is not justified

## Non-goals

The website is not intended to:

* find permanent employment
* advertise commodity web development
* attract generic website-building work
* act as a technical blog at launch
* function as a social network
* provide customer accounts
* provide prospective clients with an online project dashboard
* showcase every project Eugene has ever worked on
* display large numbers of application screenshots
* compete visually with design-agency websites

---

# 5. Brand Principles

The website should communicate four characteristics.

## 5.1 Competence

The visitor should feel that Eugene understands what he is doing.

This should come from clarity, precision and evidence rather than self-congratulation.

Avoid statements such as:

> Passionate developer creating innovative digital experiences.

Use concrete descriptions instead.

## 5.2 Restraint

The site should look deliberately designed rather than decorated.

Whitespace, typography, proportion and hierarchy should do most of the visual work.

## 5.3 Practicality

The language should make it clear that Eugene cares about whether a solution is useful, maintainable and commercially justified.

## 5.4 Trust

The free consultation, straightforward privacy policy and willingness to recommend an existing solution should establish that the first conversation is exploratory rather than a sales trap.

---

# 6. Voice and Tone

## 6.1 Tone

The writing should be:

* professional
* calm
* confident
* concise
* technically credible
* commercially aware
* plain-English
* pragmatic

It should not be:

* corporate
* hyperbolic
* overly casual
* developer-centric
* full of startup jargon
* artificially inspirational
* filled with buzzwords

## 6.2 Writing rules

Prefer:

> I build custom software around the way your business works.

Avoid:

> I leverage cutting-edge technologies to create scalable digital solutions.

Prefer:

> If an existing product already solves the problem well, I will tell you.

Avoid:

> Together, we can unlock your digital transformation journey.

Prefer:

> The system replaced a manual document workflow with a centralised process.

Avoid:

> The solution revolutionised productivity through seamless innovation.

## 6.3 First-person voice

Use **I**, not **we**.

The site should not pretend Eugene is a larger consultancy or agency.

The personal nature of the service is an advantage.

---

# 7. Information Architecture

The primary navigation will contain exactly four pages:

1. **Home**
2. **Services**
3. **Selected Work**
4. **Contact**

The persistent navigation CTA will be:

**Free Consultation**

The site will additionally contain utility/legal pages:

* Privacy Policy
* Contact success page
* 404 page
* 500 page

There will be no standalone About page at launch.

There will be no Blog link at launch.

There will be no Login link.

The Django administration interface exists but is not part of the public navigation.

---

# 8. Global Navigation

## Desktop

Left:

**Eugene Holt**

Centre/right:

* Services
* Selected Work
* Contact

Far right:

**Free Consultation**

The homepage link is the Eugene Holt wordmark rather than a separate Home navigation item on desktop.

## Mobile

Header contains:

**Eugene Holt**

and a standard menu button.

Expanded menu:

* Home
* Services
* Selected Work
* Contact
* Free Consultation

No unusual navigation behaviour.

No sticky side navigation.

## Sticky behaviour

The header should become sticky after scrolling.

It should use:

* subtle backdrop
* slightly opaque background
* 1px bottom border

No dramatic animations.

---

# 9. Homepage Specification

Route:

`/`

## 9.1 Hero

### Eyebrow

`CUSTOM BUSINESS SOFTWARE`

### H1

> **Custom software for businesses that have outgrown spreadsheets, manual processes and generic tools.**

### Supporting copy

> I design and build business systems, technical software and workflow automation around the way your company actually works.

### Primary CTA

**Book a free consultation**

Destination:

`/contact/`

### Secondary CTA

**Explore services**

Destination:

`/services/`

### Supporting reassurance

Small text beneath CTAs:

> No obligation. If an existing solution already fits the problem, I will recommend that instead.

### Visual treatment

The hero will not include:

* an illustration
* code
* a laptop mockup
* application screenshots
* floating icons
* a profile image

The typography and spacing are the visual centre.

A subtle abstract grid or line detail may exist as a background motif, but it must be rendered in CSS and remain barely visible.

The hero should occupy approximately 75 to 85 percent of the first desktop viewport.

---

# 10. Homepage: Services Overview

### Eyebrow

`WHAT I DO`

### H2

> **Software for complicated business processes.**

### Intro

> I focus on systems where existing tools no longer fit the process well, or where manual work has become an unnecessary part of running the business.

Display four service cards.

## Card 1

### Custom Business Systems

> Purpose-built internal software for managing the processes, information and workflows that are specific to your business.

Link:

**Learn more**

Target:

`/services/#business-systems`

## Card 2

### Process Automation

> Replace repetitive administration, manual hand-offs and document-heavy workflows with reliable automated processes.

## Card 3

### Technical Software

> Turn calculations, technical rules, product logic and specialised workflows into software your team can use consistently.

## Card 4

### Existing System Improvement

> Extend, modernise or stabilise custom systems that already form part of your operation.

### Design

Cards are rectangular.

No excessive border radius.

No gradient backgrounds.

Cards use:

* 1px border
* minimal shadow or no shadow
* generous padding
* small numbered identifier in monospace

Example:

`01 / BUSINESS SYSTEMS`

---

# 11. Homepage: Free Consultation

This is a major conversion section.

### Eyebrow

`FREE INITIAL CONSULTATION`

### H2

> **Not sure whether custom software is the right solution?**

### Body

> You do not need to arrive with a technical specification.
>
> I offer a free initial consultation of up to one hour to understand how the current process works, where the problems are and whether custom software would genuinely benefit your business.
>
> If an existing product or a simpler approach already solves the problem well, I will tell you.

### CTA

**Discuss your process**

Destination:

`/contact/`

### Supporting copy

> No obligation to proceed with a development project.

### Design

This section should visually stand out without using a bright promotional colour.

Use the site's dark surface background with light text.

This should be the only major dark full-width content section on the homepage.

---

# 12. Homepage: How I Work

### Eyebrow

`HOW I WORK`

### H2

> **From operational problem to working software.**

### Intro

> A custom system should start with the business process, not with a list of technologies.

Five stages.

## 01 Understand

> We start with the current process, the people involved, the pain points and what a successful outcome would look like.

## 02 Evaluate

> I assess whether custom development is justified and whether an existing product or simpler solution would make more sense.

## 03 Design

> If custom software is appropriate, I translate the requirements into a clear technical approach, scope and implementation plan.

## 04 Build

> The system is developed iteratively, with working functionality reviewed throughout the process rather than only at the end.

## 05 Deploy & Support

> I handle production deployment and can continue maintaining, supporting and improving the system after launch.

### Layout

Desktop:

Five-column progression.

Tablet:

Two or three columns.

Mobile:

Vertical sequence.

Use strong numbering.

Do not use cartoon icons.

---

# 13. Homepage: Selected Work Preview

### Eyebrow

`SELECTED WORK`

### H2

> **Software built around real operational requirements.**

### Supporting copy

> A selection of systems I have designed, developed and operated in production.

Display two case-study cards at launch.

No screenshots.

No fake browser frames.

## Case Study 1

### Category

`ENGINEERING / INTERNAL SYSTEM`

### Title

**Engineering Document & Workflow System**

### Summary

> A centralised internal platform for managing engineering projects, document workflows, approvals, generated outputs and operational records.

### Capabilities

`Project workflows / Document generation / Approvals / Audit history`

CTA:

**View case study**

## Case Study 2

### Category

`ENGINEERING / SALES PLATFORM`

### Title

**Sales & Engineering Platform**

### Summary

> A bespoke platform combining project management, technical product selection, pricing logic, automated documentation and controlled customer-facing workflows.

### Capabilities

`Product selection / Pricing / Reporting / Customer workflows`

CTA:

**View case study**

### Section CTA

**View all selected work**

Destination:

`/work/`

---

# 14. Homepage: About

### Eyebrow

`ABOUT`

### H2

> **Software engineering with end-to-end ownership.**

### Copy

> I'm Eugene Holt, a software engineer based in South Africa.
>
> I work on custom business systems from the initial requirements and architecture through development, deployment and ongoing production support.
>
> My background is strongest in engineering and technical business software, where the challenge is often less about building another application and more about understanding complicated processes well enough to improve them.
>
> I hold a BSc in Information Technology and work professionally on production systems used by engineering businesses and their clients.

### Optional portrait

A single professional photograph may be used here.

Requirements:

* natural
* professional
* no suit required
* neutral background
* no staged laptop
* cropped consistently
* black-and-white or low-saturation treatment acceptable

The photograph is optional.

The page must still look complete without it.

---

# 15. Homepage: Final CTA

Full-width section before footer.

### H2

> **Have a process that could work better?**

### Copy

> Tell me how it works today. We can figure out whether software is the right next step.

### CTA

**Book a free consultation**

---

# 16. Services Page

Route:

`/services/`

## Hero

### Eyebrow

`SERVICES`

### H1

> **Software designed around the way your business operates.**

### Body

> I help businesses replace inefficient manual processes, unsuitable generic tools and fragmented workflows with software built around their actual requirements.
>
> The starting point is always the business problem. The technology comes afterwards.

CTA:

**Book a free consultation**

---

# 17. Service 1: Custom Business Systems

Anchor:

`#business-systems`

### Label

`01`

### H2

**Custom Business Systems**

### Description

> When an important business process has become too complicated for spreadsheets, email and generic software, a purpose-built system can bring the workflow, data and business rules into one place.

### Suitable for

* project and job management
* customer and account workflows
* internal operational platforms
* role-based internal tools
* dashboards and structured operational data
* specialised administration systems
* business processes that do not fit generic SaaS products

### Typical situation

> Your business already has a working process, but the software supporting it is fragmented, manual or increasingly difficult to manage.

### What Eugene provides

> I work with you to understand the existing process, identify what should be preserved or improved, and build the system around those requirements.

---

# 18. Service 2: Process & Workflow Automation

Anchor:

`#automation`

### Label

`02`

### H2

**Process & Workflow Automation**

### Description

> Repetitive work is often a sign that the process, rather than the employee, needs better tooling.

### Suitable for

* automated document generation
* report generation
* approval workflows
* recurring data processing
* structured hand-offs between teams
* pricing and quotation workflows
* integration between existing systems
* administrative processes with predictable rules

### Typical situation

> Employees repeatedly copy data, assemble documents, perform the same checks or move information between systems.

### What Eugene provides

> I identify which parts of the workflow can be automated safely and build the automation into a process that remains understandable and maintainable.

---

# 19. Service 3: Technical Software

Anchor:

`#technical-software`

### Label

`03`

### H2

**Technical & Engineering Software**

### Description

> Some business processes are difficult to solve with generic software because the workflow depends on technical rules, calculations or specialised domain knowledge.

### Suitable for

* engineering calculations
* technical product-selection systems
* configuration logic
* pricing engines
* rules-based workflows
* technical reports and datasheets
* structured engineering data
* specialised internal tooling

### Typical situation

> Important technical logic currently lives in spreadsheets, formulas, documents or the knowledge of individual employees.

### What Eugene provides

> I translate those rules into maintainable software while working directly with the people who understand the underlying technical process.

---

# 20. Service 4: Existing System Improvement

Anchor:

`#existing-systems`

### Label

`04`

### H2

**Existing System Improvement**

### Description

> Replacing an existing application is not always the right answer. Sometimes the better investment is to improve what already works.

### Suitable for

* adding functionality to existing systems
* replacing fragile parts of an application
* improving performance
* production reliability work
* modernising workflows
* database and data-model improvements
* integrations
* deployment and infrastructure improvements

### Typical situation

> The existing system provides business value but has become difficult to maintain, extend or operate reliably.

### What Eugene provides

> I assess the current system and focus on changes that improve its usefulness without introducing unnecessary redevelopment.

---

# 21. Services Page: What I Do Not Sell

This section should be included subtly.

### H2

> **A focused service, not generic IT outsourcing.**

### Copy

> My work is centred on business software and the processes around it. I do not position myself as a general IT support provider, marketing agency or commodity website builder.
>
> Where a project requires adjacent infrastructure, deployment or integration work, I can handle that as part of delivering the software.

This section helps qualify enquiries.

---

# 22. Services Page: Consultation Section

### Eyebrow

`START HERE`

### H2

> **The first conversation is free.**

### Body

> The initial consultation is a working session of up to one hour.
>
> We will discuss the process you want to improve, how it currently works, where the friction is and what an appropriate solution might look like.
>
> There is no requirement to proceed with custom development.
>
> If existing software already solves the problem adequately, or if I believe custom software would be a poor investment, I will say so.

### CTA

**Book a free consultation**

---

# 23. Selected Work Page

Route:

`/work/`

Navigation label:

**Selected Work**

Page URL intentionally uses `/work/`.

## Hero

### Eyebrow

`SELECTED WORK`

### H1

> **Examples of systems built around real business processes.**

### Intro

> These case studies focus on the problem, the system and my involvement rather than screenshots or technology demonstrations.

Display case studies vertically with strong typography.

---

# 24. Case Study: Engineering Document & Workflow System

Route:

`/work/engineering-document-workflow-system/`

## Header

Category:

`ENGINEERING / INTERNAL BUSINESS SYSTEM`

### H1

**Engineering Document & Workflow System**

### Summary

> A bespoke internal platform designed to centralise engineering project information, document workflows, approvals and operational records.

## Context

> Engineering work often produces a large amount of structured project information, calculations, documentation and review history. When those processes are distributed across spreadsheets, files and manual administration, maintaining consistency becomes increasingly difficult.

## The Problem

> The internal workflow required a central system capable of bringing project information, engineering processes and generated documentation into a consistent environment.
>
> The solution also needed to support real production use, controlled access and continued development as requirements evolved.

## The Solution

> I designed and developed a web-based engineering document and workflow system around the organisation's existing operational requirements.
>
> The platform centralises project data and supports structured engineering workflows, generated documents, approval processes, audit history and other operational tooling.

## Key Capabilities

* project and engineering data management
* document generation
* structured approval workflows
* audit and change history
* user access controls
* operational administration
* production deployment and backups

## My Involvement

> I am responsible for the system across the full lifecycle, including requirements analysis, architecture, backend development, frontend implementation, database design, deployment, infrastructure and ongoing maintenance.

## Outcome

> The platform provides a central environment for processes that would otherwise depend on a combination of manual administration, disconnected information and document-based workflows.
>
> It remains an actively developed production system, allowing functionality to evolve alongside the organisation's operational requirements.

## Technical Note

Small, understated section at bottom:

`Python / Django / PostgreSQL / HTMX / Docker / Linux`

Technology must not visually dominate.

## CTA

> **Have a similar internal process?**

Button:

**Discuss it with me**

---

# 25. Case Study: Sales & Engineering Platform

Route:

`/work/sales-engineering-platform/`

Do not identify FanMovement unless explicit written permission has been obtained.

## Header

Category:

`ENGINEERING / SALES & TECHNICAL PLATFORM`

### H1

**Sales & Engineering Platform**

### Summary

> A production platform combining project management, technical product selection, pricing, automated reporting and controlled external workflows.

## Context

> The business process combines commercial and technical work. Users need to manage projects, select appropriate products, apply business and engineering rules, generate technical documentation and produce pricing information from the same underlying data.

## The Problem

> Managing these workflows across separate tools creates duplication and makes it difficult to maintain a consistent source of project, product and pricing information.

## The Solution

> I built and continue to develop a bespoke web platform that brings the commercial and engineering workflows into one system.
>
> The platform supports internal staff as well as controlled external workflows, with permissions and available functionality changing according to the user's role and access context.

## Key Capabilities

* project management
* technical product selection
* engineering business rules
* pricing logic
* automated datasheet generation
* pricing and reporting workflows
* internal and external access modes
* role-based permissions
* production infrastructure and backups

## My Involvement

> My involvement covers system design, application architecture, backend and frontend development, data modelling, report generation, deployment, infrastructure, maintenance and ongoing feature development.

## Outcome

> The system provides a single platform for workflows that span sales, technical product selection, pricing and documentation.
>
> It continues to operate as a live production application and is developed further as business requirements change.

## Technical Note

`Python / Django / PostgreSQL / HTMX / Docker / Linux / Nginx`

## CTA

**Discuss a similar system**

---

# 26. Future Case Studies

The design must accommodate additional case studies without redesign.

Target maximum on the Selected Work index:

**4 to 6 featured case studies**

Do not create a catalogue of dozens of minor projects.

Only include work that supports the commercial positioning.

A case study should qualify if it demonstrates at least one of:

* significant business process automation
* a custom operational system
* technical business logic
* meaningful end-to-end ownership
* a production system used by a real organisation

---

# 27. Contact Page

Route:

`/contact/`

This page is the primary conversion destination.

## Hero

### Eyebrow

`FREE INITIAL CONSULTATION`

### H1

> **Let's see whether software can improve the way your business works.**

### Body

> I offer a free initial consultation of up to one hour to understand the process you want to improve and determine whether custom software is the right approach.
>
> You do not need a specification or a technical solution in mind.

---

# 28. Contact Form

Fields:

## Name

Key:

`name`

Type:

text

Required:

yes

Maximum:

120 characters

Label:

**Your name**

## Company

Key:

`company`

Type:

text

Required:

yes

Maximum:

160 characters

Label:

**Company**

## Email

Key:

`email`

Type:

email

Required:

yes

Maximum:

254 characters

Label:

**Email address**

## Company description

Key:

`company_description`

Type:

textarea

Required:

no

Maximum:

1,000 characters

Label:

**What does your company do?**

Helper:

> A sentence or two is enough.

## Problem

Key:

`problem`

Type:

textarea

Required:

yes

Maximum:

5,000 characters

Label:

**What process or problem would you like to improve?**

Helper:

> Describe how it works today and what is causing difficulty. Technical detail is not required.

## Current tools

Key:

`current_tools`

Type:

textarea

Required:

no

Maximum:

1,500 characters

Label:

**What do you currently use?**

Helper:

> For example: spreadsheets, email, existing software or a manual process.

## Privacy acknowledgement

Required checkbox.

Text:

> I understand that the information I submit will be stored and used to respond to my enquiry in accordance with the Privacy Policy.

`Privacy Policy` links to `/privacy/`.

This checkbox records acknowledgement of the privacy notice.

It should not be written as consent to marketing.

No newsletter subscription.

No marketing opt-in.

---

# 29. Contact Form CTA

Button:

**Request a free consultation**

Beneath button:

> No obligation. I will use the email address above to respond directly.

---

# 30. Form Success State

POST follows Post/Redirect/Get.

Redirect:

`/contact/thanks/`

### H1

> **Thanks. I've received your enquiry.**

### Body

> I will review what you have sent and reply directly to the email address you provided.
>
> The first conversation is exploratory. There is no obligation to proceed with a project.

CTA:

**Return home**

No automated email is required.

---

# 31. Contact Notification Flow

Submission sequence:

1. User submits form.
2. Django validates input.
3. Anti-spam checks run.
4. Submission is committed to database.
5. Transaction completes.
6. ntfy notification is attempted.
7. User is redirected to success page.

The form submission must **not fail** because ntfy is unavailable.

The database is the source of truth.

ntfy is only the alerting mechanism.

## Example notification

Title:

`New eugeneholt.co.za enquiry`

Message:

```text
John Smith
Acme Engineering
john@acme.co.za

We currently manage...
```

Notification should include a private admin link:

`https://eugeneholt.co.za/admin/contact/contactsubmission/<id>/change/`

Do not include the entire 5,000-character enquiry in the push notification.

---

# 32. ntfy Integration

Use HTTPS POST requests to the configured ntfy server/topic.

Configuration through environment variables:

```text
NTFY_URL=
NTFY_TOPIC=
NTFY_TOKEN=
```

The token must never appear in:

* source control
* rendered HTML
* JavaScript
* browser requests

ntfy requests originate exclusively from Django on the server.

Timeout:

5 seconds maximum.

Failures:

* logged server-side
* do not roll back form submission
* visible in admin through a `notification_sent` flag

---

# 33. Contact Submission Data Model

Model:

`ContactSubmission`

Fields:

```text
id
name
company
email
company_description
problem
current_tools
created_at
updated_at
ip_hash
user_agent
privacy_notice_version
privacy_acknowledged_at
status
internal_notes
notification_sent
notification_sent_at
```

## Status choices

* New
* Reviewed
* Replied
* Qualified
* Not a Fit
* Converted
* Closed

Default:

`New`

## IP handling

Do not permanently store raw IP addresses.

For abuse prevention, compute a salted one-way hash.

Purpose:

* rate limiting
* abuse detection

Raw server access logs may temporarily contain IP addresses and are covered separately by retention rules.

---

# 34. Database Decision

Use:

**SQLite**

This is a deliberate decision.

The public site performs almost no writes.

The primary persistent application data consists of contact enquiries and admin metadata.

SQLite provides:

* substantially lower operational complexity
* no separate database service
* simple backups
* excellent performance for this workload
* straightforward Django support

Django officially supports SQLite, although its general production guidance favours PostgreSQL for larger production applications. For this site's extremely low-write workload, the operational simplicity of SQLite is preferable.

Configuration:

* SQLite database stored on a persistent host volume
* WAL mode enabled
* sane busy timeout
* daily backups
* one application container
* multiple Gunicorn workers permitted because writes are extremely infrequent

If the website later grows into a client portal or gains write-heavy functionality, migrate to PostgreSQL.

PostgreSQL is not required at launch.

---

# 35. Application Stack

## Backend

**Python**

**Django 5.2 LTS**

Reason:

The site benefits more from long-term support and stability than from the latest feature release. Django 5.2 remains supported for security and data-loss fixes until April 2028.

Do not use Django 6.1 simply because it is newer. Django 6.1 is the current feature release as of September 2026, but its support window is shorter than 5.2 LTS.

## Rendering

Server-rendered Django templates.

No SPA.

No React.

No Vue.

No Next.js.

No frontend API layer.

The site does not have a product requirement that justifies them.

## JavaScript

Minimal vanilla JavaScript only.

JavaScript responsibilities:

* mobile navigation
* small progressive enhancement where required

The contact form must work without custom JavaScript.

## CSS

**Tailwind CSS 4.x**

Tailwind is used as a styling system, not as a source of premade visual identity.

Create local reusable Django template components/partials rather than introducing a large UI library.

## Icons

**Lucide**

Use sparingly.

Primary design should not rely on icons.

---

# 36. Django Project Structure

Recommended structure:

```text
eugeneholt/
├── manage.py
├── pyproject.toml
├── Dockerfile
├── compose.prod.yaml
├── .env.example
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── local.py
│   │   └── production.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/
│   ├── views.py
│   ├── urls.py
│   └── context_processors.py
├── contact/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── services.py
│   ├── urls.py
│   ├── views.py
│   └── tests/
├── templates/
│   ├── base.html
│   ├── partials/
│   ├── core/
│   ├── contact/
│   └── errors/
├── static/
│   ├── src/
│   │   └── app.css
│   ├── dist/
│   ├── fonts/
│   └── images/
└── content/
    └── work/
```

Case-study content is version-controlled.

Do not build a CMS.

The owner of this website is a software developer. Editing a case study through Git is simpler and more reliable than introducing content-management complexity.

---

# 37. Django Admin

Route:

`/admin/`

Public users are never asked to authenticate.

Admin is used for:

* contact enquiry management
* status updates
* internal notes
* reviewing ntfy delivery status

## ContactSubmission admin list

Columns:

* created_at
* name
* company
* email
* status
* notification_sent

Filters:

* status
* created_at
* notification_sent

Search:

* name
* company
* email
* problem

Default ordering:

newest first

## Detail view

Show:

* all submitted fields
* timestamps
* status
* internal notes
* privacy notice version
* hashed IP
* notification information

## Data safety

Submission fields are read-only after creation except:

* status
* internal_notes

Original enquiry content should not be edited.

---

# 38. Admin Security

The admin is not linked publicly.

Security layers:

1. HTTPS only
2. Cloudflare proxy
3. Cloudflare Access protecting `/admin/*`
4. Django authentication
5. Strong unique admin password
6. CSRF protection
7. Secure session cookies
8. Admin page marked `noindex`

This intentionally creates two authentication barriers for admin access.

No public user accounts.

No registration.

No password reset endpoint exposed publicly.

---

# 39. Hosting Architecture

Existing VPS will host the application.

Architecture:

```text
Internet
   |
Cloudflare
   |
Nginx
   |
Gunicorn
   |
Django
   |
SQLite
```

Docker will be used for the Django application.

Nginx remains host-level or containerised according to the existing VPS convention. For this project, use host-level Nginx if the VPS already manages other virtual hosts that way.

Application container:

* Python
* Django
* Gunicorn
* compiled static files

Persistent host paths:

```text
/opt/eugeneholt/data/db.sqlite3
/opt/eugeneholt/backups/
```

---

# 40. Domain and TLS

Canonical origin:

`https://eugeneholt.co.za`

Redirect:

`https://www.eugeneholt.co.za`

to:

`https://eugeneholt.co.za`

All HTTP requests redirect to HTTPS.

Use Cloudflare DNS proxy.

SSL mode:

**Full (strict)**

Origin must have a valid certificate.

---

# 41. Static Files

Use Django `collectstatic`.

Serve static assets through Nginx.

Assets receive hashed filenames.

Cache policy:

Versioned assets:

`Cache-Control: public, max-age=31536000, immutable`

HTML:

short/no persistent caching.

Do not use a CDN framework dependency for runtime CSS or JavaScript.

---

# 42. Fonts

## Primary typeface

**IBM Plex Sans**

Use for:

* body
* navigation
* headings
* buttons
* forms

Weights:

* 400
* 500
* 600

Avoid 700 except where absolutely necessary.

## Secondary typeface

**JetBrains Mono**

Use only for:

* eyebrows
* numbered sections
* case-study metadata
* tiny technical labels

Do not use monospace for body content.

This keeps a subtle engineering/developer character without making the website look like a coding portfolio.

Self-host both fonts.

Do not load fonts from Google Fonts at runtime.

No third-party font requests.

A Nerd Font variant is not needed on the public site. Nerd Font glyphs provide no meaningful benefit for visitors and would increase the visual tendency toward developer branding.

---

# 43. Colour Palette

The palette is fixed.

## Background

`#F6F5F1`

Warm off-white.

Primary page background.

## Surface

`#FFFFFF`

Cards and forms.

## Primary text

`#171816`

Near-black with slight warmth.

## Secondary text

`#62645F`

Muted body/metadata.

## Border

`#D8D8D2`

## Dark surface

`#1B211E`

Used for the free-consultation section and footer.

## Dark surface text

`#F6F5F1`

## Accent

`#315C4C`

Deep muted green.

Used for:

* primary buttons
* links
* active states
* restrained emphasis

## Accent hover

`#26493C`

## Light accent surface

`#E5ECE8`

Used sparingly for tags and subtle highlighted information.

## Error

`#A63A36`

## Success

`#356747`

No gradients.

No purple.

No neon colours.

No blue SaaS aesthetic.

---

# 44. Visual Language

The visual style is:

**Modern engineering consultancy with editorial restraint.**

Characteristics:

* strong alignment
* whitespace
* clear grid
* deliberate typography
* fine borders
* limited colour
* little ornamentation
* no excessive shadows

## Border radius

Small.

Cards:

`rounded-lg`, approximately 8px.

Buttons:

6 to 8px.

Do not use giant pill-shaped components except small metadata tags.

## Shadows

Almost none.

Use borders to define surfaces.

If a shadow is required:

very soft and low opacity.

## Animation

Maximum transition duration:

200ms.

Permitted:

* colour transition
* subtle translate of 1 to 2px on CTA hover
* menu transition

Not permitted:

* scroll-triggered reveal animations
* parallax
* bouncing icons
* animated gradient backgrounds
* typewriter effects
* custom cursor
* page transition theatrics

---

# 45. Layout System

## Maximum content width

`1280px`

## Reading width

Long-form content:

`720px to 780px`

## Standard container

Desktop:

32px horizontal padding minimum.

Large desktop:

48px.

Tablet:

24px.

Mobile:

20px.

## Section spacing

Desktop:

120px vertical.

Tablet:

96px.

Mobile:

72px.

## Grid

Desktop:

12-column conceptual grid.

Actual Tailwind layouts should remain straightforward.

---

# 46. Typography Scale

## H1 desktop

`clamp(3rem, 6vw, 5.5rem)`

Line-height:

0.98 to 1.04

Weight:

500 or 600

Hero heading should be large but not oversized purely for visual spectacle.

## H2

`clamp(2rem, 4vw, 3.25rem)`

## H3

1.4 to 1.75rem

## Body large

1.2rem

Line-height:

1.65

## Body

1rem to 1.0625rem

Line-height:

1.7

## Small

0.875rem

## Eyebrows

JetBrains Mono.

0.75 to 0.8125rem.

Uppercase.

Letter spacing approximately `0.08em`.

---

# 47. Buttons

## Primary

Background:

accent green

Text:

white/off-white

Padding:

approximately `12px 18px`

Text:

medium weight

## Secondary

Transparent.

Dark text.

1px border.

## Text link

Underline appears on hover.

Arrow icon optional.

Use `→`, not a decorative SVG where unnecessary.

---

# 48. Forms

Forms should feel serious and quiet.

Inputs:

* white background
* 1px border
* 8px radius
* minimum 48px height
* clear focus ring
* labels above fields
* no floating labels

Textarea:

minimum 140px.

Focus:

2px accent ring with adequate contrast.

Validation errors appear directly below each field.

Do not clear fields after a validation error.

---

# 49. Responsive Behaviour

Breakpoints align with Tailwind defaults.

Mobile-first.

Important behaviours:

* hero text wraps naturally
* service cards become single-column
* how-I-work becomes vertical
* navigation collapses
* case studies remain readable without horizontal scrolling
* CTA buttons become full-width only where appropriate
* form remains one column at all widths

No horizontal carousels.

---

# 50. Accessibility

Target:

**WCAG 2.2 AA**

Requirements:

* semantic headings
* one H1 per page
* keyboard-accessible navigation
* visible focus states
* minimum contrast
* labelled form controls
* error messages connected using `aria-describedby`
* mobile menu keyboard accessible
* skip-to-content link
* reduced motion respected
* no information conveyed exclusively through colour
* landmarks: header, nav, main, footer
* meaningful link text

---

# 51. SEO Strategy

The site targets service-intent searches rather than developer-employment searches.

## Core concepts

* custom business software South Africa
* custom internal software
* business process automation
* engineering software development
* custom business systems
* workflow automation
* bespoke engineering software

Do not keyword-stuff page copy.

## Homepage title

`Custom Business Software & Automation | Eugene Holt`

## Homepage description

> Custom business systems, technical software and workflow automation for businesses that have outgrown spreadsheets, manual processes and generic tools.

## Services title

`Custom Software Development Services | Eugene Holt`

## Selected Work title

`Selected Software Engineering Work | Eugene Holt`

## Contact title

`Free Software Consultation | Eugene Holt`

---

# 52. Structured Data

Add JSON-LD.

Types:

* `Person`
* `ProfessionalService`

Include:

* Eugene Holt
* URL
* job title: Software Engineer
* country: South Africa
* service categories

Do not include fake reviews or ratings.

---

# 53. Technical SEO

Generate:

`/sitemap.xml`

Generate:

`/robots.txt`

Canonical tags on every page.

Open Graph tags.

Twitter/X summary cards.

Set meaningful page descriptions.

404 returns real HTTP 404.

Noindex:

* admin
* contact success page

---

# 54. Social Preview

Create one restrained Open Graph image.

Dimensions:

1200 × 630.

Content:

```text
Eugene Holt

Software Engineer
Business Systems & Automation

eugeneholt.co.za
```

Use site colours and typography.

No stock imagery.

---

# 55. Analytics Decision

Do **not** install third-party analytics at launch.

Do not use:

* Google Analytics
* Meta Pixel
* Hotjar
* Microsoft Clarity
* advertising pixels

Initial traffic is likely to be low enough that these provide little practical value while adding privacy, tracking and performance complexity.

Use:

* Nginx access logs
* contact-submission conversion data

If traffic grows enough to justify behavioural analytics, add a privacy-conscious analytics system later as a separate decision.

---

# 56. Cookie Policy

There is no cookie consent banner at launch.

Public site cookies are limited to technically necessary functionality such as Django's CSRF protection when interacting with the contact form.

No advertising cookies.

No analytics cookies.

No tracking cookies.

Admin authentication cookies affect only Eugene.

The Privacy Policy should disclose necessary cookies in plain language.

Do not display an irritating consent banner when there is nothing meaningful to consent to.

---

# 57. Privacy and POPIA

The contact form collects personal information, including names, email addresses and correspondence. POPIA treats identifying information such as names, email addresses and private correspondence as personal information.

The site must therefore implement a transparent privacy notice.

POPIA requires the responsible party to inform data subjects about matters including what is collected, the responsible party, the purpose of collection, whether provision is voluntary, relevant recipients, and access or correction rights.

The policy below is a practical website privacy notice, not a substitute for professional legal advice if the business grows significantly.

---

# 58. Privacy Policy Page

Route:

`/privacy/`

### H1

**Privacy Policy**

### Last updated

Display date.

## 1. Who is responsible for your information?

> This website is operated by Eugene Holt in South Africa.
>
> For purposes of the Protection of Personal Information Act 4 of 2013 (POPIA), Eugene Holt is the responsible party for personal information collected through this website.
>
> Privacy enquiries can be submitted through the contact details provided on this website.

A public email address should be inserted here before launch.

## 2. Information I collect

> When you submit the contact form, I may collect:
>
> * your name
> * your company name
> * your email address
> * information about your company
> * information about the process, project or problem you describe
> * information about tools or systems you currently use
> * basic technical information required for security and abuse prevention
>
> You choose whether to submit an enquiry. If you do not provide the required contact information, I will not be able to respond to the enquiry.

## 3. Why I collect it

> Information submitted through the contact form is used to:
>
> * review and respond to your enquiry
> * arrange and conduct an initial consultation
> * determine whether my services are appropriate for your requirements
> * maintain a record of relevant business correspondence
> * protect the website against spam, abuse and security threats
>
> Information submitted for an enquiry is not automatically added to a marketing list.

## 4. How the information is stored

> Contact enquiries are stored on the server hosting this website and are accessible only through restricted administration tools.
>
> Reasonable technical and organisational safeguards are used to protect submitted information against unauthorised access, loss or misuse.

POPIA requires reasonable technical and organisational measures to protect personal information against loss, unauthorised access and unlawful processing.

## 5. Notifications

> When a contact form is submitted, a private notification may be sent through a notification service so that I know an enquiry has been received.
>
> The database record stored on this website remains the primary copy of the enquiry.

If the chosen ntfy server is hosted by a third party, this policy must be reviewed to disclose that operator and any cross-border processing before launch.

Preferred deployment:

self-host ntfy or use an ntfy instance whose privacy implications have been explicitly reviewed.

## 6. How long information is kept

> Enquiries that do not result in an ongoing business relationship are normally deleted within 12 months after the last relevant communication, unless there is a legitimate reason or legal obligation to retain them for longer.
>
> Information relating to an established client relationship may be retained for the period reasonably necessary for contractual, accounting, legal or operational purposes.

POPIA generally requires personal records not to be retained longer than necessary for the purpose for which they were collected, subject to specified exceptions.

## 7. Sharing of information

> I do not sell personal information.
>
> Information may be processed by service providers that are necessary to operate the website, hosting, security or notification infrastructure. Information may also be disclosed where required by law.

## 8. Cookies

> This website does not use advertising or behavioural tracking cookies.
>
> Technically necessary cookies may be used for functions such as protecting forms against cross-site request forgery and securing the private administration interface.

## 9. Your rights

> Subject to applicable law, you may request access to personal information held about you, request that incorrect information be corrected, or request deletion where continued retention is not justified.
>
> You may also object to certain processing of your personal information.

POPIA gives data subjects rights that include access, correction or deletion requests and objection to certain processing.

## 10. Complaints

> If you have a concern about how your personal information is handled, please contact me first so that I can address it.
>
> You may also submit a complaint to the Information Regulator of South Africa.

The Information Regulator operates the official POPIA complaints process.

## 11. Changes

> This Privacy Policy may be updated when the website, services or data-processing practices change.
>
> The latest version will always be published on this page with its effective date.

---

# 59. Privacy Retention Implementation

Create a management command:

```text
python manage.py purge_old_contact_submissions
```

Behaviour:

* identifies closed/non-client submissions older than 12 months
* supports dry-run mode
* logs deletions
* does not delete `Converted` records automatically
* requires manual review for records relating to active/former clients

Run monthly using cron/systemd timer.

---

# 60. Security

## Django settings

Production:

```text
DEBUG=False
SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
SECURE_CONTENT_TYPE_NOSNIFF=True
X_FRAME_OPTIONS=DENY
SECURE_REFERRER_POLICY=strict-origin-when-cross-origin
```

Configure trusted origins correctly.

Set HSTS after confirming HTTPS is stable.

Initial:

```text
SECURE_HSTS_SECONDS=3600
```

Increase later to one year.

Do not preload until confident all subdomains are HTTPS-safe.

## Content Security Policy

Use a restrictive CSP.

Target:

```text
default-src 'self';
script-src 'self';
style-src 'self';
font-src 'self';
img-src 'self' data:;
connect-src 'self';
frame-ancestors 'none';
base-uri 'self';
form-action 'self';
```

If Cloudflare injects scripts or other services are added, explicitly review the policy rather than weakening it broadly.

---

# 61. Contact Form Anti-Spam

Do not use CAPTCHA at launch.

Implement:

## Honeypot

Hidden field:

`website`

Expected:

empty.

## Time trap

Render signed form timestamp.

Submissions completed implausibly quickly, e.g. under 2 seconds, may be rejected or flagged.

## Rate limiting

Per hashed IP:

* maximum 5 successful submissions per hour
* maximum 15 POST attempts per hour

Implement at application or Nginx level.

## Cloudflare

Enable basic bot/security protection.

If spam becomes material, add Cloudflare Turnstile later.

Do not impose a CAPTCHA on genuine visitors pre-emptively.

---

# 62. Logging

Application logs:

* timestamp
* level
* module
* request ID where relevant

Log:

* server errors
* failed ntfy calls
* form rejection reason
* admin security events where appropriate

Do not log full contact messages.

Do not log passwords, tokens or raw form payloads.

Nginx access logs retained:

30 days.

Rotate automatically.

---

# 63. Backups

SQLite database backup:

daily.

Retention:

* 7 daily
* 4 weekly
* 3 monthly

Backups should be copied off the VPS.

Use the same offsite-storage approach already familiar from other production systems.

Backup process must use SQLite's safe backup mechanism rather than blindly copying a database file during a write.

Test restoration before launch and periodically afterwards.

---

# 64. Monitoring

At minimum monitor:

* site availability
* HTTPS
* disk usage
* application container health
* backup success

ntfy can be used for operational alerts separately from the public contact topic.

Do not use the same public-enquiry topic for infrastructure alerts.

---

# 65. Error Pages

## 404

### H1

**That page doesn't exist.**

### Copy

> The page may have moved, or the address may be incorrect.

Actions:

* Return home
* View services

No jokes that undermine the professional tone.

## 500

### H1

**Something went wrong.**

### Copy

> The request could not be completed. Please try again shortly.

Action:

Return home.

No stack traces.

---

# 66. Performance Targets

Lighthouse targets on desktop and mobile:

* Performance: 95+
* Accessibility: 95+
* Best Practices: 95+
* SEO: 95+

Core Web Vitals should comfortably pass.

Targets:

LCP under 2.5 seconds.

CLS below 0.1.

INP comfortably within good threshold.

The absence of large images, frontend frameworks and third-party scripts should make these targets realistic.

---

# 67. Image Policy

Use images rarely.

Allowed:

* optional professional portrait
* favicon
* Open Graph image

Case studies use no screenshots at launch.

No stock photography.

No decorative stock images of offices, code or people pointing at screens.

No AI-generated imagery.

The interface itself is the visual identity.

---

# 68. Footer

Dark surface.

Left:

**Eugene Holt**

Subtext:

> Software Engineer
> Business Systems & Automation

Links:

* Services
* Selected Work
* Contact
* Privacy

Bottom:

`© [current year] Eugene Holt`

Optional:

`South Africa`

No social-media icon wall.

LinkedIn can be included as a simple text link:

**LinkedIn**

GitHub should not be emphasised. Prospective clients do not need to inspect source code to decide whether Eugene can solve a business problem.

---

# 69. Favicon / Identity

Use a simple monogram:

`EH`

No elaborate logo is necessary.

Style:

* dark green background
* off-white EH
* geometric/simple
* no code brackets
* no terminal symbols

The website is a personal professional service. A full logo system would be unnecessary.

---

# 70. Source Control

Git repository.

Branches:

* `main`
* feature branches

`main` should always represent deployable production state.

Deployment should occur from a tagged or known commit.

Do not edit production files manually except for emergency recovery.

---

# 71. Dependencies

Keep dependencies deliberately small.

Core:

* Django
* Gunicorn
* HTTP client for ntfy, preferably `httpx`
* environment/config package only if needed
* WhiteNoise optional only if Nginx static serving is not used
* rate-limit library only if it materially simplifies implementation

Avoid adding packages for functionality Django already handles well.

---

# 72. Tests

## Unit tests

Contact form:

* valid submission
* required fields
* invalid email
* maximum lengths
* honeypot
* privacy acknowledgement
* rate-limit behaviour

Model:

* default status
* timestamps
* string representation

ntfy:

* successful send
* timeout
* HTTP error
* submission preserved when notification fails

## View tests

* homepage 200
* services 200
* work index 200
* both case studies 200
* privacy 200
* contact GET
* contact POST
* success redirect

## Security

* admin requires authentication
* CSRF required
* success page noindex
* invalid methods rejected where appropriate

## Smoke tests

Deployment should verify:

* `/`
* `/services/`
* `/work/`
* `/contact/`
* `/privacy/`
* static CSS
* admin login

---

# 73. CI

On push / pull request:

1. install dependencies
2. run formatting/linting
3. run tests
4. build Tailwind CSS
5. run Django system checks
6. verify migrations are committed

Recommended tools:

* Ruff
* pytest or Django test runner

Given Eugene's existing Python workflow, pytest with pytest-django is appropriate, but standard Django tests are also acceptable. Choose one and remain consistent.

For this project use:

**pytest + pytest-django**

---

# 74. Deployment

Production deployment:

```text
git pull / checkout release
docker compose build
docker compose up -d
docker compose exec web python manage.py migrate
docker compose exec web python manage.py collectstatic --noinput
```

Prefer a deployment script to repeated manual commands.

Script:

`./scripts/deploy.sh`

Responsibilities:

* verify clean expected branch/tag
* build
* migrate
* collect static
* restart
* run health check
* fail loudly

---

# 75. Health Endpoint

Private/lightweight endpoint:

`/health/`

Returns:

```json
{"status":"ok"}
```

Check:

* Django process alive
* database readable

Do not expose implementation detail.

Nginx/container health check may use it.

---

# 76. Environment Configuration

`.env.example` documents:

```text
DJANGO_SECRET_KEY=
DJANGO_ALLOWED_HOSTS=eugeneholt.co.za,www.eugeneholt.co.za
DJANGO_CSRF_TRUSTED_ORIGINS=https://eugeneholt.co.za
DATABASE_PATH=/data/db.sqlite3

NTFY_URL=
NTFY_TOPIC=
NTFY_TOKEN=

ADMIN_URL=admin/
```

Secrets remain outside Git.

---

# 77. Content Ownership and Update Workflow

Static commercial content:

Git-managed.

Case studies:

Git-managed.

Privacy policy:

Git-managed.

Contact enquiries:

database-managed.

This division is intentional.

There is no business justification for building a CMS for a website owned by a developer.

---

# 78. Launch Content Checklist

Before launch, provide:

* final public email address for privacy enquiries
* professional portrait if desired
* final LinkedIn URL
* confirmation that anonymised descriptions of existing client work are acceptable
* exact ntfy deployment choice
* final contact-form notification topic
* company/employment wording if HCE is mentioned explicitly anywhere

---

# 79. Pre-Launch Legal Checklist

Before production:

1. Read the final Privacy Policy against actual deployed behaviour.
2. Verify where ntfy processes notification data.
3. Ensure no undisclosed third-party analytics exist.
4. Ensure contact data is only used for the stated purpose.
5. Confirm retention job is configured.
6. Confirm enquiry deletion requests can be performed.
7. Ensure production backups are protected.
8. Ensure the administration interface is access-controlled.
9. Confirm the privacy notice version is recorded with each form submission.

The Information Regulator provides POPIA compliance and complaint resources through its official eServices platform.

---

# 80. User Journey

The preferred user journey is:

## Entry

Visitor arrives from:

* LinkedIn
* referral
* search result
* direct link

## Recognition

Within approximately five seconds, the visitor should understand:

> Eugene builds custom software for businesses whose processes no longer fit spreadsheets or generic tools.

## Exploration

Visitor selects:

* Services, if evaluating capability
* Selected Work, if evaluating credibility

## Risk reduction

Visitor sees:

> Free initial consultation.

and:

> If an existing solution is better, Eugene will recommend it.

## Conversion

Visitor submits a short description of the business problem.

## Follow-up

Eugene receives ntfy notification.

Eugene reviews the submission in Django admin.

Eugene replies manually from his normal email account.

No automated sales funnel.

No mailing sequence.

No CRM integration at launch.

---

# 81. What the Site Must Never Become

During implementation, reject changes that push the site toward:

## Developer portfolio clichés

* terminal windows
* GitHub contribution graphs
* skill progress bars
* language percentage charts
* giant technology logo grids
* animated code
* “Hello World”
* “I'm a passionate coder”
* GitHub as the primary CTA

## AI-template clichés

* purple gradient blobs
* excessive rounded cards
* giant glowing buttons
* vague three-column feature sections repeated endlessly
* random iconography
* stock phrases
* excessive em dashes
* unnecessary bento grids
* fake testimonials

## Agency theatre

* “we”
* fake team language
* “our experts”
* inflated corporate terminology
* pretending to have capabilities Eugene does not provide personally

## Sales pressure

* countdowns
* scarcity claims
* intrusive popups
* newsletter modals
* instant chat widgets
* fake urgency

---

# 82. Primary Conversion Copy

The following wording should remain consistent throughout the site.

## Primary service proposition

> **Custom software for businesses that have outgrown spreadsheets, manual processes and generic tools.**

## Supporting proposition

> I design and build business systems, technical software and workflow automation around the way your company actually works.

## Consultation proposition

> **Not sure whether custom software is the right solution?**

> I offer a free initial consultation of up to one hour to understand the process, identify the problem and determine whether custom software would genuinely benefit your business.

## Trust statement

> **If an existing product or simpler solution already solves the problem well, I will tell you.**

## Primary CTA

**Book a free consultation**

## Secondary CTA

**Explore services**

## Selected work CTA

**View case study**

---

# 83. Definition of Done

The first production release is complete when:

### Public site

* homepage complete
* services complete
* selected work index complete
* two case studies complete
* contact form operational
* success page operational
* privacy policy published
* custom 404/500 pages
* responsive navigation
* footer complete

### Contact flow

* database persistence works
* ntfy notification works
* ntfy failure does not lose enquiry
* Django admin supports enquiry management
* anti-spam controls operational
* privacy acknowledgement recorded

### Infrastructure

* Docker deployment
* Nginx
* HTTPS
* Cloudflare
* admin protected
* SQLite persistent volume
* backups
* health check
* production logging

### Quality

* automated tests pass
* responsive testing complete
* keyboard navigation tested
* accessibility audit performed
* Lighthouse targets met
* metadata and social preview tested
* sitemap and robots operational

### Privacy

* privacy policy matches actual processing
* data retention process configured
* no unnecessary tracking
* enquiry deletion process known
* backup handling documented

---

# 84. Final Product Character

The finished site should feel like:

> **A highly competent independent engineer who understands business operations and happens to be very capable of building the software required to improve them.**

It should not feel like:

> **A developer trying to convince people that he knows Django.**

The visitor should remember three things after leaving:

1. **Eugene builds software around difficult business processes.**
2. **He can take responsibility for the whole system, not merely write code.**
3. **I can speak to him for free and find out whether this is even worth building.**

If those three messages are clear, the website is doing its job.
