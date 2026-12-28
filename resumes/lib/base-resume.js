/**
 * Canonical resume content from resumes/_Nick_Myers_Resume_Base.pdf.
 * Tailor emphasis in application specs; do not invent employers, dates, or metrics.
 */
const CONTACT = {
  name: "Nick Myers",
  city: "Camas, WA",
  location: "Camas, WA · Open to Remote | Hybrid | On-site",
  email: "korefucius00@gmail.com",
  phone: "360-831-3070",
  linkedin: "https://www.linkedin.com/in/nmyersdev/",
  defaultTagline: "Full-Stack Software Engineer",
};

const DEFAULT_SUMMARY =
  "Full-stack software engineer with five years at Resource Data delivering production web applications, APIs, and data integrations for public-sector and commercial clients. Owns features end-to-end from requirements through deployment across React, Angular, Node.js, TypeScript, and .NET. Mentored 2 new developers and currently builds a full-stack Next.js and Supabase product at Critable.";

const DEFAULT_SKILLS = [
  "Languages & Frameworks: JavaScript, TypeScript, C#, HTML/CSS, React, Next.js, Redux, Angular, Node.js, .NET (6, 8, 10) / .NET Core (MVC), jQuery, Bootstrap, SASS/LESS, Vite",
  "Additional Experience: Python, Java (Spring Boot)",
  "Data & APIs: SQL Server, GraphQL, REST APIs, JSON, Postman, Boomi, ETL, data modeling & migrations, Postgres, Supabase, MySQL, Node Express",
  "Tools & Practices: Git/GitHub/Bitbucket/GitKraken, Visual Studio | VS Code, Cursor, Agile/Scrum, Storybook, Figma, Jest, Firebase, Google Cloud Platform (GCP), dotCMS, Esri Maps JS, Docker, GitHub Copilot, Agentic Development",
];

const CRITABLE = {
  company: "Critable, LLC",
  title: "Full Stack Developer",
  meta: "May 2026 – Present · Virtual tabletop platform",
  bullets: [
    "Developing a virtual tabletop platform (alpha) with ~20 active test users and ongoing feedback cycles",
    "Architected and developed a full-stack Next.js and Supabase system with ADLC",
    "Implementing core gameplay features and scalable backend services in Next.js and Supabase, iterating based on user feedback",
    "Owned product direction, technical architecture, and deployment end-to-end",
  ],
};

const RDI = {
  company: "Resource Data, Inc.",
  title: "Software Engineer",
  meta: "May 2021 – May 2026",
  bullets: [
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
};

const FREELANCE = {
  company: "Freelance / Independent Full-Stack Developer",
  title: "SaaS platform",
  meta: "2021 – 2023",
  bullets: [
    "Built a SaaS-style application from wireframes to a functional product using React and Redux",
    "Designed and implemented backend services using Firebase and Google Cloud Platform (GCP)",
    "Developed scalable data models and real-time features leveraging Firebase services",
    "Translated product requirements into technical architecture, owning the system end-to-end",
  ],
};

const LAMBDA = {
  company: "Lambda School | Bloomtech Institute of Technology",
  title: "Team Lead",
  meta: "2020 – 2021",
  bullets: [
    "Mentored ~10 students through weekly 1:1 sessions, code reviews, and daily standups",
    "Improved student outcomes through structured feedback and technical guidance",
  ],
};

const EARLY_CAREER = [
  "Cable Technician — Spectra Broadband · 2019 – 2020",
  "Customer Support — Xerox (Verizon) · 2016",
  "Technical Support Specialist — Stream Global Services (HP Devices and Xbox) · 2009 – 2011",
  "Assistant Manager — Burger King · 2005 – 2007 — Awarded for operational excellence; speed of service and improving operations across 4 stores",
];

const EDUCATION = [
  "Full-Stack Web Development & Technical Interviewing — Bloomtech Institute of Technology (Lambda School)",
];

const CERTIFICATIONS = [
  "Boomi Associate MDH | Boomi Associate Developer | Boomi Professional Developer",
];

module.exports = {
  CONTACT,
  DEFAULT_SUMMARY,
  DEFAULT_SKILLS,
  CRITABLE,
  RDI,
  FREELANCE,
  LAMBDA,
  EARLY_CAREER,
  EDUCATION,
  CERTIFICATIONS,
};
