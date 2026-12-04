import type { Metadata } from "next";
import DocPage from "@/components/japac-startups/DocPage";

export const metadata: Metadata = { title: "GCR brief — JAPAC startup AI book, Stage A (internal)" };

export default function Page() {
  return <DocPage file="briefs/gcr.md" kicker="Phase 2 · Market brief (with/without layer)" tocLevel={3} />;
}
