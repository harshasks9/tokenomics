import type { Metadata, Viewport } from "next";
import "./ignite.css";

export const metadata: Metadata = {
  title: "Microsoft Ignite 2026: competitive study (internal and confidential)",
  description: "Competitive intelligence, structural analysis and the Google Cloud AI response to Microsoft Ignite 2026. Internal and confidential draft.",
  robots: { index: false, follow: false, nocache: true, googleBot: { index: false, follow: false } },
};

export const viewport: Viewport = { themeColor: "#ffffff", colorScheme: "light" };

export default function IgniteLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <div className="ig-root">
      <div className="ig-conf" role="note">
        <div className="ig-wrap">
          <strong>Internal and confidential</strong>
          <span>Draft for leadership discussion · Do not forward · Independent analysis from public sources; Google-internal data appears only as [INPUT] placeholders</span>
        </div>
      </div>
      {children}
      <footer className="ig-foot">
        <div className="ig-wrap">
          Internal and confidential. As of 5 Dec 2026. Every material claim carries an evidence label (FACT, MSFT-CLAIM, GOOGLE-CLAIM, OTHER-CLAIM, INDEPENDENT, ESTIMATE, HYPOTHESIS) and a dated source. Vendor statements are claims, not facts, until independently verified.
        </div>
      </footer>
    </div>
  );
}
