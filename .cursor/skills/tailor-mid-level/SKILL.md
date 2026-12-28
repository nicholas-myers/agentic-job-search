---
name: tailor-mid-level
description: Tailors Nick Myers's resume to mid-level engineer positions and runs /analyze. Use when the user asks for a mid-level, Software Engineer II, or full-stack engineer resume, pastes a mid-level posting, or runs /tailor-mid-level.
---

# Tailor mid-level engineer resume

Tailor a resume to mid-level engineer positions, then run `/analyze`.

Optional arguments: a posting URL, pasted job description, company slug, or `--resume-only`.

Do not submit applications. Do not move companies in `unemployment/prospects.md`.

## Level fit

Use this skill for Software Engineer, Full-Stack Software Engineer, Software Engineer II / 2, Application Developer, and similar mid-level engineering roles. See `target-job-titles.md`.

If the posting is junior, entry-level, new grad, or intern, stop and use `.cursor/skills/tailor-junior/SKILL.md`.
If the posting is Principal, Staff, Lead, or Architect, say so and do not inflate the resume to that level.

## Sources of truth

- Facts: `resumes/_Nick_Myers_Resume_Base.pdf` first, then `resumes/lib/base-resume.js`. Reorder, shorten, or rephrase. Do not invent employers, titles, dates, or metrics.
- If those two disagree, keep the PDF wording and report the conflict. PDF examples: Critable title `Full Stack Developer`; Resource Data `Mentored and onboarded 2 new developers`.
- Email: `korefucius00@gmail.com`
- LinkedIn: `https://www.linkedin.com/in/nmyersdev/`
- Spec shape: `.cursor/skills/apply-prospects/spec-schema.md`
- Cover letter voice: `.cursor/rules/cover-letter-voice.mdc`. Model: `resumes/applications/TrendFrontend.json`

## Workflow

```
- [ ] 1. Read the posting and confirm mid-level engineering fit
- [ ] 2. Draft resumes/applications/{Slug}.json
- [ ] 3. Generate DOCX files
- [ ] 4. Run /analyze on the resume and cover letter
- [ ] 5. Re-score until the resume is ≥90
- [ ] 6. List files, score, and leftover deductions
```

**1. Posting**

Fetch the URL if given. Pull title, stack, years asked, and must-have keywords. If the page is blocked, continue from the pasted text or title and say so.

**2. Spec**

Write `resumes/applications/{Slug}.json`.

Mid-level emphasis:

- Tagline: `Full-Stack Software Engineer` or the posting title when it matches real work, plus the matching stack and `Camas, WA`
- Summary: five years at Resource Data, production web apps, APIs, and data; end-to-end feature ownership. No Senior/Staff/Lead claim unless the user asked and the PDF supports the work
- Skills: posting keywords first, using the posting’s wording only when it matches real experience
- Experience order: Critable, Resource Data, Freelance, Lambda. Keep early career unless space is a problem
- Resource Data: 5–7 bullets that map to the posting
- Critable: current full-stack product work; do not upgrade the title past the PDF
- Mentoring: keep the PDF’s “2 new developers” line when teamwork or mentoring is in the posting

**3. Generate**

```bash
node resumes/generate_from_spec.js resumes/applications/{Slug}.json
```

Outputs: `resumes/Nick_Myers_Resume_{Slug}.docx` and `cover_letters/Nick_Myers_Cover_Letter_{Slug}.docx`.
Skip the cover letter only when the user passed `--resume-only`.

**4. Analyze**

Read and follow `.cursor/skills/analyze/SKILL.md` on the generated resume and cover letter. That is the `/analyze` pass: ATS score for Workday, Taleo, iCIMS, Greenhouse, and Lever, then cleanup.

`/analyze` must keep Education and keep Spectra Broadband, Xerox, Stream Global Services, and Burger King under Early Career. Fix the generator if it would overwrite those headings.

**5. Done**

Do not treat the resume as finished below 90%. Report the local score, files written, and any fact conflicts.

## Cover letter

To line `Hiring Team @ [Company] — [Location] ([arrangement])`. Four short paragraphs in the Trend frontend flow: excitement to work and contribute, Resource Data evidence plus Critable and honest gaps, work authorization and location, then “Thank you for reading.” and excitement to contribute.
