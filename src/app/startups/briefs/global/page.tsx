import type { Metadata } from "next";
import DocPage from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "Global brief — JAPAC startup AI book, Stage A (internal)" };

export default function Page() {
  return <DocPage file="briefs/global.md" kicker="Phase 2 · Global brief" tocLevel={2} />;
}
