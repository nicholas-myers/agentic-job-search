const {
  Document,
  Paragraph,
  TextRun,
  AlignmentType,
  BorderStyle,
} = require("docx");
const { CONTACT } = require("./base-resume");

const PAGE = {
  margin: { top: 720, bottom: 720, left: 720, right: 720 },
};

function center(text, opts = {}) {
  return new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: 80 },
    children: [
      new TextRun({
        text,
        bold: opts.bold ?? false,
        size: opts.size ?? 22,
        font: "Calibri",
      }),
    ],
  });
}

function body(text, opts = {}) {
  return new Paragraph({
    spacing: { after: opts.after ?? 120, before: opts.before ?? 0 },
    children: [
      new TextRun({
        text,
        size: opts.size ?? 22,
        font: "Calibri",
        italics: opts.italics ?? false,
        bold: opts.bold ?? false,
      }),
    ],
  });
}

function sectionHeading(title, opts = {}) {
  const text = opts.upper === false ? title : title.toUpperCase();
  return new Paragraph({
    spacing: { before: 280, after: 120 },
    border: {
      bottom: { color: "333333", size: 6, style: BorderStyle.SINGLE },
    },
    children: [
      new TextRun({
        text,
        bold: true,
        size: 22,
        font: "Calibri",
      }),
    ],
  });
}

function roleHeader(company, title, meta) {
  return [
    new Paragraph({
      spacing: { before: 160, after: 40 },
      children: [
        new TextRun({ text: company, bold: true, size: 22, font: "Calibri" }),
        new TextRun({ text: ` — ${title}`, size: 22, font: "Calibri" }),
      ],
    }),
    new Paragraph({
      spacing: { after: 80 },
      children: [
        new TextRun({
          text: meta,
          italics: true,
          size: 20,
          font: "Calibri",
        }),
      ],
    }),
  ];
}

function bullet(text) {
  return new Paragraph({
    spacing: { after: 60 },
    bullet: { level: 0 },
    children: [new TextRun({ text, size: 22, font: "Calibri" })],
  });
}

function resumeDoc(children) {
  return new Document({
    sections: [{ properties: { page: PAGE }, children }],
  });
}

function coverLetterDoc(children) {
  return new Document({
    sections: [{ properties: { page: PAGE }, children }],
  });
}

function resumeHeader(tagline) {
  return [
    center("Nick Myers", { bold: true, size: 40 }),
    center(tagline, { size: 22 }),
    center(
      `${CONTACT.email} · ${CONTACT.phone} · ${CONTACT.linkedin}`,
      { size: 20 }
    ),
  ];
}

function resumeHeaderFull(tagline) {
  return [
    center("Nick Myers", { bold: true, size: 40 }),
    center(tagline, { size: 22 }),
    center(CONTACT.location, { size: 20 }),
    center(
      "korefucius00@gmail.com · 360-831-3070 · https://www.linkedin.com/in/nmyersdev/",
      { size: 20 }
    ),
  ];
}

function coverToLine(company, place) {
  return place
    ? `Hiring Team @ ${company} — ${place}`
    : `Hiring Team @ ${company}`;
}

function coverLetterHeader(locationLine) {
  const today = new Date().toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });
  return [
    center("Nick Myers", { bold: true, size: 32 }),
    center(locationLine, { size: 22 }),
    center("https://www.linkedin.com/in/nmyersdev/", { size: 20 }),
    body(today, { after: 200 }),
  ];
}

function coverLetterClosing() {
  return [body("Sincerely,", { before: 160 }), body("Nick Myers", { bold: true })];
}

const RDI = {
  company: "Resource Data, Inc.",
  title: "Software Engineer",
  meta: "May 2021 – May 2026 · Remote-friendly consulting · Custom web applications",
};

const OTHER_ROLES = {
  freelance: roleHeader(
    "Freelance Developer — NimblePath",
    "Full-stack product delivery",
    "2021 – 2023 · SaaS"
  ).concat([
    bullet(
      "Translated wireframes into a React/Redux UI and shipped a Java Spring API on Heroku—end-to-end ownership from problem definition through deployment."
    ),
  ]),
  lambda: roleHeader("Team Lead — Lambda School", "Technical mentorship", "2020 – 2021").concat([
    bullet(
      "Coached ~10 students via weekly 1:1s, standups, and code review—building feedback loops similar to high-velocity, remote engineering teams."
    ),
  ]),
  earlier: roleHeader(
    "Earlier experience",
    "Customer-facing technical roles",
    "2016 – 2020"
  ).concat([
    bullet(
      "Phone support and field troubleshooting—strengthened communication, empathy, and calm problem-solving under time pressure."
    ),
  ]),
  education: [
    sectionHeading("Education & certifications"),
    bullet("Full-Stack Web Development and Technical Interviewing — Lambda School"),
    bullet(
      "Boomi Associate MDH; Boomi Associate Developer; Boomi Professional Developer (integration background)"
    ),
  ],
};

module.exports = {
  center,
  body,
  sectionHeading,
  roleHeader,
  bullet,
  resumeDoc,
  coverLetterDoc,
  resumeHeader,
  resumeHeaderFull,
  coverLetterHeader,
  coverToLine,
  coverLetterClosing,
  RDI,
  OTHER_ROLES,
};
