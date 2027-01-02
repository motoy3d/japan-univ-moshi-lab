import { isHomeScreenApp, PrintButton } from "../components/PrintButton";
import { useSerifFont } from "../fonts";
import { Fragment, useEffect, useState, type ReactNode } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";
import { api } from "../api";
import { useAsync } from "../hooks";
import { renderMarkup, splitSpeaker } from "../components/PassageText";
import { FigureView } from "../components/FigureView";
import { allQuestions, choiceNumber, markColumns, questionLabel, usesTwoDigitMarks } from "../../../shared/scoring";
import type { Exam, Passage, Question, QuestionGroup } from "../../../shared/types";

type Paper = "A4" | "B5";
const PARTS = [
  ["cover", "表紙"],
  ["booklet", "問題"],
  ["mark", "解答用紙A（マーク）"],
  ["write", "解答用紙B（記述）"],
] as const;
type Part = (typeof PARTS)[number][0];

/** 用紙サイズに応じた @page ルール（ページ番号は本文のみ） */
export function pageCss(paper: Paper, large = false) {
  const m = large ? "12mm 11mm 14mm" : paper === "A4" ? "20mm 18mm 22mm" : "16mm 15mm 18mm";
  return `
@page { size: ${paper} portrait; margin: ${m};
  @bottom-center { content: "— " counter(page) " —"; font-family: "Tinos", "Times New Roman", serif; font-size: 9pt; } }
@page :first { @bottom-center { content: none; } }
@page answer-sheet { @bottom-center { content: none; } }
@page mark-sheet { size: ${paper} landscape; margin: 8mm; @bottom-center { content: none; } }
`;
}

export function PrintPage() {
  useSerifFont();
  const { id = "" } = useParams();
  const [params, setParams] = useSearchParams();
  const exam = useAsync(() => api.exam(id), [id]);
  const [paper, setPaper] = useState<Paper>((params.get("paper") as Paper) === "B5" ? "B5" : "A4");
  const initParts = (params.get("parts")?.split(",") as Part[] | undefined) ?? ["cover", "booklet", "mark", "write"];
  const [parts, setParts] = useState<Set<Part>>(new Set(initParts));
  // 文字を大きく: 1枚に2ページ並べて印刷したり、スマホ・タブレットで読んだりするとき用
  const [large, setLarge] = useState(params.get("text") === "large");

  useEffect(() => {
    setParams({ paper, parts: [...parts].join(","), ...(large ? { text: "large" } : {}) }, { replace: true });
  }, [paper, parts, large, setParams]);

  useEffect(() => {
    if (exam.data) document.title = `${exam.data.edition} ${exam.data.title}`;
  }, [exam.data]);

  if (exam.error) return <div className="container"><p className="error">{exam.error}</p></div>;
  if (!exam.data) return <div className="container"><p className="muted">読み込み中…</p></div>;
  const e = exam.data;
  // ホーム画面のアプリでは、できあがった PDF を共有する。用紙や中身は選べない
  const app = isHomeScreenApp();
  const toggle = (p: Part) =>
    setParts((s) => {
      const n = new Set(s);
      if (n.has(p)) n.delete(p);
      else n.add(p);
      return n;
    });

  return (
    <div className={`paper-${paper} ${large ? "large-print" : ""}`}>
      <style>{pageCss(paper, large)}</style>
      <div className="print-toolbar no-print">
        <Link to={`/exams/${id}`} className="btn" style={{ minHeight: 36 }}>←</Link>
        {!app && <label>
          用紙
          <select value={paper} onChange={(ev) => setPaper(ev.target.value as Paper)}>
            <option value="A4">A4</option>
            <option value="B5">B5</option>
          </select>
        </label>}
        <label>
          <input type="checkbox" checked={large} onChange={() => setLarge((v) => !v)} /> 文字を大きく
        </label>
        {!app && PARTS.map(([k, label]) => (
          <label key={k}>
            <input type="checkbox" checked={parts.has(k)} onChange={() => toggle(k)} /> {label}
          </label>
        ))}
        <PrintButton pdf={`${id}${large ? "-large" : ""}`} />
        <span className="small muted" style={{ width: "100%" }}>
          {app ? "表紙・問題・解答用紙が入った A4 の PDF です。共有の画面で「プリント」か「“ファイル”に保存」を選びます。" : <>印刷ダイアログで送信先を「PDFに保存」にするとPDFになります。「ヘッダーとフッター」はオフ、倍率は100%を推奨（Chrome / Edge 推奨）。</>}
        </span>
      </div>
      <div className="print-stage" data-testid="print-stage">
        {parts.has("cover") && (
          <div className="sheet"><Cover exam={e} /></div>
        )}
        {parts.has("booklet") && (
          <div className="sheet"><Booklet exam={e} /></div>
        )}
        {parts.has("mark") &&
          Array.from({ length: markSheetPages(e) }, (_, pg) => (
            <div className="sheet landscape" key={pg}><MarkSheet exam={e} page={pg} /></div>
          ))}
        {parts.has("write") && (
          <div className="sheet"><WriteSheet exam={e} /></div>
        )}
      </div>
    </div>
  );
}

