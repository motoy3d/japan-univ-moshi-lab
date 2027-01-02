// 模試データの整合性チェック: npm run validate
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { EXAMS } from "../content/index";
import { allQuestions, markColumns, normalizeWritten } from "../shared/scoring";
import { CATEGORY_LABELS } from "../shared/types";
import { ADMISSIONS } from "../content/admissions";
import { findExam } from "../content/index";
import { loadReviews, solvedCount, unreviewed } from "./review-lib";

let errors = 0;
const here = path.dirname(fileURLToPath(import.meta.url));

interface Profile {
  totalPoints: number;
  durationMin: number;
  markQuestions: number;
  writeQuestions: number;
  choicesPerMark: number;
  longPassages: { sections: string[]; wordsEach: [number, number]; wordsTotal: [number, number]; questionTypes: Record<string, [number, number]> };
  sections: { label: string; kind: string; mark: [number, number]; write: number; words?: [number, number]; wordsEach?: [number, number] }[];
}

const countWords = (paras: string[] = []) =>
  paras.join(" ").replace(/\{\{[buw]:\w+\|?/g, " ").replace(/\}\}/g, " ").split(/\s+/).filter(Boolean).length;
const inRange = (v: number, [lo, hi]: [number, number]) => v >= lo && v <= hi;

function checkProfile(exam: (typeof EXAMS)[number], qs: ReturnType<typeof allQuestions<(typeof EXAMS)[number]["sections"][number]["groups"][number]["questions"][number]>>) {
  const file = path.join(here, "../content/profiles", `${exam.profile}.json`);
  if (!fs.existsSync(file)) return fail(exam.id, `プロファイル ${exam.profile} が見つからない`);
  const raw = JSON.parse(fs.readFileSync(file, "utf8"));
  if (raw.format === "history-blank-bank") return checkHistoryProfile(exam, raw as HistoryProfile);
  if (raw.format === "ronbun") return checkRonbunProfile(exam, raw as RonbunProfile);
  const pr: Profile = raw;
  const tag = `プロファイル ${exam.profile}`;
  if (exam.totalPoints !== pr.totalPoints || exam.durationMin !== pr.durationMin) fail(exam.id, `${tag}: 配点・試験時間が違う`);
  const marks = qs.filter((q) => q.kind === "mark"), writes = qs.filter((q) => q.kind === "write");
  if (marks.length !== pr.markQuestions || writes.length !== pr.writeQuestions)
    fail(exam.id, `${tag}: 設問数 マーク${marks.length}/記述${writes.length}（基準 ${pr.markQuestions}/${pr.writeQuestions}）`);
  for (const q of marks) if (q.choices?.length !== pr.choicesPerMark) fail(exam.id, `${tag}: ${q.id} の選択肢が${pr.choicesPerMark}つでない`);
  if (exam.sections.map((s) => s.label).join(",") !== pr.sections.map((s) => s.label).join(","))
    return fail(exam.id, `${tag}: 大問の並びが違う`);
  let longTotal = 0;
  const typeCount: Record<string, number> = {};
  pr.sections.forEach((ps, i) => {
    const s = exam.sections[i];
    const sq = s.groups.flatMap((g) => g.questions);
    const m = sq.filter((q) => q.kind === "mark").length, w = sq.filter((q) => q.kind === "write").length;
    if (!inRange(m, ps.mark) || w !== ps.write) fail(exam.id, `${tag}: 大問${s.label} の設問数 ${m}/${w}`);
    if (ps.kind === "long") {
      const wc = countWords(s.passage?.paragraphs);
      longTotal += wc;
      if (!inRange(wc, pr.longPassages.wordsEach)) fail(exam.id, `${tag}: 大問${s.label} の語数 ${wc}（基準 ${pr.longPassages.wordsEach.join("〜")}）`);
      if (s.groups.length !== 2 || s.groups[0].questions.some((q) => q.prompt) || s.groups[1].questions.some((q) => !q.prompt))
        fail(exam.id, `${tag}: 大問${s.label} は (i) 空所 → (ii) その他 の2グループにする`);
      for (const q of sq) {
        const k = q.category === "logic" || q.category === "vocab" ? "logic+vocab" : q.category;
        typeCount[k] = (typeCount[k] ?? 0) + 1;
      }
    }
    if (ps.words && !inRange(countWords(s.passage?.paragraphs), ps.words)) fail(exam.id, `${tag}: 大問${s.label} の語数が基準外`);
    if (ps.wordsEach) for (const g of s.groups) if (!inRange(countWords(g.passage?.paragraphs), ps.wordsEach)) fail(exam.id, `${tag}: 大問${s.label} の短文の語数が基準外（${countWords(g.passage?.paragraphs)}語）`);
  });
  if (!inRange(longTotal, pr.longPassages.wordsTotal)) fail(exam.id, `${tag}: 長文の総語数 ${longTotal}`);
  for (const [k, range] of Object.entries(pr.longPassages.questionTypes))
    if (!inRange(typeCount[k] ?? 0, range)) fail(exam.id, `${tag}: 長文の設問の種類 ${k} が ${typeCount[k] ?? 0} 問（基準 ${range.join("〜")}）`);
  console.log(`  ↳ ${tag} に適合（長文 計${longTotal}語、設問の種類 ${Object.entries(typeCount).map(([k, v]) => `${k}:${v}`).join(" ")}）`);
}
/** 世界史（語群から2桁の番号で選ぶ空欄＋記述・論述）の形式: profile.format === "history-blank-bank" */
interface HistoryProfile {
  format: "history-blank-bank";
  totalPoints: number;
  durationMin: number;
  choiceStart: number;
  sections: { label: string; blanks: [number, number]; writes: [number, number] }[];
  blanksTotal: [number, number];
  writesTotal: [number, number];
  essays: [number, number];
  essayChars: [number, number];
  yearBlanks: [number, number];
  bankSize: [number, number];
  passageChars: [number, number];
}
const countChars = (paras: string[] = []) => paras.join("").replace(/\{\{[bw]:[\wァ-ヶ]+\}\}/g, "").replace(/\{\{u:\w+\|/g, "").replace(/\}\}/g, "").length;

