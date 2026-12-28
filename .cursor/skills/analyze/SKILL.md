---
name: analyze
description: Runs analysis for ATS compliance and fixes resumes and cover letters. Use when the user runs /analyze, asks to score or clean up a resume or cover letter, or wants Workday, Taleo, iCIMS, Greenhouse, or Lever parseability checked and repaired.
---

# Analyze

analysis for ATS compliance and fixes resumes and cover letter's

Optional arguments after `/analyze`: a file path, a slug (`TSMC`), or `--report-only`. With no argument, use the open resume or cover letter. If a tailored slug is named, analyze the matching resume, cover letter, and `resumes/applications/{Slug}.json`.

Do not submit applications. Do not upload files to third-party scanners unless the user asks.

## Sources of truth

- Facts: `resumes/_Nick_Myers_Resume_Base.pdf` and `resumes/lib/base-resume.js`. Reorder, shorten, or rephrase. Do not invent employers, titles, dates, or metrics.
- If the PDF and `base-resume.js` disagree, keep the PDF wording and report the conflict.
- Email: `korefucius00@gmail.com`
- LinkedIn: `https://www.linkedin.com/in/nmyersdev/`
- Resume format: `.cursor/rules/resume-ats-compliance.mdc` — at least 90% for Workday, Taleo, iCIMS, Greenhouse, and Lever; aim as close to 100% as the facts allow.
- Cover letter voice: `.cursor/rules/cover-letter-voice.mdc`. Model: `resumes/applications/TrendFrontend.json`.

## Workflow

Copy and track:

```
- [ ] 1. Resolve files
- [ ] 2. Score locally
- [ ] 3. Report findings
- [ ] 4. Fix (unless --report-only)
- [ ] 5. Re-score until ≥90 and as close to 100 as facts allow
- [ ] 6. List files changed and leftover deductions
```

**1. Resolve files**

- Resume: `.pdf` or `.docx` under `resumes/`
- Cover letter: `.docx` under `cover_letters/`
- Tailored pair: also read `resumes/applications/{Slug}.json` when it exists
- Base files: `resumes/_Nick_Myers_Resume_Base.pdf`, `resumes/Nick_Myers_Resume_Base.docx`

**2. Score locally**

```bash
python .cursor/skills/analyze/scripts/score_ats.py <file>
python .cursor/skills/analyze/scripts/score_ats.py <cover.docx> --kind cover
```

Read the JSON. Then extract full text (`pdftotext` or the script preview) and judge issues the scorer can miss: keyword typos, split contact lines, missing Education, Critable title drift, cover-letter voice.

Local score is an estimate. It is not a live Workday/Taleo/iCIMS/Greenhouse/Lever score.

**3. Report** using the template below before editing, unless the user asked only for fixes.

**4. Fix**

Resumes — clean up after analysis:

- Single column, body contact (name, city, phone, `korefucius00@gmail.com`, canonical LinkedIn), standard headings: Summary, Skills or Technical skills, Experience, Education, Certifications
- Selectable text, Calibri or Arial, simple bullets, one dash style. Prefer `May 2021 – May 2026`. Keep year-only ranges when the source has no month; do not invent months.
- Put Lambda School / Bloomtech under Education; keep Boomi certs under Certifications
- Spectra Broadband, Xerox, Stream Global Services, and Burger King go under an Early Career heading
- Early-career lines stay readable: title, employer, dates on one line with spaces
- Filename `Nick_Myers_Resume_{Slug}.docx` or `.pdf` (no leading `_` on shipped files)
- Tailored resumes: edit the spec JSON, then `node resumes/generate_from_spec.js resumes/applications/{Slug}.json`
- Base resume: edit `resumes/lib/base-resume.js` and the matching builder; do not hand-paint a one-off PDF that generators will overwrite
- Two-column general PDF (`resumes/build_general_resume.py`) fails ATS. Rebuild as single column if that file is in scope

Cover letters — clean up after analysis:

- Match the Trend frontend format and flow in `.cursor/rules/cover-letter-voice.mdc` and `resumes/applications/TrendFrontend.json`
- To line: `Hiring Team @ [Company] — [Location] ([arrangement])`, matching `Hiring Team @ Trend Capital Holdings, Inc. — Vancouver, WA (hybrid)`
- Four short paragraphs: excitement to work and contribute, Resource Data evidence plus Critable and honest gaps, work authorization and location, then “Thank you for reading.” and excitement to contribute
- Contractions, short paragraphs, casual honesty about gaps
- Facts only from the base resume
- Canonical LinkedIn in the header body
- Strip template lines (“I am applying because”, “Thank you for your consideration”, “I would welcome a conversation”)
- Tailored letters: edit `cover.paragraphs` in the spec, then regenerate
- Keep generator closing `Sincerely, Nick Myers` only if the last paragraph already has “Thank you for reading.”

If a generator produces an ATS miss (missing Education heading or glued dates), fix the generator or helpers so the next render stays clean. Keep Early Career as its own heading for Spectra Broadband, Xerox, Stream Global Services, and Burger King.

**5. Re-score** every edited file. Do not treat a resume as done below 90%. Stop inventing content to chase 100%.

**6. Done** when scores, remaining deductions, and changed files are listed.

## Report template

```markdown
# ATS analysis

**File:**
**Kind:** resume | cover letter
**Local score:** N/100
**Floor:** 90
**Systems:** Workday, Taleo, iCIMS, Greenhouse, Lever

## Deductions
- [issue and where it shows up]

## Cover letter
- Voice / facts / LinkedIn / closing

## Fixes
- [change made, or "report only"]

## After
- New score, leftover deductions, files written
```

## Additional resources

- Scoring weights and heading aliases: [reference.md](reference.md)