/* ---------------- 表紙 ---------------- */
function Cover({ exam }: { exam: Exam }) {
  return (
    <div className="booklet cover">
      <div className="cover-top">
        <span>{exam.edition}　{exam.university} {exam.faculty} 予想模試</span>
        <span>{exam.faculty}</span>
      </div>
      <div className="subject">{exam.subject}</div>
      <div className="subtitle">（ 問 題 ）</div>
      <div className="time">試験時間 <b>{exam.durationMin}分</b>　　配点 {exam.totalPoints}点</div>
      <div className="notes-box">
        <h4>注意事項</h4>
        <ol>
          {exam.coverNotes.map((n, i) => <li key={i}>{n}</li>)}
        </ol>
      </div>
      <div className="id-boxes">
        <div className="id-box"><span>受験番号</span><div /></div>
        <div className="id-box name"><span>氏　名</span><div /></div>
      </div>
      <div className="disclaimer">{exam.disclaimer}</div>
    </div>
  );
}

/* ---------------- 問題本文 ---------------- */
function Booklet({ exam }: { exam: Exam }) {
  // 2桁の語群番号で答える空欄は、本文に (1)(2) のように解答欄の組を示す
  // 接続語の空欄（A）のように名前の付いたものは、枠で囲まずに名前を示す
  const columns = new Map(markColumns(exam).map((c) => [c.q.no, c]));
  const blank = usesTwoDigitMarks(exam)
    ? (no: number) => {
        const c = columns.get(no);
        if (c?.cols.length === 1 && /^[A-Z]$/.test(c.q.label ?? "")) return <span className="b-blank w">（　{c.q.label}　）</span>;
        return <span className="b-ansbox">{(c?.cols ?? [no]).map((n, i) => <Fragment key={n}>{i > 0 && <>&thinsp;┆&thinsp;</>}({n})</Fragment>)}</span>;
      }
    : undefined;
  return (
    <div className="booklet">
      {exam.sections.map((s) => (
        <section className="b-section" key={s.label}>
          {s.sheetNotice && <div className="b-sheet-notice">{s.sheetNotice}</div>}
          <div className="b-section-head">
            <span className="b-roman">{s.label}</span>
            <span className="b-instruction">{s.instruction}</span>
          </div>
          {s.example && <div className="b-example">{s.example}</div>}
          {s.passage && s.groups.map((g, gi) => g.wordBox && <WordBox key={gi} words={g.wordBox} />)}
          {s.passage && <BookletPassage passage={s.passage} blank={blank} />}
          {s.groups.map((g, gi) => (
            <BookletGroup key={gi} group={g} wordBoxShown={!!s.passage} blank={blank} />
          ))}
        </section>
      ))}
      <div className="b-end">《以下余白》</div>
    </div>
  );
}

function BookletPassage({ passage, blank }: { passage: Passage; blank?: (no: number) => ReactNode }) {
  return (
    <>
      <div className={`b-passage ${passage.dialogue ? "dialogue" : ""}`}>
        {passage.title && <p style={{ textAlign: "center", textIndent: 0, fontWeight: 700 }}>{passage.title}</p>}
        {passage.paragraphs.map((para, i) => {
          const sp = passage.dialogue ? splitSpeaker(para) : null;
          return (
            <p key={i}>
              {i === 0 && passage.label && <span className="b-plabel">{passage.label}</span>}
              {sp ? <><span style={{ display: "inline-block", width: "4.2em" }}>{sp[0]}:</span>{renderMarkup(sp[1], { blank })}</> : renderMarkup(para, { blank })}
            </p>
          );
        })}
      </div>
      {passage.source && <div className="b-source">{passage.source}</div>}
      {passage.notes && (
        <div className="b-notes">
          （注）{passage.notes.map((n) => <span key={n}>{n}</span>)}
        </div>
      )}
    </>
  );
}

function choiceLayout(choices: string[]) {
  const max = Math.max(...choices.map((c) => c.length));
  if (max <= 16 && choices.length <= 4) return "inline";
  if (max <= 38) return "cols2";
  return "";
}

const WordBox = ({ words }: { words: string[] }) => (
  <div className="word-box print">
    {words.map((w) => <span key={w}>{w}</span>)}
  </div>
);

