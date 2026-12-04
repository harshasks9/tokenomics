import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import { headings, Markdown } from "@/lib/japac-startups/markdown";

export const XLSX_HREF = "/japac-startups/japac-startup-ai-model.xlsx";

export function readStageA(file: string): string {
  return fs.readFileSync(path.join(process.cwd(), "src", "lib", "japac-startups", "stage-a", file), "utf8");
}

/** Server component: renders one Stage A Markdown deliverable from src/lib/japac-startups/stage-a/. */
export default function DocPage({ file, kicker, tocLevel = 2 }: { file: string; kicker: string; tocLevel?: number }) {
  const source = readStageA(file);
  const h1 = /^# (.*)\n/.exec(source);
  const title = h1 ? h1[1].trim() : file;
  const body = h1 ? source.slice(h1[0].length) : source;
  const hs = headings(body, tocLevel);
  return (
    <>
      <div className="jsa-top">
        <div className="jsa-wrap jsa-top-inner">
          <Link href="/japac-startups" prefetch={false}>← Stage A overview</Link>
          <a href={XLSX_HREF} download>Download the model (.xlsx)</a>
        </div>
      </div>
      <header className="jsa-hero">
        <div className="jsa-wrap">
          <div className="jsa-eyebrow">{kicker}</div>
          <h1 className="jsa-title">{title}</h1>
        </div>
      </header>
      <div className="jsa-wrap">
        <div className="jsa-doclayout">
          <nav className="jsa-toc" aria-label="Contents">
            {hs.map((h) => <a key={h.id} href={`#${h.id}`} className={h.level > 2 ? "l3" : undefined}>{h.text}</a>)}
          </nav>
          <Markdown source={body} className="jsa-doc" />
        </div>
      </div>
    </>
  );
}
