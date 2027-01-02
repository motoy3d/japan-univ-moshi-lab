import assert from "node:assert/strict";
import fs from "node:fs";
import test from "node:test";
import { EXAMS } from "../content/index";
import { SUBJECT_LABELS, SUBJECT_LINE } from "../shared/subjects";

test("公開している科目が、題名・共有用の説明にすべて出ている", () => {
  assert.deepEqual(new Set(EXAMS.map((e) => e.subject)), new Set(Object.keys(SUBJECT_LABELS)));
  const html = fs.readFileSync("web/index.html", "utf8");
  const pick = (re: RegExp) => html.match(re)?.[1] ?? "";
  for (const text of [pick(/<title>(.*?)<\/title>/), pick(/og:title" content="(.*?)"/), pick(/og:image:alt" content="(.*?)"/)]) assert.ok(text.includes(SUBJECT_LINE), text);
  const desc = pick(/name="description" content="(.*?)"/);
  for (const label of Object.values(SUBJECT_LABELS)) assert.ok(desc.includes(label), `${label}: ${desc}`);
});
