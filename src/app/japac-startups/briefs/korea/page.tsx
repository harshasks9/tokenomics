import type { Metadata } from "next";
import DocPage from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "Korea brief — JAPAC startup AI book, Stage A (internal)" };

export default function Page() {
  return <DocPage file="briefs/korea.md" kicker="Phase 2 · Market brief" tocLevel={2} />;
}
