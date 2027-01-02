// 本番に近づける機能: 試験監督モード、1日通し模試、公表値との比較
import assert from "node:assert/strict";
import test from "node:test";
import { EXAMS } from "../content/index";
import { OFFICIAL_RESULTS } from "../content/official-results";
import { attemptIn, defaultPick, timetable } from "../web/src/fullmock";
import { dueCue, minutesTaken, phaseOf } from "../web/src/proctor";
import { fullScore } from "../web/src/selfgrade";

const MIN = 60_000;
const t0 = Date.parse("2027-01-31T01:00:00Z");

test("時間割は3科目・400点で、どの模試の試験時間・満点とも合う", () => {
  const slots = timetable();
  assert.deepEqual(slots.map((s) => s.subject), ["英語", "世界史", "論文テスト"]);
  assert.equal(slots.reduce((t, s) => t + s.points, 0), 400);
  const min = (x: string) => Number(x.split(":")[0]) * 60 + Number(x.split(":")[1]);
  for (const s of slots) {
    const mocks = EXAMS.filter((e) => e.kind !== "practice" && e.subject === s.subject);
    assert.ok(mocks.length > 0, s.subject);
    for (const e of mocks) {
      assert.equal(e.durationMin, min(s.end) - min(s.start), e.id);
      assert.equal(e.totalPoints, s.points, e.id);
    }
  }
});

test("公表値: 模試のある科目に平均があり、値が満点を超えない", () => {
  for (const o of OFFICIAL_RESULTS) {
    for (const e of EXAMS.filter((x) => x.university === o.university && x.faculty === o.faculty)) assert.equal(o.means[e.subject]?.max, EXAMS.find((m) => m.kind !== "practice" && m.subject === e.subject)?.totalPoints, e.subject);
    for (const m of Object.values(o.means)) assert.ok(m.mean < m.max);
    for (const m of o.methods) assert.ok(m.pass < o.total);
  }
});

test("試験監督: 開始待ち・試験中・終了と、かかった分", () => {
  const s = { startedAt: t0 };
  assert.equal(phaseOf(null, t0, 90), "ready");
  assert.equal(phaseOf(s, t0 - 1, 90), "waiting");
  assert.equal(phaseOf(s, t0, 90), "running");
  assert.equal(phaseOf(s, t0 + 90 * MIN, 90), "ended");
  assert.equal(minutesTaken(s, t0 + 300 * MIN, 90), 90);
  assert.equal(minutesTaken({ ...s, endedAt: t0 + 72 * MIN }, t0 + 73 * MIN, 90), 72);
  assert.equal(minutesTaken(s, t0 + MIN, 90), null);
});

test("試験監督: 合図は1回ずつ。眠っていて遅れた「残り10分」は鳴らさず、「終了」は必ず鳴らす", () => {
  assert.equal(dueCue(t0 - 1, t0, t0, 90), "start");
  assert.equal(dueCue(t0, t0 + 250, t0, 90), null);
  assert.equal(dueCue(t0 + 80 * MIN - 100, t0 + 80 * MIN + 100, t0, 90), "ten");
  assert.equal(dueCue(t0 + 70 * MIN, t0 + 85 * MIN, t0, 90), null);
  assert.equal(dueCue(t0 + 70 * MIN, t0 + 120 * MIN, t0, 90), "end");
});

test("論述は、0点を付けたものと未採点を区別して足す", () => {
  const essays = [{ id: "e1", points: 4 }, { id: "e2", points: 3 }];
  assert.deepEqual(fullScore({ score: 60, maxScore: 93 }, essays, { e1: 0 }), { score: 60, max: 97, pending: 3 });
  assert.deepEqual(fullScore({ score: 60, maxScore: 93 }, essays, { e1: 4, e2: 1 }), { score: 65, max: 100, pending: 0 });
});

test("通し模試: 未受験の新しい回を選び、始めたあとの最初の受験だけを数える", () => {
  const exams = EXAMS as never;
  assert.equal(defaultPick(exams, "英語", () => false), "keio-shogaku-eigo-05");
  assert.equal(defaultPick(exams, "英語", (id) => id === "keio-shogaku-eigo-05"), "keio-shogaku-eigo-04");
  assert.equal(defaultPick(exams, "論文テスト", () => true), EXAMS.filter((e) => e.kind !== "practice" && e.subject === "論文テスト").at(-1)?.id);
  const at = (id: string, m: number) => ({ id, examId: "x", createdAt: new Date(t0 + m * MIN).toISOString() });
  const run = { startedAt: t0, examIds: ["x"] };
  assert.equal(attemptIn(run, "x", [at("redo", 300), at("main", 100), at("old", -60)])?.id, "main");
  assert.equal(attemptIn(run, "x", [at("old", -60)]), undefined);
});
