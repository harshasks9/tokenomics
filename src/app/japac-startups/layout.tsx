import type { Metadata, Viewport } from "next";
import "./jsa.css";

export const metadata: Metadata = {
  title: "JAPAC startup AI book — Stage A (internal and confidential)",
  description: "Stage A review draft: can the JAPAC (ex-Japan) startup AI consumption book reach a $2B run rate? Internal and confidential.",
  robots: { index: false, follow: false, nocache: true, googleBot: { index: false, follow: false } },
};

export const viewport: Viewport = { themeColor: "#ffffff", colorScheme: "light" };

export default function JapacStartupsLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <div className="jsa-root">
      <div className="jsa-conf" role="note">
        <div className="jsa-wrap">
          <strong>Internal and confidential</strong>
          <span>Stage A draft for review · Do not forward · Independent analysis from public sources; Google-internal figures are [INPUT] placeholders</span>
        </div>
      </div>
      {children}
      <footer className="jsa-foot">
        <div className="jsa-wrap">
          Internal and confidential. Stage A of 4, as of 4 Dec 2026. Every figure carries an evidence label (FACT, ESTIMATE, HYPOTHESIS, ASSUMPTION) and a confidence level (H, M, L). Company lists are leads, not facts.
        </div>
      </footer>
    </div>
  );
}
