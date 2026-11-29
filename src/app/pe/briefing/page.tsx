import type { Metadata } from "next";
import DocPage from "@/components/pe/DocPage";

export const metadata: Metadata = { title: "Executive briefing — JAPAC PE Intelligence", robots: { index: false, follow: false } };

export default function BriefingPage() {
  return <DocPage file="executive-briefing.md" kicker="Executive synthesis" title="JAPAC private equity: where a PE-led AI motion is real, and where it is not" />;
}
