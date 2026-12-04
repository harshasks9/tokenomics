import type { Metadata } from "next";
import DocPage from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "Feasibility memo — JAPAC startup AI book, Stage A (internal)" };

export default function Page() {
  return <DocPage file="feasibility-memo.md" kicker="Stage A gate · Feasibility memo" tocLevel={2} />;
}
