// 問題の確認記録をつける: npm run review -- <命令>
//   status                                 確認と解き直しの状況
//   show <模試ID> [設問ID...]               確認が必要な設問を、本文・選択肢・正解・解説つきで表示
//   sign <模試ID> <確認者> <設問ID...|all>   読んで確かめた設問に印を付ける（読まずに付けない）
//   packet <模試ID>                         正解・解説を除いた問題（正解を知らない人・AI に解かせる）
//   compare <模試ID> <解答者> <解答.json>    解答 {"設問ID": 番号または語句} を正解と比べ、一致した設問に印を付ける
import fs from "node:fs";
import { EXAMS, findExam } from "../content/index";
import { isCorrect } from "../shared/scoring";
import { items, loadReviews, reviewHash, saveReviews, solvedCount, solveHash, unreviewed, type Item } from "./review-lib";

const [cmd = "status", id = "", who = "", ...rest] = process.argv.slice(2);
const today = new Date().toISOString().slice(0, 10);
const die = (m: string): never => {
  console.error(m);
  process.exit(1);
};
const exam = () => findExam(id) ?? die(`模試 ${id} がない`);

function print(list: Item[], key: boolean) {
  let section: unknown, group: unknown;
  for (const { section: s, group: g, question: q } of list) {
    if (s !== section) {
      console.log(`\n===== 大問 ${s.label} =====\n${s.instruction}`);
      s.passage?.paragraphs.forEach((p, i) => console.log(`[第${i + 1}段落] ${p}`));
      if (s.passage?.notes) console.log(`（注）${s.passage.notes.join(" / ")}`);
    }
    if (g !== group) {
      if (g.instruction) console.log(`\n${g.instruction}`);
      g.passage?.paragraphs.forEach((p) => console.log(p));
      if (g.wordBox) console.log(`語群: ${g.wordBox.join(", ")}`);
      if (g.choices) console.log(`語群: ${g.choices.map((c, i) => `${i + (g.choiceStart ?? 1)}.${c}`).join("  ")}`);
    }
    [section, group] = [s, g];
    console.log(`\n● ${q.id} ${q.label ?? `(${q.no})`} ${q.prompt ?? ""}`);
    if (q.figure) console.log(`   図: web/public${q.figure.src}`);
    q.choices?.forEach((c, i) => console.log(`   ${i + 1}. ${c}`));
    if (key) console.log(`   正解: ${q.digits ? q.answer : typeof q.answer === "number" ? `${q.answer}. ${(q.choices ?? g.choices)?.[q.answer - 1]}` : q.answer.join(" / ")}\n   解説: ${q.explanation}`);
  }
}

if (cmd === "status") {
  for (const e of EXAMS) {
    const r = loadReviews(e.id), n = items(e).length;
    console.log(`${e.id}: 確認 ${n - unreviewed(e, r).length}/${n}　解き直しで一致 ${solvedCount(e, r)}/${n}`);
  }
} else if (cmd === "show") {
  const ids = [who, ...rest].filter(Boolean), e = exam();
  print(ids.length ? items(e).filter((it) => ids.includes(it.question.id)) : unreviewed(e, loadReviews(id)).map((u) => u.item), true);
} else if (cmd === "packet") {
  print(items(exam()), false);
} else if (cmd === "sign") {
  if (!who || !rest.length) die("確認者と設問ID（または all）を指定する");
  const e = exam(), r = loadReviews(id), all = items(e);
  for (const x of rest) if (x !== "all" && !all.some((it) => it.question.id === x)) die(`設問 ${x} がない`);
  // すでに有効な印は、だれがいつ確認したかを残すため上書きしない
  const todo = unreviewed(e, r).map((u) => u.item).filter((it) => rest.includes("all") || rest.includes(it.question.id));
  for (const it of todo) (r.questions[it.question.id] ??= {}).reviewed = { hash: reviewHash(it), by: who, date: today };
  saveReviews(e, r);
  console.log(`${id}: ${todo.length}問に確認の印を付けた`);
} else if (cmd === "compare") {
  const e = exam(), r = loadReviews(id), got = JSON.parse(fs.readFileSync(rest[0] ?? die("解答のファイルを指定する"), "utf8"));
  let ng = 0, ok = 0;
  for (const it of items(e)) {
    const q = it.question;
    if (q.selfGrade) continue;
    // 語群の番号は 11 などから始まるので、選択肢の順番に直す
    const raw = got[q.id], a = q.kind === "mark" && raw != null ? Number(raw) - ((it.group.choiceStart ?? 1) - 1) : raw;
    const entry = (r.questions[q.id] ??= {});
    if (a != null && isCorrect(q, a)) {
      entry.solved = { hash: solveHash(it), by: who, date: today };
      ok++;
    } else {
      delete entry.solved;
      ng++;
      console.log(`✗ ${q.id}: 解答 ${raw ?? "なし"} ／ 登録の正解 ${typeof q.answer === "number" ? q.answer + (it.group.choiceStart ?? 1) - 1 : q.answer.join(" / ")}`);
    }
  }
  saveReviews(e, r);
  console.log(`${id}: 一致 ${ok}、不一致 ${ng}（不一致は、問題が悪いのか解答者の誤りかを1問ずつ確かめる）`);
} else die(`命令 ${cmd} がない`);
