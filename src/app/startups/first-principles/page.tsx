import type { Metadata } from "next";
import DocPage from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "First principles — JAPAC startup AI book, Stage A (internal)" };

export default function Page() {
  return <DocPage file="first-principles.md" kicker="Phase 1 · First principles and Q1–Q12" tocLevel={3} />;
}
