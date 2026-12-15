# Pathway v1.1.0 — Opportunity Expansion

UAE-first student opportunity intelligence. Atlas Edition, based on v1.0.1. Static GitHub Pages release; no build tools or server required.

## Deploy

Commit `index.html`, `styles.css`, `app.js`, `catalogue.js`, and `opportunities.json` together to the GitHub Pages publishing directory. Keep the existing Pages configuration and repository history. The relative paths work for project sites such as `/pathway/`. The standalone HTML supplied separately is an alternative single-file distribution; do not mix its deployment with this modular entry point.

After publishing, check that all three asset requests succeed, the header says ATLAS 1.1.0, and the directory has 59 researched records. Test search, save, reload, and the Expired filter. Tag v1.1.0 only after deployment confirmation. No remote repository changes were made by this package.

## Data maintenance

`opportunities.json` is the canonical catalogue, and `catalogue.js` is the browser-ready generated copy. Run `python generate_catalogue.py` after editing the JSON; commit both together. IDs 101–117 are unchanged; 118–159 are new. Reviewer demo IDs are allocated above 9999. Do not reuse IDs. Existing real saved records and profiles use the previous storage key. Older sandbox IDs colliding with newly allocated real IDs are removed from saved state rather than silently mapped to real records.

Research snapshot: 15 December 2026. There are 59 entries (10 open by dates, 3 upcoming, 45 programme/portal leads, 1 conflicting). These are not 59 open applications. A programme record is not proof of a current intake. Dates are evaluated dynamically in GST; no continuous source monitoring. Eligibility modeling is incomplete and manual checks remain visible. New records are based on retrieved organizer pages/search excerpts; not every detail or link has been independently reverified end-to-end. Existing records carried over from v1.0.1. Reminders are preferences only; calendar export is available for dated open calls. No accounts or real notifications.

## QA

29 assertions passed in Chromium against the assembled modular bundle and instrumented standalone HTML; navigation to localhost was blocked, so assets were inlined for browser testing and storage was simulated. `node --check app.js` passed. Verify actual deployed asset paths and storage on GitHub Pages. See QA.txt. The target of 100+ records has not yet been reached; expansion must not come at the cost of reliable information.
