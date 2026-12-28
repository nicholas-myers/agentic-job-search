#!/usr/bin/env python3
"""Local ATS parseability scorer for resumes and cover letters.

Run from repo root:
  python .cursor/skills/analyze/scripts/score_ats.py resumes/_Nick_Myers_Resume_Base.pdf
  python .cursor/skills/analyze/scripts/score_ats.py cover_letters/Nick_Myers_Cover_Letter_TSMC.docx --kind cover

Prints JSON. Score is a local estimate for Workday, Taleo, iCIMS, Greenhouse, and Lever.
It is not a live employer ATS score.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

CANONICAL_LINKEDIN = "https://www.linkedin.com/in/nmyersdev/"
OLD_LINKEDIN = "nicholas-myers-professional"
CANONICAL_EMAIL = "korefucius00@gmail.com"
OLD_EMAIL = "nmyers@critable.com"
STANDARD_FONTS = {
    "arial",
    "calibri",
    "times new roman",
    "times",
    "georgia",
    "garamond",
    "cambria",
    "calibri light",
    "arial narrow",
}
RESUME_HEADINGS = {
    "summary": ("summary", "professional summary", "profile"),
    "skills": ("skills", "technical skills", "core skills"),
    "experience": (
        "experience",
        "work experience",
        "professional experience",
        "employment",
    ),
    "education": ("education", "education and training", "education & training"),
    "certifications": (
        "certifications",
        "certificates",
        "licenses",
        "certifications & licenses",
        "certifications and licenses",
    ),
    "early_career": ("early career",),
}
DATE_RE = re.compile(
    r"(?:(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|"
    r"Dec(?:ember)?)\s+\d{4}|\d{4})\s*[–—-]\s*"
    r"(?:Present|Current|(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|"
    r"May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|"
    r"Nov(?:ember)?|Dec(?:ember)?)\s+\d{4}|\d{4})",
    re.I,
)
MONTH_YEAR_RE = re.compile(
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|"
    r"Dec(?:ember)?)\s+\d{4}",
    re.I,
)
YEAR_ONLY_RANGE_RE = re.compile(
    r"\b(?:19|20)\d{2}\s*(?:[–—-]|to)\s*(?:Present|Current|(?:19|20)\d{2})\b",
    re.I,
)
NUMERIC_DATE_RE = re.compile(
    r"\b\d{1,2}/\d{4}\s*(?:[–—-]|to)\s*(?:Present|Current|\d{1,2}/\d{4})\b",
    re.I,
)
SPLIT_SPACE_RE = re.compile(r"\S {8,}\S")
EMAIL_RE = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.I)
PHONE_RE = re.compile(r"\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b")
W_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def add_issue(issues: list[dict], points: int, code: str, detail: str) -> int:
    issues.append({"code": code, "points": points, "detail": detail})
    return points


def normalize_heading(line: str) -> str:
    return re.sub(r"[^a-z0-9& ]+", "", line.lower()).strip()


def find_headings(text: str) -> dict[str, str | None]:
    found: dict[str, str | None] = {key: None for key in RESUME_HEADINGS}
    unusual: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or len(line) > 48:
            continue
        key = normalize_heading(line)
        matched = False
        for name, aliases in RESUME_HEADINGS.items():
            if key in aliases or key.replace(" and ", " & ") in aliases:
                found[name] = line
                matched = True
                break
        if not matched and line.isupper() and 2 <= len(line.split()) <= 4:
            unusual.append(line)
    found["unusual"] = unusual  # type: ignore[assignment]
    return found


def date_style_issues(text: str) -> list[str]:
    styles = set()
    if MONTH_YEAR_RE.search(text):
        styles.add("month-year")
    if YEAR_ONLY_RANGE_RE.search(text):
        styles.add("year-only")
    if NUMERIC_DATE_RE.search(text):
        styles.add("numeric-month")
    notes = []
    dash_styles = []
    if "–" in text or "—" in text:
        dash_styles.append("en/em dash")
    if re.search(r"\d\s+-\s+\d|\d\s+-\s+Present", text, re.I):
        dash_styles.append("hyphen")
    if len(dash_styles) > 1:
        notes.append("mixed date dashes: " + ", ".join(dash_styles))
    if "numeric-month" in styles and ("month-year" in styles or "year-only" in styles):
        notes.append("mixed date formats: " + ", ".join(sorted(styles)))
    elif "numeric-month" in styles:
        notes.append("numeric dates (use May 2021 – May 2026)")
    if re.search(r"\d{4}[A-Za-z]", text):
        notes.append("date glued to the next word (missing space or line break)")
    return notes


def score_common(text: str, kind: str, filename: str) -> tuple[int, list[dict], dict]:
    issues: list[dict] = []
    deducted = 0
    facts = {
        "chars": len(text),
        "has_email": CANONICAL_EMAIL in text.lower(),
        "has_old_email": OLD_EMAIL in text.lower(),
        "has_phone": bool(PHONE_RE.search(text)),
        "has_canonical_linkedin": CANONICAL_LINKEDIN.rstrip("/") in text.replace("https://www.", "https://www."),
        "has_old_linkedin": OLD_LINKEDIN in text.lower(),
        "headings": find_headings(text) if kind == "resume" else {},
        "date_notes": date_style_issues(text),
    }
    linkedin_ok = "linkedin.com/in/nmyersdev" in text.lower()
    facts["has_canonical_linkedin"] = linkedin_ok

    if not text.strip():
        deducted += add_issue(issues, 40, "no_text", "No extractable text. File may be a scan or image PDF.")
        return deducted, issues, facts

    if kind == "resume":
        if not facts["has_email"]:
            deducted += add_issue(
                issues,
                4,
                "missing_email",
                f"Canonical email missing. Use {CANONICAL_EMAIL}",
            )
        if facts["has_old_email"]:
            deducted += add_issue(issues, 4, "old_email", f"Old email found. Use {CANONICAL_EMAIL}")
        if not facts["has_phone"]:
            deducted += add_issue(issues, 4, "missing_phone", "Phone not found in body text.")
        if not linkedin_ok:
            deducted += add_issue(
                issues,
                4,
                "linkedin",
                f"Canonical LinkedIn URL missing. Use {CANONICAL_LINKEDIN}",
            )
        if facts["has_old_linkedin"]:
            deducted += add_issue(issues, 4, "old_linkedin", "Old LinkedIn vanity URL found.")
        headings = facts["headings"]
        missing = [name for name in ("summary", "skills", "experience", "education") if not headings.get(name)]
        if missing:
            points = 9 if "education" in missing else 0
            points += 3 * len([name for name in missing if name != "education"])
            deducted += add_issue(
                issues,
                min(15, points),
                "headings",
                "Missing standard headings: " + ", ".join(missing),
            )
        unusual = headings.get("unusual") or []
        if unusual:
            deducted += add_issue(
                issues,
                min(6, 2 * len(unusual)),
                "unusual_headings",
                "Unusual headings: " + ", ".join(unusual[:6]),
            )
        if facts["date_notes"]:
            deducted += add_issue(issues, 5, "dates", "; ".join(facts["date_notes"]))
        if (
            not DATE_RE.search(text)
            and not YEAR_ONLY_RANGE_RE.search(text)
            and not NUMERIC_DATE_RE.search(text)
        ):
            deducted += add_issue(issues, 4, "no_dates", "No employment date ranges found.")
        if SPLIT_SPACE_RE.search(text):
            deducted += add_issue(
                issues,
                6,
                "split_layout",
                "Wide gaps in extracted lines suggest a split header or columns.",
            )
        expected = re.compile(r"^Nick_Myers_Resume_[A-Za-z0-9_]+\.(pdf|docx)$", re.I)
        if filename.startswith("_") or not expected.match(filename):
            deducted += add_issue(
                issues,
                3,
                "filename",
                "Use Nick_Myers_Resume_{Slug}.docx or .pdf with no leading underscore.",
            )
    else:
        if not linkedin_ok:
            deducted += add_issue(
                issues,
                6,
                "linkedin",
                f"Canonical LinkedIn URL missing. Use {CANONICAL_LINKEDIN}",
            )
        if facts["has_old_linkedin"]:
            deducted += add_issue(issues, 4, "old_linkedin", "Old LinkedIn vanity URL found.")
        expected = re.compile(r"^Nick_Myers_Cover_Letter_[A-Za-z0-9_]+\.(pdf|docx)$", re.I)
        if not expected.match(filename):
            deducted += add_issue(
                issues,
                3,
                "filename",
                "Use Nick_Myers_Cover_Letter_{Slug}.docx or .pdf.",
            )
        lowered = text.lower()
        template_hits = [
            phrase
            for phrase in (
                "i am applying for",
                "i am applying because",
                "thank you for your consideration",
                "i would welcome a conversation",
                "i do not claim",
            )
            if phrase in lowered
        ]
        if template_hits:
            deducted += add_issue(
                issues,
                8,
                "template_voice",
                "Template phrasing: " + "; ".join(template_hits),
            )
        if "thank you for reading" not in lowered:
            deducted += add_issue(
                issues,
                4,
                "closing",
                'Cover letter should close with "Thank you for reading." plus one concrete hope.',
            )

    return deducted, issues, facts


def score_pdf(path: Path, kind: str) -> dict:
    import pymupdf

    doc = pymupdf.open(path)
    issues: list[dict] = []
    deducted = 0
    pages = []
    full_text = []
    image_count = 0
    fonts: set[str] = set()
    two_column_pages = 0

    for page in doc:
        text = page.get_text("text") or ""
        full_text.append(text)
        image_count += len(page.get_images())
        blocks = [b for b in page.get_text("blocks") if b[6] == 0 and str(b[4]).strip()]
        width = page.rect.width or 1
        left = [b for b in blocks if b[0] < width * 0.40 and (b[2] - b[0]) < width * 0.55]
        right = [b for b in blocks if b[0] > width * 0.40 and (b[2] - b[0]) < width * 0.55]
        if len(left) >= 4 and len(right) >= 4:
            overlap = False
            for lb in left:
                for rb in right:
                    if min(lb[3], rb[3]) - max(lb[1], rb[1]) > 12:
                        overlap = True
                        break
                if overlap:
                    break
            if overlap:
                two_column_pages += 1
        for item in page.get_fonts():
            name = (item[3] or "").split("+")[-1]
            if name:
                fonts.add(name)
        pages.append({"page": page.number + 1, "chars": len(text.strip())})

    text = "\n".join(full_text)
    common_deducted, common_issues, facts = score_common(text, kind, path.name)
    deducted += common_deducted
    issues.extend(common_issues)

    if image_count:
        deducted += add_issue(issues, 8, "images", f"{image_count} image(s) found. ATS may skip image-only content.")
    if two_column_pages:
        deducted += add_issue(
            issues,
            12,
            "columns",
            f"{two_column_pages} page(s) look two-column. Use a single top-to-bottom column.",
        )
    odd_fonts = sorted(
        f for f in fonts if re.sub(r"[-,].*$", "", f).strip().lower() not in STANDARD_FONTS
        and not any(std in f.lower() for std in STANDARD_FONTS)
    )
    if odd_fonts:
        deducted += add_issue(issues, 4, "fonts", "Nonstandard fonts: " + ", ".join(odd_fonts[:8]))
    if any(p["chars"] < 40 for p in pages) and text.strip():
        deducted += add_issue(issues, 6, "sparse_page", "A page has almost no extractable text.")

    score = max(0, 100 - deducted)
    return {
        "file": str(path).replace("\\", "/"),
        "kind": kind,
        "format": "pdf",
        "pages": len(doc),
        "score": score,
        "pass_90": score >= 90,
        "systems": ["Workday", "Taleo", "iCIMS", "Greenhouse", "Lever"],
        "facts": facts,
        "fonts": sorted(fonts),
        "images": image_count,
        "issues": issues,
        "text_preview": text[:1500],
    }


def docx_xml_flags(path: Path) -> dict:
    flags = {
        "tables": 0,
        "drawings": 0,
        "textboxes": 0,
        "header_text": "",
        "footer_text": "",
        "fonts": set(),
    }
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        xml = zf.read("word/document.xml")
        root = ET.fromstring(xml)
        flags["tables"] = len(root.findall(".//w:tbl", W_NS))
        flags["drawings"] = len(root.findall(".//w:drawing", W_NS))
        flags["textboxes"] = len(root.findall(".//w:txbxContent", W_NS))
        for font in root.findall(".//w:rFonts", W_NS):
            ascii_font = font.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}ascii")
            if ascii_font:
                flags["fonts"].add(ascii_font)
        for name in names:
            if name.startswith("word/header") and name.endswith(".xml"):
                header = ET.fromstring(zf.read(name))
                flags["header_text"] += "".join(header.itertext())
            if name.startswith("word/footer") and name.endswith(".xml"):
                footer = ET.fromstring(zf.read(name))
                flags["footer_text"] += "".join(footer.itertext())
    return flags


def extract_docx_text(path: Path) -> str:
    import docx

    document = docx.Document(str(path))
    parts = [p.text for p in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            parts.append(" | ".join(cell.text for cell in row.cells))
    return "\n".join(parts)


def score_docx(path: Path, kind: str) -> dict:
    text = extract_docx_text(path)
    flags = docx_xml_flags(path)
    deducted, issues, facts = score_common(text, kind, path.name)

    if flags["tables"]:
        deducted += add_issue(
            issues,
            10,
            "tables",
            f"{flags['tables']} table(s) found. Layout tables scramble reading order.",
        )
    if flags["drawings"] or flags["textboxes"]:
        deducted += add_issue(
            issues,
            8,
            "shapes",
            "Drawings or text boxes found. Keep content in ordinary paragraphs.",
        )
    header_footer = (flags["header_text"] + " " + flags["footer_text"]).strip()
    if header_footer and (
        EMAIL_RE.search(header_footer)
        or PHONE_RE.search(header_footer)
        or "linkedin.com" in header_footer.lower()
    ):
        deducted += add_issue(
            issues,
            6,
            "header_contact",
            "Contact info is in a header or footer. Put it in the document body.",
        )
    odd_fonts = sorted(f for f in flags["fonts"] if f.lower() not in STANDARD_FONTS)
    if odd_fonts:
        deducted += add_issue(issues, 4, "fonts", "Nonstandard fonts: " + ", ".join(odd_fonts[:8]))

    # Concatenated dates like 2020Customer Support
    if re.search(r"\d{4}[A-Za-z]", text):
        if not any(i["code"] == "dates" for i in issues):
            deducted += add_issue(issues, 5, "dates", "Date glued to the next word.")

    score = max(0, 100 - deducted)
    return {
        "file": str(path).replace("\\", "/"),
        "kind": kind,
        "format": "docx",
        "pages": None,
        "score": score,
        "pass_90": score >= 90,
        "systems": ["Workday", "Taleo", "iCIMS", "Greenhouse", "Lever"],
        "facts": facts,
        "fonts": sorted(flags["fonts"]),
        "tables": flags["tables"],
        "issues": issues,
        "text_preview": text[:1500],
    }


def infer_kind(path: Path, explicit: str | None) -> str:
    if explicit:
        return explicit
    name = path.name.lower()
    if "cover" in name:
        return "cover"
    return "resume"


def main() -> int:
    parser = argparse.ArgumentParser(description="Local ATS parseability scorer")
    parser.add_argument("path", help="Resume or cover letter PDF/DOCX")
    parser.add_argument("--kind", choices=("resume", "cover"), default=None)
    args = parser.parse_args()
    path = Path(args.path)
    if not path.exists():
        print(json.dumps({"error": f"File not found: {path}"}), file=sys.stderr)
        return 1
    kind = infer_kind(path, args.kind)
    suffix = path.suffix.lower()
    try:
        if suffix == ".pdf":
            result = score_pdf(path, kind)
        elif suffix == ".docx":
            result = score_docx(path, kind)
        else:
            print(json.dumps({"error": "Score PDF or DOCX only."}), file=sys.stderr)
            return 1
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0 if result["score"] >= 90 else 2


if __name__ == "__main__":
    raise SystemExit(main())
