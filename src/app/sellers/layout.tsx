import type { Metadata, Viewport } from "next";
import "./sellers.css";

export const metadata: Metadata = {
  title: "Seller guide: Microsoft and AWS, Level 100 to 500 (internal and confidential)",
  description: "What sellers need to know about Microsoft Ignite 2026 and AWS re:Invent 2026, organized by level, priority and impact. Internal and confidential.",
  robots: { index: false, follow: false, nocache: true, googleBot: { index: false, follow: false } },
};

export const viewport: Viewport = { themeColor: "#ffffff", colorScheme: "light" };

export default function SellersLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <div className="sg-root">
      <div className="sg-conf" role="note">
        <div className="sg-wrap">
          <strong>Internal and confidential</strong>
          <span>For Google sellers · Do not forward to customers · Only sections marked Customer-safe may be adapted for customers</span>
        </div>
      </div>
      {children}
      <footer className="sg-foot">
        <div className="sg-wrap">
          Internal and confidential. As of 6 Dec 2026, from public sources. Simplified from the Microsoft Ignite 2026 and AWS re:Invent 2026 competitive studies, where every claim carries an evidence label and a dated source. Competitor and Google statements are claims until independently verified. Prices are list prices; check them on the day.
        </div>
      </footer>
    </div>
  );
}
