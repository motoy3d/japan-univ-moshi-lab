import { officialFor } from "../../../content/official-results";
import type { FullScore } from "../selfgrade";

/**
 * 本番と比べる: 大学が公表した受験者平均・合格最低点を、得点率にそろえて並べる。
 * 合格最低点は全科目の合計にしかないので、1科目の合否の判定には使わない（目安と明記する）。公表がない学部では何も出さない。
 */
export function PassCompare({ exam, full }: { exam: { university: string; faculty: string; subject: string }; full: FullScore }) {
  const o = officialFor(exam);
  const mean = o?.means[exam.subject];
  if (!o || !mean) return null;
  const rows = [
    { name: "あなた", rate: full.score / full.max, me: true },
    { name: "受験者平均", rate: mean.mean / mean.max, me: false },
    ...o.methods.filter((m) => m.subjects.includes(exam.subject)).map((m) => ({ name: `${m.name}の合格最低点`, rate: m.pass / o.total, me: false })),
  ];
  return (
    <section className="card pass" aria-labelledby="pass-h">
      <h2 id="pass-h">{o.year}年度の本番と比べる</h2>
      <ul>
        {rows.map((r) => (
          <li key={r.name} className={r.me ? "me" : undefined}>
            <span>{r.name}</span>
            <span className="pass-bar" aria-hidden><i style={{ width: `${r.rate * 100}%` }} /></span>
            <b>{Math.round(r.rate * 100)}%</b>
          </li>
        ))}
      </ul>
      <p className="small muted">
        {full.pending > 0 && `論述は自己採点すると加わります。`}
        {mean.label && `平均は${mean.label}。`}
        合格最低点は全科目の合計の得点率で、模試の難しさも本番と同じとは限らないため、目安です。<a href={o.source.url} target="_blank" rel="noopener noreferrer">大学の公表資料</a>
      </p>
    </section>
  );
}
