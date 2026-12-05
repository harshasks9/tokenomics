import Link from "next/link";
import { headings, Markdown } from "@/lib/ignite-2026/markdown";
import { readDoc, splitTitle, type StudyDoc } from "@/lib/ignite-2026/docs";

/** Server component: renders one study document from src/lib/ignite-2026/deliverables/. */
export default function DocPage({ doc, prev, next }: { doc: StudyDoc; prev?: StudyDoc; next?: StudyDoc }) {
  const { title, body } = splitTitle(readDoc(doc.file), doc.title);
  const hs = headings(body, doc.tocLevel);
  return (
    <>
      <div className="ig-top">
        <div className="ig-wrap ig-top-inner">
          <Link href="/ignite" prefetch={false}>← Study overview</Link>
          <span>{doc.kicker}</span>
        </div>
      </div>
      <header className="ig-hero ig-hero-doc">
        <div className="ig-wrap">
          <div className="ig-eyebrow">{doc.kicker}</div>
          <h1 className="ig-title ig-title-doc">{title}</h1>
        </div>
      </header>
      <div className="ig-wrap">
        <div className="ig-doclayout">
          <nav className="ig-toc" aria-label="Contents">
            {hs.map((h) => <a key={h.id} href={`#${h.id}`} className={h.level > 2 ? "l3" : undefined}>{h.text}</a>)}
          </nav>
          <div>
            <Markdown source={body} className="ig-doc" />
            <nav className="ig-pager" aria-label="More documents">
              {prev ? <Link href={`/ignite/${prev.slug}`} prefetch={false}><span>Previous</span>{prev.title}</Link> : <span />}
              {next ? <Link href={`/ignite/${next.slug}`} prefetch={false} className="nx"><span>Next</span>{next.title}</Link> : <span />}
            </nav>
          </div>
        </div>
      </div>
    </>
  );
}
