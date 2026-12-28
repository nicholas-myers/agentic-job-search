#!/usr/bin/env python3
"""Build the mid-level ATS base resume.

Run from repo root:
  python resumes/build_base_resume.py

Writes:
  resumes/Nick_Myers_Resume_Base.docx
  resumes/_Nick_Myers_Resume_Base.pdf  (via Word, same filename as the source PDF)
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

RESUMES_DIR = Path(__file__).resolve().parent
DOCX_PATH = RESUMES_DIR / "Nick_Myers_Resume_Base.docx"
PDF_PATH = RESUMES_DIR / "_Nick_Myers_Resume_Base.pdf"
EXPORT_PS1 = RESUMES_DIR / "export_docx_to_pdf.ps1"

CONTACT_LINES = [
    "Camas, WA · Open to Remote | Hybrid | On-site",
    "360-831-3070 · korefucius00@gmail.com",
    "https://www.linkedin.com/in/nmyersdev/",
]

SUMMARY = (
    "Full-stack software engineer with five years at Resource Data delivering production "
    "web applications, APIs, and data integrations for public-sector and commercial clients. "
    "Owns features end-to-end from requirements through deployment across React, Angular, "
    "Node.js, TypeScript, and .NET. Mentored 2 new developers and currently builds a "
    "full-stack Next.js and Supabase product at Critable."
)

SKILLS = [
    "Languages & Frameworks: JavaScript, TypeScript, C#, HTML/CSS, React, Next.js, Redux, Angular, Node.js, .NET (6, 8, 10) / .NET Core (MVC), jQuery, Bootstrap, SASS/LESS, Vite",
    "Additional Experience: Python, Java (Spring Boot)",
    "Data & APIs: SQL Server, GraphQL, REST APIs, JSON, Postman, Boomi, ETL, data modeling & migrations, Postgres, Supabase, MySQL, Node Express",
    "Tools & Practices: Git/GitHub/Bitbucket/GitKraken, Visual Studio | VS Code, Cursor, Agile/Scrum, Storybook, Figma, Jest, Firebase, Google Cloud Platform (GCP), dotCMS, Esri Maps JS, Docker, GitHub Copilot, Agentic Development",
]

ROLES = [
    {
        "company": "Critable, LLC",
        "title": "Full Stack Developer",
        "meta": "May 2026 – Present · Virtual tabletop platform",
        "bullets": [
            "Developing a virtual tabletop platform (alpha) with ~20 active test users and ongoing feedback cycles",
            "Architected and developed a full-stack Next.js and Supabase system with ADLC",
            "Implementing core gameplay features and scalable backend services in Next.js and Supabase, iterating based on user feedback",
            "Owned product direction, technical architecture, and deployment end-to-end",
        ],
    },
    {
        "company": "Resource Data, Inc.",
        "title": "Software Engineer",
        "meta": "May 2021 – May 2026",
        "bullets": [
            "Mentored and onboarded 2 new developers onto the team",
            "Modernized reporting and upgraded application dependencies for the Washington Department of Natural Resources burn permit portal (React, Redux, .NET)",
            "Developed full-stack features for public-sector platforms, improving form workflows, data visibility, and map-based user experiences",
            "Built Angular front-end and .NET backend components for Alaska Housing Finance Corporation planning applications",
            "Designed and delivered configurable ordering and document-generation systems for manufacturing clients (React, TypeScript, Storybook)",
            "Improved reliability of e-commerce integrations by enhancing GraphQL and .NET APIs with structured Postman testing",
            "Designed and implemented a reusable component library aligned with client UI/UX requirements",
            "Used Figma on one client project",
            "Wrote unit tests for React with Jest and Vite",
            "Led student information system migrations, including PowerSchool transitions and Edgenuity integrations using Node.js/TypeScript and .NET",
            "Extended enterprise CMS capabilities (dotCMS) to improve content authoring and delivery workflows",
            "Contributed to enterprise data integration initiatives using Boomi and ETL pipelines for a global marketing data platform, implementing localization standards to support multi-language data",
        ],
    },
    {
        "company": "Freelance / Independent Full-Stack Developer",
        "title": "SaaS platform",
        "meta": "2021 – 2023",
        "bullets": [
            "Built a SaaS-style application from wireframes to a functional product using React and Redux",
            "Designed and implemented backend services using Firebase and Google Cloud Platform (GCP)",
            "Developed scalable data models and real-time features leveraging Firebase services",
            "Translated product requirements into technical architecture, owning the system end-to-end",
        ],
    },
    {
        "company": "Lambda School | Bloomtech Institute of Technology",
        "title": "Team Lead",
        "meta": "2020 – 2021",
        "bullets": [
            "Mentored ~10 students through weekly 1:1 sessions, code reviews, and daily standups",
            "Improved student outcomes through structured feedback and technical guidance",
        ],
    },
]

EARLY_CAREER = [
    {
        "company": "Spectra Broadband",
        "title": "Cable Technician",
        "meta": "2019 – 2020",
        "bullets": [],
    },
    {
        "company": "Xerox (Verizon)",
        "title": "Customer Support",
        "meta": "2016",
        "bullets": [],
    },
    {
        "company": "Stream Global Services (HP Devices and Xbox)",
        "title": "Technical Support Specialist",
        "meta": "2009 – 2011",
        "bullets": [],
    },
    {
        "company": "Burger King",
        "title": "Assistant Manager",
        "meta": "2005 – 2007",
        "bullets": [
            "Awarded for operational excellence; speed of service and improving operations across 4 stores",
        ],
    },
]

EDUCATION = [
    "Full-Stack Web Development & Technical Interviewing — Bloomtech Institute of Technology (Lambda School)",
]

CERTIFICATIONS = [
    "Boomi Associate MDH | Boomi Associate Developer | Boomi Professional Developer",
]


def set_run_font(run, *, size=11, bold=False, italic=False) -> None:
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    run.font.name = "Calibri"
    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.get_or_add_rFonts()
    rfonts.set(qn("w:ascii"), "Calibri")
    rfonts.set(qn("w:hAnsi"), "Calibri")
    rfonts.set(qn("w:cs"), "Calibri")


def add_paragraph(doc: Document, text: str, *, size=11, bold=False, italic=False, center=False, before=0, after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, italic=italic)
    return p


def add_heading_line(doc: Document, title: str) -> None:
    add_paragraph(doc, title, size=12, bold=True, before=10, after=4)


def add_bullet(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.paragraph_format.left_indent = Inches(0.2)
    run = p.add_run(f"- {text}")
    set_run_font(run, size=11)


def add_role(doc: Document, role: dict) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(0)
    company = p.add_run(role["company"])
    set_run_font(company, size=11, bold=True)
    dash = p.add_run(" — ")
    set_run_font(dash, size=11)
    title = p.add_run(role["title"])
    set_run_font(title, size=11)
    add_paragraph(doc, role["meta"], size=10, italic=True, after=2)
    for bullet in role["bullets"]:
        add_bullet(doc, bullet)


def build() -> Document:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.6)
    section.bottom_margin = Inches(0.6)
    section.left_margin = Inches(0.7)
    section.right_margin = Inches(0.7)
    section.header_distance = Inches(0.3)
    section.footer_distance = Inches(0.3)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")

    add_paragraph(doc, "Nick Myers", size=18, bold=True, center=True, after=2)
    add_paragraph(doc, "Full-Stack Software Engineer", size=12, center=True, after=2)
    for line in CONTACT_LINES:
        add_paragraph(doc, line, size=10, center=True, after=1)

    add_heading_line(doc, "Summary")
    add_paragraph(doc, SUMMARY, after=4)

    add_heading_line(doc, "Technical Skills")
    for line in SKILLS:
        add_paragraph(doc, line, after=2)

    add_heading_line(doc, "Experience")
    for role in ROLES:
        add_role(doc, role)

    add_heading_line(doc, "Early Career")
    for role in EARLY_CAREER:
        add_role(doc, role)

    add_heading_line(doc, "Education")
    for line in EDUCATION:
        add_bullet(doc, line)

    add_heading_line(doc, "Certifications")
    for line in CERTIFICATIONS:
        add_bullet(doc, line)

    return doc


def export_pdf() -> None:
    cmd = [
        "powershell.exe",
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(EXPORT_PS1),
        "-DocxPath",
        str(DOCX_PATH),
        "-PdfPath",
        str(PDF_PATH),
    ]
    subprocess.run(cmd, check=True)


def main() -> int:
    doc = build()
    doc.save(DOCX_PATH)
    print(f"Wrote {DOCX_PATH}")
    export_pdf()
    return 0


if __name__ == "__main__":
    sys.exit(main())
