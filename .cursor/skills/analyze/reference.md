# ATS scoring reference

Local estimate only. Not a live employer ATS result.

## Resume deductions

| Check | Points | Fail when |
| --- | --- | --- |
| Extractable text | 40 | Scan, image PDF, or empty extract |
| Two-column layout | 12 | Overlapping left and right text blocks |
| Split header / wide gaps | 6 | Extracted lines with large internal spaces |
| Layout tables | 10 | DOCX `w:tbl` used for structure |
| Images / drawings / text boxes | 8 | Graphics or floating shapes |
| Header/footer contact | 6 | Email, phone, or LinkedIn outside the body |
| Missing email / phone / LinkedIn | 4 each | Not found in body text. Email must be `korefucius00@gmail.com`. |
| Old email | 4 | `nmyers@critable.com` found |
| Old LinkedIn vanity URL | 4 | `nicholas-myers-professional` |
| Missing Education | 9 | No Education heading |
| Other missing standard headings | 3 each | Missing Summary, Skills, or Experience |
| Unusual ALL-CAPS headings | 2 each, max 6 | Nonstandard section titles |
| Dates | 5 | Mixed dash styles, numeric `01/2026` dates, or glued dates. Year-only is allowed when the source has no month. |
| No date ranges | 4 | No employment ranges found |
| Nonstandard fonts | 4 | Outside Calibri, Arial, Times New Roman, Georgia, Garamond, Cambria |
| Filename | 3 | Not `Nick_Myers_Resume_{Slug}.pdf` or `.docx` |
| Sparse PDF page | 6 | A page with almost no text |

Pass floor: **90**. Target: as close to **100** as facts and a single-column layout allow.

## Heading aliases

- Summary: Summary, Professional summary, Profile
- Skills: Skills, Technical skills, Core skills
- Experience: Experience, Work experience, Professional experience, Employment
- Education: Education, Education and Training
- Certifications: Certifications, Certificates, Licenses, Certifications & Licenses

Keep Spectra Broadband, Xerox, Stream Global Services, and Burger King under an `Early Career` heading.

## Cover letter checks

Cover letters are scored for parseability and repo voice, not keyword match:

- Canonical LinkedIn
- Filename `Nick_Myers_Cover_Letter_{Slug}.docx` or `.pdf`
- No tables, text boxes, or header-only contact
- No “I am applying because / for”, “Thank you for your consideration”, “I would welcome a conversation”, “I do not claim”
- Closing includes “Thank you for reading.”
- To line: `Hiring Team @ [Company] — [Location] ([arrangement])`
- Four-paragraph Trend frontend flow: excitement to work and contribute, evidence, authorization, close

Voice still follows `.cursor/rules/cover-letter-voice.mdc` even when the numeric score is high.

## Agent judgment beyond the script

The script cannot reliably catch:

- Keyword typos (`JS,,`, `GitBucket` vs Bitbucket)
- Split left/right contact lines that still extract as text
- Title drift (Founder vs Full Stack Developer)
- Invented metrics
- Cover-letter mission-speak or missing contractions

Read the extracted text and apply those checks by hand.
