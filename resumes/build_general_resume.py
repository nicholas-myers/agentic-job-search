#!/usr/bin/env python3
"""Build the general job-search resume PDF (same two-column layout as
_Nick_Myers_Resume_General.pdf: hexagon monogram, Bodoni headings, Trebuchet body).

Run from repo root:
  python resumes/build_general_resume.py

Renders HTML -> PDF with headless Edge/Chrome. Fonts come from C:\\Windows\\Fonts.
Rules: max 3 bullets per job; facts only from the existing resume / base-resume.js.
Anything still unknown is written as [bracketed] so it is easy to spot and fix.
"""
from __future__ import annotations

import html
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RESUMES_DIR = Path(__file__).resolve().parent
OUT_PDF = RESUMES_DIR / "Nick_Myers_Resume_General.pdf"

FONT_DIR = "file:///C:/Windows/Fonts"

# --------------------------------------------------------------------------- #
# Content
# --------------------------------------------------------------------------- #

CONTACT = ["korefucius00@gmail.com", "360-831-3070", "Camas, WA 98607"]

SUMMARY = (
    "Dependable professional with a background in software engineering, customer "
    "support, and hands-on service work. Built full-stack web applications and data "
    "integrations for public-sector and commercial clients, mentored developers, and "
    "resolved customer issues by phone and chat. Quick learner, comfortable on a team "
    "or independently in fast-paced, customer-facing environments."
)

# (heading, [(label, text), ...])
SKILL_GROUPS = [
    (
        "TECHNICAL SKILLS",
        [
            ("Languages", "JavaScript, TypeScript, C#, Python, Java, SQL, HTML5, CSS3"),
            ("Frontend", "React, Redux, Angular, jQuery, Bootstrap, SASS/LESS, Storybook, Vite, Figma"),
            ("Backend & APIs", ".NET (6/8/10), .NET Core MVC, Node.js, Express.js, REST, GraphQL"),
            ("Databases & Data", "SQL Server, PostgreSQL, MySQL, Firestore, ETL, Data Modeling & Migration"),
            ("Cloud & Platforms", "GCP, Firebase, dotCMS, Boomi, Esri Maps API, PowerSchool, Edgenuity"),
            ("Dev Tools & Practices", "Git, GitHub, GitKraken, Visual Studio, VS Code, Cursor, Azure DevOps, Docker, Postman, Jest, GitHub Copilot, Agile/Scrum, CI/CD"),
        ],
    ),
    (
        "CUSTOMER & PEOPLE SKILLS",
        [
            ("Customer Support", "Phone & chat support, troubleshooting, issue resolution, CRM documentation"),
            ("Teamwork & Leadership", "Mentoring, training new staff, supervising daily operations, daily standups"),
            ("Field & Service Work", "Vehicle operation, route navigation, on-site installation and repair"),
        ],
    ),
]

EDUCATION = [
    ("Computer Science", ["Lambda School", "2020"]),
    ("High School Diploma", ["Hillsboro High School", "Hillsboro, OR", "06/2005"]),
]

CERTIFICATIONS = [
    "Boomi Associate MDH | Boomi Associate Developer | Boomi Professional Developer",
    "Full-Stack Web Development & Technical Interviewing — Lambda School",
]

