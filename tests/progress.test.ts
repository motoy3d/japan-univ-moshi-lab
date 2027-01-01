// ステッカー帳と苦手ボスの計算
import assert from "node:assert/strict";
import test from "node:test";
import type { ExamListItem } from "../shared/types";
import { mergeBest, weakBoss } from "../web/src/progress";

const at = (examId: string, attemptId: string, score: number, day: number, maxScore = 20) => ({ examId, attemptId, score, maxScore, createdAt: `2026-12-${String(day).padStart(2, "0")}T00:00:00Z` });
const ex = (id: string, practiceType: string) => ({ id, practiceType, subject: "英語", kind: "practice" }) as ExamListItem;
const list = [ex("a1", "長文"), ex("a2", "長文"), ex("b1", "短文"), ex("b2", "短文")];

test("自己ベストは最高点、獲得した回は最初の受験になる（並び順によらない）", () => {
  const best = mergeBest({}, [at("a1", "t2", 15, 2), at("a1", "t1", 10, 1), at("a1", "t3", 12, 3)]);
  assert.deepEqual(best, { a1: { score: 15, max: 20, first: "t1" } });
});

test("保存済みの記録に同じ結果を足しても変わらない", () => {
  const best = mergeBest({}, [at("a1", "t1", 10, 1)]);
  assert.deepEqual(mergeBest(best, [at("a1", "t1", 10, 1)]), best);
});

test("苦手ボスは得点率の低い種類の、まだ解いていない演習をすすめる", () => {
  const boss = weakBoss(list, mergeBest({}, [at("a1", "t1", 14, 1), at("b1", "t2", 8, 2)]));
  assert.equal(boss?.type, "短文");
  assert.equal(boss?.next.id, "b2");
  assert.equal(boss?.retry, false);
});

test("その種類を解き終えていたら、得点率の低い演習の解き直しをすすめる", () => {
  const boss = weakBoss(list, mergeBest({}, [at("a1", "t1", 14, 1), at("b1", "t2", 10, 2), at("b2", "t3", 6, 3)]));
  assert.equal(boss?.next.id, "b2");
  assert.equal(boss?.retry, true);
});

test("比べる種類が1つだけのときと、どれも8割以上のときは出さない", () => {
  assert.equal(weakBoss(list, mergeBest({}, [at("a1", "t1", 5, 1)])), null);
  assert.equal(weakBoss(list, mergeBest({}, [at("a1", "t1", 18, 1), at("b1", "t2", 17, 2)])), null);
});
