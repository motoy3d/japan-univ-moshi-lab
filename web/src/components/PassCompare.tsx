import { officialFor } from "../../../content/official-results";
import type { FullScore } from "../selfgrade";

const pct = (r: number) => `${Math.round(r * 100)}%`;

/**
 * 本番と比べる: 大学が公表した受験者平均・合格最低点を、得点率にそろえて並べる。
 * 合格最低点は全科目の合計にしかないので、1科目の合否の判定には使わない（参考と明記する）。公表がない学部では何も出さない。
 */
export function PassCompare({ exam, full }: { exam: { university: string; faculty: string; subject: string }; full: FullScore }) {
  const o = officialFor(exam);
  const mean = o?.means[exam.subject];
  if (!o || !mean) return null;
  const rate = full.score / full.max;
  const rows = [
    { name: "あなた", rate, note: `${full.score} / ${full.max}点${full.pending ? "（論述を除く）" : ""}`, me: true },
    { name: "受験者平均", rate: mean.mean / mean.max, note: `${mean.mean} / ${mean.max}点${mean.label ? `（${mean.label}）` : ""}` },
    ...o.methods.filter((m) => m.subjects.includes(exam.subject)).map((m) => ({ name: `${m.name} 合格最低点`, rate: m.pass / o.total, note: `${m.pass} / ${o.total}点（全科目の合計）` })),
  ];
  return (
    <section className="card pass" aria-labelledby="pass-h">
      <h2 id="pass-h">本番と比べる<small>{o.year}年度・得点率</small></h2>
      <ul>
        {rows.map((r) => (
          <li key={r.name} className={"me" in r ? "me" : undefined}>
            <span className="pass-name">{r.name}</span>
            <b>{pct(r.rate)}</b>
            <span className="pass-bar" aria-hidden><i style={{ width: `${r.rate * 100}%` }} /></span>
            <small>{r.note}</small>
          </li>
        ))}
      </ul>
      <p className="small muted">
        {full.pending > 0 && <>論述（{full.pending}点分）の自己採点を付けると、あなたの得点率に加わります。</>}
        合格最低点は全科目の合計で決まるので、1科目の得点率は目安です。模試の難しさが本番と同じかは確かめられていないため、参考としてご覧ください。
        出典：<a href={o.source.url} target="_blank" rel="noopener noreferrer">{o.source.title}</a>
      </p>
    </section>
  );
}
