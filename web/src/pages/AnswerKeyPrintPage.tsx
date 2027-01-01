import { TermsNote } from "../components/TermsNote";
import { isHomeScreenApp, PrintButton } from "../components/PrintButton";
import { useSerifFont } from "../fonts";
import { useState } from "react";
import { useParams, useSearchParams, Link } from "react-router-dom";
import { api } from "../api";
import { currentUser } from "../auth";
import { clientId, getLocalResult } from "../guest";
import { useAsync, useTitle } from "../hooks";
import { pageCss } from "./PrintPage";
import { answerText } from "./ResultPage";
import { TranslationSheet } from "../components/TranslationSheet";
import { hasTranslation, questionLabel } from "../../../shared/scoring";
import type { AttemptDetail, ExamWithKey } from "../../../shared/types";

/** 解答・解説冊子（採点後: 自分の解答つき。ログイン中の受験） */
export function AnswerKeyPrintPage() {
  const { id = "" } = useParams();
  const r = useAsync(() => api.attempt(id), [id]);
  if (r.error) return <div className="container"><p className="error">{r.error}</p></div>;
  if (!r.data) return <div className="container"><p className="muted">読み込み中…</p></div>;
  return <AnswerKeySheet exam={r.data.exam} attempt={r.data.attempt} back={`/results/${id}`} />;
}

/** 登録なしで受けた結果（端末内に保存したもの）の解答・解説 */
export function LocalAnswerKeyPrintPage() {
  const { id = "" } = useParams();
  const local = getLocalResult(id);
  if (!local) return <div className="container"><p className="notice">この端末に結果が見つかりません。<Link to="/">ホームへ</Link></p></div>;
  return <AnswerKeySheet exam={local.review.exam} attempt={local.review.attempt} back={`/results/local/${id}`} />;
}

/**
 * 紙で解いて自分で丸付けする人向けの解答・解説（答えを入力しない）。
 * 正解を見たあとの受験は公平に比べられないので、開く前に確かめ、サーバーに「見た」印を残す。
 */
export function SelfGradeKeyPage() {
  const { id = "" } = useParams();
  const [exam, setExam] = useState<ExamWithKey>();
  const [state, setState] = useState<"confirm" | "loading" | string>("confirm");
  useTitle("解答・解説（自己採点用）");
  if (exam) return <AnswerKeySheet exam={exam} back={`/exams/${id}`} />;
  const open = async () => {
    setState("loading");
    try {
      setExam(await api.answerKey(id, clientId(), !!currentUser()));
    } catch (e) {
      setState((e as Error).message);
    }
  };
  return (
    <div className="container" style={{ maxWidth: 600 }}>
      <h1>解答・解説（自己採点用）</h1>
      <div className="card grid" style={{ gap: 12 }}>
        <p style={{ margin: 0 }}>紙で解いた答案に、自分で丸を付けるための解答・解説です。印刷するか PDF に保存できます。</p>
        <ul className="small" style={{ margin: 0, paddingLeft: "1.2em" }}>
          <li><b>まだ解いていない人は、解いてから開いてください。</b>正解を見たあとにこの模試を受けても、偏差値の比較（母集団）には入りません。</li>
          <li>得点や苦手な分野を記録したいときは、解答・解説を開く前に「解き終えた答えを入力して採点」を使うと、結果の画面から同じ解答・解説を印刷できます。</li>
        </ul>
        {state !== "confirm" && state !== "loading" && <p className="error small">{state}</p>}
        <div className="row">
          <button className="btn btn-primary" disabled={state === "loading"} onClick={open}>{state === "loading" ? "読み込み中…" : "解答・解説を開く"}</button>
          <Link className="btn" to={`/exams/${id}/take?mode=paper`}>答えを入力して採点する</Link>
          <Link className="btn" to={`/exams/${id}`}>戻る</Link>
        </div>
        <TermsNote />
      </div>
    </div>
  );
}

/** 設問の名前。世界史の「問2」はそのまま、英語の記述は「記(a)」、マークは「(12)」 */
const qName = (q: { kind: string } & Parameters<typeof questionLabel>[0]) => {
  const l = questionLabel(q);
  return l.startsWith("問") ? l : `${q.kind === "write" ? "記" : ""}(${l})`;
};