/** practice: 大問演習（大問ごとの形式だけを見る。合計・試験時間・大問の並びは見ない） */
function checkHistoryProfile(exam: (typeof EXAMS)[number], pr: HistoryProfile, practice = false) {
  const tag = `プロファイル ${exam.profile}`;
  if (!practice) {
    if (exam.totalPoints !== pr.totalPoints || exam.durationMin !== pr.durationMin) fail(exam.id, `${tag}: 配点・試験時間が違う`);
    if (exam.sections.map((s) => s.label).join(",") !== pr.sections.map((s) => s.label).join(","))
      return fail(exam.id, `${tag}: 大問の並びが違う`);
  } else if (!exam.practiceType) fail(exam.id, "practiceType（一覧の表示名）がない");
  let blanks = 0, writes = 0, essays = 0, years = 0;
  const pairs = practice
    ? exam.sections.map((s) => [pr.sections.find((x) => x.label === s.label), s] as const)
    : pr.sections.map((ps, i) => [ps, exam.sections[i]] as const);
  pairs.forEach(([ps, s]) => {
    if (!ps) return fail(exam.id, `大問${s.label} がプロファイルにない`);
    const [mg, wg] = s.groups;
    if (s.groups.length !== 2 || !mg.choices || mg.questions.some((q) => q.kind !== "mark") || wg.questions.some((q) => q.kind !== "write"))
      return fail(exam.id, `${tag}: 大問${s.label} は「問1 空欄（語群）」「問2以降 記述」の2グループにする`);
    if (mg.choiceStart !== pr.choiceStart) fail(exam.id, `${tag}: 大問${s.label} の語群の番号が ${pr.choiceStart} から始まっていない`);
    if (!inRange(mg.choices.length, pr.bankSize)) fail(exam.id, `${tag}: 大問${s.label} の語群 ${mg.choices.length}語（基準 ${pr.bankSize.join("〜")}）`);
    if ((pr.choiceStart + mg.choices.length - 1) > 99) fail(exam.id, `${tag}: 大問${s.label} の語群の番号が2桁に収まらない`);
    const nb = mg.questions.length, nw = wg.questions.length;
    if (!inRange(nb, ps.blanks)) fail(exam.id, `${tag}: 大問${s.label} の空欄 ${nb}（基準 ${ps.blanks.join("〜")}）`);
    if (!inRange(nw, ps.writes)) fail(exam.id, `${tag}: 大問${s.label} の記述 ${nw}（基準 ${ps.writes.join("〜")}）`);
    const chars = countChars(s.passage?.paragraphs);
    if (!inRange(chars, pr.passageChars)) fail(exam.id, `${tag}: 大問${s.label} の本文 ${chars}字（基準 ${pr.passageChars.join("〜")}）`);
    // 本文の空欄は (1)(2) の組のラベルで、マークシートの列と一致すること
    for (const q of mg.questions) if (q.label !== `${2 * q.no - 1}-${2 * q.no}`) fail(exam.id, `${q.id}: 空欄のラベルが ${2 * q.no - 1}-${2 * q.no} でない`);
    // 正解の語句が本文にそのまま出ていないか（答えが見えてしまう）
    const plain = (s.passage?.paragraphs ?? []).join("").replace(/\{\{b:\d+\}\}/g, "");
    for (const q of mg.questions) {
      const t = mg.choices[(q.answer as number) - 1];
      if (t && t.length >= 2 && !/^\d+$/.test(t) && plain.includes(t)) fail(exam.id, `${q.id}: 正解「${t}」が本文にそのまま出ている`);
      if (/^\d+$/.test(t ?? "")) years++;
    }
    for (const q of wg.questions) {
      if (!q.prompt) fail(exam.id, `${q.id}: 設問文がない`);
      if (q.selfGrade) {
        essays++;
        if (!q.maxChars || !inRange(q.maxChars, pr.essayChars)) fail(exam.id, `${q.id}: 論述の字数 ${q.maxChars}（基準 ${pr.essayChars.join("〜")}）`);
        if (q.maxChars && (q.answer as string[])[0].length > q.maxChars) fail(exam.id, `${q.id}: 模範解答が字数を超えている`);
      }
    }
    blanks += nb;
    writes += nw;
  });
  if (practice) {
    console.log(`  ↳ 大問演習（${exam.practiceType}）: ${tag} の大問の形式に適合（空欄 ${blanks}・記述 ${writes}（論述 ${essays}）、本文 ${exam.sections.map((s) => countChars(s.passage?.paragraphs)).join("/")}字）`);
    return;
  }
  if (!inRange(blanks, pr.blanksTotal)) fail(exam.id, `${tag}: 空欄の合計 ${blanks}（基準 ${pr.blanksTotal.join("〜")}）`);
  if (!inRange(writes, pr.writesTotal)) fail(exam.id, `${tag}: 記述の合計 ${writes}（基準 ${pr.writesTotal.join("〜")}）`);
  if (!inRange(essays, pr.essays)) fail(exam.id, `${tag}: 論述 ${essays}問（基準 ${pr.essays.join("〜")}）`);
  if (!inRange(years, pr.yearBlanks)) fail(exam.id, `${tag}: 年号・数値の空欄 ${years}（基準 ${pr.yearBlanks.join("〜")}）`);
  console.log(`  ↳ ${tag} に適合（空欄 ${blanks}・記述 ${writes}（論述 ${essays}）・年号 ${years}、本文 ${exam.sections.map((s) => countChars(s.passage?.paragraphs)).join("/")}字）`);
}