function BookletGroup({ group, wordBoxShown, blank }: { group: QuestionGroup; wordBoxShown?: boolean; blank?: (no: number) => ReactNode }) {
  return (
    <div className={`b-group ${(group.choices && group.choices.length <= 30) || group.questions.some((q) => q.kind === "mark" && q.figure) ? "keep" : ""}`}>
      {group.instruction && <div className="b-group-inst">{renderMarkup(group.instruction, { blank })}</div>}
      {group.passage && <BookletPassage passage={group.passage} />}
      {group.wordBox && !wordBoxShown && <WordBox words={group.wordBox} />}
      {group.choices && (
        // 語群が多いとき（世界史の語群など）は4列に並べる
        <div className="b-shared" style={group.choices.length >= 8 ? { display: "grid", gridTemplateColumns: "repeat(4, 1fr)", columnGap: "3mm", fontSize: "10pt", lineHeight: 1.45 } : undefined}>
          {group.choices.map((c, i) => (
            <div className="c" key={i} style={group.choiceStart ? { gridTemplateColumns: "7mm 1fr" } : undefined}>
              <span>{choiceNumber(group, i + 1)}{group.choiceStart ? "" : "."}</span><span>{c}</span>
            </div>
          ))}
        </div>
      )}
      {group.questions
        // 「問6(A)〜(D)」のような小問は、問題冊子には最初の (A) の設問文だけを載せる（本番と同じ。(B) 以降は解答用紙Bの欄だけ）
        .filter((q) => q.kind === "write" && q.prompt && !/\([B-Z]\)$/.test(q.label ?? ""))
        .map((q) => (
          <div className="b-q no-num" key={q.id}>
            <div>
              <div className="prompt jp">{questionLabel(q).replace(/\(A\)$/, "")}　{q.prompt}</div>
              {q.figure && <FigureView figure={q.figure} />}
            </div>
          </div>
        ))}
      {!group.choices &&
        group.questions
          .filter((q) => q.kind === "mark" && !q.digits) // 数値の設問は、指示文の中に解答欄がある
          .map((q) => <BookletQuestion key={q.id} q={q} answerLine={group.answerLine} hideNo={!!group.passage?.label || /\{\{b:/.test(group.instruction)} />)}
    </div>
  );
}

/** 解答番号の枠（本文の空所と同じ見た目） */
const AnsBox = ({ no }: { no: string }) => <span className="b-ansbox">({no})</span>;

function BookletQuestion({ q, answerLine, hideNo }: { q: Question; answerLine?: boolean; hideNo?: boolean }) {
  const isJp = q.prompt ? /[぀-ヿ一-龯]/.test(q.prompt.split("\n")[0]) : false;
  const no = questionLabel(q);
  return (
    <div className={`b-q ${hideNo ? "no-num" : ""}`}>
      {!hideNo && <span className="no">({no})</span>}
      <div>
        {q.figure && <div className="b-fig-mark"><FigureView figure={q.figure} /></div>}
        {(q.prompt || answerLine) && (
          <div className={`prompt ${isJp ? "jp" : ""}`}>
            {q.prompt}
            {answerLine && <>{q.prompt ? " " : ""}The answer is: <AnsBox no={no} />.</>}
          </div>
        )}
        {q.choices && (
          <div className={`b-choices ${choiceLayout(q.choices)}`}>
            {q.choices.map((c, i) => (
              <span className="c" key={i}><span>{i + 1}</span><span>{c}</span></span>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

/* ---------------- マーク解答用紙 ----------------
   大学が公表している様式（見本）に合わせ、解答番号を横に並べ、各列に縦に 1〜9・0・− の楕円を置く。
   1ブロック35列 × 2ブロック。 */
const COLS_PER_BLOCK = 35;
const BLOCKS = 2;
const COLS_PER_PAGE = COLS_PER_BLOCK * BLOCKS;

/** マーク解答用紙の枚数（2桁の語群番号で答える模試は解答欄が多く、70列を超えると2枚目に続ける） */
export function markSheetPages(exam: Exam): number {
  const cols = markColumns(exam).reduce((n, c) => n + c.cols.length, 0);
  return Math.max(1, Math.ceil(cols / COLS_PER_PAGE));
}
const DIGITS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-"];

export function MarkSheet({ exam, filled, page = 0 }: { exam: Exam; filled?: Record<number, number>; page?: number }) {
  // 解答欄（列）の数。2桁の語群番号で答える空欄は1問で2列使う
  const used = markColumns(exam).reduce((n, c) => n + c.cols.length, 0);
  const pages = markSheetPages(exam);
  const offset = page * COLS_PER_PAGE;
  return (
    <div className="ms">
      <div className="ms-top">
        <div className="ms-box ms-name">
          <div className="h">氏　　　名</div>
          <div className="b" />
        </div>
        <div className="ms-box ms-mid">
          <span>{exam.edition}　{exam.university} {exam.faculty} 予想模試　{exam.subject}{pages > 1 ? `（${page + 1}/${pages}枚目）` : ""}</span>
          <b>解答用紙A</b>
        </div>
        <div className="ms-notes">
          <div>［注意事項］</div>
          <div>1. マークにはＨＢの黒色鉛筆を使用してください。</div>
          <div>2. 折り曲げたり、汚したりしてはいけません。</div>
          <div>3. 訂正は消しゴムできれいに消し、消しくずを残してはいけません。</div>
          <div>4. 氏名・受験番号・解答欄以外にはマークしたり記入したりしてはいけません。</div>
          <div className="ex">
            マーク例　よい例 <span className="oval filled" />
            　悪い例 <span className="oval check">✓</span><span className="oval cross">×</span><span className="oval thin" /><span className="oval dot">•</span>
          </div>
        </div>
      </div>
      <div className="ms-main">
        <div className="ms-left">
          <div className="ms-box ms-id" aria-label="受験番号">
            <div className="h">受　験　番　号</div>
            <div className="write-row">{Array.from({ length: 5 }, (_, i) => <div key={i} />)}</div>
            <div className="digit-row">
              {Array.from({ length: 5 }, (_, c) => (
                <div className="col" key={c}>
                  {DIGITS.slice(0, c === 0 ? 9 : 10).map((d) => <span className="oval" key={d}>{d}</span>)}
                </div>
              ))}
            </div>
          </div>
          <div className="ms-box ms-nomark">
            <div className="h">この欄にはマークしないこと</div>
            <div className="b" />
          </div>
        </div>
        <div className="ms-blocks">
          {Array.from({ length: BLOCKS }, (_, b) => (
            <div className="ms-box ms-block" key={b}>
              <div className="h">解　　　　答　　　　欄</div>
              <div className="ms-qcols">
                {Array.from({ length: COLS_PER_BLOCK }, (_, c) => {
                  const no = offset + b * COLS_PER_BLOCK + c + 1;
                  return (
                    <div className={`ms-qcol ${no > used ? "unused" : ""}`} key={no}>
                      <span className="qno">({no})</span>
                      {DIGITS.map((d, i) => (
                        <span key={d} className={`cell ${d === "0" ? "zero" : ""}`}>
                          <span className={`oval ${filled?.[no] === i + 1 ? "filled" : ""}`}>{d}</span>
                        </span>
                      ))}
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
          <div className="ms-foot">
            {page < pages - 1 ? `解答番号（${offset + COLS_PER_PAGE + 1}）以降は${page + 2}枚目に続きます。` : `解答番号（${used + 1}）以降の欄は使用しません。`}
            {allQuestions(exam).some((q) => q.kind === "write") && "記述の設問は解答用紙Bに記入すること。"}
          </div>
        </div>
      </div>
    </div>
  );
}

/* ---------------- 記述解答用紙 ---------------- */
function WriteSheet({ exam }: { exam: Exam }) {
  const secs = exam.sections.filter((s) => s.groups.some((g) => g.questions.some((q) => q.kind === "write")));
  const rows = secs.reduce((n, s) => n + s.groups.flatMap((g) => g.questions).filter((q) => q.kind === "write").length, 0);
  return (
    // 欄が多いとき（世界史など）は行を詰めて、1枚に収める
    <div className={`ws ${rows > 14 ? "dense" : ""}`}>
      <div className="ws-head">
        <div className="ws-title">{exam.subject}　解答用紙B</div>
        <div className="ws-id">
          <span>受験番号</span><div />
          <span>氏名</span><div className="name" />
        </div>
      </div>
      {secs.map((s) => {
        const qs = s.groups.flatMap((g) => g.questions).filter((q) => q.kind === "write");
        return (
          <div className="ws-sec" key={s.label}>
            <h4>{s.label}</h4>
            <table className="ws-table">
              <tbody>
                {qs.map((q) => (
                  <tr key={q.id}>
                    <td className={`no ${questionLabel(q).startsWith("問") ? "jp" : ""}`}>{questionLabel(q).startsWith("問") ? questionLabel(q) : `(${questionLabel(q)})`}</td>
                    <td className="ans">
                      {q.maxChars ? (
                        // 字数の指定がある論述は、原稿用紙のように1字1マス（20字ずつ折り返す）
                        <div className="ws-grid" aria-label={`${q.maxChars}字以内`}>
                          {Array.from({ length: q.maxChars }, (_, i) => <span key={i} className={(i + 1) % 10 === 0 ? "ten" : ""} />)}
                        </div>
                      ) : null}
                    </td>
                    <td className="score" />
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        );
      })}
      <div className="ws-note">※ 斜線の欄には何も記入しないこと。</div>
    </div>
  );
}