/** 正解の表示。記述は1つ目を正解として太字にし、ほかは「別解」として小さく添える */
function Correct({ q, g }: { q: ExamWithKey["sections"][number]["groups"][number]["questions"][number]; g: ExamWithKey["sections"][number]["groups"][number] }) {
  // マークは番号だけでなく選択肢の語句も出す（例: 4. Although）
  // 長い選択肢（文）は先頭だけにして、答えの欄が縦に伸びないようにする
  if (q.kind !== "write") {
    const t = answerText(q, g.choices, q.answer, g.choiceStart ?? 1);
    if (t.length <= 26) return <>{t}</>;
    const cut = t.slice(0, 25);
    const sp = cut.lastIndexOf(" "); // 英語は語の切れ目で切る
    return <>{(sp > 8 ? cut.slice(0, sp) : cut).replace(/[,;:]$/, "")}…</>;
  }
  const [first, ...rest] = q.answer as string[];
  return <>{first}{rest.length > 0 && <span className="ak-alt">別解: {rest.join("、")}</span>}</>;
}

/** 解答・解説の版面。attempt があれば自分の解答と○×、無ければ丸付け用の空欄を出す */
function AnswerKeySheet({ exam, attempt: a, back }: { exam: ExamWithKey; attempt?: AttemptDetail; back: string }) {
  useSerifFont();
  const [params, setParams] = useSearchParams();
  const large = params.get("text") === "large";
  // 全訳（英語の模試で、訳のあるものだけ）。?view=translation で直接開ける
  const canTranslate = hasTranslation(exam);
  const translation = canTranslate && params.get("view") === "translation";
  const show = (v: "key" | "translation") => {
    const p = new URLSearchParams(params);
    if (v === "key") p.delete("view");
    else p.set("view", v);
    setParams(p, { replace: true });
    window.scrollTo(0, 0);
  };
  const res = new Map((a?.results ?? []).map((x) => [x.id, x]));
  const title = `${exam.kind === "practice" ? "" : `${exam.edition} `}${exam.title}`;
  // PDF に保存するときのファイル名になる
  useTitle(`${title} ${translation ? "全訳" : "解答・解説"}`);
  return (
    <div className={`paper-A4 ${large ? "large-print" : ""}`}>
      <style>{pageCss("A4", large)}</style>
      <div className="print-toolbar no-print">
        <Link to={back} className="btn" style={{ minHeight: 36 }}>←</Link>
        {canTranslate ? (
          <span className="print-tabs" role="group" aria-label="表示する内容">
            <button className="btn" aria-pressed={!translation} onClick={() => show("key")}>解答・解説</button>
            <button className="btn" aria-pressed={translation} onClick={() => show("translation")}>全訳</button>
          </span>
        ) : (
          <b>解答・解説{a ? "" : "（自己採点用）"}</b>
        )}
        <PrintButton key={translation ? "ja" : "key"} pdf={`${exam.id}${translation ? "-ja" : "-key"}`} />
        {isHomeScreenApp() && (
          <span className="small muted" style={{ width: "100%" }}>
            共有の画面で「プリント」か「“ファイル”に保存」を選びます。{a && !translation && "この PDF には、あなたの解答と○×は入りません。"}
          </span>
        )}
      </div>
      <div className="print-stage">
        {translation ? <TranslationSheet exam={exam} title={title} /> : (
        <div className="sheet ak">
          <h2>{title}　解答・解説</h2>
          {a ? (
            <p style={{ textAlign: "right" }}>得点 <b>{a.score}</b> / {a.maxScore}点</p>
          ) : (
            <p className="ak-score">得点　<span className="ak-box" />　/ {exam.totalPoints}点</p>
          )}
          {exam.sections.map((s) => {
            const items = s.groups.flatMap((g) => g.questions.map((q) => ({ q, g })));
            const pts = items.reduce((t, { q }) => t + q.points, 0);
            return (
              <div key={s.label}>
                <h3>
                  <span style={{ fontFamily: "var(--font-en)" }}>{s.label}</span>（{pts}点）
                  {!a && <span className="ak-sub">小計 <span className="ak-box small" /> / {pts}</span>}
                </h3>
                {items.map(({ q, g }) => (
                  <div className={`exp ${a ? "" : "self"}`} key={q.id}>
                    {a ? (
                      <span>{q.selfGrade ? "自" : res.get(q.id)?.correct ? "○" : "×"} {qName(q)}</span>
                    ) : (
                      <span className="ak-mark"><span className="ak-box" aria-label="○×を記入" />{qName(q)}</span>
                    )}
                    <span className="ans"><Correct q={q} g={g} /></span>
                    <span>
                      {q.explanation}
                      <br />
                      <span className="you">
                        {a ? <>あなたの解答: {answerText(q, g.choices, a.answers[q.id], g.choiceStart)}（配点 {q.points}）</> : <>配点 {q.points}{q.selfGrade ? "（採点の観点に沿って自分で採点）" : ""}</>}
                      </span>
                    </span>
                  </div>
                ))}
              </div>
            );
          })}
        </div>
        )}
      </div>
    </div>
  );
}
