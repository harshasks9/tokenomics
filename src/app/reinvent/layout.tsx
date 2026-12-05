import type { Metadata, Viewport } from "next";
import "./reinvent.css";

export const metadata: Metadata = {
  title: "AWS re:Invent 2026: competitive study (internal and confidential)",
  description: "Competitive intelligence, structural analysis and the Google Cloud AI response to AWS re:Invent 2026. Internal and confidential draft.",
  robots: { index: false, follow: false, nocache: true, googleBot: { index: false, follow: false } },
};

export const viewport: Viewport = { themeColor: "#ffffff", colorScheme: "light" };

export default function ReinventLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <div className="ri-root">
      <div className="ri-conf" role="note">
        <div className="ri-wrap">
          <strong>Internal and confidential</strong>
          <span>Draft for leadership discussion · Do not forward · Independent analysis from public sources; Google-internal data appears only as [INPUT] placeholders</span>
        </div>
      </div>
      {children}
      <footer className="ri-foot">
        <div className="ri-wrap">
          Internal and confidential. As of 5 Dec 2026. Every material claim carries an evidence label (FACT, AWS-CLAIM, GOOGLE-CLAIM, OTHER-CLAIM, INDEPENDENT, ESTIMATE, HYPOTHESIS) and a dated source. Vendor statements are claims, not facts, until independently verified.
        </div>
      </footer>
    </div>
  );
}
