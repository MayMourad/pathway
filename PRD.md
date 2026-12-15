# Product Requirements Document (PRD)

**Working product name:** Student Opportunity Intelligence Platform (placeholder)  
**Version:** 1.0 — Discovery baseline  
**Date:** 15 December 2026  
**Status:** Draft for product validation and MVP planning  
**Initial market:** United Arab Emirates (UAE)  
**Primary audience:** High school and university students  
**Product principle:** Reliability and accuracy first; relevance second; organization third.  
**Tagline:** Less searching. More achieving.

---

## 1. Executive summary

Students currently discover development opportunities through disconnected institutional websites, social media accounts, school announcements, emails, group chats, search engines and personal networks. Searching, checking eligibility, verifying authenticity and keeping track of deadlines require repeated manual effort. Outdated or incomplete information can cause students to miss opportunities or pursue ones for which they are not eligible.

The product is a UAE-first student development and opportunity intelligence platform that consolidates trustworthy, current opportunity information, helps students identify opportunities relevant to their circumstances and ambitions, and supports follow-through through saved opportunities and deadline reminders.

The platform is not intended to be a general productivity tool or another uncurated event directory. Its primary promise is **reliable discovery**, supported by personalization and lightweight opportunity management. Official sources remain the source of truth; any AI assistance must be subordinate to that standard.

### One-sentence product idea

A UAE-first student development platform that helps high school and university students discover verified, up-to-date opportunities, identify those most relevant to their ambitions, and manage applications and deadlines in one centralized space.

## 2. Problem definition

### 2.1 Problem statement

High school and university students in the UAE struggle to discover, evaluate and manage relevant student development opportunities because information is fragmented across multiple sources, frequently outdated and time-consuming to verify, which costs them valuable time, wastes effort and leads to missed opportunities and deadlines.

### 2.2 Current alternatives and pain points

| Current alternative | Pain point | Consequence |
| --- | --- | --- |
| Official institutional social media accounts (e.g., education authorities, universities, institutes) | Students must follow and repeatedly check many accounts; posts may be missed. | Late discovery and incomplete coverage. |
| School announcements, email and group chats | Information is distributed through different channels and depends on what is shared. | Uneven awareness and limited visibility. |
| Institutional websites | Navigation and eligibility details may be difficult to locate; reminders are not consistently available. | Time spent searching and interpreting information. |
| Search engines and general-purpose AI tools | Results can be irrelevant, outdated or inaccurate. | Repeated cross-checking and potentially misleading decisions. |
| Calendars, spreadsheets, notes and reminders | Require manual entry, updates and follow-up. | Administrative burden and missed changes or deadlines. |

**Primary cost:** time spent searching, verifying and organizing opportunities.  
**Secondary costs:** wasted effort, missed deadlines, missed opportunities, stress, information overload and decision fatigue.

The discovery interview establishes these as founder-observed problems. Their frequency, severity and quantitative baseline across the wider student population remain to be validated.

## 3. Product vision, goals and boundaries

### 3.1 Vision

Become a trusted student development ecosystem that enables students to discover and act on meaningful opportunities without navigating fragmented sources or repeatedly verifying basic information themselves.

### 3.2 Product goals (ordered)

1. **Discover — trust and accessibility:** Make source-backed, current opportunities easy to find.
2. **Prioritize — relevance:** Help students identify opportunities that suit their educational stage, interests, eligibility, location and goals.
3. **Manage — productivity:** Reduce the manual burden of saving opportunities, tracking deadlines and following through.

If these goals conflict, the product must favor information reliability over coverage, relevance scoring, engagement or speed of publication.

### 3.3 Non-goals for the MVP

- Global market coverage or an all-purpose event aggregator.
- Team accountability, delegation or general project management.
- Full social networking, public student profiles or direct messaging.
- Applying on behalf of students, collecting application documents or promising acceptance.
- AI-generated opportunities without attributable official evidence.
- Monetization optimization, advertising-driven ranking or paid placement that compromises trust.

