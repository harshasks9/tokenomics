"use client";

import { useCallback, useState, type ReactNode } from "react";
import type { Basis, PeData } from "@/lib/pe/types";

export function Tag({ b, title }: { b: Basis | null | undefined; title?: string }) {
  if (!b) return null;
  const t = title ?? { D: "Disclosed by the company, firm or a filing", R: "Reported by a credible third party", E: "Our estimate — see method", A: "Modelling assumption" }[b];
  return <span className={`pe-tag ${b}`} title={t}>{b}</span>;
}

export function SrcLink({ d, id, label }: { d: PeData; id: string | null | undefined; label?: string }) {
  if (!id) return null;
  const s = d.sources[id];
  if (!s) return <span className="pe-muted pe-small">[{id}]</span>;
  return <a href={s.url} target="_blank" rel="noreferrer noopener" className="pe-small" title={`${s.title}${s.pub ? ` — ${s.pub}` : ""}${s.date ? ` (${s.date})` : ""}`}>{label ?? "source"}↗</a>;
}

export function SourceList({ d, ids }: { d: PeData; ids: string[] }) {
  const uniq = [...new Set(ids)].filter((i) => d.sources[i]);
  if (!uniq.length) return <p className="pe-muted pe-small">No sources recorded.</p>;
  return (
    <ol className="pe-srcs">
      {uniq.map((i) => {
        const s = d.sources[i];
        return <li key={i}><a href={s.url} target="_blank" rel="noreferrer noopener">{s.title || s.url}</a>{s.pub ? ` — ${s.pub}` : ""}{s.date ? ` · ${s.date}` : ""} <span className="pe-muted">[{i}]</span></li>;
      })}
    </ol>
  );
}

export function Stat({ label, value, sub }: { label: string; value: ReactNode; sub?: ReactNode }) {
  return <div className="pe-card pe-stat"><span>{label}</span><b>{value}</b>{sub ? <small>{sub}</small> : null}</div>;
}

export function Bars({ rows, fmt, max }: { rows: { key: string; label: ReactNode; value: number; onClick?: () => void }[]; fmt: (v: number) => string; max?: number }) {
  const m = max ?? Math.max(1, ...rows.map((r) => r.value));
  return (
    <div className="pe-bars">
      {rows.map((r) => (
        <div className="pe-bar-row" key={r.key}>
          <span className="lbl">{r.onClick ? <button type="button" className="pe-link" onClick={r.onClick}>{r.label}</button> : r.label}</span>
          <span className="pe-bar-track" title={`${fmt(r.value)}`}><span className="pe-bar-fill" style={{ width: `${Math.max(0.5, (r.value / m) * 100)}%`, display: "block" }} /></span>
          <span className="num pe-small" style={{ fontVariantNumeric: "tabular-nums" }}>{fmt(r.value)}</span>
        </div>
      ))}
    </div>
  );
}

export function Seg<T extends string>({ value, options, onChange, label }: { value: T; options: { id: T; label: string }[]; onChange: (v: T) => void; label: string }) {
  return (
    <span className="pe-seg" role="group" aria-label={label}>
      {options.map((o) => <button key={o.id} type="button" aria-pressed={o.id === value} onClick={() => onChange(o.id)}>{o.label}</button>)}
    </span>
  );
}

/** Lightweight hover tooltip that follows the pointer. */
export function useTip() {
  const [tip, setTip] = useState<{ x: number; y: number; content: ReactNode } | null>(null);
  const show = useCallback((e: React.MouseEvent | React.FocusEvent, content: ReactNode) => {
    const r = (e.target as HTMLElement).getBoundingClientRect();
    const x = "clientX" in e ? e.clientX : r.left + r.width / 2;
    const y = "clientY" in e ? e.clientY : r.top;
    setTip({ x, y, content });
  }, []);
  const hide = useCallback(() => setTip(null), []);
  const node = tip ? (
    <div className="pe-tip" style={{ left: Math.min(tip.x + 14, (typeof window !== "undefined" ? window.innerWidth : 1200) - 330), top: tip.y + 14 }}>{tip.content}</div>
  ) : null;
  return { show, hide, node };
}

const HEAT = ["var(--heat-1)", "var(--heat-2)", "var(--heat-3)", "var(--heat-4)", "var(--heat-5)", "var(--heat-6)", "var(--heat-7)"];
/** Sequential one-hue scale (sqrt so a few giant cells don't wash out the rest). Ink flips on the dark steps. */
export function heatColor(v: number, max: number): { bg: string; ink: string } {
  if (!v || max <= 0) return { bg: "var(--heat-0)", ink: "var(--ink-3)" };
  const t = Math.sqrt(v / max);
  const i = Math.min(HEAT.length - 1, Math.floor(t * HEAT.length));
  return { bg: HEAT[i], ink: i >= 3 ? "#fff" : "var(--ink)" };
}
export function HeatLegend({ max, fmt }: { max: number; fmt: (v: number) => string }) {
  return (
    <div className="pe-legend" aria-hidden="true">
      <span>0</span>
      <i style={{ background: "var(--heat-0)", border: "1px solid var(--line)" }} />
      {HEAT.map((c) => <i key={c} style={{ background: c }} />)}
      <span>{fmt(max)}</span>
      <span className="pe-muted">(square-root scale)</span>
    </div>
  );
}
