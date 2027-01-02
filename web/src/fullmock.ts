// 1日通し模試: 入試当日の時間割どおりに全科目を受け、合計点を出す。
// 組み合わせと開始した時刻だけを端末に保存し、結果は受験の履歴から探す（サーバーの変更は要らない）
import { findTarget, periodsFor, type TargetRef } from "../../content/admissions";
import type { AttemptSummary, ExamListItem } from "../../shared/types";
import { store } from "./hooks";

/** 通しで受けられる方式。全科目の模試がそろったものだけを置く（A方式は数学の模試がない） */
export const FULL_TARGET: TargetRef = { admissionId: "keio", facultyId: "shogaku", methodId: "b" };

/** 要項の教科名 → 模試の科目名 */
const SUBJECT_OF: Record<string, string> = { 外国語: "英語", 地理歴史: "世界史", 論文テスト: "論文テスト" };

export interface Slot {
  subject: string;
  start: string;
  end: string;
  points: number;
}

/** 当日の時間割（content/admissions.ts の公式の日程から作る） */
export function timetable(t: TargetRef = FULL_TARGET): Slot[] {
  const r = findTarget(t);
  if (!r) return [];
  return periodsFor(r.faculty.stages[0], r.method, 0).map((p) => ({ subject: SUBJECT_OF[p.subject] ?? p.subject, start: p.start, end: p.end, points: p.points ?? 0 }));
}

export interface FullRun {
  startedAt: number;
  /** 時間割の順の模試ID */
  examIds: string[];
}
const KEY = "moshi.full.v1";
export const loadRun = () => store.get<FullRun>(KEY);
export const saveRun = (r: FullRun) => store.set(KEY, r);
export const clearRun = () => store.del(KEY);

/** 科目ごとの初めの選択: まだ受けていない回のうち新しいもの。全部受けていれば、いちばん新しい回 */
export function defaultPick(exams: ExamListItem[], subject: string, taken: (id: string) => boolean): string | undefined {
  const all = exams.filter((e) => e.kind !== "practice" && e.subject === subject).reverse();
  return (all.find((e) => !taken(e.id)) ?? all[0])?.id;
}

/** 端末とサーバーの時計のずれの許容 */
const SKEW_MS = 5 * 60_000;

/** この通し模試で受けた回。始めてからの最初の受験だけを数える（解き直しで点を上書きしない） */
export function attemptIn<T extends Pick<AttemptSummary, "examId" | "createdAt">>(run: FullRun, examId: string, list: T[]): T | undefined {
  return list
    .filter((a) => a.examId === examId && Date.parse(a.createdAt) >= run.startedAt - SKEW_MS)
    .sort((x, y) => x.createdAt.localeCompare(y.createdAt))[0];
}
