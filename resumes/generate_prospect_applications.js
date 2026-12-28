/**
 * Generate tailored resumes and cover letters for unemployment/prospects.md roles.
 * Run from repo root: node resumes/generate_prospect_applications.js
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
  resumeDoc,
  resumeHeader,
  roleHeader,
  RDI,
  OTHER_ROLES,
  sectionHeading,
} = require("./lib/docx-helpers");

const RESUMES_DIR = __dirname;
const COVER_LETTERS_DIR = path.join(RESUMES_DIR, "..", "cover_letters");

const APPLICATIONS = [
  {
    slug: "Anza",
    resumeFile: "Nick_Myers_Resume_Anza.docx",
    coverFile: "Nick_Myers_Cover_Letter_Anza.docx",
    buildResume() {
      return resumeDoc([
        ...resumeHeader(
          "Senior Software Engineer · React, TypeScript, Node.js, SQL · Camas, WA"
        ),
        body(
          "Full-stack engineer who owns features from requirements through production—React/TypeScript front ends, Node.js and .NET APIs, and SQL-backed data models. " +
            "Five years delivering comparison-heavy web apps, complex forms, and integration workflows for public-sector and commercial clients at Resource Data. " +
            "Pragmatic about trade-offs, strong on relational modeling and API design, and comfortable shipping in fast-moving product environments."
        ),
        sectionHeading("Technical skills"),
        body(
          "Languages & front end: TypeScript, JavaScript, React, Redux, HTML/CSS, Storybook, Figma, Vite, responsive UI."
        ),
        body(
          "Back end & data: Node.js, .NET / .NET Core (MVC), REST, GraphQL, SQL Server, PostgreSQL-oriented modeling, migrations."
        ),
        body(
          "Practices: Git/GitHub, Jest, Agile/Scrum, Postman/API testing, CI-friendly delivery, cloud-ready architecture (GCP/AWS exposure via consulting)."
        ),
        sectionHeading("Experience"),
        ...roleHeader(RDI.company, RDI.title, RDI.meta),
        bullet(
          "Owned full-stack features for data-dense web applications—React/TypeScript UI, REST/GraphQL APIs, and SQL Server schemas—translating ambiguous stakeholder requirements into shippable, maintainable software."
        ),
        bullet(
          "Built configurable ordering and quoting flows (IdeaRoom / American Steel) with Storybook-documented components—reducing manual sales friction through clearer product configuration and PDF outputs."
        ),
        bullet(
          "Delivered public-sector portals (Washington DNR burn permitting; WSAC Career Launch) with complex forms, tables, and map-driven workflows where accuracy and auditability mattered."
        ),
        bullet(
          "Led integration and migration programs (Epic Charter School; Bel/Cinch e-commerce)—Node.js/TypeScript automations, .NET services, and performance tuning for concurrent, user-impacting workloads."
        ),
        bullet(
          "Partnered with product owners through demos and production support; mentored developers on debugging, code review, and pragmatic delivery."
        ),
        ...OTHER_ROLES.freelance,
        ...OTHER_ROLES.lambda,
        ...OTHER_ROLES.education,
      ]);
    },
    buildCoverLetter() {
      return coverLetterDoc([
        ...coverLetterHeader("Camas, WA"),
        body("Hiring Team @ Anza Renewables", { bold: true, after: 200 }),
        body(
          "I'm excited for the opportunity to work at Anza and contribute to the Node.js and React platform. I live in Camas, WA. I'd be building software that helps solar and storage buyers compare products, pricing, and risk."
        ),
        body(
          "At Resource Data I spent five years on full-stack delivery across React/TypeScript front ends and Node.js and .NET APIs backed by SQL Server. I built configurable ordering experiences, and I improved forms, tables, and workflows for Washington DNR and WSAC Career Launch. I used Figma on one project there, and I've written a lot of React unit tests with Jest and Vite. Critable is a personal passion project I started an LLC from. It has no current income. I'm building it with Next.js and Supabase. I use Cursor, GitHub Copilot, and coding agents every day, and I still read the diff before it ships."
        ),
        body(
          "I'm authorized to work in the United States without sponsorship, and I'm based in Camas, WA."
        ),
        body(
          "Thank you for reading. I'm excited to contribute to Anza and help buyers compare solar and storage products."
        ),
        ...coverLetterClosing(),
      ]);
    },
  },
  {
    slug: "Mercury_FullStack",
    resumeFile: "Nick_Myers_Resume_Mercury_FullStack.docx",
    coverFile: "Nick_Myers_Cover_Letter_Mercury_FullStack.docx",
    buildResume() {
      return resumeDoc([
        ...resumeHeader(
          "Senior Full-Stack Engineer · React, TypeScript, Redux · Camas, WA · Remote"
        ),
        body(
          "Product-minded full-stack engineer who ships lovable, dependable web experiences in React and TypeScript and collaborates deeply on APIs and data. " +
            "Five years building customer-facing software for startups’ end customers (education, manufacturing, public sector) at Resource Data—translating requirements into maintainable UI, partnering with design and stakeholders, and supporting production when users depend on the system. " +
            "Seeking a remote fintech team where ownership, craft, and customer impact matter."
        ),
        sectionHeading("Technical skills"),
        body(
          "Frontend: TypeScript, JavaScript, React, Redux, Redux-Saga, HTML/CSS, Storybook, Figma, Vite, Jest, accessible forms and dense data UI."
        ),
        body(
          "Backend & APIs: Node.js, .NET / .NET Core (MVC), REST, GraphQL, JSON; comfortable collaborating on service design and performance."
        ),
        body(
          "Delivery: Git/GitHub, Agile/Scrum, Postman testing, AI-assisted development for refactors and tests; eager to deepen Haskell in a product context."
        ),
        sectionHeading("Experience"),
        ...roleHeader(RDI.company, RDI.title, RDI.meta),
        bullet(
          "Shipped React/TypeScript product UI for manufacturing sales (IdeaRoom)—configurable ordering, custom PDFs, and Storybook-backed components that made complex purchases feel straightforward."
        ),
        bullet(
          "Built public-sector and education web apps (Washington DNR; WSAC Career Launch)—forms, tables, and map workflows where clarity and reliability built user trust."
        ),
        bullet(
          "Partnered on GraphQL/.NET integrations (Bel/Cinch) with structured API testing—catching defects early and improving release confidence for customer-facing flows."
        ),
        bullet(
          "Owned Node.js/TypeScript automations and .NET/SQL features for Epic Charter School migrations—balancing speed with maintainability under real user load."
        ),
        bullet(
          "Mentored developers on React patterns and debugging; strong async written communication with distributed clients and engineers."
        ),
        ...OTHER_ROLES.freelance,
        ...OTHER_ROLES.lambda,
        ...OTHER_ROLES.education,
      ]);
    },
    buildCoverLetter() {
      return coverLetterDoc([
        ...coverLetterHeader("Camas, WA · Remote (US)"),
        body("Hiring Team @ Mercury — Remote", { bold: true, after: 200 }),
        body(
          "I'm excited for the opportunity to work at Mercury and contribute to the full-stack product. I live in Camas, WA, and remote work is a fit. I'd be building banking software founders actually use."
        ),
        body(
          "At Resource Data I spent five years on user-facing React and TypeScript. I built dense forms, configurable workflows, and data views, and I worked across Node.js and .NET APIs, SQL-backed data, and GraphQL. I used Figma on one project there, and I've written a lot of React unit tests with Jest and Vite. Critable is a personal passion project I started an LLC from. It has no current income. I'm building it with Next.js and Supabase. I use Cursor, GitHub Copilot, and coding agents every day, and I still read the diff before it ships. I haven't shipped Haskell in production; I'd learn it."
        ),
        body(
          "I'm authorized to work in the United States without sponsorship, and I'm set up for remote work."
        ),
        body(
          "Thank you for reading. I'm excited to contribute to Mercury and help ship banking that still feels good to use."
        ),
        ...coverLetterClosing(),
      ]);
    },
  },
  {
    slug: "Mercury_DesignSystems",
    resumeFile: "Nick_Myers_Resume_Mercury_DesignSystems.docx",
    coverFile: "Nick_Myers_Cover_Letter_Mercury_DesignSystems.docx",
    buildResume() {
      return resumeDoc([
        ...resumeHeader(
          "Senior Frontend Engineer · React, TypeScript, Design Systems · Camas, WA · Remote"
        ),
        body(
          "Frontend engineer focused on reusable systems, component libraries, and polished product UI in React and TypeScript. " +
            "Five years building Storybook-documented components, configurable ordering flows, and accessible forms for enterprise and public-sector users at Resource Data. " +
            "Strong collaboration with design and product; cares about tokens, consistency, performance, and the leverage a good design system gives every team."
        ),
        sectionHeading("Technical skills"),
        body(
          "Frontend: TypeScript, JavaScript, React, Redux, HTML/CSS, Storybook, Figma, Vite, component libraries, responsive UI, accessibility-minded forms."
        ),
        body(
          "Systems: reusable patterns, design tokens, Jest unit tests, CI-friendly UI testing, Git/GitHub, code review culture."
        ),
        body(
          "Collaboration: partnering with UX on new patterns, documenting components, mentoring on frontend craft; familiar with .NET/Node APIs for integration work."
        ),
        sectionHeading("Experience"),
        ...roleHeader(RDI.company, RDI.title, RDI.meta),
        bullet(
          "Built and documented reusable React components with Storybook for IdeaRoom/American Steel—configurable manufacturing sales UI where consistency reduced rework across order flows."
        ),
        bullet(
          "Improved complex public-sector forms and data views (Washington DNR; WSAC Career Launch)—translating requirements into maintainable UI patterns non-technical users could trust."
        ),
        bullet(
          "Established frontend conventions across consulting engagements—state management with Redux, predictable component structure, and attention to visual and interaction detail."
        ),
        bullet(
          "Partnered with designers and product owners on demos, iteration, and production fixes; mentored developers on React debugging and component design."
        ),
        bullet(
          "Supported API-integrated UI (GraphQL/.NET, REST) with Postman-driven testing—ensuring frontend contracts stayed reliable as backends evolved."
        ),
        ...OTHER_ROLES.freelance,
        ...OTHER_ROLES.lambda,
        ...OTHER_ROLES.education,
      ]);
    },
    buildCoverLetter() {
      return coverLetterDoc([
        ...coverLetterHeader("Camas, WA · Remote (US)"),
        body("Hiring Team @ Mercury — Remote", { bold: true, after: 200 }),
        body(
          "I'm excited for the opportunity to work at Mercury and contribute to the design system. I live in Camas, WA, and remote work is a fit. I'd be building reusable React components and the pattern library product teams ship from."
        ),
        body(
          "At Resource Data I spent five years building Storybook-backed components for configurable manufacturing ordering and React/TypeScript UI for public-sector and education projects. I used Figma on one project there, and I've written a lot of React unit tests with Jest and Vite. Critable is a personal passion project I started an LLC from. It has no current income. I'm building it with Next.js and Supabase. I use Cursor, GitHub Copilot, and coding agents every day, and I still read the diff before it ships."
        ),
        body(
          "I'm authorized to work in the United States without sponsorship, and I'm based in Camas, WA."
        ),
        body(
          "Thank you for reading. I'm excited to contribute to Mercury and help build the patterns the product is woven from."
        ),
        ...coverLetterClosing(),
      ]);
    },
  },
  {
    slug: "Eclypsium",
    resumeFile: "Nick_Myers_Resume_Eclypsium.docx",
    coverFile: "Nick_Myers_Cover_Letter_Eclypsium.docx",
    buildResume() {
      return resumeDoc([
        ...resumeHeader(
          "Software Engineer (Frontend) · React, TypeScript, Node.js · Camas, WA"
        ),
        body(
          "Frontend-leaning full-stack engineer who builds secure, scalable SaaS UI in React and TypeScript and collaborates on Node.js services and APIs. " +
            "Five years shipping enterprise web applications for public-sector and commercial clients at Resource Data—complex forms, data views, production support, and disciplined testing. " +
            "Based in Camas, WA; comfortable in fast-paced, hybrid teams building software people rely on."
        ),
        sectionHeading("Technical skills"),
        body(
          "Frontend: TypeScript, JavaScript, React, Redux, HTML/CSS, Storybook, Figma, Vite, Jest, responsive UI, component-driven development."
        ),
        body(
          "Back end & quality: Node.js, .NET APIs, REST, SQL, Git/GitHub, Postman/API testing, unit and integration testing mindset."
        ),
        body(
          "Practices: Agile/Scrum, code review, AI-assisted development, production troubleshooting, cross-functional collaboration with product and design."
        ),
        sectionHeading("Experience"),
        ...roleHeader(RDI.company, RDI.title, RDI.meta),
        bullet(
          "Built and maintained React/TypeScript SaaS-style web applications for education, manufacturing, and public-sector clients—translating requirements into testable, maintainable UI."
        ),
        bullet(
          "Delivered complex forms, tables, and map-driven workflows (Washington DNR; WSAC Career Launch) where reliability and clarity mattered to non-technical users."
        ),
        bullet(
          "Strengthened API reliability with GraphQL/.NET services and Postman suites (Bel/Cinch)—surfacing defects before release and supporting secure integration patterns."
        ),
        bullet(
          "Owned Node.js/TypeScript automation and .NET/SQL features for data migrations (Epic Charter School)—comfortable debugging production issues across the stack."
        ),
        bullet(
          "Partnered with stakeholders through agile ceremonies, code review, and production support; mentored developers on frontend quality and debugging."
        ),
        ...OTHER_ROLES.freelance,
        ...OTHER_ROLES.lambda,
        ...OTHER_ROLES.education,
      ]);
    },
    buildCoverLetter() {
      return coverLetterDoc([
        ...coverLetterHeader("Camas, WA"),
        body("Hiring Team @ Eclypsium", { bold: true, after: 200 }),
        body(
          "I'm excited for the opportunity to work at Eclypsium and contribute to the frontend. I live in Camas, WA. I'd be building TypeScript, React, and Node.js product work that helps people trust devices from chip to cloud."
        ),
        body(
          "At Resource Data I spent five years on user-facing web applications in React and TypeScript. I built complex forms, dense data views, and integration-heavy features for public-sector and commercial clients. I used Figma on one project there, and I've written a lot of React unit tests with Jest and Vite. Critable is a personal passion project I started an LLC from. It has no current income. I'm building it with Next.js and Supabase. I use Cursor, GitHub Copilot, and coding agents every day, and I still read the diff before it ships."
        ),
        body(
          "I'm authorized to work in the United States without sponsorship, and I'm based in Camas, WA."
        ),
        body(
          "Thank you for reading. I'm excited to contribute to Eclypsium and help build cybersecurity products customers can rely on."
        ),
        ...coverLetterClosing(),
      ]);
    },
  },
  {
    slug: "NewRelic",
    resumeFile: "Nick_Myers_Resume_NewRelic.docx",
    coverFile: "Nick_Myers_Cover_Letter_NewRelic.docx",
    buildResume() {
      return resumeDoc([
        ...resumeHeader(
          "Software Engineer · C#, SQL, Distributed Systems · Camas, WA · Remote"
        ),
        body(
          "Software engineer with strong OOP fundamentals in C# and .NET, deep SQL experience, and a track record supporting production SaaS web applications. " +
            "Five years building APIs, data migrations, and integration-heavy systems for consulting clients—comfortable going deep on debugging, ownership, and reliable delivery. " +
            "Seeking a Camas, WA / remote role where backend craft, query/data problems, and operational excellence matter."
        ),
        sectionHeading("Technical skills"),
        body(
          "Languages: C#, TypeScript, JavaScript, SQL, Python (scripting); OOP design, data structures, algorithms."
        ),
        body(
          "Platforms: .NET / .NET Core (MVC), Node.js, REST, GraphQL, SQL Server, migrations, Postman/API testing."
        ),
        body(
          "Practices: Git/GitHub, Agile/Scrum, production support, performance troubleshooting, cross-team collaboration; interest in distributed systems and observability."
        ),
        sectionHeading("Experience"),
        ...roleHeader(RDI.company, RDI.title, RDI.meta),
        bullet(
          "Built and maintained .NET Core MVC services and SQL Server-backed features for public-sector and education clients—translating requirements into reliable, testable backend code."
        ),
        bullet(
          "Owned data migration and integration programs (Epic Charter School)—Node.js/TypeScript automations, repository patterns, and SQL performance tuning for concurrent workloads."
        ),
        bullet(
          "Strengthened API reliability for e-commerce integrations (Bel/Cinch) with GraphQL/.NET services and structured Postman regression suites."
        ),
        bullet(
          "Delivered full-stack features (React/Redux UI + .NET APIs) for Washington DNR and WSAC Career Launch—enough frontend context to collaborate across the stack."
        ),
        bullet(
          "Supported production issues with calm troubleshooting; mentored developers on debugging practices and maintainable code."
        ),
        ...OTHER_ROLES.freelance,
        ...OTHER_ROLES.lambda,
        ...OTHER_ROLES.education,
      ]);
    },
    buildCoverLetter() {
      return coverLetterDoc([
        ...coverLetterHeader("Camas, WA · Remote"),
        body("Hiring Team @ New Relic — Remote", { bold: true, after: 200 }),
        body(
          "I'm excited for the opportunity to work at New Relic and contribute to the Query Language team. I live in Camas, WA, and remote work is a fit. I'd be building backend work in C#, SQL, and APIs, and growing into the query-language stack."
        ),
        body(
          "At Resource Data I spent five years in C# and .NET Core with SQL Server. I built services, migrations, and integrations, tuned concurrent database access for Epic Charter School, and tested GraphQL/.NET APIs. Critable is a personal passion project I started an LLC from. It has no current income. I'm building it with Next.js and Supabase. I use Cursor, GitHub Copilot, and coding agents every day, and I still read the diff before it ships. My day-to-day has been .NET rather than Java; I'd learn the query-language stack."
        ),
        body(
          "I'm authorized to work in the United States without sponsorship, and I'm based in Camas, WA."
        ),
        body(
          "Thank you for reading. I'm excited to contribute to New Relic and help with NRDB and the query language stack."
        ),
        ...coverLetterClosing(),
      ]);
    },
  },
];

async function main() {
  fs.mkdirSync(COVER_LETTERS_DIR, { recursive: true });

  for (const app of APPLICATIONS) {
    const resumePath = path.join(RESUMES_DIR, app.resumeFile);
    const coverPath = path.join(COVER_LETTERS_DIR, app.coverFile);

    fs.writeFileSync(resumePath, await Packer.toBuffer(app.buildResume()));
    fs.writeFileSync(coverPath, await Packer.toBuffer(app.buildCoverLetter()));

    console.log(`Wrote ${resumePath}`);
    console.log(`Wrote ${coverPath}`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