/** 論文テスト（日本語の文章＋語群・接続語・抜き出し・数値・短い論述）の形式: profile.format === "ronbun" */
interface RonbunProfile {
  format: "ronbun";
  totalPoints: number;
  durationMin: number;
  choiceStart: number;
  sections: { label: string; passageChars: [number, number]; questionGroups: [number, number]; bankBlanks: [number, number]; essays: [number, number]; required: string[] }[];
  bankSize: [number, number];
  essayChars: [number, number];
  markColumns: [number, number];
}
/** practice: 大問演習（大問ごとの形式だけを見る。合計・試験時間・大問の並びは見ない） */
function checkRonbunProfile(exam: (typeof EXAMS)[number], pr: RonbunProfile, practice = false) {
  const tag = `プロファイル ${exam.profile}`;
  if (practice) {
    if (!exam.practiceType) fail(exam.id, "practiceType（一覧の表示名）がない");
  } else {
    if (exam.totalPoints !== pr.totalPoints || exam.durationMin !== pr.durationMin) fail(exam.id, `${tag}: 配点・試験時間が違う`);
    if (exam.sections.map((s) => s.label).join(",") !== pr.sections.map((s) => s.label).join(",")) return fail(exam.id, `${tag}: 大問の並びが違う`);
  }
  const check = (name: string, v: number, r: [number, number]) => inRange(v, r) || fail(exam.id, `${tag}: ${name} ${v}（基準 ${r.join("〜")}）`);
  exam.sections.forEach((s) => {
    const ps = pr.sections.find((x) => x.label === s.label), at = `大問${s.label} の`;
    if (!ps) return fail(exam.id, `大問${s.label} がプロファイルにない`);
    const sq = s.groups.flatMap((g) => g.questions);
    check(`${at}本文の字数`, countChars(s.passage?.paragraphs), ps.passageChars);
    check(`${at}問の数`, s.groups.length, ps.questionGroups);
    for (const c of ps.required) if (!sq.some((q) => q.category === c)) fail(exam.id, `${tag}: ${at}設問に ${c} がない`);
    const bank = s.groups.filter((g) => g.choiceStart);
    if (bank.length !== 1 || bank[0].choiceStart !== pr.choiceStart) fail(exam.id, `${tag}: ${at}語群は1つ、番号は ${pr.choiceStart} から`);
    else {
      check(`${at}語群の語数`, bank[0].choices!.length, pr.bankSize);
      check(`${at}語群の空欄`, bank[0].questions.length, ps.bankBlanks);
      const plain = (s.passage?.paragraphs ?? []).join("").replace(/\{\{b:\d+\}\}/g, "□");
      for (const c of bank[0].choices!) if (plain.includes(c)) fail(exam.id, `${tag}: ${at}語群の「${c}」が本文にそのまま出ている`);
    }
    const essays = sq.filter((q) => q.selfGrade);
    check(`${at}論述`, essays.length, ps.essays);
    for (const q of essays) {
      check(`${q.id} の字数`, q.maxChars ?? 0, pr.essayChars);
      if ((q.answer as string[])[0].length > (q.maxChars ?? 0)) fail(exam.id, `${q.id}: 模範解答が字数を超えている`);
    }
    // 抜き出しの正解が、空欄を除いた本文にあり、字数が合っているか
    const text = (s.passage?.paragraphs ?? []).join("").replace(/\{\{[bw]:[^}]+\}\}/g, "□");
    for (const q of sq.filter((q) => q.category === "ron-extract"))
      for (const a of q.answer as string[]) if (!text.includes(a) || a.length !== q.maxChars) fail(exam.id, `${q.id}: 抜き出しの正解「${a}」が本文にないか、字数が合わない`);
  });
  const cols = markColumns(exam);
  if (!practice) check("マークの解答欄", cols.reduce((n, c) => n + c.cols.length, 0), pr.markColumns);
  // 表示する番号が、マークシートの列と一致すること（接続語は A〜）
  for (const { q, cols: c } of cols) {
    const want = c.length > 1 ? `${c[0]}-${c[c.length - 1]}` : String(c[0]);
    if (q.label !== want && !(c.length === 1 && /^[A-Z]$/.test(q.label ?? ""))) fail(exam.id, `${q.id}: ラベル ${q.label} が解答欄 ${want} と違う`);
  }
  console.log(`  ↳ ${tag} に適合（解答欄 ${cols.reduce((n, c) => n + c.cols.length, 0)}、本文 ${exam.sections.map((s) => countChars(s.passage?.paragraphs)).join("/")}字）`);
}

