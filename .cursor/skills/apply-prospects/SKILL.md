---
name: apply-prospects
description: Generate a tailored resume and cover letter for each job posting in unemployment/prospects.md using Nick_Myers_Resume_Base.pdf as the source of truth, then move those companies to applied-jobs-history.md. Use when the user runs /apply-prospects or asks to create application materials for listed prospects.
disable-model-invocation: true
---

# Apply prospects

Create a tailored resume (`resumes/Nick_Myers_Resume_{Slug}.docx`) and cover letter (`cover_letters/Nick_Myers_Cover_Letter_{Slug}.docx`) for each job in `unemployment/prospects.md`, then move those companies into `unemployment/applied-jobs-history.md`.

Optional argument after `/apply-prospects` is a company name filter (example: `/apply-prospects Deloitte`).

Do **not** submit applications.

## Workflow

1. Parse listings: `node unemployment/parse-prospects.js`
2. If a company filter was given, keep only matching entries.
3. For each listing:
   - Skip drafting if both output docx files already exist, unless the user asked to regenerate.
   - Fetch the apply URL (WebFetch). If the page is a login wall or empty, continue with title + URL only and say so.
   - Draft a spec from [spec-schema.md](spec-schema.md). Facts must come from `resumes/Nick_Myers_Resume_Base.pdf` / `resumes/lib/base-resume.js`. You may reorder, shorten, or rephrase; you may not invent employers, dates, titles, or metrics. `master_achievements_doc.md` is optional color only when it does not contradict the PDF.
   - Write `resumes/applications/{Slug}.json`.
   - Run `node resumes/generate_from_spec.js resumes/applications/{Slug}.json`
4. After materials exist (newly generated or already on disk), move those companies out of prospects:
   - `node unemployment/move-prospect-to-applied.js "Company" ["Company" ...]`
   - That script inserts a Work Search History row (`DD-Mon-YYYY`, company in UPPERCASE, `Camas, WA, remote`, `Email`, role, `Applied For Job`) under the current month and week-ending-Saturday headers, removes the company block from `unemployment/prospects.md`, and runs `node unemployment/sync-applied-companies.js`.
   - Pass every processed company, including skipped regenerations whose docx files already exist.
   - Do not hand-edit history or prospects; do not call the move script for companies that were not processed.
5. List the files written and the companies moved. Stop.

## Tailoring

- **Resume:** rewrite the summary for the role; put matching skills first; keep 5–7 Resource Data bullets that map to the posting (drop the rest). Keep Critable, freelance, Lambda, early career, and certifications unless space is clearly a problem.
- **Cover letter:** To line `Hiring Team @ [Company] — [Location] ([arrangement])`, then four short paragraphs in the Trend frontend flow. Follow `.cursor/rules/cover-letter-voice.mdc`. Match `resumes/applications/TrendFrontend.json`.
- Email in every resume: `korefucius00@gmail.com`
- LinkedIn in every doc: `https://www.linkedin.com/in/nmyersdev/`
