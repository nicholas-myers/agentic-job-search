/**
 * Generate WSP-tailored cover letter (DOCX).
 * Run from repo root: node resumes/generate_wsp_cover_letter.js
 *
 * Job context: jobs/wsp.md
 */
const fs = require("fs");
const path = require("path");
const {
  Document,
  Packer,
  Paragraph,
  TextRun,
  AlignmentType,
} = require("docx");

const RESUMES_DIR = __dirname;
const COVER_LETTERS_DIR = path.join(RESUMES_DIR, "..", "cover_letters");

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
          page: {
            margin: { top: 720, bottom: 720, left: 720, right: 720 },
          },
        },
        children: [
          center("Nick Myers", { bold: true, size: 32 }),
          center("Camas, WA · Open to Vancouver, WA / hybrid", { size: 22 }),
          center("https://www.linkedin.com/in/nmyersdev/", {
            size: 20,
          }),
          body(today, { after: 200 }),
          body("Hiring Team @ WSP — Vancouver, WA", { bold: true, after: 200 }),
          body(
            "I'm excited for the opportunity to work at WSP and contribute to Software Solutions. I live in Camas, WA, a short commute from Vancouver. I'd be building full-stack Microsoft-stack apps, responsive UIs, and reporting, workflow, and map-driven tools clients can run a program on."
          ),
          body(
            "At Resource Data I spent five years delivering production software for public-sector and commercial clients. I used React, TypeScript, Angular, and .NET with SQL Server, improved Washington DNR burn-permit forms and Esri map workflows, and built Angular and .NET planning apps for Alaska Housing. I used Figma on one project there, and I've written a lot of React unit tests with Jest and Vite. Critable is a personal passion project I started an LLC from. It has no current income. I'm building it with Next.js and Supabase. I use Cursor, GitHub Copilot, and coding agents every day, and I still read the diff before it ships. I haven't shipped Blazor, SharePoint, or Power BI in production; I'd learn them."
          ),
          body(
            "I'm authorized to work in the United States without sponsorship, and I live in Camas, WA, a short commute from Vancouver."
          ),
          body(
            "Thank you for reading. I'm excited to contribute to WSP and help Software Solutions build tools clients can actually run a program on."
          ),
          body("Sincerely,", { before: 160 }),
          body("Nick Myers", { bold: true }),
        ],
      },
    ],
  });
}

async function main() {
  fs.mkdirSync(COVER_LETTERS_DIR, { recursive: true });

  const coverPath = path.join(
    COVER_LETTERS_DIR,
    "Nick_Myers_Cover_Letter_WSP.docx"
  );

  const coverBuf = await Packer.toBuffer(buildCoverLetter());
  fs.writeFileSync(coverPath, coverBuf);
  console.log(`Wrote ${coverPath}`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