## 4. Target users and market scope

| Segment | Needs | Illustrative use case |
| --- | --- | --- |
| High school students | Age-appropriate opportunities, competitions, leadership, academic enrichment and career exploration. | A Grade 11 student finds a competition accepting their grade level and saves its application deadline. |
| University students | Internships, research, scholarships, entrepreneurship, leadership and skills development. | An undergraduate filters internships by field and eligibility, then follows an official application link. |
| Content operations staff (internal) | Efficient source review, verification, publishing, correction and auditability. | A reviewer detects a deadline change and updates the listing and affected reminders. |

The two student segments are the agreed primary audience. Internal content operations are an enabling role, not an additional customer market. Institutional partners, educators and parents may become stakeholders later; they are not separate MVP personas.

**Geographical scope:** UAE-based students, UAE-based opportunities and international or online opportunities explicitly accessible to eligible UAE-based students. International expansion should follow validated operations in the UAE. Residency and nationality must not be treated as interchangeable eligibility criteria.

## 5. Jobs-to-be-Done (JTBD)

| Priority | Job statement |
| --- | --- |
| Primary — discovery | When I am looking for opportunities to develop academically, professionally or personally, I want to access accurate, up-to-date and verified opportunities in one place, so I can spend less time searching and more time pursuing meaningful opportunities. |
| Secondary — prioritization | When I encounter multiple development opportunities, I want to identify those that align with my interests, eligibility, ambitions and availability, so I can make informed decisions without information overload. |
| Supporting — organization | When I find opportunities worth pursuing, I want to organize their deadlines, requirements and application progress, so I can manage my commitments without missing important deadlines. |

## 6. Opportunity taxonomy and coverage

| Coverage priority | Category | Examples |
| --- | --- | --- |
| Primary | Academic | Scholarships, research programmes, academic enrichment, summer schools |
| Primary | Career | Internships, work experience, career exploration |
| Primary | Innovation and entrepreneurship | Hackathons, competitions, innovation challenges, incubators |
| Primary | Leadership | Youth councils, ambassador programmes, leadership initiatives |
| Primary | Personal development | Mentoring, training, workshops, certifications |
| Secondary | Community | Volunteering, community service, social impact |
| Secondary | Networking | Conferences, exhibitions, professional development events |

Coverage priorities guide source onboarding and editorial effort, not a universal ranking of student benefit. Opportunities may have multiple categories. Ranking should consider individual fit; a community opportunity may be more relevant than a scholarship for a particular student.

## 7. MoSCoW prioritization

The MVP has exactly three Must-have capability groups. The detailed functional requirements in Section 9 implement those groups; supporting controls are necessary to deliver them responsibly, not additional product pillars.

| Priority | Capability |
| --- | --- |
| Must M1 | Centralized, verified opportunity directory with official source links, eligibility, deadlines or deadline status, and verification dates. |
| Must M2 | Personalized discovery and filtering based on educational stage, interests, location, eligibility and development goals. |
| Must M3 | Saved opportunities, deadline tracking and timely reminders. |
| Should | Automated source monitoring and verification assistance; explainable relevance scoring; calendar integration; application progress tracking; alerts for newly published relevant opportunities; English and Arabic language support; student-facing listing issue reporting. |
| Could | AI development assistant; personalized roadmaps; achievement portfolios; institutional publishing dashboards; community and networking; application preparation assistance; weekly personalized digests. |
| Won't (initially) | Global coverage; team management and accountability; full social networking; automated applications; general-purpose productivity features; unverified AI-generated listings. |

Manual or semi-automated verification, an internal correction workflow and source traceability are required from day one. Full automation and student-facing reporting are enhancements, not prerequisites for accuracy. Basic saved-opportunity tracking is a Must; a richer application pipeline is a Should.

## 8. MVP experience and user journeys