const fail = (examId: string, msg: string) => {
  errors++;
  console.error(`✗ [${examId}] ${msg}`);
};

/** 大問演習: 各大問がプロファイルの同じ大問の形式に合っているか（設問数・語数・(i)/(ii) の構成） */
function checkPracticeProfile(exam: (typeof EXAMS)[number]) {
  const file = path.join(here, "../content/profiles", `${exam.profile}.json`);
  if (!fs.existsSync(file)) return fail(exam.id, `プロファイル ${exam.profile} が見つからない`);
  const raw = JSON.parse(fs.readFileSync(file, "utf8"));
  if (raw.format === "history-blank-bank") return checkHistoryProfile(exam, raw as HistoryProfile, true);
  if (raw.format === "ronbun") return checkRonbunProfile(exam, raw as RonbunProfile, true);
  const pr: Profile = raw;
  if (!exam.practiceType) fail(exam.id, "practiceType（一覧の表示名）がない");
  for (const s of exam.sections) {
    const ps = pr.sections.find((x) => x.label === s.label);
    if (!ps) {
      fail(exam.id, `大問${s.label} がプロファイルにない`);
      continue;
    }
    const sq = s.groups.flatMap((g) => g.questions);
    const m = sq.filter((q) => q.kind === "mark").length, w = sq.filter((q) => q.kind === "write").length;
    if (!inRange(m, ps.mark) || w !== ps.write) fail(exam.id, `大問${s.label} の設問数 ${m}/${w}（基準 ${ps.mark.join("〜")}/${ps.write}）`);
    if (ps.kind === "long") {
      const wc = countWords(s.passage?.paragraphs);
      if (!inRange(wc, pr.longPassages.wordsEach)) fail(exam.id, `大問${s.label} の語数 ${wc}（基準 ${pr.longPassages.wordsEach.join("〜")}）`);
      if (s.groups.length !== 2 || s.groups[0].questions.some((q) => q.prompt) || s.groups[1].questions.some((q) => !q.prompt))
        fail(exam.id, `大問${s.label} は (i) 空所 → (ii) その他 の2グループにする`);
    }
    if (ps.words && !inRange(countWords(s.passage?.paragraphs), ps.words)) fail(exam.id, `大問${s.label} の語数が基準外`);
    if (ps.wordsEach) for (const g of s.groups) if (!inRange(countWords(g.passage?.paragraphs), ps.wordsEach)) fail(exam.id, `大問${s.label} の短文の語数が基準外（${countWords(g.passage?.paragraphs)}語）`);
  }
  console.log(`  ↳ 大問演習（${exam.practiceType}）: プロファイル ${exam.profile} の大問 ${exam.sections.map((s) => s.label).join("・")} に適合`);
}

