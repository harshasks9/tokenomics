import fs from "node:fs";
import path from "node:path";

export type Level = {
  id: string;
  file: string;
  label: string;
  title: string;
  audience: string;
  time: string;
  goal: string;
};

/** The guide's five levels, in reading order. Content lives in src/lib/sellers-guide/content/. */
export const LEVELS: Level[] = [
  {
    id: "l100",
    file: "l100.md",
    label: "Level 100",
    title: "The two-minute brief",
    audience: "Every seller",
    time: "2 minutes",
    goal: "Say the right thing in a first meeting, and nothing that backfires.",
  },
  {
    id: "l200",
    file: "l200.md",
    label: "Level 200",
    title: "Where we win, and how to qualify",
    audience: "Account executives and customer engineers",
    time: "10 minutes",
    goal: "Pick the right play for the account, qualify fast and handle the top objections.",
  },
  {
    id: "l300",
    file: "l300.md",
    label: "Level 300",
    title: "Proof cards",
    audience: "Specialists and solution engineers",
    time: "20 minutes",
    goal: "Run a fair evaluation with public proof, and know which claims to leave alone.",
  },
  {
    id: "l400",
    file: "l400.md",
    label: "Level 400",
    title: "Cost ratios and contract terms",
    audience: "Architects, pricing and deal desk",
    time: "30 minutes",
    goal: "Know where Google wins at list price, what discount erases it, and which terms to check.",
  },
  {
    id: "l500",
    file: "l500.md",
    label: "Level 500",
    title: "Strategy and what Google must fix",
    audience: "Sales leaders and strategists",
    time: "30 minutes",
    goal: "Understand the scoreboard, the bets, the fixes and what would change the picture.",
  },
];

const DIR = path.join(process.cwd(), "src", "lib", "sellers-guide", "content");

export function readLevel(l: Level): string {
  return fs.readFileSync(path.join(DIR, l.file), "utf8");
}
