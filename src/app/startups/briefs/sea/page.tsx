import type { Metadata } from "next";
import DocPage from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "Southeast Asia brief — JAPAC startup AI book, Stage A (internal)" };

export default function Page() {
  return <DocPage file="briefs/sea.md" kicker="Phase 2 · Market brief" tocLevel={2} />;
}