### 8.1 Proposed navigation

- **Discover:** searchable directory, filters, relevant opportunities and clear source/freshness indicators.
- **Opportunity details:** structured requirements, organizer, dates, location, eligibility, verification information and official application link.
- **My Opportunities:** saved opportunities, upcoming deadlines, changed or closed listing notices and reminder preferences.
- **Profile / Preferences:** educational stage, interests, development goals, location, optional eligibility details and notification controls.
- **Internal content workspace:** source register, review queue, publication, corrections and audit history; access restricted to authorized staff.

Browsing without sign-in is a proposed default to reduce friction. An account is needed to sync preferences, saves and reminders across sessions/devices. The interface and technology stack are not yet prescribed.

### 8.2 Journey A — Discover and verify

1. Student opens Discover and optionally sets their educational stage or interests.
2. Student searches or filters the directory.
3. Student opens a matching opportunity and reviews its requirements, source and verification date.
4. Student follows the official organizer or application link, or saves it for later.

### 8.3 Journey B — Prioritize

1. Student provides a minimal profile or chooses filters directly.
2. The system presents relevant opportunities with observable reasons for their inclusion.
3. Student checks specific eligibility criteria and distinguishes likely matches from uncertain matches.
4. Student adjusts preferences or explores the wider directory without being restricted by recommendations.

### 8.4 Journey C — Manage and follow through

1. Student saves an opportunity and sees it in My Opportunities.
2. If a confirmed deadline exists, the student configures or accepts a reminder schedule.
3. The system sends reminders through the available, consented channel.
4. If a deadline changes or a listing closes, the saved record reflects the change and obsolete reminders are canceled or rescheduled.
5. Student follows the official application process externally and can remove the saved item when finished. Rich application status tracking may be added after the MVP.

## 9. Functional requirements and acceptance criteria

Normative terms: **Must** denotes MVP release requirements. **Should** and **Could** follow the priorities in Section 7. Requirement IDs support design, development and testing. All MVP acceptance criteria must pass before launch.

### 9.1 M1 — Verified discovery

| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| FR-01 | Source register and editorial intake | An authorized reviewer can create a source record, attach an official URL or announcement, and submit a candidate listing for review. A candidate cannot appear as verified without approval. |
| FR-02 | Structured listing | A listing displays title, organizer, category, summary, educational stage, known eligibility, dates/deadline status, location or delivery format, official source URL, verification date and current status. Unknown optional facts are visibly marked as unknown; no invented values are shown. |
| FR-03 | Verification and publication gate | Publishing a verified listing requires an approved official source, required structured fields, human or authorized accountable approval, and no unresolved material contradiction. The system records reviewer, timestamp and evidence. |
| FR-04 | Search and directory | Students can search by title, organizer and keywords and browse open, currently verified listings. Empty states explain how to broaden a search. Closed, canceled and unconfirmed listings are not included in default actionable results. |
| FR-05 | Source traceability | Every verified listing links to its official evidence. Where an application link differs from the source, it is separately identified. A student can view when the listing was last checked and what verification means. |
| FR-06 | Freshness and correction | Reviewers can update, withdraw or archive listings. Confirmed deadlines trigger expiry; overdue rechecks suppress actionable recommendations until reviewed. Material corrections propagate to saved records, and the change is auditable. |
| FR-07 | Duplicate and conflict handling | A reviewer can merge duplicate records while retaining source history and saved associations. Conflicting authoritative information is flagged for resolution, not silently combined. |

### 9.2 M2 — Personalized discovery and filtering

| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| FR-08 | Student preferences | Students can optionally provide educational stage, interests, location and development goals; they can edit or reset them. Optional personal criteria have a skip option. |
| FR-09 | Filters | Students can combine category, educational stage, location/delivery format and known eligibility filters; deadline sorting and date filters are available for confirmed dates. Results reflect selected filters and can be reset. |
| FR-10 | Relevant results | A deterministic, rules-based recommendation method may be used for MVP. Results favor known matches, provide a concise reason (e.g., matches stage and interest), exclude confirmed ineligible opportunities from personalized recommendations and flag uncertain eligibility without claiming qualification. |
| FR-11 | User control | Students can browse the complete verified directory independently of personalization. Missing profile information does not prevent browsing or create a claim of eligibility. |

