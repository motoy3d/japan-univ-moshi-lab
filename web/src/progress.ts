// ステッカー帳と苦手ボスのもとになる計算（画面から切り離して、単体テストできるようにする）
import type { AttemptSummary, ExamListItem } from "../../shared/types";

/** 模試・演習ごとの記録。first は最初に解いた回（ステッカーを獲得した回）の attemptId */
export interface Best {
  score: number;
  max: number;
  first: string;
}
export type BestMap = Record<string, Best>;

type Summary = Pick<AttemptSummary, "examId" | "attemptId" | "score" | "maxScore" | "createdAt">;

/** 受験の一覧（並び順は問わない）を、記録に足し合わせる。base は変更しない */
export function mergeBest(base: BestMap, list: Summary[]): BestMap {
  const out: BestMap = { ...base };
  for (const a of [...list].sort((x, y) => x.createdAt.localeCompare(y.createdAt))) {
    const b = out[a.examId];
    out[a.examId] = b ? { ...b, score: Math.max(b.score, a.score) } : { score: a.score, max: a.maxScore, first: a.attemptId };
  }
  return out;
}

export interface Boss {
  type: string;
  /** 得点率（その種類で解いた演習の自己ベストの合計 / 満点の合計） */
  rate: number;
  next: ExamListItem;
  /** その種類に未着手の演習がなく、解き直しをすすめるとき true */
  retry: boolean;
}

/**
 * 苦手ボス: 解いた大問演習の種類のうち、得点率がいちばん低いもの。
 * 比べる種類が2つ以上そろうまでと、いちばん低くても8割以上のときは出さない。
 */
export function weakBoss(practice: ExamListItem[], best: BestMap): Boss | null {
  const types = [...new Set(practice.map((e) => `${e.subject}/${e.practiceType}`))].flatMap((key) => {
    const all = practice.filter((e) => `${e.subject}/${e.practiceType}` === key);
    const done = all.filter((e) => best[e.id]);
    if (!done.length) return [];
    const rateOf = (e: ExamListItem) => best[e.id].score / best[e.id].max;
    const rate = done.reduce((t, e) => t + best[e.id].score, 0) / done.reduce((t, e) => t + best[e.id].max, 0);
    const fresh = all.find((e) => !best[e.id]);
    return [{ type: all[0].practiceType ?? "", rate, next: fresh ?? [...done].sort((a, b) => rateOf(a) - rateOf(b))[0], retry: !fresh }];
  });
  if (types.length < 2) return null;
  const boss = types.sort((a, b) => a.rate - b.rate)[0];
  return boss.rate < 0.8 ? boss : null;
}