for (const exam of EXAMS) {
  const qs = allQuestions(exam);
  const ids = new Set<string>();
  for (const q of qs) {
    if (ids.has(q.id)) fail(exam.id, `問題IDが重複: ${q.id}`);
    ids.add(q.id);
  }
  // 解答番号が 1 から連番か
  for (const kind of ["mark", "write"] as const) {
    const nos = qs.filter((q) => q.kind === kind).map((q) => q.no);
    nos.forEach((n, i) => {
      if (n !== i + 1) fail(exam.id, `${kind} の解答番号が連番でない: ${i + 1} の位置に ${n}`);
    });
  }
  const total = qs.reduce((s, q) => s + q.points, 0);
  if (total !== exam.totalPoints) fail(exam.id, `配点合計 ${total} ≠ 満点 ${exam.totalPoints}`);

  const tokensOf = (paras: string[] | undefined) => {
    const text = (paras ?? []).join("\n");
    return {
      marks: [...text.matchAll(/\{\{([bu]):(\d+)(?:\|[^}]*)?\}\}/g)].map((m) => Number(m[2])),
      writes: [...text.matchAll(/\{\{w:([a-zァ-ヶ]+)\}\}/g)].map((m) => m[1]),
    };
  };
  // 全訳: 段落の数と、空所・下線部の番号が英文と同じか
  const passages = exam.sections.flatMap((s) => [s.passage, ...s.groups.map((g) => g.passage)]).filter((p) => p !== undefined);
  if (passages.some((p) => p.translation))
    for (const p of passages) {
      const name = `「${p.paragraphs[0].slice(0, 30)}…」の訳`;
      if (p.translation?.length !== p.paragraphs.length) {
        fail(exam.id, `${name}: 段落の数が英文と違う（${p.translation?.length ?? 0} / ${p.paragraphs.length}）`);
        continue;
      }
      p.translation.forEach((ja, i) => {
        const marks = (t: string) => [...t.matchAll(/\{\{([buw]:\w+)/g)].map((m) => m[1]).sort().join(",");
        if (marks(ja) !== marks(p.paragraphs[i])) fail(exam.id, `${name}: 第${i + 1}段落の空所・下線部が英文と違う（${marks(ja)} / ${marks(p.paragraphs[i])}）`);
        if (/\{\{[buw]:\w+(\|\s*)?\}\}/.test(ja)) fail(exam.id, `${name}: 第${i + 1}段落に、訳のない空所がある`);
      });
    }
  for (const section of exam.sections) {
    const secTokens = tokensOf(section.passage?.paragraphs);
    const allMarkTokens = [...secTokens.marks];
    const allWriteTokens = [...secTokens.writes];
    for (const group of section.groups) {
      const gTokens = tokensOf(group.passage?.paragraphs);
      allMarkTokens.push(...gTokens.marks);
      allWriteTokens.push(...gTokens.writes);
      const iTokens = tokensOf([group.instruction]);
      allMarkTokens.push(...iTokens.marks);
      const tokens = [...secTokens.marks, ...gTokens.marks, ...iTokens.marks];
      const hasPassage = !!(section.passage || group.passage);
      for (const q of group.questions) {
        const choices = q.choices ?? group.choices;
        if (q.kind === "mark") {
          if (q.digits) {
            if (choices?.length) fail(exam.id, `${q.id}: 数値の設問に選択肢がある`);
            if (typeof q.answer !== "number" || !Number.isInteger(q.answer) || q.answer < 0 || q.answer >= 10 ** q.digits) fail(exam.id, `${q.id}: 正解 ${q.answer} が${q.digits}桁の数でない`);
          } else if (!choices?.length) fail(exam.id, `${q.id}: 選択肢がない`);
          else if (typeof q.answer !== "number" || q.answer < 1 || q.answer > choices.length)
            fail(exam.id, `${q.id}: 正解番号 ${q.answer} が選択肢の範囲外`);
          if (choices && new Set(choices).size !== choices.length) fail(exam.id, `${q.id}: 選択肢が重複`);
          // 設問文がない設問は本文中の空所・下線部と対応していること
          if (!q.prompt && hasPassage && !tokens.includes(q.no))
            fail(exam.id, `${q.id}: 本文に空所 {{b:${q.no}}} が見つからない`);
          // 下線部の設問は本文に下線部があること
          if (q.prompt?.includes(`underlined (${q.no})`) && !tokens.includes(q.no))
            fail(exam.id, `${q.id}: 本文に下線部 {{u:${q.no}|...}} が見つからない`);
        } else {
          if (!Array.isArray(q.answer) || q.answer.length === 0) fail(exam.id, `${q.id}: 記述の許容解答が空`);
          // 本文の記述空所 {{w:a}} と対応する設問（ラベルが英小文字）だけ照合する。世界史の「問2」などは設問文で問う
          if (hasPassage && q.label && /^[a-zァ-ヶ]+$/.test(q.label) && !allWriteTokens.includes(q.label) && !secTokens.writes.includes(q.label))
            fail(exam.id, `${q.id}: 本文に記述の空所 {{w:${q.label}}} が見つからない`);
        }
        if (!q.explanation) fail(exam.id, `${q.id}: 解説がない`);
        // 解説で同じ選択肢番号を二度挙げている = 正解の位置を入れ替えたときの番号の直し漏れ（「3 に同意するはず。…3 は逆」）
        if (q.kind === "mark" && choices?.length === 4) {
          const cited = [...q.explanation.matchAll(/(?<![0-9０-９第年（(\-,.])([1-4])(?=(?:・[1-4])*(?: ?[はがのを]|。| に| と))/g)].map((m) => m[1]);
          if (new Set(cited).size !== cited.length) fail(exam.id, `${q.id}: 解説の選択肢番号が重複している（${cited.join(",")}）`);
        }
        if (q.figure && !fs.existsSync(path.join(here, "../web/public", q.figure.src))) fail(exam.id, `${q.id}: 図 ${q.figure.src} が web/public にない`);
        if (q.figure && !q.figure.alt) fail(exam.id, `${q.id}: 図の説明（alt）がない`);
        if (!(q.category in CATEGORY_LABELS)) fail(exam.id, `${q.id}: 未定義の分野 ${q.category}`);
      }
      if (group.wordForms) {
        const keys = Object.keys(group.wordForms).sort().join(",");
        if (keys !== [...(group.wordBox ?? [])].sort().join(",")) fail(exam.id, `大問${section.label}: wordForms の語が語群と一致しない`);
        // 正解の語形はすべて、いずれかの語の語形として登録されていること（二回使用の判定が効くように）
        const forms = new Set(Object.values(group.wordForms).flat().map(normalizeWritten));
        for (const q of group.questions)
          if (q.kind === "write") for (const a of q.answer as string[]) if (!forms.has(normalizeWritten(a))) fail(exam.id, `${q.id}: 正解 ${a} が wordForms にない`);
      }
      if (group.wordBox) {
        const writes = group.questions.filter((q) => q.kind === "write");
        if (group.wordBox.length !== writes.length) fail(exam.id, `大問${section.label}: 語群の語数（${group.wordBox.length}）と設問数（${writes.length}）が違う`);
      }
      if (group.choices) {
        const answers = group.questions.map((q) => q.answer);
        if (new Set(answers).size !== answers.length) fail(exam.id, `大問${section.label}: 共通選択肢の正解が重複`);
      }
    }
    const secQs = section.groups.flatMap((g) => g.questions);
    for (const t of allMarkTokens)
      if (!secQs.some((q) => q.kind === "mark" && q.no === t)) fail(exam.id, `大問${section.label}: 本文の番号 ${t} に対応する設問がない`);
    for (const t of allWriteTokens)
      if (!secQs.some((q) => q.kind === "write" && q.label === t)) fail(exam.id, `大問${section.label}: 本文の記述空所 ${t} に対応する設問がない`);
    // 論文テストでは、本番と同じく一つの空欄が本文に二度出ることがある
    if (exam.profile !== "keio-shogaku-ronbun" && new Set(allMarkTokens).size !== allMarkTokens.length) fail(exam.id, `大問${section.label}: 本文の番号が重複`);
  }
  // 入試プロファイルへの適合（content/profiles/<profile>.json）
  if (exam.profile && exam.kind === "practice") checkPracticeProfile(exam);
  else if (exam.profile) checkProfile(exam, qs);

  // 正解の位置の偏り（4択で一つの番号に集中すると、当て推量で点が取れてしまう）
  const four = qs.filter((q) => q.kind === "mark" && (q.choices?.length ?? 0) === 4);
  const counts = [1, 2, 3, 4].map((n) => four.filter((q) => q.answer === n).length);
  if (four.length >= 20 && counts.some((c) => c === 0 || c / four.length > 0.4))
    fail(exam.id, `正解の位置が偏っている（1〜4: ${counts.join(" / ")}）`);
  console.log(`✓ ${exam.id}: マーク ${qs.filter((q) => q.kind === "mark").length} 問 / 記述 ${qs.filter((q) => q.kind === "write").length} 問 / ${total} 点`);
}
// 確認の記録: 一問ずつ確かめた印がない設問、確かめたあとで中身が変わった設問があれば公開させない
{
  let n = 0, solved = 0;
  for (const exam of EXAMS) {
    const r = loadReviews(exam.id);
    for (const { item, reason } of unreviewed(exam, r)) fail(exam.id, `${item.question.id}: ${reason}。npm run review -- show ${exam.id} で読んで確かめ、sign で印を付ける`);
    n += allQuestions(exam).length;
    solved += solvedCount(exam, r);
  }
  console.log(`  全${n}問のうち、正解を知らない解答者の答えと一致を確かめたもの: ${solved}問`);
}
// 模試と大問演習の重複: 同じ英文（本文・選択肢）が別の試験に出ていないか（演習で解いた英文が模試に再掲されると初見でなくなる）
{
  const N = 8;
  const grams = new Map<string, string>();
  const textOf = (e: (typeof EXAMS)[number]) =>
    e.sections.flatMap((s) => [
      ...(s.passage?.paragraphs ?? []),
      // 設問文（Which one of the following ... などの定型）は除き、本文と選択肢を比べる
      ...s.groups.flatMap((g) => [...(g.passage?.paragraphs ?? []), ...g.questions.flatMap((q) => q.choices ?? [])]),
    ]);
  for (const e of EXAMS) {
    const words = textOf(e)
      .join(" ")
      .replace(/\{\{[buw]:\w+\|?/g, " ")
      .toLowerCase()
      .replace(/[^a-z' ]+/g, " ")
      .split(/\s+/)
      .filter(Boolean);
    const seen = new Set<string>();
    let reported = 0;
    for (let i = 0; i + N <= words.length; i++) {
      const g = words.slice(i, i + N).join(" ");
      if (seen.has(g)) continue;
      seen.add(g);
      const other = grams.get(g);
      if (other && other !== e.id && reported++ < 3) fail(e.id, `${other} と同じ英文が出ている: 「${g}」`);
      if (!other) grams.set(g, e.id);
    }
  }
  console.log(`✓ 試験間の重複なし（${EXAMS.length}件、${N}語連続一致で検査）`);
}

// 日本語の本文（世界史など）の重複: 句読点・記号を除いて20字連続で同じ部分が別の試験にないか
{
  const N = 20;
  const grams = new Map<string, string>();
  for (const e of EXAMS) {
    const text = e.sections
      // 設問文は「〜字以内で記述しなさい」などの決まった言い回しが多いので、本文だけを比べる。段落の境目はまたがない
      .flatMap((s) => [...(s.passage?.paragraphs ?? []), ...s.groups.flatMap((g) => g.passage?.paragraphs ?? [])])
      .join("｜")
      .replace(/\{\{[buw]:\w+\|?/g, "")
      .replace(/\}\}/g, "")
      .replace(/[^぀-ヿ一-龯々ー0-9０-９｜]/g, "");
    const seen = new Set<string>();
    let reported = 0;
    for (let i = 0; i + N <= text.length; i++) {
      const g = text.slice(i, i + N);
      if (g.includes("｜") || seen.has(g)) continue;
      seen.add(g);
      const other = grams.get(g);
      if (other && other !== e.id && reported++ < 3) fail(e.id, `${other} と同じ日本語の文が出ている: 「${g}」`);
      if (!other) grams.set(g, e.id);
    }
  }
  console.log(`✓ 日本語の本文の重複なし（${N}字連続一致で検査）`);
}

// 志望校データ: 日付の形式・模試 ID の存在・年度切れ
const DATE = /^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2})?$/;
const today = new Date().toISOString().slice(0, 10);
for (const a of ADMISSIONS) {
  for (const f of a.faculties) {
    if (!f.stages.length) fail(a.id, `${f.id}: 試験日がない`);
    for (const st of f.stages) {
      if (!DATE.test(st.date) || (st.result && !DATE.test(st.result))) fail(a.id, `${f.id}: 日付の形式が不正`);
      for (const pd of st.periods) if (!/^\d{1,2}:\d{2}$/.test(pd.start) || !/^\d{1,2}:\d{2}$/.test(pd.end)) fail(a.id, `${f.id}: 時刻の形式が不正`);
    }
    for (const id of f.mockExamIds) if (!findExam(id)) fail(a.id, `${f.id}: 模試 ${id} が存在しない`);
    if (!f.methods.length) fail(a.id, `${f.id}: 受験方式がない`);
  }
  const last = a.faculties.flatMap((f) => f.stages.map((st) => st.date)).sort().at(-1)!;
  if (last < today) console.warn(`⚠ [${a.id}] ${a.year}年度の日程はすべて終了しています。新年度の要項で更新してください（出典: ${a.source.url}）`);
  console.log(`✓ ${a.id}: ${a.year}年度 ${a.faculties.length}学部（${a.source.checkedAt} 確認）`);
}

if (errors) {
  console.error(`${errors} 件のエラー`);
  process.exit(1);
}
