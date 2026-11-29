import type { Metadata, Viewport } from "next";
import "./pe.css";

export const metadata: Metadata = {
  title: "JAPAC PE Intelligence — who owns what, and where a repeatable AI motion exists",
  description:
    "A cited map of the largest private-equity firms in Asia-Pacific and Japan, their active portfolio companies, a micro-vertical taxonomy built from those holdings, the PE firm × micro-vertical matrix, and a transparent AI workload model.",
  openGraph: {
    title: "JAPAC PE Intelligence & Portfolio Mapping",
    description: "PE firm × micro-vertical matrix, cited holdings and AI workload sizing for JAPAC private equity.",
    siteName: "aitokenomics",
    type: "article",
  },
  robots: { index: false, follow: false },
};

export const viewport: Viewport = { themeColor: "#f6f7f9" };

export default function PeLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <div className="pe-root">{children}</div>;
}
