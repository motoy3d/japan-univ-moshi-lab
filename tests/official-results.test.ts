// 本番との比較: 大学の公表値と、論述の自己採点を含めた得点
import assert from "node:assert/strict";
import test from "node:test";
import { EXAMS } from "../content/index";
import { OFFICIAL_RESULTS } from "../content/official-results";
import { fullScore } from "../web/src/selfgrade";

test("公表値: 模試のある科目に平均があり、値が満点を超えない", () => {
  for (const o of OFFICIAL_RESULTS) {
    for (const e of EXAMS.filter((x) => x.university === o.university && x.faculty === o.faculty)) assert.equal(o.means[e.subject]?.max, EXAMS.find((m) => m.kind !== "practice" && m.subject === e.subject)?.totalPoints, e.subject);
    for (const m of Object.values(o.means)) assert.ok(m.mean < m.max);
    for (const m of o.methods) assert.ok(m.pass < o.total);
  }
});

test("論述は、0点を付けたものと未採点を区別して足す", () => {
  const essays = [{ id: "e1", points: 4 }, { id: "e2", points: 3 }];
  assert.deepEqual(fullScore({ score: 60, maxScore: 93 }, essays, { e1: 0 }), { score: 60, max: 97, pending: 3 });
  assert.deepEqual(fullScore({ score: 60, maxScore: 93 }, essays, { e1: 4, e2: 1 }), { score: 65, max: 100, pending: 0 });
});
