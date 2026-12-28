# Application spec schema

Write one JSON file per listing at `resumes/applications/{Slug}.json`. Render with:

```bash
node resumes/generate_from_spec.js resumes/applications/{Slug}.json
```

Slug comes from `node unemployment/parse-prospects.js` (`HimsAndHers`, `DutchVet`, …).

## Required fields

```json
{
  "slug": "Deloitte",
  "company": "Deloitte",
  "role": "Cyber Full-Stack Technical Software Engineer",
  "tagline": "Full-Stack Software Engineer · React, TypeScript, Node.js, .NET · Camas, WA",
  "summary": "Two to four sentences tailored to the posting. Facts only from the base resume.",
  "skills": [
    "Languages & Frameworks: …reorder base skills so the posting’s stack is first…",
    "Additional Experience: Python, Java (Spring Boot)",
    "Data & APIs: …",
    "Tools & Practices: …"
  ],
  "rdiBullets": [
    "5–7 Resource Data bullets from base-resume.js, optionally rephrased, never invented"
  ],
  "cover": {
    "locationLine": "Camas, WA",
    "toLine": "Hiring Team @ Deloitte — Portland, OR",
    "paragraphs": [
      "I'm excited for the opportunity to work at [Company] and contribute to [the work]. Location, then what he'd build.",
      "Resource Data evidence, Critable passion-project / LLC / no-income note, AI tools, one or two honest gaps.",
      "Authorized to work in the United States without sponsorship, plus the schedule or location.",
      "Thank you for reading. I'm excited to contribute to [Company] and [one concrete hope]."
    ]
  }
}
```

## Optional overlays

Omit these to use `resumes/lib/base-resume.js` defaults:

- `critableBullets`, `freelanceBullets`, `lambdaBullets`
- `includeEarlyCareer` (default `true`)
- `includeCritable`, `includeFreelance` (default `true`)
- `resumeStyle`: `"operations"` leads with early-career customer/operations work and uses a **Skills** heading instead of **Technical skills**
- `skillsHeading` (overrides the heading above)
- `resumeFile`, `coverFile` (default `Nick_Myers_Resume_{slug}.docx` / `Nick_Myers_Cover_Letter_{slug}.docx`)

Cover letter paragraphs must follow `.cursor/rules/cover-letter-voice.mdc` and the Trend frontend format and flow.

Do not add employers, dates, or metrics that are not in the base PDF.
