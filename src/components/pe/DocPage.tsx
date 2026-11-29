import fs from "node:fs";
import path from "node:path";
import { headings, Markdown } from "@/lib/pe/markdown";
import TopBar from "./TopBar";

/** Server component: renders one of the study's Markdown documents from public/pe/. */
export default function DocPage({ file, title, kicker, after }: { file: string; title: string; kicker: string; after?: React.ReactNode }) {
  const source = fs.readFileSync(path.join(process.cwd(), "public", "pe", file), "utf8");
  const body = source.replace(/^# .*\n/, "");
  const hs = headings(body, 2);
  return (
    <>
      <TopBar />
      <header className="pe-hero">
        <div className="pe-wrap">
          <div className="pe-eyebrow">{kicker}</div>
          <h1 className="pe-title">{title}</h1>
          <p><a className="pe-btn" href={`/pe/${file}`} download>Download .md</a></p>
        </div>
      </header>
      <div className="pe-wrap">
        <div className="pe-doclayout">
          <nav className="pe-toc" aria-label="Contents">{hs.map((h) => <a key={h.id} href={`#${h.id}`}>{h.text}</a>)}</nav>
          <div>
            <Markdown source={body} className="pe-doc" />
            {after}
          </div>
        </div>
      </div>
    </>
  );
}