### 9.3 M3 — Saved opportunities and deadline reminders

| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| FR-12 | Save and remove | An authenticated student can save or remove a listing. Saved items persist between sessions and are not duplicated. |
| FR-13 | Deadline view | My Opportunities displays saved items with deadline, time zone where confirmed, status and a deadline-sorted view. Rolling, unknown and closed deadlines are clearly distinguished. |
| FR-14 | Reminders | For a confirmed deadline, a student can choose or disable supported reminder offsets. Proposed defaults: 7 days and 1 day before, only when applicable. At least one implemented, tested delivery channel must support timely reminders; channel choice is subject to design validation. Unknown deadlines never create a fabricated reminder. |
| FR-15 | Deadline and status changes | When a saved listing's deadline changes, the old reminder is canceled and any applicable reminder is recalculated. A canceled or closed listing no longer produces application deadline reminders, and the student can see the updated status. |
| FR-16 | External application handoff | An official application or organizer link is clearly distinguished from the platform. The student is not told they have applied simply because they clicked the link. |

### 9.4 Cross-cutting MVP controls

| ID | Requirement | Acceptance criteria |
| --- | --- | --- |
| FR-17 | Role-based access | Students can access their own saved opportunities and settings only. Authorized reviewers can manage listings. Privileged actions are access-controlled and recorded. |
| FR-18 | Privacy and account controls | Students can review notification preferences, edit profile data and request deletion. The service does not require unnecessary identity documents or sensitive personal data for discovery. |
| FR-19 | Operational observability | Authorized staff can identify pending and overdue reviews, expired listings, correction history and reminder failures. Failed deliveries are recorded without exposing private student information publicly. |

## 10. Data reliability and verification operating model

This is the product's critical dependency. The following workflow is a proposed implementation of the agreed reliability-first principle; review cadence and staffing need validation.

### 10.1 Source policy

- Prefer official websites, official programme/application pages and authentic institutional announcements, including official social accounts where the relevant announcement can be attributed and accessed.
- Potential source classes include education authorities, universities, government entities, established institutes, recognized organizers and official programme partners. Inclusion of a source class does not imply partnership, endorsement or guaranteed access.
- Third-party aggregators, AI output and community submissions can be discovery leads, not sufficient verification evidence on their own.
- Use permitted source access methods (official feeds, APIs where offered, manual review or authorized ingestion). Do not assume every website or social platform permits automated extraction.
- Store links, factual structured fields and appropriate evidence references rather than unnecessarily reproducing source material. Assess platform terms and content rights before ingestion.

### 10.2 Verification lifecycle

```mermaid
flowchart TD
    A[Official source identified] --> B[Candidate captured and structured]
    B --> C[Check source, dates, eligibility and link]
    C --> D{Material fields supported?}
    D -->|No| E[Hold for clarification or reject]
    D -->|Yes| F[Authorized review and publication]
    F --> G[Published and verified]
    G --> H[Scheduled or triggered recheck]
    H --> I{Still accurate and open?}
    I -->|Yes| G
    I -->|Changed| J[Correct and update saved records]
    J --> G
    I -->|Closed or canceled| K[Archive or withdraw]
    I -->|Uncertain| E
```

AI may assist in discovering candidate sources, extracting fields, detecting duplicates and changes, categorizing opportunities, or suggesting relevance. It must not fabricate missing facts, independently establish official verification, or silently override conflicting source evidence. Treat external content as untrusted data, not instructions to AI or system components.

### 10.3 Verification and availability rules

