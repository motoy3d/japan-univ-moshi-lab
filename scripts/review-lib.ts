// 問題の確認記録（content/reviews/<模試ID>.json）。
// 設問ごとに「確認したときの中身の印」を残し、あとから本文・選択肢・正解・解説のどれかが変わったら、確認をやり直すまで公開できなくする。
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import type { ExamWithKey } from "../shared/types";

type Section = ExamWithKey["sections"][number];
type Group = Section["groups"][number];
export type Question = Group["questions"][number];
export interface Item { section: Section; group: Group; question: Question }
interface Mark { hash: string; by: string; date: string }
export interface Reviews { questions: Record<string, { reviewed?: Mark; solved?: Mark }> }

const root = path.resolve(import.meta.dirname, "..");
const sha = (v: unknown) => crypto.createHash("sha256").update(JSON.stringify(v)).digest("hex").slice(0, 16);
const figure = (q: Question) => {
  if (!q.figure) return null;
  const f = path.join(root, "web/public", q.figure.src);
  return [q.figure, fs.existsSync(f) ? sha(fs.readFileSync(f, "utf8")) : "missing"];
};

export const items = (exam: ExamWithKey): Item[] =>
  exam.sections.flatMap((section) => section.groups.flatMap((group) => group.questions.map((question) => ({ section, group, question }))));

/** 受験者に見えるもの（本文を含む）と正解。本文が変われば、その本文の設問すべての印が変わる */
export function solveHash({ section, group, question: q }: Item) {
  const text = (p: Section["passage"]) => (p ? [p.label, p.title, p.paragraphs, p.notes, p.source] : null);
  return sha([
    section.label, section.instruction, section.example, text(section.passage),
    group.instruction, text(group.passage), group.wordBox, group.wordForms, group.choices, group.choiceStart,
    q.kind, q.no, q.label, q.prompt, q.choices, q.maxChars, q.selfGrade, q.points, figure(q), q.answer,
    ...(q.digits ? [q.digits] : []), // ない設問では、これまでの印を変えない
  ]);
}
/** solveHash に解説を加えたもの */
export const reviewHash = (it: Item) => sha([solveHash(it), it.question.explanation]);

const file = (id: string) => path.join(root, "content/reviews", `${id}.json`);
export const loadReviews = (id: string): Reviews => (fs.existsSync(file(id)) ? JSON.parse(fs.readFileSync(file(id), "utf8")) : { questions: {} });
export function saveReviews(exam: ExamWithKey, r: Reviews) {
  const rows = items(exam).filter((it) => r.questions[it.question.id]).map((it) => `    ${JSON.stringify(it.question.id)}: ${JSON.stringify(r.questions[it.question.id])}`);
  fs.mkdirSync(path.dirname(file(exam.id)), { recursive: true });
  fs.writeFileSync(file(exam.id), `{\n  "questions": {\n${rows.join(",\n")}\n  }\n}\n`);
}

/** 確認が済んでいない、または確認のあとで中身が変わった設問 */
export function unreviewed(exam: ExamWithKey, r: Reviews) {
  return items(exam).flatMap((it) => {
    const m = r.questions[it.question.id]?.reviewed;
    return m?.hash === reviewHash(it) ? [] : [{ item: it, reason: m ? "確認のあとで中身が変わった" : "確認の記録がない" }];
  });
}
export const solvedCount = (exam: ExamWithKey, r: Reviews) =>
  items(exam).filter((it) => r.questions[it.question.id]?.solved?.hash === solveHash(it)).length;