# Each job: company, role line (role | location), dates, bullets (max 3).
JOBS = [
    dict(
        company="DoorDash",
        role="Delivery Driver", loc="", dates="2018 to Current",
        bullets=[
            "Deliver food orders as an independent contractor, managing my own schedule and routes.",
            "Navigate routes safely and on time, resolving delivery issues with customers.",
            "Maintained a 5-star rating with a 90% acceptance rate.",
        ],
    ),
    dict(
        company="Critable, LLC",
        role="Founder", loc="Portland, Oregon", dates="01/2026 to Current",
        bullets=[
            "Developed alpha virtual tabletop platform with about 20 active test users using Cursor and an agentic development life cycle (ADLC).",
            "Architected full-stack system with Next.js and Supabase for real-time interactions and multiplayer sessions.",
            "Owned product direction, strategy, and deployment.",
        ],
    ),
    dict(
        company="Resource Data, Inc.",
        role="Software Engineer", loc="Portland, Oregon", dates="05/2021 to 05/2026",
        bullets=[
            "Delivered full-stack features for public-sector platforms, including the Washington DNR burn permit portal and Alaska Housing Finance planning apps (React, Redux, Angular, .NET).",
            "Led student information system migrations (PowerSchool, Edgenuity) and built configurable ordering and document-generation systems for manufacturing clients.",
            "Mentored and onboarded new developers, and improved e-commerce API reliability with GraphQL, .NET, and Postman testing.",
        ],
    ),
    dict(
        company="SaaS Platform Project",
        role="Freelance / Independent Full-Stack Developer", loc="Portland, Oregon", dates="01/2021 to 01/2023",
        bullets=[
            "Built a SaaS-style web application from wireframes to production using React and Redux.",
            "Built backend services and real-time features on Firebase and Google Cloud Platform (GCP).",
            "Turned business requirements into technical decisions, from concept to deployment.",
        ],
    ),
    dict(
        company="BloomTech (Formerly Lambda School)",
        role="Team Lead", loc="Portland, Oregon", dates="05/2020 to 08/2020",
        bullets=[
            "Mentored 10 software engineering students through weekly 1:1 coaching and code reviews.",
            "Led daily standups to improve team accountability and project delivery.",
            "Gave structured feedback on JavaScript, React, and full-stack projects.",
        ],
    ),
    dict(
        company="Spectra Broadband",
        role="Cable Technician", loc="Portland, Oregon", dates="2019 to 2020",
        bullets=[
            "Installed and repaired cable systems for residential and commercial clients.",
            "Troubleshot technical problems and resolved service inquiries on site.",
            "Drove a company vehicle to customer sites daily and completed vehicle inspections.",
        ],
    ),
    dict(
        company="NW College of Carpentry",
        role="Apprentice Carpenter", loc="", dates="10/2018 to 03/2019",
        bullets=[
            "Performed rough framing on active job sites.",
            "Kept job sites clean and organized.",
            "Passed written OSHA and flagging tests.",
        ],
    ),
    dict(
        company="Lyft",
        role="Rideshare Driver", loc="", dates="2017 to 2019",
        bullets=[
            "Drove passengers as an independent contractor, managing my own schedule and routes.",
            "Navigated routes safely and on time while keeping riders comfortable and informed.",
            "Maintained a 5-star rating with a 90% acceptance rate.",
        ],
    ),
    dict(
        company="Fred Meyer",
        role="Housewares Lead (Graveyard Shift)", loc="", dates="2017 to 2018",
        bullets=[
            "Organized product in the Housewares department according to planograms.",
            "Operated a forklift to move product on the overnight shift.",
        ],
    ),
    dict(
        company="Xerox (Verizon)",
        role="Customer Support Specialist", loc="", dates="2015 to 2016",
        bullets=[
            "Resolved complex customer issues by phone and chat using internal knowledge bases.",
            "Documented customer interactions in CRM software.",
            "Worked with team members to streamline service delivery.",
        ],
    ),
    dict(
        company="Gateway Inn Express",
        role="Front Desk Agent (Graveyard Shift)", loc="", dates="2013 to 2014",
        bullets=[
            "Checked guests in and out on the overnight shift.",
            "Handled guest requests on my own overnight.",
            "Processed payments and kept the lobby in order.",
        ],
    ),
    dict(
        company="The Church of Jesus Christ of Latter-day Saints",
        role="Full-Time Missionary", loc="", dates="2011 to 2012",
        bullets=[
            "Taught and talked with people every day through proselyting.",
            "Gave regular community service.",
        ],
    ),
    dict(
        company="Stream Global Services",
        role="Technical Support Specialist & Floor Lead", loc="", dates="2009 to 2011",
        bullets=[
            "Provided phone support for Xbox and HP desktop and laptop customers, troubleshooting hardware and software.",
            "Served as floor lead, helping other call agents with questions and difficult calls.",
            "Handled high call volume in a busy call center.",
        ],
    ),
    dict(
        company="Hollywood Video",
        role="Customer Service Representative", loc="", dates="2009",
        bullets=[
            "Handled video rentals and returns at the front counter.",
            "Answered customer questions and recommended movies.",
            "Kept serving customers through the store's closing.",
        ],
    ),
    dict(
        company="Office Depot",
        role="Tech Sales Associate", loc="", dates="2008 to 2009",
        bullets=[
            "Led district sales for 6 months.",
            "Sold protection plans on technology purchases.",
            "Helped customers choose computers and other tech.",
        ],
    ),
    dict(
        company="Subway",
        role="Sandwich Artist", loc="", dates="2006 to 2008",
        bullets=[
            "Made sandwiches to order quickly and accurately.",
            "Handled cash and card transactions at the counter.",
            "Followed food safety standards and kept the store clean.",
        ],
    ),
    dict(
        company="Burger King",
        role="Assistant Manager", loc="Portland, Oregon", dates="2005 to 2007",
        bullets=[
            "Supervised daily operations to maintain speed and quality.",
            "Trained new staff on food safety and customer service.",
            "Recognized for operational excellence, improving speed of service across 4 stores.",
        ],
    ),
]

# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #

CSS = f"""
@font-face {{ font-family: 'TrebuchetMS'; src: url('{FONT_DIR}/trebuc.ttf'); font-weight: 400; font-style: normal; }}
@font-face {{ font-family: 'TrebuchetMS'; src: url('{FONT_DIR}/trebucbd.ttf'); font-weight: 700; font-style: normal; }}
@font-face {{ font-family: 'TrebuchetMS'; src: url('{FONT_DIR}/trebucit.ttf'); font-weight: 400; font-style: italic; }}
@font-face {{ font-family: 'TrebuchetMS'; src: url('{FONT_DIR}/trebucbi.ttf'); font-weight: 700; font-style: italic; }}
@font-face {{ font-family: 'BodoniMT'; src: url('{FONT_DIR}/BOD_R.TTF'); font-weight: 400; }}
@font-face {{ font-family: 'BodoniMT'; src: url('{FONT_DIR}/BOD_B.TTF'); font-weight: 700; }}

@page {{ size: 612pt 791pt; margin: 22pt 28pt 22pt 28pt; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'TrebuchetMS', sans-serif; font-size: 8.5pt; line-height: 12.5pt;
        letter-spacing: 0.3pt; color: #2a2a2a; }}

.header {{ position: relative; height: 104pt; border-bottom: 2pt solid #ececec; margin-bottom: 10pt; }}
.hex {{ position: absolute; left: 1pt; top: 0; }}
.hex-text {{ position: absolute; left: 1pt; top: 0; width: 105pt; height: 91pt;
             font-family: 'BodoniMT'; font-size: 36pt; line-height: 91pt; text-align: center;
             color: #34393e; letter-spacing: 0; }}
.name {{ position: absolute; left: 120pt; top: 0; font-family: 'BodoniMT'; font-weight: 700;
         font-size: 36pt; line-height: 34pt; color: #34393e; letter-spacing: 0; }}
.contact {{ position: absolute; right: 0; top: 8pt; text-align: right; font-size: 10pt;
            line-height: 20pt; letter-spacing: 0.45pt; }}

.cols {{ display: flex; align-items: flex-start; justify-content: space-between; }}
.left {{ width: 138pt; }}
.right {{ width: 396pt; }}

h2 {{ font-family: 'BodoniMT'; font-weight: 700; font-size: 14pt; line-height: 17pt;
      color: #34393e; letter-spacing: 0; padding-bottom: 5pt; margin-bottom: 7pt;
      border-bottom: 2pt solid #dadada; break-after: avoid; }}
.left section {{ margin-bottom: 14pt; }}

.skill-head {{ font-weight: 700; font-style: italic; text-decoration: underline; }}
.skill-label {{ font-weight: 700; }}
.skill-group {{ break-inside: avoid; }}
.skill-group + .skill-group {{ margin-top: 8pt; }}

.edu-title {{ font-weight: 700; }}
.edu-item + .edu-item {{ margin-top: 8pt; }}
ul {{ list-style: none; }}
li {{ position: relative; }}
.right li {{ padding-left: 12pt; }}
.right li::before {{ content: '\\2022'; position: absolute; left: 1pt; font-size: 10pt; letter-spacing: 0; }}
.cert li {{ padding-left: 15pt; }}
.cert li::before {{ content: '\\2022'; position: absolute; left: 1pt; font-size: 10pt; letter-spacing: 0; }}

.job {{ margin-bottom: 7pt; }}
li {{ break-inside: avoid; }}
.job-company, .job-role, .skill-label, .skill-head {{ break-after: avoid; }}
.job-company {{ font-weight: 700; font-size: 10.5pt; line-height: 15pt; }}
.job-role {{ font-style: italic; margin-bottom: 2pt; word-spacing: 0; }}
.job-role .dates {{ margin-left: 14pt; white-space: nowrap; }}
.nw {{ white-space: nowrap; }}
"""


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def hexagon() -> str:
    # Coordinates are relative to the hexagon box (origin = 51pt, 40pt on the page).
    pts = [(26.2, 90.9), (0, 45.5), (26.2, 0), (78.8, 0), (105, 45.5), (78.8, 90.9)]
    p = " ".join(f"{x},{y}" for x, y in pts)
    return (
        f'<svg class="hex" width="106pt" height="92pt" viewBox="-0.5 -0.5 106 92">'
        f'<polygon points="{p}" fill="#fff" stroke="#34393e" stroke-width="1"/></svg>'
    )


