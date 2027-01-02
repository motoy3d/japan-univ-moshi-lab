// 論述の自己採点（この端末にだけ保存する）。まだ付けていない設問は、0点とは区別して「未採点」とする
import { store } from "./hooks";

export type SelfPoints = Record<string, number>;
const key = (attemptId: string) => `moshi.self.${attemptId}`;

export const loadSelf = (attemptId: string): SelfPoints => store.get<SelfPoints>(key(attemptId)) ?? {};
export const saveSelf = (attemptId: string, pts: SelfPoints) => store.set(key(attemptId), pts);

export interface FullScore {
  score: number;
  max: number;
  /** まだ自己採点していない論述の配点の合計。0 なら全部そろっている */
  pending: number;
}

/** 自動採点の得点に、自己採点した論述を足す。pending があるときの max は、採点済みの分だけ */
export function fullScore(a: { score: number; maxScore: number }, essays: { id: string; points: number }[], pts: SelfPoints): FullScore {
  const out = { score: a.score, max: a.maxScore, pending: 0 };
  for (const q of essays) {
    if (pts[q.id] === undefined) out.pending += q.points;
    else {
      out.score += pts[q.id];
      out.max += q.points;
    }
  }
  return out;
}