| State | Student-facing behavior |
| --- | --- |
| Draft / pending review | Not publicly actionable. |
| Verified / open | Discoverable; shows source and last verification date. |
| Needs recheck / conflicting information | Suppressed from default discovery and recommendations; saved item shows a caution if previously published. |
| Closed / expired | Removed from default active results; retained in saved history with closed status. |
| Canceled / withdrawn | Marked clearly for previously saved users; obsolete reminders canceled. |
| Rejected | Not published. |

Proposed operational baseline (not a proven service-level commitment): check active listings at least every seven days, increase checks to daily within 72 hours of a known deadline, and queue review when a broken source link, reported issue or material change is detected. A passed recheck updates the verification timestamp; overdue checks do not. Validate feasibility against staff capacity and source availability before launch.

A date-only deadline must remain date-only unless the organizer specifies a cutoff time. Avoid claiming an exact closing time; remind earlier and direct students to confirm on the official source. Use the stated organizer time zone; display UAE local time when conversion is possible. Rolling and unknown deadlines are not treated as guaranteed open indefinitely. A material unknown (e.g., whether an opportunity is still accepting applications) prevents an actionable verified-open classification. Non-material unknowns may be displayed explicitly.

## 11. Conceptual data model

This is a technology-neutral starting point; exact storage schema and API design belong in the technical specification.

| Entity | Key fields / responsibilities |
| --- | --- |
| Source | Source ID, institution, source type, official URL, approval state, access method, last checked. |
| Opportunity | ID, organizer, title, summary, categories, stages, interests, goals, location, format, cost if known, eligibility criteria, event dates, deadline type/date/time/time zone, source ID, official application URL, availability state, verification state, last verified, next review due. |
| Evidence / Verification | Opportunity ID, source URL, evidence reference, captured/check timestamp, reviewer, reviewed facts, decision, discrepancy notes. |
| Student preferences | User ID, educational stage, optional interests, goals, coarse location, optional eligibility attributes, notification preferences. |
| Saved opportunity | User ID, opportunity ID, saved timestamp, optional notes in later phases; unique per user and opportunity. |
| Reminder | User ID, opportunity ID, deadline version, scheduled time, channel, consent state, delivery status, idempotency key. |
| Change / audit record | Actor, action, affected record, timestamps, previous and new values, reason. |

Store explicit unknown values rather than guessing. Keep historical revisions for material listing changes and prevent stale cached data from overriding newer verified facts. The same opportunity may have multiple source evidence records and categories.

## 12. Non-functional requirements

| Area | MVP expectation |
| --- | --- |
| Trust | All verified published listings are traceable to an official source; verification status and last checked date are visible. |
| Accessibility | Responsive, keyboard-accessible and readable interface; use WCAG 2.2 AA as a proposed design target, with testing before claiming conformance. Do not rely on color alone to indicate verification or status. |
| Performance | Proposed target: p95 search/filter response within 2 seconds under agreed pilot load, measured on the deployed system. Define load assumptions before release. |
| Security | Encrypted transport, protected credentials, least-privilege access, secure authentication, validation of inputs and external links, and audit logging for editorial changes. |
| Privacy and minors | Collect minimal student data, avoid exact location, public profiles and unnecessary birth dates or identity documents, offer clear consent and deletion controls, and obtain jurisdiction-specific privacy/age/consent review before public launch. Do not assume this PRD establishes legal compliance. |
| Reliability | Reminder jobs are deduplicated, failures monitored and retried where appropriate; changed deadlines invalidate old jobs. Avoid a guarantee of delivery when dependent on external channels. |
| Scalability | Support country, locale, time zone, currency and eligibility rules as configurable fields; design for UAE-first operation rather than hardcoding all logic to one geography. |
| Localization | Use localization-ready text and date formatting from the outset; Arabic and right-to-left UI support are Should-have scope unless pilot findings promote them. |
| Maintainability | Separate source ingestion, validation, publishing, matching and reminder concerns; document editorial procedures and operational ownership. |

