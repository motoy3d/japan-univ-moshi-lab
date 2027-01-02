// ステッカー帳と苦手ボスのもとになる計算（画面から切り離して、単体テストできるようにする）
import type { AttemptSummary, Category, ExamListItem, PartScore } from "../../shared/types";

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

export interface ReviewPick {
  exam: ExamListItem;
  /** この演習で練習できる、失点のあった分野（失点の多い順） */
  fields: { key: string; label: string; lost: number }[];
  /** 解き終えた演習の解き直しをすすめるとき true */
  retry: boolean;
}

/** その分野が演習の配点のこの割合以上を占めるときだけ、「その分野の練習になる」とみなす */
const MIN_SHARE = 0.2;

/**
 * 模試の結果から、復習に向く大問演習を選ぶ。失点の多い分野から順に、その分野の配点の割合がいちばん高い演習を1つずつ選び、
 * 同じ演習になった分野はまとめる。まだ解いていない演習を優先し、なければ得点率の低いものの解き直しをすすめる。
 * 対応する演習がない分野・科目は飛ばすので、科目を足してもここは変えなくてよい。
 */
export function reviewPicks(categories: PartScore[], practice: ExamListItem[], best: BestMap, n = 3): ReviewPick[] {
  const share = (e: ExamListItem, key: string) => {
    const points = e.categoryPoints ?? {};
    const total = Object.values(points).reduce((t, v) => t + v, 0);
    return total ? (points[key as Category] ?? 0) / total : 0;
  };
  const rate = (e: ExamListItem) => best[e.id].score / best[e.id].max;
  const picks: ReviewPick[] = [];
  const lostFields = categories.map((c) => ({ key: c.key, label: c.label, lost: c.max - c.score })).filter((c) => c.lost > 0).sort((a, b) => b.lost - a.lost);
  for (const field of lostFields) {
    const fit = practice.filter((e) => share(e, field.key) >= MIN_SHARE);
    const fresh = fit.filter((e) => !best[e.id]).sort((a, b) => share(b, field.key) - share(a, field.key));
    const exam = fresh[0] ?? fit.sort((a, b) => rate(a) - rate(b))[0];
    if (!exam) continue;
    const same = picks.find((p) => p.exam.id === exam.id);
    if (same) same.fields.push(field);
    else if (picks.length < n) picks.push({ exam, fields: [field], retry: !fresh.length });
  }
  return picks;
}
