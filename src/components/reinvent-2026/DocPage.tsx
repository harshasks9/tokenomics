import Link from "next/link";
import { headings, Markdown } from "@/lib/reinvent-2026/markdown";
import { readDoc, splitTitle, type StudyDoc } from "@/lib/reinvent-2026/docs";

/** Server component: renders one study document from src/lib/reinvent-2026/deliverables/. */
export default function DocPage({ doc, prev, next }: { doc: StudyDoc; prev?: StudyDoc; next?: StudyDoc }) {
  const { title, body } = splitTitle(readDoc(doc.file), doc.title);
  const hs = headings(body, doc.tocLevel);
  return (
    <>
      <div className="ri-top">
        <div className="ri-wrap ri-top-inner">
          <Link href="/reinvent" prefetch={false}>← Study overview</Link>
          <span>{doc.kicker}</span>
        </div>
      </div>
      <header className="ri-hero ri-hero-doc">
        <div className="ri-wrap">
          <div className="ri-eyebrow">{doc.kicker}</div>
          <h1 className="ri-title ri-title-doc">{title}</h1>
        </div>
      </header>
      <div className="ri-wrap">
        <div className="ri-doclayout">
          <nav className="ri-toc" aria-label="Contents">
            {hs.map((h) => <a key={h.id} href={`#${h.id}`} className={h.level > 2 ? "l3" : undefined}>{h.text}</a>)}
          </nav>
          <div>
            <Markdown source={body} className="ri-doc" />
            <nav className="ri-pager" aria-label="More documents">
              {prev ? <Link href={`/reinvent/${prev.slug}`} prefetch={false}><span>Previous</span>{prev.title}</Link> : <span />}
              {next ? <Link href={`/reinvent/${next.slug}`} prefetch={false} className="nx"><span>Next</span>{next.title}</Link> : <span />}
            </nav>
          </div>
        </div>
      </div>
    </>
  );
}
