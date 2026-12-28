---
name: tailor-junior
description: Tailors Nick Myers's resume to junior or entry-level engineering positions. Use when the user asks for a junior, entry-level, new-grad, or early-career engineer resume, pastes that kind of posting, or runs /tailor-junior.
---

# Tailor junior / entry-level engineer resume

Tailor a resume to junior/entry level positions. Keep every date, title, and employer honest.

Optional arguments: a posting URL, pasted job description, company slug, or `--resume-only`.

Do not submit applications. Do not move companies in `unemployment/prospects.md`.

## Level fit

Use this skill for Junior Software Engineer, Entry-Level Software Engineer, Associate Engineer, New Grad, Intern-to-hire engineering, and similar postings.

If the posting is mid-level, Software Engineer II, or a standard full-stack engineer role with 2+ years, stop and use `.cursor/skills/tailor-mid-level/SKILL.md`.
If the posting is not engineering (banker, support-only, operations), do not use this skill. Those use `resumeStyle: "operations"` in an application spec.

## Honesty rules

- Keep Resource Data as `Software Engineer`, `May 2021 – May 2026`. Do not shrink the dates or retitle the role as Junior, Intern, or Associate.
- Do not hide Critable, freelance, or Lambda to look earlier-career.
- Do not add coursework, internships, GPA, or tools that are not on the base resume.
- Tagline stays a real title such as `Software Engineer` or `Full-Stack Software Engineer`. Do not write `Junior Software Engineer` as if that were his title.
- The summary may say he is applying to a junior or entry-level engineering role. It may not pretend the five years did not happen.

## Sources of truth

- Facts: `resumes/_Nick_Myers_Resume_Base.pdf` first, then `resumes/lib/base-resume.js`. Reorder, shorten, or rephrase. Do not invent employers, titles, dates, or metrics.
- If those two disagree, keep the PDF wording and report the conflict.
- Email: `korefucius00@gmail.com`
- LinkedIn: `https://www.linkedin.com/in/nmyersdev/`
- Spec shape: `.cursor/skills/apply-prospects/spec-schema.md`
- Cover letter voice: `.cursor/rules/cover-letter-voice.mdc`. Model: `resumes/applications/TrendFrontend.json`

## Workflow

```
- [ ] 1. Read the posting and confirm junior/entry engineering fit
- [ ] 2. Draft resumes/applications/{Slug}.json
- [ ] 3. Generate DOCX files
- [ ] 4. Run /analyze on the resume and cover letter
- [ ] 5. Re-score until the resume is ≥90
- [ ] 6. List files, score, and leftover deductions
```

**1. Posting**

Fetch the URL if given. Pull title, stack, years asked, and must-have keywords. If the page is blocked, continue from the pasted text or title and say so.

**2. Spec**

Write `resumes/applications/{Slug}.json`. Do not set `resumeStyle` to `"operations"` for an engineering role.

Junior / entry emphasis:

- Summary: fundamentals, shipping features, debugging, Git, testing, and learning the team’s stack. Name the five years at Resource Data in plain language
- Skills: posting keywords first. Lead with HTML/CSS, JavaScript, TypeScript, React, Git, and the rest of the real stack. Drop tools the posting does not need only when space is tight
- Experience order: Critable, Resource Data, Freelance, Lambda, then early career
- Resource Data: 4–6 bullets about implementing features, fixing bugs, forms, UI, APIs, and working with teammates. Keep mentoring only if the posting asks for collaboration or training
- Critable: current project work and iteration from user feedback
- Lambda: Team Lead mentoring can stay short; Education must still list Bloomtech / Lambda School
- Early career: keep support and technician roles; they help entry-level screens that look for work history
- Cover letter: say why this junior/entry role, map real evidence, stay casual about gaps, Camas / US work authorization / no sponsorship

**3. Generate**

```bash
node resumes/generate_from_spec.js resumes/applications/{Slug}.json
```

Outputs: `resumes/Nick_Myers_Resume_{Slug}.docx` and `cover_letters/Nick_Myers_Cover_Letter_{Slug}.docx`.
Skip the cover letter only when the user passed `--resume-only`.

**4. Analyze**

Read and follow `.cursor/skills/analyze/SKILL.md` on the generated resume and cover letter. ATS floor is 90% for Workday, Taleo, iCIMS, Greenhouse, and Lever.

`/analyze` must keep Education and keep Spectra Broadband, Xerox, Stream Global Services, and Burger King under Early Career. Fix the generator if it would overwrite those headings.

**5. Done**

Do not treat the resume as finished below 90%. Report the local score, files written, and any fact conflicts.

## Cover letter

To line `Hiring Team @ [Company] — [Location] ([arrangement])`. Four short paragraphs in the Trend frontend flow: excitement to work and contribute, mapped evidence and honest gaps, work authorization, then “Thank you for reading.” and excitement to contribute. Do not apologize for having more experience than the posting asks for.
