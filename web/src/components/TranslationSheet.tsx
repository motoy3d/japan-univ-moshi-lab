import { renderMarkup } from "./PassageText";
import type { ExamWithKey, Passage } from "../../../shared/types";

/** 全訳の版面（採点後・自己採点用）。左に英文（空所は正解で埋める）、右に和訳を段落ごとに並べる */
export function TranslationSheet({ exam, title }: { exam: ExamWithKey; title: string }) {
  return (
    <div className="sheet ak tr">
      <h2>{title}　全訳</h2>
      <p className="tr-guide">左の英文の空所には正解を入れ、番号を添えて太字にしています。右の訳の太字は、その空所に当たる部分です。下線部は英文・訳とも下線で示しています。</p>
      {exam.sections.map((s) => {
        const questions = s.groups.flatMap((g) => g.questions.map((q) => ({ q, choices: q.choices ?? g.choices ?? [] })));
        const marks = new Map(questions.flatMap(({ q, choices }) => (q.kind === "mark" ? [[q.no, choices[(q.answer as number) - 1]] as const] : [])));
        const writes = new Map(questions.flatMap(({ q }) => (q.kind === "write" && q.label ? [[q.label, (q.answer as string[])[0]] as const] : [])));
        const passages = [s.passage, ...s.groups.map((g) => g.passage)].filter((p): p is Passage => !!p?.translation);
        if (!passages.length) return null;
        const fill = (no: string | number, text?: string) => <b className="tr-fill"><small>({no})</small>{text}</b>;
        const en = { blank: (n: number) => fill(n, marks.get(n)), write: (l: string) => fill(l, writes.get(l)) };
        const ja = { blank: (n: number, t?: string) => fill(n, t), write: (l: string, t?: string) => fill(l, t) };
        return (
          <section key={s.label}>
            <h3 style={{ fontFamily: "var(--font-en)" }}>{s.label}</h3>
            {passages.map((p, pi) => (
              <div key={pi} className="tr-passage">
                {p.paragraphs.map((para, i) => (
                  <div className="tr-row" key={i}>
                    <span className="tr-no">{p.label ?? i + 1}</span>
                    <p className="tr-en" lang="en">{renderMarkup(para, en)}</p>
                    <p className="tr-ja">{renderMarkup(p.translation![i], ja)}</p>
                  </div>
                ))}
                {p.notes && <p className="tr-notes">（注）{p.notes.join("　")}</p>}
              </div>
            ))}
          </section>
        );
      })}
    </div>
  );
}