## 13. Success metrics and instrumentation

**Primary outcome:** reduce time students spend finding and verifying an actionable, relevant opportunity. Optimize for successful discovery and follow-through, not session duration or raw engagement.

The numerical targets below were proposed during discovery, not validated or guaranteed. Establish a baseline with representative high school and university students before committing them as launch KPIs. Compare equivalent tasks and disclose sample size and uncertainty.

| Metric | Proposed target | Measurement |
| --- | --- | --- |
| Search and verification time | 70% reduction | Compare median time to find and correctly verify a suitable opportunity using current methods vs. prototype. Use equivalent tasks and count task failures separately. |
| Official source traceability | 100% | Verified published listings with accessible attributable official evidence / all verified published listings. Audit continuously. |
| Listing information accuracy | 99%+ | Correct critical field values / audited critical field values compared with official evidence at review time. Track critical errors and affected listings separately. |
| Missed tracked deadlines | 80% reduction | Compare the share of intended, tracked applications missed solely due to deadline awareness/organization vs. baseline; collect student self-report. |
| Recommendation relevance | 85%+ | Share of rated recommendations marked relevant by students, with response counts and segment breakdown. |

Supporting metrics: search task completion rate, verification coverage and overdue review rate, median correction time, official-link click-through, save rate, reminder delivery success, and reported listing errors. Avoid counting an external application-link click as a submitted or accepted application.

Proposed analytics events: `search_performed`, `filters_applied`, `opportunity_viewed`, `official_source_opened`, `official_application_opened`, `opportunity_saved`, `opportunity_unsaved`, `reminder_configured`, `reminder_sent`, `reminder_failed`, `listing_verified`, `listing_corrected`, `listing_withdrawn`. Collect minimal necessary event properties; do not store sensitive profile attributes or raw personal search text in analytics by default.

## 14. Validation and release plan

### Phase 0 — Validate the problem and operating model

- Interview high school and university students in the UAE across varied educational contexts; test existing discovery behavior and baseline time cost.
- Test source coverage and the effort required to capture, verify and recheck a small representative opportunity inventory.
- Test a discovery prototype for source trust, relevance and ease of use.
- Conduct competitor research and identify gaps; no competitor claims have been validated in this PRD.

### Phase 1 — MVP build and controlled pilot

- Implement M1–M3 and cross-cutting controls.
- Seed an editorially verified, representative inventory; confirm ownership for rechecks and corrections.
- Pilot with both student segments; exercise deadline changes, conflicting sources, unknown eligibility and reminder failures.
- Evaluate time savings, coverage, trust and operational workload; resolve critical defects before public launch.

### Phase 2 — UAE expansion

- Improve coverage, automate permitted monitoring where effective, introduce Should-have enhancements in response to pilot evidence, and assess institutional partnerships.
- Expand to additional regions only when verification operations, language support, eligibility modeling and relevant compliance can be sustained.

No launch date, development duration, budget or staffing commitment has been agreed.

### MVP release gates

- [ ] All Must-have acceptance criteria (FR-01–FR-19) pass.
- [ ] Every verified published opportunity has official source evidence and recorded verification; no known unresolved material misinformation is actionable.
- [ ] Editorial ownership, source review cadence, correction and incident escalation procedures are documented and staffed.
- [ ] Reminder delivery, deduplication, rescheduling and cancellation are tested end-to-end, including dates with unknown cutoff times.
- [ ] Eligibility uncertainty, stale information, empty results and failed links have understandable user states.
- [ ] Security, privacy/minors and accessibility checks are completed; critical risks are resolved or launch is held.
- [ ] Both student segments have participated in usability validation; baseline and pilot outcome data have been reviewed.
- [ ] Pilot inventory coverage, operating load and release thresholds have been agreed by the product owner.

## 15. Risks, dependencies and mitigation

