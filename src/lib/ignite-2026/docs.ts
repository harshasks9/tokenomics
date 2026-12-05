import fs from "node:fs";
import path from "node:path";

export type StudyDoc = {
  slug: string;
  file: string;
  group: "start" | "deliverable" | "supporting";
  kicker: string;
  title: string;
  blurb: string;
  tocLevel: number;
};

/** The study's documents, in reading order. Files live in src/lib/ignite-2026/deliverables/. */
export const DOCS: StudyDoc[] = [
  { slug: "executive-readout", file: "01-executive-readout.md", group: "start", kicker: "Deliverable 1", title: "Executive readout", blurb: "Two pages: what leadership needs to internalize from Microsoft Ignite 2026.", tocLevel: 2 },
  { slug: "adversarial-review", file: "14-adversarial-review.md", group: "start", kicker: "Review and answers", title: "Adversarial review and six direct answers", blurb: "The analysis attacked from four seats (Microsoft CEO, Microsoft principal engineer, enterprise CIO, investor), the corrections made, and six direct answers.", tocLevel: 2 },
  { slug: "announcements", file: "02-announcement-inventory.md", group: "deliverable", kicker: "Deliverable 2", title: "Announcement inventory", blurb: "Every material Ignite 2026 announcement, its real status and its competitive relevance.", tocLevel: 2 },
  { slug: "capability-matrix", file: "03-capability-matrix.md", group: "deliverable", kicker: "Deliverable 3", title: "Capability matrix", blurb: "Microsoft vs Google across twelve layers of the AI stack, shipped against shipped.", tocLevel: 2 },
  { slug: "promise-delivery", file: "04-promise-delivery-ledger.md", group: "deliverable", kicker: "Deliverable 4", title: "Promise-to-delivery ledger", blurb: "What Microsoft promised from 2020 to 2026 and what shipped, with a symmetric audit of Google.", tocLevel: 2 },
  { slug: "path-dependency", file: "05-path-dependency.md", group: "deliverable", kicker: "Deliverable 5", title: "Path dependency", blurb: "Hypotheses A–H tested: where history helps or constrains each company in the AI era.", tocLevel: 2 },
  { slug: "gap-register", file: "06-gap-register.md", group: "deliverable", kicker: "Deliverable 6", title: "Google gap register", blurb: "Product, commercial and GTM gaps, with severity, evidence and the response for each.", tocLevel: 2 },
  { slug: "rebuttal-playbook", file: "07-rebuttal-playbook.md", group: "deliverable", kicker: "Deliverable 7", title: "Rebuttal playbook", blurb: "Microsoft's strongest claims, what is true, what is missing, and the proof Google needs. Internal and customer-facing versions.", tocLevel: 2 },
  { slug: "asymmetric-bets", file: "08-asymmetric-bets.md", group: "deliverable", kicker: "Deliverable 8", title: "Asymmetric bets", blurb: "Where Google can change the basis of competition rather than match Microsoft feature by feature.", tocLevel: 2 },
  { slug: "action-plan", file: "09-action-plan.md", group: "deliverable", kicker: "Deliverable 9", title: "30/60/90-day action plan", blurb: "P0, P1, P2 and deliberate concessions, with accountable functions and milestones.", tocLevel: 2 },
  { slug: "appendix", file: "10-research-appendix.md", group: "deliverable", kicker: "Deliverable 10", title: "Research appendix", blurb: "Sources, method, assumptions and unresolved questions.", tocLevel: 2 },
  { slug: "msft-strategy", file: "11-msft-strategy.md", group: "supporting", kicker: "Supporting analysis", title: "Microsoft strategy, reverse-engineered", blurb: "What Microsoft is trying to become, its economic architecture, and its ranked strategic bets.", tocLevel: 2 },
  { slug: "workloads", file: "12-workload-architectures.md", group: "supporting", kicker: "Supporting analysis", title: "Eight workloads", blurb: "Microsoft and Google reference architectures with cost per successful outcome, time to production and lock-in.", tocLevel: 2 },
  { slug: "customers-japac", file: "13-customer-consequences.md", group: "supporting", kicker: "Supporting analysis", title: "Customers and JAPAC", blurb: "Consequences by segment and buyer, and a market-by-market view of Japan, India, Korea, ASEAN, ANZ and GCR.", tocLevel: 2 },
];

export const XLSX_HREF = "/ignite-2026/workload-cost-models.xlsx";

const DIR = path.join(process.cwd(), "src", "lib", "ignite-2026", "deliverables");

export function docExists(d: StudyDoc): boolean {
  return fs.existsSync(path.join(DIR, d.file));
}

export function readDoc(file: string): string {
  return fs.readFileSync(path.join(DIR, file), "utf8");
}

/** Documents whose files exist, so the site builds while drafts are still landing. */
export function availableDocs(): StudyDoc[] {
  return DOCS.filter(docExists);
}

/** Splits a document into its H1 title and body. */
export function splitTitle(source: string, fallback: string): { title: string; body: string } {
  const h1 = /^# (.*)\n/.exec(source);
  return h1 ? { title: h1[1].trim(), body: source.slice(h1[0].length) } : { title: fallback, body: source };
}