def skills_html() -> str:
    groups: list[str] = []
    for head, rows in SKILL_GROUPS:
        body = "".join(
            f'<div class="skill-label">{esc(label)}</div><div>{esc(text)}</div>' for label, text in rows
        )
        groups.append(f'<div class="skill-group"><div class="skill-head">{esc(head)}</div>{body}</div>')
    return "\n".join(groups)


def job_html(j: dict) -> str:
    assert len(j["bullets"]) <= 3, f"{j['company']}: more than 3 bullets"
    role = esc(j["role"])
    if j["loc"]:
        role += f' &nbsp;|&nbsp; <span class="nw">{esc(j["loc"])}</span>'
    lis = "\n".join(f"<li>{esc(b)}</li>" for b in j["bullets"])
    return (
        f'<div class="job"><div class="job-company">{esc(j["company"])}</div>'
        f'<div class="job-role">{role}<span class="dates">{esc(j["dates"])}</span></div>'
        f"<ul>{lis}</ul></div>"
    )


def build_html() -> str:
    contact = "".join(f"<div>{esc(c)}</div>" for c in CONTACT)
    edu = "".join(
        f'<div class="edu-item"><div class="edu-title">{esc(t)}</div>'
        + "".join(f"<div>{esc(x)}</div>" for x in lines)
        + "</div>"
        for t, lines in EDUCATION
    )
    certs = "".join(f"<li>{esc(c)}</li>" for c in CERTIFICATIONS)
    jobs = "\n".join(job_html(j) for j in JOBS)
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Nick Myers</title>
<style>{CSS}</style></head><body>
<div class="header">
  {hexagon()}<div class="hex-text">NM</div>
  <div class="name">Nick<br>Myers</div>
  <div class="contact">{contact}</div>
</div>
<div class="cols">
  <div class="left">
    <section><h2>Summary</h2><div>{esc(SUMMARY)}</div></section>
    <section><h2>Skills</h2>{skills_html()}</section>
    <section><h2>Education and Training</h2>{edu}</section>
    <section class="cert"><h2>Certifications &amp; Licenses</h2><ul>{certs}</ul></section>
  </div>
  <div class="right"><h2>Experience</h2>
{jobs}
  </div>
</div>
</body></html>"""


def find_browser() -> str:
    for c in (
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ):
        if Path(c).exists():
            return c
    found = shutil.which("msedge") or shutil.which("chrome")
    if not found:
        sys.exit("No Edge/Chrome found for PDF rendering")
    return found


def main() -> None:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        src = Path(profile) / "resume.html"
        src.write_text(build_html(), encoding="utf-8")
        tmp_pdf = Path(profile) / "resume.pdf"
        subprocess.run(
            [
                find_browser(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--user-data-dir={profile}", f"--print-to-pdf={tmp_pdf}",
                src.as_uri(),
            ],
            check=True, capture_output=True, timeout=120,
        )
        for _ in range(30):  # the browser can exit before the PDF lands on disk
            if tmp_pdf.exists() and tmp_pdf.stat().st_size > 0:
                break
            time.sleep(0.5)
        else:
            sys.exit("Browser did not produce a PDF")
        time.sleep(0.5)
        shutil.copyfile(tmp_pdf, OUT_PDF)  # fails loudly if the PDF is locked/open elsewhere
    print(f"Wrote {OUT_PDF}")


if __name__ == "__main__":
    main()
