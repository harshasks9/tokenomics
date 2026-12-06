import type { ReactNode } from "react";

/**
 * A small Markdown renderer for the seller guide (copied from the Ignite 2026 study renderer).
 * Adds badge tokens such as [[HIGH]] and [[SAFE]]. Input is trusted repository
 * content, rendered to React elements (no HTML injection).
 *
 * Supports headings, paragraphs, **bold**, *italic*, `code`, [links](url), bare URLs,
 * pipe tables (alignment from the separator row, numeric columns right-aligned),
 * blockquotes, rules, fenced code, and ordered/unordered lists of any depth. A list
 * item's indented lines are parsed recursively, so items can hold nested lists,
 * tables and further paragraphs.
 */

type Align = "left" | "right" | "center";
type Item = { blocks: Block[] };
export type Block =
  | { kind: "h"; level: number; text: string; id: string }
  | { kind: "p"; text: string }
  | { kind: "list"; ordered: boolean; start: number; items: Item[] }
  | { kind: "table"; head: string[]; rows: string[][]; align: Align[] }
  | { kind: "quote"; text: string }
  | { kind: "code"; text: string }
  | { kind: "hr" };

export function slug(s: string): string {
  return s
    .toLowerCase()
    .replace(/\[\[[A-Z]+\]\]/g, "")
    .replace(/\*\*|`/g, "")
    .replace(/[^\w\s-]/g, "")
    .trim()
    .replace(/\s+/g, "-")
    .slice(0, 80);
}

const LI = /^(\s*)([-*]|\d+\.)\s+(.*)$/;
const HEADING = /^(#{1,6})\s+(.*)$/;
const HR = /^(-{3,}|\*{3,}|_{3,})\s*$/;
const FENCE = /^\s*```/;
const SEP = /^\s*\|?\s*:?-{2,}/;

const cells = (line: string) =>
  line.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map((c) => c.trim());

const indentOf = (line: string) => /^\s*/.exec(line)![0].length;

const NUMERIC = /^[~≈<>+−-]?\s*(US)?\$?\s*[\d][\d,.]*\s*(%|x|M|B|k|bn|pp)?$/;
const plain = (s: string) => s.replace(/\*\*|\*|`/g, "").trim();

function dedent(lines: string[]): string[] {
  const ind = lines.filter((l) => l.trim()).map(indentOf);
  const n = ind.length ? Math.min(...ind) : 0;
  return lines.map((l) => (l.trim() ? l.slice(n) : ""));
}

function startsBlock(line: string): boolean {
  return HEADING.test(line) || line.startsWith(">") || LI.test(line) || line.trim().startsWith("|") || HR.test(line.trim()) || FENCE.test(line);
}

function parseLines(lines: string[], ids: Map<string, number>): Block[] {
  const out: Block[] = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) { i += 1; continue; }

    if (FENCE.test(line)) {
      const buf: string[] = [];
      i += 1;
      while (i < lines.length && !FENCE.test(lines[i])) { buf.push(lines[i]); i += 1; }
      i += 1;
      out.push({ kind: "code", text: buf.join("\n") });
      continue;
    }

    const h = HEADING.exec(line);
    if (h) {
      let id = slug(h[2]);
      const seen = ids.get(id) ?? 0;
      ids.set(id, seen + 1);
      if (seen) id = `${id}-${seen + 1}`;
      out.push({ kind: "h", level: h[1].length, text: h[2].trim(), id });
      i += 1;
      continue;
    }

    if (HR.test(line.trim())) { out.push({ kind: "hr" }); i += 1; continue; }

    if (line.trim().startsWith("|") && i + 1 < lines.length && SEP.test(lines[i + 1])) {
      const head = cells(line);
      const seps = cells(lines[i + 1]);
      i += 2;
      const rows: string[][] = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) { rows.push(cells(lines[i])); i += 1; }
      const align: Align[] = head.map((_, c) => {
        const s = seps[c] ?? "";
        if (s.startsWith(":") && s.endsWith(":")) return "center";
        if (s.endsWith(":")) return "right";
        if (s.startsWith(":")) return "left";
        const body = rows.map((r) => plain(r[c] ?? "")).filter(Boolean);
        return c > 0 && body.length > 0 && body.every((v) => NUMERIC.test(v)) ? "right" : "left";
      });
      out.push({ kind: "table", head, rows, align });
      continue;
    }

    if (line.startsWith(">")) {
      const buf: string[] = [];
      while (i < lines.length && lines[i].startsWith(">")) { buf.push(lines[i].replace(/^>\s?/, "")); i += 1; }
      out.push({ kind: "quote", text: buf.join(" ") });
      continue;
    }

    const li = LI.exec(line);
    if (li) {
      const base = li[1].length;
      const ordered = /\d/.test(li[2]);
      const start = ordered ? parseInt(li[2], 10) : 1;
      const items: Item[] = [];
      while (i < lines.length) {
        const m = LI.exec(lines[i]);
        if (!m || m[1].length !== base || /\d/.test(m[2]) !== ordered) break;
        const first = m[3];
        i += 1;
        const body: string[] = [];
        while (i < lines.length) {
          const l = lines[i];
          if (l.trim() && indentOf(l) > base) { body.push(l); i += 1; continue; }
          if (!l.trim()) {
            // A blank line stays inside the item only if indented content follows it.
            let j = i;
            while (j < lines.length && !lines[j].trim()) j += 1;
            if (j < lines.length && indentOf(lines[j]) > base) { while (i < j) { body.push(""); i += 1; } continue; }
            break;
          }
          // Lazy continuation of the item's first paragraph.
          if (body.length === 0 && !startsBlock(l)) { body.push(" ".repeat(base + 2) + l.trim()); i += 1; continue; }
          break;
        }
        // The first line plus its continuation lines form the opening paragraph.
        const rest = dedent(body);
        let k = 0;
        const para = [first];
        while (k < rest.length && rest[k].trim() && !startsBlock(rest[k])) { para.push(rest[k].trim()); k += 1; }
        items.push({ blocks: [{ kind: "p", text: para.join(" ") }, ...parseLines(rest.slice(k), ids)] });
        // Skip blank lines between items of the same list.
        let j = i;
        while (j < lines.length && !lines[j].trim()) j += 1;
        const nx = j < lines.length ? LI.exec(lines[j]) : null;
        if (nx && nx[1].length === base && /\d/.test(nx[2]) === ordered) { i = j; continue; }
        break;
      }
      out.push({ kind: "list", ordered, start, items });
      continue;
    }

    const buf: string[] = [line.trim()];
    i += 1;
    while (i < lines.length && lines[i].trim() && !startsBlock(lines[i])) { buf.push(lines[i].trim()); i += 1; }
    out.push({ kind: "p", text: buf.join(" ") });
  }
  return out;
}

export function parse(md: string): Block[] {
  return parseLines(md.replace(/\r\n/g, "\n").split("\n"), new Map());
}

/** Inline: **bold**, *italic*, `code`, [text](url) and bare http(s) URLs. */
export const BADGES: Record<string, { label: string; cls: string }> = {
  HIGH: { label: "High impact", cls: "hi" },
  MED: { label: "Medium impact", cls: "med" },
  LOW: { label: "Lower impact", cls: "low" },
  SAFE: { label: "Customer-safe", cls: "safe" },
  INTERNAL: { label: "Internal only", cls: "int" },
  AVOID: { label: "Do not say", cls: "avoid" },
  STRONG: { label: "Strong", cls: "strong" },
  COND: { label: "Conditional", cls: "cond" },
  WEAK: { label: "Weak", cls: "weak" },
  NONE: { label: "No answer today", cls: "none" },
};

export function inline(text: string, keyBase = "i"): ReactNode[] {
  const nodes: ReactNode[] = [];
  const re = /(\[\[([A-Z]+)\]\]|\*\*(.+?)\*\*|\*([^*\s][^*]*?)\*|`([^`]+)`|\[([^\]]+)\]\(([^)\s]+)\)|(https?:\/\/[^\s<>()]+[^\s<>().,;:!?'"]))/g;
  let last = 0;
  let m: RegExpExecArray | null;
  let k = 0;
  while ((m = re.exec(text))) {
    if (m.index > last) nodes.push(text.slice(last, m.index));
    const key = `${keyBase}-${k++}`;
    if (m[2] !== undefined) {
      const b = BADGES[m[2]];
      nodes.push(b ? <span key={key} className={`sg-badge ${b.cls}`}>{b.label}</span> : m[0]);
    } else if (m[3] !== undefined) nodes.push(<strong key={key}>{inline(m[3], key)}</strong>);
    else if (m[4] !== undefined) nodes.push(<em key={key}>{inline(m[4], key)}</em>);
    else if (m[5] !== undefined) nodes.push(<code key={key}>{m[5]}</code>);
    else if (m[6] !== undefined) {
      const href = m[7];
      const ext = /^https?:/.test(href);
      nodes.push(<a key={key} href={href} {...(ext ? { target: "_blank", rel: "noopener noreferrer" } : {})}>{inline(m[6], key)}</a>);
    } else if (m[8] !== undefined) {
      nodes.push(<a key={key} href={m[8]} target="_blank" rel="noopener noreferrer" className="sg-url">{m[8]}</a>);
    }
    last = m.index + m[0].length;
  }
  if (last < text.length) nodes.push(text.slice(last));
  return nodes;
}

function renderBlocks(blocks: Block[], keyBase: string, tight = false): ReactNode[] {
  return blocks.map((b, idx) => {
    const key = `${keyBase}.${idx}`;
    switch (b.kind) {
      case "h": {
        const Tag = `h${Math.min(6, Math.max(2, b.level))}` as "h2" | "h3" | "h4" | "h5" | "h6";
        return <Tag key={key} id={b.id}>{inline(b.text, key)}</Tag>;
      }
      case "p":
        return tight && idx === 0 ? <span key={key}>{inline(b.text, key)}</span> : <p key={key}>{inline(b.text, key)}</p>;
      case "hr":
        return <hr key={key} />;
      case "quote":
        return <blockquote key={key}>{inline(b.text, key)}</blockquote>;
      case "code":
        return <pre key={key}><code>{b.text}</code></pre>;
      case "list": {
        const items = b.items.map((it, j) => <li key={`${key}-${j}`}>{renderBlocks(it.blocks, `${key}-${j}`, true)}</li>);
        return b.ordered
          ? <ol key={key} start={b.start === 1 ? undefined : b.start}>{items}</ol>
          : <ul key={key}>{items}</ul>;
      }
      case "table":
        return (
          <div key={key} className="sg-table-wrap">
            <table>
              <thead>
                <tr>{b.head.map((c, j) => <th key={j} style={b.align[j] !== "left" ? { textAlign: b.align[j] } : undefined}>{inline(c, `${key}-h${j}`)}</th>)}</tr>
              </thead>
              <tbody>
                {b.rows.map((r, j) => (
                  <tr key={j}>
                    {r.map((c, n) => <td key={n} className={b.align[n] === "right" ? "num" : undefined} style={b.align[n] === "center" ? { textAlign: "center" } : undefined}>{inline(c, `${key}-${j}-${n}`)}</td>)}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        );
    }
  });
}

export function Markdown({ source, className }: { source: string; className?: string }) {
  return <div className={className}>{renderBlocks(parse(source), "b")}</div>;
}

export function headings(source: string, maxLevel = 2): { id: string; text: string; level: number }[] {
  return parse(source)
    .filter((b): b is Extract<Block, { kind: "h" }> => b.kind === "h" && b.level <= maxLevel)
    .map((b) => ({ id: b.id, text: b.text.replace(/\[\[[A-Z]+\]\]/g, "").replace(/\*\*|`/g, "").trim(), level: b.level }));
}
