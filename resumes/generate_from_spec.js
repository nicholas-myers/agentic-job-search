/**
 * Render a tailored resume + cover letter from an application spec JSON.
 * Run from repo root:
 *   node resumes/generate_from_spec.js resumes/applications/Deloitte.json
 *   node resumes/generate_from_spec.js --all
 */
const fs = require("fs");
const path = require("path");
const { Packer } = require("docx");
const {
  body,
  bullet,
  coverLetterClosing,
  coverLetterDoc,
  coverLetterHeader,
  coverToLine,
  resumeDoc,
  resumeHeaderFull,
  roleHeader,
  sectionHeading,
} = require("./lib/docx-helpers");
const {
  CERTIFICATIONS,
  CONTACT,
  CRITABLE,
  DEFAULT_SKILLS,
  DEFAULT_SUMMARY,
  EARLY_CAREER,
  EDUCATION,
  FREELANCE,
  LAMBDA,
  RDI,
} = require("./lib/base-resume");

const RESUMES_DIR = __dirname;
const COVER_LETTERS_DIR = path.join(RESUMES_DIR, "..", "cover_letters");
const APPLICATIONS_DIR = path.join(RESUMES_DIR, "applications");

function roleBlock(role, bullets) {
  if (!bullets || !bullets.length) return [];
  return [...roleHeader(role.company, role.title, role.meta), ...bullets.map((t) => bullet(t))];
}

function validateSpec(spec, filePath) {
  const missing = [];
  if (!spec.company) missing.push("company");
  if (!spec.role) missing.push("role");
  if (!spec.summary) missing.push("summary");
  if (!spec.cover || !Array.isArray(spec.cover.paragraphs) || spec.cover.paragraphs.length !== 4) {
    missing.push("cover.paragraphs (need 4, Trend frontend flow)");
  }
  if (!spec.cover || !spec.cover.toLine) {
    missing.push("cover.toLine (Hiring Team @ Company — Location)");
  }
  if (missing.length) {
    throw new Error(`${filePath} missing: ${missing.join(", ")}`);
  }
}

function earlyCareerBlock() {
  return [
    sectionHeading("Early Career", { upper: false }),
    ...EARLY_CAREER.map((line) => body(line, { after: 60 })),
  ];
}

function buildResume(spec) {
  const operations = spec.resumeStyle === "operations";
  const tagline = spec.tagline || `${spec.role} · ${spec.company}`;
  const skills = spec.skills && spec.skills.length ? spec.skills : DEFAULT_SKILLS;
  const includeEarlyCareer = spec.includeEarlyCareer !== false;
  const includeCritable = spec.includeCritable !== false;
  const includeFreelance = spec.includeFreelance !== false;
  const skillsHeading = spec.skillsHeading || (operations ? "Skills" : "Technical skills");
  const children = [
    ...resumeHeaderFull(tagline),
    sectionHeading("Summary"),
    body(spec.summary || DEFAULT_SUMMARY),
    sectionHeading(skillsHeading),
    ...skills.map((line) => body(line)),
  ];

  if (operations) {
    if (includeEarlyCareer) children.push(...earlyCareerBlock());
    children.push(sectionHeading("Experience"));
    children.push(...roleBlock(RDI, spec.rdiBullets || RDI.bullets));
    children.push(...roleBlock(LAMBDA, spec.lambdaBullets || LAMBDA.bullets));
    if (includeCritable) {
      children.push(...roleBlock(CRITABLE, spec.critableBullets || CRITABLE.bullets));
    }
    if (includeFreelance) {
      children.push(...roleBlock(FREELANCE, spec.freelanceBullets || FREELANCE.bullets));
    }
  } else {
    children.push(sectionHeading("Experience"));
    if (includeCritable) {
      children.push(...roleBlock(CRITABLE, spec.critableBullets || CRITABLE.bullets));
    }
    children.push(...roleBlock(RDI, spec.rdiBullets || RDI.bullets));
    if (includeFreelance) {
      children.push(...roleBlock(FREELANCE, spec.freelanceBullets || FREELANCE.bullets));
    }
    children.push(...roleBlock(LAMBDA, spec.lambdaBullets || LAMBDA.bullets));
    if (includeEarlyCareer) children.push(...earlyCareerBlock());
  }

  children.push(sectionHeading("Education"));
  for (const line of EDUCATION) children.push(bullet(line));

  children.push(sectionHeading("Certifications"));
  for (const line of CERTIFICATIONS) children.push(bullet(line));

  return resumeDoc(children);
}

function buildCoverLetter(spec) {
  const locationLine = (spec.cover && spec.cover.locationLine) || CONTACT.city;
  const toLine =
    (spec.cover && spec.cover.toLine) || coverToLine(spec.company, spec.cover && spec.cover.place);
  const paragraphs = spec.cover.paragraphs;

  return coverLetterDoc([
    ...coverLetterHeader(locationLine),
    body(toLine, { bold: true, after: 200 }),
    ...paragraphs.map((p) => body(p)),
    ...coverLetterClosing(),
  ]);
}

async function generateOne(specPath) {
  const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
  validateSpec(spec, specPath);

  const slug = spec.slug || path.basename(specPath, ".json");
  const resumeFile = spec.resumeFile || `Nick_Myers_Resume_${slug}.docx`;
  const coverFile = spec.coverFile || `Nick_Myers_Cover_Letter_${slug}.docx`;

  fs.mkdirSync(COVER_LETTERS_DIR, { recursive: true });

  const resumePath = path.join(RESUMES_DIR, resumeFile);
  const coverPath = path.join(COVER_LETTERS_DIR, coverFile);

  fs.writeFileSync(resumePath, await Packer.toBuffer(buildResume(spec)));
  fs.writeFileSync(coverPath, await Packer.toBuffer(buildCoverLetter(spec)));

  return { resumePath, coverPath, company: spec.company, role: spec.role };
}

function listSpecFiles() {
  if (!fs.existsSync(APPLICATIONS_DIR)) return [];
  return fs
    .readdirSync(APPLICATIONS_DIR)
    .filter((f) => f.endsWith(".json") && !f.startsWith("_"))
    .map((f) => path.join(APPLICATIONS_DIR, f));
}

async function main() {
  const args = process.argv.slice(2);
  const files = args.includes("--all")
    ? listSpecFiles()
    : args.filter((a) => a !== "--all");

  if (!files.length) {
    console.error(
      "Usage: node resumes/generate_from_spec.js <spec.json> [...]\n" +
        "       node resumes/generate_from_spec.js --all"
    );
    process.exit(1);
  }

  for (const file of files) {
    const result = await generateOne(file);
    console.log(`Wrote ${result.resumePath}`);
    console.log(`Wrote ${result.coverPath}`);
  }
}

if (require.main === module) {
  main().catch((err) => {
    console.error(err);
    process.exit(1);
  });
}

module.exports = { generateOne, buildResume, buildCoverLetter };
