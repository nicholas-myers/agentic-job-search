/**
 * Generate school bus driver cover letter (DOCX).
 * Run from repo root: node resumes/generate_school_bus_cover_letter.js
 */
const fs = require("fs");
const path = require("path");
const { Document, Packer, Paragraph, TextRun, AlignmentType } = require("docx");

const COVER_LETTERS_DIR = path.join(__dirname, "..", "cover_letters");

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
        bold: opts.bold ?? false,
      }),
    ],
  });
}

const PARAGRAPHS = [
  "I'm excited for the opportunity to work as a school bus driver and contribute to getting kids to school safely. I live in Camas, WA. I'd be looking for steady, long-term work I can build my family's life around. My background is in software engineering, and I'm changing direction on purpose.",
  "I work with youth in church groups of twenty or more, and I also work with nursery-age children, so I'm used to keeping a full group of kids calm and accounted for. As a cable technician I drove a company vehicle from job to job and did the vehicle inspections that came with it. I also do side work as a DoorDash driver, so traffic, a schedule, and showing up when people are counting on me are already part of my week. I'm ready to complete the training, licensing, and background checks this job requires.",
  "I'm authorized to work in the United States without sponsorship, and I'm in Camas, WA.",
  "Thank you for reading. I'm excited to contribute and help kids get to school and home safely.",
];

function buildCoverLetter() {
  const today = new Date().toLocaleDateString("en-US", {
    year: "numeric",
    month: "long",
    day: "numeric",
  });

  return new Document({
    sections: [
      {
        properties: {
          page: { margin: { top: 720, bottom: 720, left: 720, right: 720 } },
        },
        children: [
          center("Nick Myers", { bold: true, size: 32 }),
          center("Camas, WA", { size: 22 }),
          center("https://www.linkedin.com/in/nmyersdev/", { size: 20 }),
          body(today, { after: 200 }),
          body("Hiring Team — Camas, WA (on-site)", { bold: true, after: 200 }),
          ...PARAGRAPHS.map((p) => body(p)),
          body("Sincerely,", { before: 160 }),
          body("Nick Myers", { bold: true }),
        ],
      },
    ],
  });
}

async function main() {
  fs.mkdirSync(COVER_LETTERS_DIR, { recursive: true });
  const out = path.join(
    COVER_LETTERS_DIR,
    "Nick_Myers_Cover_Letter_SchoolBusDriver.docx"
  );
  fs.writeFileSync(out, await Packer.toBuffer(buildCoverLetter()));
  console.log(`Wrote ${out}`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
