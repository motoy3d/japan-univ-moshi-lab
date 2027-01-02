// 模試・演習・結果のページで「今どこにいるか」と「次にどこへ行けるか」を見せる部品
import { Link } from "react-router-dom";
import { api } from "../api";
import { currentUser } from "../auth";
import { guestBest } from "../guest";
import { mergeBest } from "../progress";
import { useAsync } from "../hooks";
import type { ExamListItem } from "../../../shared/types";

type ExamMeta = Pick<ExamListItem, "id" | "kind" | "subject" | "title" | "edition" | "practiceType">;

const kindLabel = (e: Pick<ExamMeta, "kind">) => (e.kind === "practice" ? "大問演習" : "模試");
/** 一覧の場所。演習は科目で絞った大問演習のページ、模試はホームの一覧 */
export const listLink = (e: Pick<ExamMeta, "kind" | "subject">) => (e.kind === "practice" ? `/practice?subject=${encodeURIComponent(e.subject)}` : "/#mocks");

/** 一覧での呼び名。演習は「返品無料の代償」、模試は「第1回」 */
export function shortName(e: ExamMeta) {
  if (e.kind !== "practice") return e.edition;
  const t = e.title.replace(/^大問演習\d+\s*/, "");
  const rest = e.practiceType && t.startsWith(e.practiceType) ? t.slice(e.practiceType.length).trim() : t;
  return !rest || /^その\d+$/.test(rest) ? t : rest; // 「短文の内容推測 その2」は、種類の名前を残す
}

/** 案内・結果の題名。スマホでも1行に収まるよう、大学名や演習の番号は上に小さく出す */
export function examHeading(e: ExamMeta) {
  return e.kind === "practice" ? shortName(e) : `${e.edition} ${e.subject} 予想模試`;
}
export function ExamTitle({ exam }: { exam: ExamMeta & { university: string; faculty: string } }) {
  const no = exam.title.match(/^大問演習\d+/)?.[0] ?? "大問演習";
  const name = shortName(exam);
  const type = exam.practiceType && !name.startsWith(exam.practiceType) ? ` ${exam.practiceType}` : "";
  return (
    <div className="exam-title">
      <p>{exam.kind === "practice" ? `${no}${type}` : `${exam.university} ${exam.faculty}`}</p>
      <h1>{examHeading(exam).replace(/ その\d+$/, "")}</h1>{/* 「その2」は上の番号と道筋で分かるので、1行に収めるために省く */}
    </div>
  );
}

/** 道筋: ホーム › 大問演習（英語） › 返品無料の代償 [› 結果] */
export function ExamCrumbs({ exam, tail }: { exam: ExamMeta; tail?: string }) {
  return (
    <nav aria-label="現在の位置">
      <ol className="crumbs">
        <li><Link to="/">ホーム</Link></li>
        <li><Link to={listLink(exam)}>{kindLabel(exam)}（{exam.subject}）</Link></li>
        {tail ? (
          <>
            <li><Link to={`/exams/${exam.id}`}>{shortName(exam)}</Link></li>
            <li aria-current="page">{tail}</li>
          </>
        ) : (
          <li aria-current="page">{shortName(exam)}</li>
        )}
      </ol>
    </nav>
  );
}

/**
 * 続けて解く: 同じ科目の同じ種類（演習なら演習）を、まだ解いていないものから並べ、
 * 最後に同じ科目のもう一方の種類（演習なら模試）を1つ添える。
 */
export function NextExams({ exam }: { exam: ExamMeta }) {
  const exams = useAsync(() => api.exams(), []);
  const mine = useAsync(() => (currentUser() ? api.attempts() : Promise.resolve(null)), []);
  if (!exams.data) return null;
  const best = mine.data ? mergeBest({}, mine.data) : currentUser() ? {} : guestBest();
  const done = new Map(Object.entries(best).map(([id, b]) => [id, b.score]));
  const same = exams.data.filter((e) => e.subject === exam.subject && e.id !== exam.id);
  const sameKind = same.filter((e) => (e.kind === "practice") === (exam.kind === "practice")).sort((a, b) => Number(done.has(a.id)) - Number(done.has(b.id)));
  const other = same.filter((e) => (e.kind === "practice") !== (exam.kind === "practice")).sort((a, b) => Number(done.has(a.id)) - Number(done.has(b.id)))[0];
  const rows = [...sameKind.slice(0, 4), ...(other ? [other] : [])];
  if (!rows.length) return null;
  return (
    <section className="next-list no-print" aria-labelledby="next-h">
      <h2 id="next-h">続けて解く（{exam.subject}）</h2>
      <div className="next-rows">
        {rows.map((e) => (
          <Link key={e.id} to={`/exams/${e.id}`} className="next-row">
            <span className="badge">{e.kind === "practice" ? e.practiceType : "模試"}</span>
            <b>{e.kind === "practice" ? shortName(e) : `${e.edition} 予想模試`}</b>
            {done.has(e.id) ? <small className="done">済 {done.get(e.id)}/{e.totalPoints}</small> : <small>{e.durationMin}分</small>}
          </Link>
        ))}
      </div>
      <Link className="next-more" to={listLink(exam)}>{kindLabel(exam)}（{exam.subject}）の一覧へ →</Link>
    </section>
  );
}
