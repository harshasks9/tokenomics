"use client";

import { useMemo, useState } from "react";
import { firmMatrix, countryMatrix, LEVELS, METRICS, metricOf, toCsv, downloadText, type Agg, type Level, type Metric } from "@/lib/pe/explore";
import type { MicroVertical, PeData, PortCo } from "@/lib/pe/types";
import { heatColor, HeatLegend, Seg, useTip } from "./ui";

export interface MatrixProps {
  d: PeData; list: PortCo[]; mvById: Map<string, MicroVertical>; mode: "firm" | "country";
  onCell: (title: string, ids: string[]) => void; onRow: (id: string) => void; onCol: (key: string, level: Level) => void;
}

/** E (firm × micro-vertical) and F (country × micro-vertical) heatmaps with selectable metric and taxonomy level. */
export default function Matrix({ d, list, mvById, mode, onCell, onRow, onCol }: MatrixProps) {
  const [metric, setMetric] = useState<Metric>("n");
  const [level, setLevel] = useState<Level>(mode === "firm" ? "mv" : "l2");
  const [maxCols, setMaxCols] = useState(40);
  const tip = useTip();
  const m = METRICS.find((x) => x.id === metric)!;

  const { cells, rows, cols } = useMemo(() => (mode === "firm" ? firmMatrix(list, mvById, level) : countryMatrix(list, mvById, level)), [list, mvById, level, mode]);
  const firmName = useMemo(() => new Map(d.firms.map((f) => [f.id, f.name])), [d.firms]);
  const label = (rowId: string) => (mode === "firm" ? firmName.get(rowId) ?? rowId : d.countryNames[rowId] ?? rowId);
  const colLabel = (k: string) => (level === "mv" ? mvById.get(k)?.name ?? k : k.split(" › ").pop() ?? k);

  const unclassified = (cols.get("MV-000")?.n ?? 0) + (cols.get("Unclassified")?.n ?? 0);
  const colKeys = [...cols.entries()].filter(([k]) => k !== "MV-000" && k !== "Unclassified").sort((a, b) => metricOf(b[1], metric) - metricOf(a[1], metric) || b[1].n - a[1].n).slice(0, maxCols).map(([k]) => k);
  const rowKeys = [...rows.entries()].sort((a, b) => metricOf(b[1], metric) - metricOf(a[1], metric) || b[1].n - a[1].n).map(([k]) => k);
  const max = Math.max(1, ...colKeys.flatMap((c) => rowKeys.map((r) => metricOf(cells.get(`${r}|${c}`), metric))));

  const exportCsv = () => {
    const head = [mode === "firm" ? "firm" : "country", ...colKeys.map(colLabel), "row_total"];
    const body = rowKeys.map((r) => [label(r), ...colKeys.map((c) => round(metricOf(cells.get(`${r}|${c}`), metric))), round(metricOf(rows.get(r), metric))]);
    downloadText(`pe-${mode}-x-${level}-${metric}.csv`, toCsv([head, ...body]));
  };

  const tipBody = (r: string, c: string, a: Agg | undefined) => (
    <div>
      <b>{label(r)}</b> × <b>{colLabel(c)}</b>
      <div>{a ? `${a.n} compan${a.n === 1 ? "y" : "ies"}` : "No holdings"}</div>
      {a ? <div>Revenue {METRICS[1].fmt(a.revenue)} ({a.withRev} of {a.n} disclosed) · AI base {METRICS[3].fmt(a.ai)}/yr</div> : null}
      {a ? <div style={{ opacity: 0.8 }}>Click to list companies</div> : null}
    </div>
  );

  return (
    <div className="pe-card">
      <div style={{ display: "flex", gap: 10, flexWrap: "wrap", alignItems: "center", marginBottom: 10 }}>
        <Seg label="Metric" value={metric} onChange={setMetric} options={METRICS.map((x) => ({ id: x.id, label: x.label.replace(/ \(.*\)/, "").replace(", base case $/yr", "") }))} />
        <Seg label="Taxonomy level" value={level} onChange={setLevel} options={LEVELS} />
        <label className="pe-small pe-muted">Columns&nbsp;
          <select value={maxCols} onChange={(e) => setMaxCols(Number(e.target.value))}>
            {[20, 40, 80, 300].map((n) => <option key={n} value={n}>{n === 300 ? "all" : `top ${n}`}</option>)}
          </select>
        </label>
        <button type="button" className="pe-btn" onClick={exportCsv}>Download this matrix (CSV)</button>
      </div>
      <p className="pe-small pe-muted">
        {mode === "firm"
          ? "Rows: PE firms. A company held by two firms in the universe appears in both rows (sponsor exposure), so row totals overlap; column totals count each company once."
          : "Rows: headquarters country. Each company counted once."}{" "}
        Columns sorted by {m.label.toLowerCase()}; showing {colKeys.length} of {cols.size - (unclassified ? 1 : 0)}{unclassified ? ` (${unclassified} not-yet-classified companies are left out)` : ""}. Revenue and employees sum only disclosed or reported figures; AI opportunity is the modelled base case (assumptions on the Method page).
      </p>
      <HeatLegend max={max} fmt={m.fmt} />
      <div className="pe-table-wrap tall" style={{ marginTop: 8 }}>
        <table className="pe-heat" aria-label={`${mode === "firm" ? "Firm" : "Country"} by ${level} matrix, ${m.label}`}>
          <thead>
            <tr>
              <th style={{ position: "sticky", left: 0, zIndex: 3 }} />
              {colKeys.map((c) => (
                <th key={c}><div className="colh" title={c} onClick={() => onCol(c, level)}>{colLabel(c)}</div></th>
              ))}
              <th><div className="colh">Row total</div></th>
            </tr>
          </thead>
          <tbody>
            {rowKeys.map((r) => (
              <tr key={r}>
                <th scope="row" className="rowh"><button type="button" className="pe-link" onClick={() => onRow(r)}>{label(r)}</button></th>
                {colKeys.map((c) => {
                  const a = cells.get(`${r}|${c}`);
                  const v = metricOf(a, metric);
                  const { bg, ink } = heatColor(v, max);
                  return (
                    <td key={c} className="cell" tabIndex={a ? 0 : -1} style={{ background: bg, color: ink }}
                      onMouseMove={(e) => tip.show(e, tipBody(r, c, a))} onMouseLeave={tip.hide} onFocus={(e) => tip.show(e, tipBody(r, c, a))} onBlur={tip.hide}
                      onClick={() => a && onCell(`${label(r)} × ${colLabel(c)}`, a.ids)}
                      onKeyDown={(e) => { if (a && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); onCell(`${label(r)} × ${colLabel(c)}`, a.ids); } }}>
                      {metric === "n" && v ? v : ""}
                    </td>
                  );
                })}
                <td className="tot">{m.fmt(metricOf(rows.get(r), metric))}</td>
              </tr>
            ))}
            <tr>
              <th scope="row" className="rowh">Column total (unique)</th>
              {colKeys.map((c) => <td key={c} className="tot" style={{ writingMode: "vertical-rl", transform: "rotate(180deg)", padding: "4px 0 !important", fontSize: 10.5 }}>{m.fmt(metricOf(cols.get(c), metric))}</td>)}
              <td />
            </tr>
          </tbody>
        </table>
      </div>
      {tip.node}
    </div>
  );
}
const round = (v: number) => Math.round(v * 10) / 10;
