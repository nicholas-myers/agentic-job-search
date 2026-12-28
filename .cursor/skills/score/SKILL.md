---
name: score
description: Scores a resume or cover letter and reports the local ATS number only. Use when the user runs /score, asks for a resume or cover letter score, or wants Workday, Taleo, iCIMS, Greenhouse, or Lever parseability scored without edits.
---

# Score

just tells me the score of a resume or cover letter

Optional arguments after `/score`: a file path or a slug (`TSMC`). With no argument, use the open resume or cover letter. Default file: `resumes/_Nick_Myers_Resume_Base.pdf`.

Do not edit, rebuild, or regenerate any file. Do not run `/analyze` fixes. Do not upload the file unless the user asks.

## Workflow

1. Resolve the resume PDF or DOCX under `resumes/`, or the cover letter DOCX under `cover_letters/`.
2. Run:

```bash
python .cursor/skills/analyze/scripts/score_ats.py <file>
python .cursor/skills/analyze/scripts/score_ats.py <cover.docx> --kind cover
```

3. Read `score`, `pass_90`, and `issues` from the JSON.
4. Reply with the template below. Stop.

Local score is an estimate for Workday, Taleo, iCIMS, Greenhouse, and Lever. It is not a live employer ATS score. Floor is 90.

## Report template

```markdown
**Score:** N/100
**Floor:** 90
**Pass:** yes | no
**File:**
**Systems:** Workday, Taleo, iCIMS, Greenhouse, Lever

## Deductions
- [points] [issue]
```

If there are no issues, write `None`.