| Risk / dependency | Impact | Mitigation |
| --- | --- | --- |
| Source access restrictions or inconsistent publication formats | Incomplete coverage and fragile ingestion | Prioritize authorized methods, manual capture and institutional relationships; maintain a source register. |
| Stale or incorrect deadlines | Loss of trust; missed opportunities | Review cadence, status suppression, correction audit and reminder rescheduling. |
| Incorrect eligibility interpretation | Wasted applications or unfair exclusion | Structured criteria, uncertainty labels, conservative matching and direct official links. |
| AI extraction errors or malicious source content | Fabricated or manipulated listings | Treat inputs as untrusted, validate extracted fields, require accountable publication approval. |
| High editorial workload | Unsustainable freshness and coverage | Limit launch scope, measure review time, automate only proven tasks, hold listings when verification capacity is insufficient. |
| Privacy and safety of younger students | Harm and compliance exposure | Data minimization, no public profiles or messaging in MVP, appropriate age/consent and privacy review. |
| Reminder delivery failures | Missed deadlines | Consent, delivery monitoring, retries, visible deadline view and transparent limitations. |
| Limited or biased inventory | Students miss relevant opportunities | Diversify institutional sources, allow unpersonalized browsing and audit coverage across student segments. |

## 16. Decisions, assumptions and open questions

### Agreed through product discovery

- Primary users: high school and university students.
- UAE-first launch with international expansion potential.
- Student development opportunity focus across the seven categories in Section 6.
- Reliability and accuracy as the defining goal; personalization and organization as supporting pillars.
- Time loss as the primary cost; wasted effort, missed deadlines and cognitive overload as secondary costs.
- Three Must-have capability groups and an initially narrow product scope.

### Proposed decisions requiring product-owner confirmation or testing

- Public browsing with optional personalization; authentication for synchronized saves and reminders.
- Rules-based matching before advanced AI scoring; explicit uncertainty rather than inferred eligibility.
- Human-accountable editorial publication, source register, verification state model and recheck cadence.
- Reminder offsets, notification channel, navigation, data model, performance targets and release gates.
- Arabic UI and calendar integration as Should-have enhancements; localization-ready architecture from the start.

### Open questions

| ID | Decision required | Why it matters |
| --- | --- | --- |
| OQ-01 | How many hours do students actually spend searching and verifying, and how often do they miss relevant opportunities? | Establishes measurable baseline and urgency. |
| OQ-02 | Which sources and categories provide enough reliable inventory for the pilot? | Determines launch coverage and editorial workload. |
| OQ-03 | Who owns content verification, and what review capacity is available? | Accuracy is unsustainable without operational ownership. |
| OQ-04 | Which delivery channel and reminder timing do students prefer? | Drives notification UX and infrastructure selection. |
| OQ-05 | What eligibility attributes are necessary, and what consent/age safeguards apply? | Prevents excess collection and incorrect recommendations. |
| OQ-06 | Web, native mobile or responsive web first? Which technical stack and hosting model? | Determines build architecture and effort. |
| OQ-07 | What are the budget, team size, delivery milestones and launch criteria thresholds? | Determines feasible MVP implementation and resourcing. |
| OQ-08 | What business and institutional partnership model can sustain the service without compromising trust? | Determines long-term viability; not a prerequisite to define the problem. |
| OQ-09 | Is Arabic at-launch coverage essential for the pilot audience? | Determines localization scope and inclusive access. |

## 17. Definition of product success

The MVP succeeds when a student can find a genuinely relevant, current opportunity, inspect its official evidence, determine what eligibility details are known or uncertain, and save and track its confirmed deadline with less effort than their existing workflow — while the product team can sustain that level of information quality over time.

**Guiding rule:** No feature, recommendation, partnership or growth target should undermine the reliability of opportunity information.

---

*End of PRD — v1.0. This document is the product-discovery baseline, not a validated market study, technical architecture, legal assessment or delivery commitment.*
