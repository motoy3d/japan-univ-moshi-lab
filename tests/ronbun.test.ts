// 論文テスト（慶應商）の形式: 数値をマークする設問・接続語・抜き出し
import { test } from "node:test";
import assert from "node:assert/strict";
import { findExam } from "../content/index";
import { allQuestions, autoMaxScore, isCorrect, markColumns, scoreExam, stripAnswers, usesDigitMarks } from "../shared/scoring";

const exam = findExam("keio-shogaku-ronbun-01")!;
const qs = allQuestions(exam);

test("解答欄は、語群2列・接続語1列・数値は桁数ぶんで、通しの番号になる", () => {
  assert.ok(usesDigitMarks(exam));
  assert.ok(!usesDigitMarks(findExam("keio-shogaku-sekaishi-01")!));
  const cols = markColumns(exam);
  assert.deepEqual(cols.flatMap((c) => c.cols), Array.from({ length: 53 }, (_, i) => i + 1));
  const three = cols.find((c) => c.q.answer === 175)!;
  assert.deepEqual([three.cols, three.q.label], [[17, 18, 19], "17-19"]);
  assert.equal(cols.find((c) => c.q.label === "A")!.cols[0], 13);
});

test("数値の設問は、数そのもので採点する（上の位の 0 は付けても同じ）", () => {
  const nine = qs.find((q) => q.digits === 2 && q.answer === 9)!;
  assert.ok(isCorrect(nine, 9));
  assert.ok(isCorrect(nine, "09"));
  assert.ok(!isCorrect(nine, 90));
  assert.ok(!isCorrect(nine, null));
  assert.ok(!isCorrect(nine, ""));
});

test("全問正解で自動採点の満点になり、論述は含まれない", () => {
  const r = scoreExam(exam, Object.fromEntries(qs.map((q) => [q.id, typeof q.answer === "number" ? q.answer : q.answer[0]])));
  assert.equal(r.score, autoMaxScore(exam));
  assert.equal(r.score + qs.filter((q) => q.selfGrade).reduce((t, q) => t + q.points, 0), exam.totalPoints);
});

test("受験前のデータに桁数は残り、正解・解説は残らない", () => {
  const s = JSON.stringify(stripAnswers(exam));
  assert.match(s, /"digits":3/);
  assert.ok(!/"answer"|"explanation"/.test(s));
});
