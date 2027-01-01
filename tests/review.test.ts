// 問題の間違いを止める仕組みそのものの検査（実際に起きた誤りを、もう一度起こして止まることを確かめる）
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import path from "node:path";
import { test } from "node:test";
import { EXAMS, findExam } from "../content/index";
import { items, loadReviews, reviewHash, solveHash, unreviewed } from "../scripts/review-lib";

const exam = () => structuredClone(findExam("keio-shogaku-eigo-01")!);
const ids = (e: ReturnType<typeof exam>) => unreviewed(e, loadReviews(e.id)).map((u) => u.item.question.id);

test("確認の記録: 公開する全問に、いまの中身と一致する印がある", () => {
  for (const e of EXAMS) assert.deepEqual(unreviewed(e, loadReviews(e.id)).map((u) => u.item.question.id), [], e.id);
});

test("確認の記録: 解説・選択肢・正解を1文字でも変えると、その設問が未確認に戻る", () => {
  const change = (f: (q: ReturnType<typeof items>[number]["question"]) => void) => {
    const e = exam(), q = items(e)[4].question;
    f(q);
    return [ids(e), [q.id]];
  };
  for (const f of [(q: any) => (q.explanation += "。"), (q: any) => (q.choices[0] += "s"), (q: any) => (q.answer = (q.answer % 4) + 1)]) {
    const [got, want] = change(f);
    assert.deepEqual(got, want);
  }
});

test("確認の記録: 本文に段落を足すと、その大問の設問がすべて未確認に戻る", () => {
  const e = exam();
  e.sections[0].passage!.paragraphs.splice(1, 0, "A new paragraph.");
  assert.deepEqual(ids(e), e.sections[0].groups.flatMap((g) => g.questions.map((q) => q.id)));
});

test("解き直しの印は、解説だけの変更では消えない", () => {
  const a = items(exam())[0], b = items(exam())[0];
  b.question.explanation += "追記";
  assert.equal(solveHash(a), solveHash(b));
  assert.notEqual(reviewHash(a), reviewHash(b));
});

/** 原稿の番号の印（scripts/authoring/keio_shogaku_eigo.py） */
const fill = (text: string) => {
  const code = `import sys; sys.path.insert(0, "scripts"); from authoring.keio_shogaku_eigo import fill_numbers; print(fill_numbers(sys.argv[1], ["One cat sat.", "Two dogs ran.", "Two birds flew."], [3, 2, 1, 4], "t"))`;
  const r = spawnSync("python3", ["-B", "-c", code, text], { cwd: path.resolve(import.meta.dirname, ".."), encoding: "utf8" });
  return { ok: r.status === 0, out: (r.stdout + r.stderr).trim() };
};

test("原稿: 選択肢と段落の番号は、印から計算する", () => {
  assert.deepEqual(fill("{p:dogs ran}と一致する {c1}。"), { ok: true, out: "第2段落と一致する 3。" });
});

test("原稿: 番号を直接書いた解説、本文にない・複数の段落にある根拠は、生成を止める", () => {
  for (const t of ["3 が一致。", "第5段落と一致。", "次の段落の内容。", "{p:no such text}と一致。", "{p:Two}と一致。", "{c5} が一致。"]) assert.equal(fill(t).ok, false, t);
});
