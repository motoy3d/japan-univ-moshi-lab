// ステッカー帳と苦手ボスの計算
import assert from "node:assert/strict";
import test from "node:test";
import type { ExamListItem } from "../shared/types";
import { EXAMS } from "../content/index";
import { categoryPoints } from "../shared/scoring";
import { mergeBest, reviewPicks, weakBoss } from "../web/src/progress";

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

const pr = (id: string, categoryPoints: ExamListItem["categoryPoints"]) => ({ ...ex(id, "x"), categoryPoints }) as ExamListItem;
const part = (key: string, score: number, max: number) => ({ key, label: key, score, max, correct: 0, total: 0 });

test("模試の復習: 失点の多い分野の順に、その分野の割合が高い演習をすすめ、同じ演習はまとめる", () => {
  const picks = reviewPicks(
    [part("vocab", 20, 27), part("paraphrase", 10, 50), part("detail", 20, 40), part("grammar", 14, 14)],
    [pr("g", { grammar: 14, vocab: 12 }), pr("l1", { paraphrase: 15, detail: 15, logic: 9 }), pr("l2", { paraphrase: 10, detail: 10, logic: 20 })],
    {},
  );
  assert.deepEqual(picks.map((p) => [p.exam.id, p.fields.map((f) => f.key), p.retry]), [["l1", ["paraphrase", "detail"], false], ["g", ["vocab"], false]]);
});

test("模試の復習: 解いていない演習を優先し、なければ得点率の低いものを解き直す", () => {
  const list = [pr("a1", { detail: 20 }), pr("a2", { detail: 10, logic: 10 })];
  const lost = [part("detail", 0, 20)];
  assert.equal(reviewPicks(lost, list, mergeBest({}, [at("a1", "t1", 5, 1)]))[0].exam.id, "a2");
  const again = reviewPicks(lost, list, mergeBest({}, [at("a1", "t1", 15, 1), at("a2", "t2", 8, 2)]))[0];
  assert.deepEqual([again.exam.id, again.retry], ["a2", true]);
});

test("模試の復習: 満点のときと、対応する演習がない分野では何もすすめない", () => {
  assert.deepEqual(reviewPicks([part("detail", 20, 20)], [pr("a", { detail: 20 })], {}), []);
  assert.deepEqual(reviewPicks([part("ron-calc", 0, 20)], [pr("a", { detail: 20 })], {}), []);
});

test("模試の復習: 演習のある科目では、全問まちがえた人に必ず1つはすすめる", () => {
  const items = EXAMS.map((e) => ({ ...e, categoryPoints: categoryPoints(e) }) as unknown as ExamListItem);
  for (const m of items.filter((e) => e.kind !== "practice")) {
    const practice = items.filter((e) => e.kind === "practice" && e.subject === m.subject);
    const lost = Object.entries(m.categoryPoints ?? {}).map(([k, v]) => part(k, 0, v));
    if (practice.length) assert.ok(reviewPicks(lost, practice, {}).length > 0, m.id);
  }
});
