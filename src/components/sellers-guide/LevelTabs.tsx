"use client";

import { useEffect, useState, type ReactNode } from "react";

export type TabSpec = { id: string; label: string; title: string; panel: ReactNode };

/**
 * Tabs for the seller guide. Every panel is rendered on the server, so the page reads and
 * prints in full without JavaScript; the client only hides inactive panels and keeps the
 * selected level in the URL hash (#l100 to #l500), so a link can open a given level.
 */
export default function LevelTabs({ tabs }: { tabs: TabSpec[] }) {
  const [active, setActive] = useState<string | null>(null);

  useEffect(() => {
    // A hash is either a level (#l300) or a heading inside a level's panel; open that level.
    const fromHash = () => {
      const h = decodeURIComponent(window.location.hash.replace("#", ""));
      if (tabs.some((t) => t.id === h)) { setActive(h); return; }
      const panel = h ? document.getElementById(h)?.closest(".sg-panel") : null;
      const owner = panel?.id.replace(/^panel-/, "");
      setActive((cur) => (owner && tabs.some((t) => t.id === owner) ? owner : cur ?? tabs[0].id));
    };
    fromHash();
    window.addEventListener("hashchange", fromHash);
    return () => window.removeEventListener("hashchange", fromHash);
  }, [tabs]);

  const select = (id: string) => {
    setActive(id);
    history.replaceState(null, "", `#${id}`);
  };

  return (
    <div className={active ? "sg-tabs js" : "sg-tabs"}>
      <div className="sg-tablist" role="tablist" aria-label="Seller levels">
        {tabs.map((t) => (
          <button
            key={t.id}
            type="button"
            role="tab"
            id={`tab-${t.id}`}
            aria-controls={`panel-${t.id}`}
            aria-selected={active === t.id}
            className={active === t.id ? "on" : undefined}
            onClick={() => select(t.id)}
          >
            <span className="lv">{t.label}</span>
            <span className="tt">{t.title}</span>
          </button>
        ))}
      </div>
      {tabs.map((t) => (
        <section
          key={t.id}
          id={`panel-${t.id}`}
          role="tabpanel"
          aria-labelledby={`tab-${t.id}`}
          className="sg-panel"
          hidden={active !== null && active !== t.id}
        >
          {t.panel}
        </section>
      ))}
    </div>
  );
}
