// 模試の一覧（ホーム）と大問演習の一覧で共通に使うもの
import type { ExamListItem } from "../../../shared/types";

/** 科目ごとにまとめる（並びは登録順） */
export function bySubject(xs: ExamListItem[]) {
  return [...new Set(xs.map((e) => e.subject))].map((sub) => [sub, xs.filter((e) => e.subject === sub)] as const);
}

/** 所要時間の幅。「15〜25分」「90分」 */
export function minutesLabel(xs: ExamListItem[]) {
  const m = xs.map((e) => e.durationMin);
  if (!m.length) return "";
  const [lo, hi] = [Math.min(...m), Math.max(...m)];
  return lo === hi ? `${lo}分` : `${lo}〜${hi}分`;
}

/** 読み込み中の枠。実物と同じ大きさにして、表示されたときに中身がずれないようにする */
export function Skeletons({ n, cls }: { n: number; cls: string }) {
  return <>{Array.from({ length: n }, (_, i) => <div key={i} className={`skeleton ${cls}`} aria-hidden />)}</>;
}
