import { ExamCrumbs, ExamTitle, NextExams, examHeading, listLink, shortName } from "../components/ExamNav";
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { api } from "../api";
import { track } from "../analytics";
import { currentUser } from "../auth";
import { clientId, getLocalResult, guestBest, localResults } from "../guest";
import { mergeBest, reviewPicks, type BestMap } from "../progress";
import { Sticker } from "../components/Sticker";
import { fmtDate, fmtDuration, store, useAsync, useTitle } from "../hooks";
import { Histogram, PartBars } from "../components/Charts";
import { FigureView } from "../components/FigureView";
import { PassCompare } from "../components/PassCompare";
import { fullScore, loadSelf, saveSelf } from "../selfgrade";
import { attemptIn, loadRun } from "../fullmock";
import { CountUp, Ring, cheer, opportunities } from "../components/Motivation";
import { MIN_POPULATION_FOR_DEVIATION, scoreForDeviation } from "../../../shared/stats";
import { hasTranslation, questionLabel } from "../../../shared/scoring";
import { FEEDBACK_REASONS, type AttemptReview, type AttemptSummary, type FeedbackReason, type PartScore, type Profile, type QuestionWithKey } from "../../../shared/types";

export function ResultPage() {
  const { id = "" } = useParams();
  const r = useAsync(() => Promise.all([api.attempt(id), api.attempts(), api.me()]), [id]);
  if (r.error) return <p className="error">{r.error}</p>;
  if (!r.data) return <p className="muted">読み込み中…</p>;
  const [review, history, profile] = r.data;
  return <Result review={review} history={history} best={mergeBest({}, history)} profile={profile} />;
}

/** 登録なし受験の結果（端末内に保存したもの） */
export function LocalResultPage() {
  const { id = "" } = useParams();
  const local = getLocalResult(id);
  if (!local) return <p className="notice">この端末に結果が見つかりません。<Link to="/">ホームへ</Link></p>;
  const history = localResults().map((x) => x.review.attempt);
  return <Result review={local.review} history={history} best={guestBest()} profile={{}} local />;
}

/** 解答の表示。start は語群の番号の始まり（世界史の語群は 11 から） */
export function answerText(q: QuestionWithKey, groupChoices: string[] | undefined, v: unknown, start = 1) {
  if (v === undefined || v === null || v === "") return "（無解答）";
  if (q.kind === "write") return String(v);
  const c = (q.choices ?? groupChoices)?.[Number(v) - 1];
  return c ? `${start + Number(v) - 1}. ${c}` : String(v);
}

function Result({ review, history, best, profile, local }: { review: AttemptReview; history: AttemptSummary[]; best: BestMap; profile: Profile; local?: boolean }) {
  const { attempt: a, exam, stats } = review;
  const [onlyWrong, setOnlyWrong] = useState(false);
  const [catFilter, setCatFilter] = useState<string | null>(null);
  const resultById = new Map(a.results.map((x) => [x.id, x]));
  // 論述（自己採点）: 模範解答と観点を見て、利用者が自分で点を付ける（この端末に保存。サーバーの得点・偏差値には入れない）
  const selfQs = exam.sections.flatMap((s) => s.groups.flatMap((g) => g.questions)).filter((q) => q.selfGrade);
  const selfMax = selfQs.reduce((t, q) => t + q.points, 0);
  const [selfPts, setSelfPts] = useState(() => loadSelf(a.attemptId));
  const setSelf = (id: string, v: number | undefined) =>
    setSelfPts((p) => {
      const n = { ...p };
      if (v === undefined) delete n[id];
      else n[id] = v;
      saveSelf(a.attemptId, n);
      return n;
    });
  const selfTotal = selfQs.reduce((t, q) => t + (selfPts[q.id] ?? 0), 0);
  const full = fullScore(a, selfQs, selfPts);
  // 1日通し模試の途中なら、時間割へ戻る道を出す
  const run = loadRun();
  const inRun = !!run && run.examIds.includes(exam.id) && attemptIn(run, exam.id, history)?.attemptId === a.attemptId;
  const loggedIn = !!currentUser();
  useEffect(() => track("result_view", { exam_id: exam.id, kind: exam.kind ?? "mock" }), [exam.id, exam.kind]);
  useTitle(`${examHeading(exam)} 結果`);
  const pct = a.score / a.maxScore;

  // 同じ模試の過去の受験（この回より前）
  const sameExam = history.filter((h) => h.examId === a.examId);
  const before = sameExam.filter((h) => h.attemptId < a.attemptId);
  const msg = cheer(pct, before.length === 0);
  const prev = before[0];
  const delta = prev ? a.score - prev.score : null;
  const isFirst = best[a.examId]?.first === a.attemptId; // ステッカーを獲得した回
  const isBest = before.length > 0 && before.every((h) => a.score > h.score);
  const goal = profile.goalDeviation;
  const goalScore = goal ? scoreForDeviation(goal, stats) : null;
  const opp = opportunities(a.categories);

  const showCategory = (key: string) => {
    setCatFilter(key);
    setOnlyWrong(true);
    requestAnimationFrame(() => document.getElementById("review")?.scrollIntoView({ behavior: "smooth" }));
  };

  return (
    <>
      <ExamCrumbs exam={exam} tail="結果" />
      <p className="muted small" style={{ margin: 0 }}>
        {fmtDate(a.createdAt)} ／ {a.mode === "paper" ? "紙で受験" : "Web受験"}
        {!a.counted && (a.excludedReason ? ` ／ ${a.excludedReason}、偏差値の母集団には含まれません` : " ／ 2回目以降（偏差値の母集団には含まれません）")}
      </p>
      <ExamTitle exam={exam} />

      <section className="result-hero">
        <Stamp pct={pct} isBest={isBest} cleared={isFirst} />
        <Ring value={a.score} max={a.maxScore} size={156} label={<CountUp to={a.score} />} sub={`/ ${a.maxScore}点`} />
        <div className="result-hero-body">
          <div className="badges">
            {isBest && <span className="pill pill-gold">自己ベスト更新</span>}
            {delta !== null && delta !== 0 && (
              <span className={`pill ${delta > 0 ? "pill-up" : "pill-down"}`}>前回比 {delta > 0 ? `+${delta}` : delta}点</span>
            )}
            {sameExam.length === 1 && <span className="pill">初受験</span>}
          </div>
          <h2 className="result-title">{msg.title}</h2>
          <p className="result-msg">{msg.body}</p>
          {goal && goalScore !== null && (
            <p className="result-goal">
              {a.score >= goalScore ? (
                <>目標の偏差値{goal}（{goalScore}点）に<b>到達</b>しています。</>
              ) : (
                <>目標の偏差値{goal}まで あと <b>{goalScore - a.score}点</b>（現時点の換算で {goalScore}点）。</>
              )}
            </p>
          )}
        </div>
      </section>

      {isFirst && <StickerAward exam={exam} score={a.score} best={best} />}

      <div className="score-hero">
        <div className="stat">
          <div className="label">偏差値</div>
          <div className="value">{review.currentDeviation !== null ? <CountUp to={review.currentDeviation} decimals={1} /> : "—"}</div>
          <div className="sub">{review.currentDeviation === null ? `受験者が${MIN_POPULATION_FOR_DEVIATION}人に達すると表示（現在 ${stats.count}人）` : `受験者 ${stats.count}人中`}</div>
        </div>
        <div className="stat">
          <div className="label">推定順位</div>
          <div className="value">{review.topPercent !== null ? <>上位 <CountUp to={review.topPercent} decimals={review.topPercent < 10 ? 1 : 0} /><small>%</small></> : "—"}</div>
          <div className="sub">{review.topPercent !== null ? `平均 ${stats.mean.toFixed(1)}点 ／ 標準偏差 ${stats.sd.toFixed(1)}` : "偏差値と同時に表示"}</div>
        </div>
        <div className="stat">
          <div className="label">得点率</div>
          <div className="value"><CountUp to={pct * 100} decimals={1} /><small>%</small></div>
          <div className="sub">{a.score} / {a.maxScore}点</div>
        </div>
        <div className="stat">
          <div className="label">所要時間</div>
          <div className="value" style={{ fontSize: 24 }}>{fmtDuration(a.durationSec)}</div>
          <div className="sub">制限 {exam.durationMin}分</div>
        </div>
      </div>
      {exam.kind !== "practice" && <PassCompare exam={exam} full={full} />}
      {inRun && <p className="notice"><Link to="/full">1日通し模試の時間割に戻る →</Link></p>}
      <Rating examId={exam.id} attemptRef={a.attemptId} kind={exam.kind ?? "mock"} />

      {local && !loggedIn && (
        <p className="notice small" style={{ marginTop: 12 }}>
          この結果はこの端末にだけ保存されています。<Link to={`/login?next=${encodeURIComponent(`/results/local/${a.attemptId}`)}`}>ログイン</Link>すると、受験の履歴として残り、次の受験と比べられます（無料）。
        </p>
      )}

      {opp.length > 0 && (
        <>
          <h2>伸びしろ（失点の大きい分野）</h2>
          <div className="opp-list">
            {opp.map((o, i) => (
              <button key={o.key} className="opp" onClick={() => showCategory(o.key)}>
                <span className="opp-rank">{i + 1}</span>
                <span className="opp-body">
                  <b>{o.label}</b>
                  <span>{o.correct}/{o.total}問正解 ・ 失点 {o.lost}点</span>
                </span>
                <span className="opp-gain">+{o.lost}<small>点</small></span>
              </button>
            ))}
          </div>
          <p className="small muted">タップすると、その分野で間違えた問題の解説に移動します。</p>
        </>
      )}

      {exam.kind !== "practice" && <ReviewPractice exam={exam} categories={a.categories} best={best} />}

      <div className="row no-print" style={{ marginTop: 8 }}>
        <Link className="btn" to={local ? `/results/local/${a.attemptId}/print` : `/results/${a.attemptId}/print`}>解答・解説を印刷 / PDF</Link>
        {hasTranslation(exam) && <Link className="btn" to={`${local ? `/results/local/${a.attemptId}/print` : `/results/${a.attemptId}/print`}?view=translation`}>全訳を印刷 / PDF</Link>}
        <Link className="btn btn-primary" to={listLink(exam)}>{exam.kind === "practice" ? "ほかの大問演習を選ぶ" : "ほかの模試を選ぶ"}</Link>
        <Link className="btn" to={`/exams/${exam.id}/take`}>もう一度解く</Link>
        {loggedIn && <Link className="btn" to="/history">成績分析へ</Link>}
      </div>

      <div className="grid grid-2" style={{ marginTop: 8 }}>
        <div>
          <h2>大問別</h2>
          <div className="card"><PartBars parts={a.sections} means={stats.count > 0 ? stats.sectionMeans : undefined} /></div>
        </div>
        <div>
          <h2>分野別</h2>
          <div className="card"><PartBars parts={[...a.categories].sort((x, y) => x.score / x.max - y.score / y.max)} /></div>
        </div>
      </div>

      {stats.count >= MIN_POPULATION_FOR_DEVIATION && (
        <>
          <h2>得点分布（受験者 {stats.count}人）</h2>
          <div className="card"><Histogram stats={stats} myScore={a.score} /></div>
        </>
      )}

      {selfQs.length > 0 && (
        <section className="card" style={{ marginTop: 16 }} aria-label="論述の自己採点">
          <b>論述は自己採点です</b>
          <p className="small" style={{ margin: "4px 0" }}>
            論述 {selfQs.length}問（{selfMax}点）は自動採点の得点・偏差値に含めていません。下の解説にある模範解答と採点の観点を見て、各問に点を付けてください（この端末に保存されます）。
          </p>
          <p style={{ margin: 0 }}>
            自動採点 {a.score} / {a.maxScore}点 ＋ 論述 {selfTotal} / {selfMax}点 ＝ <b>{a.score + selfTotal}</b> / {a.maxScore + selfMax}点（参考）
          </p>
        </section>
      )}

      <h2 id="review">解答・解説</h2>
      {exam.sections.length > 1 && (
        // 解説は長い（世界史は79問）ので、大問ごとに飛べるようにする
        <nav className="review-nav no-print" aria-label="大問へ移動">
          {exam.sections.map((s) => (
            <a key={s.label} href={`#rev-${s.label}`} onClick={(e) => { e.preventDefault(); document.getElementById(`rev-${s.label}`)?.scrollIntoView({ behavior: "smooth" }); }}>
              大問{s.label}
            </a>
          ))}
        </nav>
      )}
      <div className="row small no-print" style={{ marginBottom: 8 }}>
        <label className="row"><input type="checkbox" checked={onlyWrong} onChange={(e) => setOnlyWrong(e.target.checked)} /> 間違えた問題だけ</label>
        {catFilter && (
          <button className="chip on" onClick={() => setCatFilter(null)}>
            {a.categories.find((c) => c.key === catFilter)?.label} ✕
          </button>
        )}
      </div>
      {exam.sections.map((s) => {
        const items = s.groups.flatMap((g) => g.questions.map((q) => ({ q, g })));
        const shown = items.filter(({ q }) => (!onlyWrong || !resultById.get(q.id)?.correct) && (!catFilter || q.category === catFilter));
        if (!shown.length) return null;
        return (
          <div className="card review-sec" id={`rev-${s.label}`} key={s.label} style={{ marginBottom: 12 }}>
            <h3 style={{ marginTop: 0, fontFamily: "var(--font-en)" }}>{s.label}</h3>
            {shown.map(({ q, g }) => {
              const res = resultById.get(q.id);
              const correctText = q.kind === "write" ? (q.answer as string[]).join(" / ") : answerText(q, g.choices, q.answer, g.choiceStart);
              return (
                <div className="review-q" key={q.id}>
                  <div>
                    {q.selfGrade ? (
                      <span className="mark">自</span>
                    ) : (
                      <span className={`mark ${res?.correct ? "o" : "x"}`}>{res?.correct ? "○" : "×"}</span>
                    )}
                    <b>{q.kind === "write" ? "記述" : ""}({questionLabel(q)})</b>
                    <span className="badge" style={{ marginLeft: 8 }}>{q.points}点</span>
                  </div>
                  {q.prompt && <div className="q-prompt" style={{ fontSize: 15, margin: "4px 0" }}>{q.prompt}</div>}
                  {q.figure && <FigureView figure={q.figure} />}
                  <div className="ans">あなたの解答: {answerText(q, g.choices, a.answers[q.id], g.choiceStart)}</div>
                  {q.selfGrade ? (
                    <label className="ans row no-print">
                      自己採点
                      <select value={selfPts[q.id] ?? ""} onChange={(e) => setSelf(q.id, e.target.value === "" ? undefined : Number(e.target.value))} aria-label={`(${questionLabel(q)}) の自己採点`}>
                        <option value="">未採点</option>
                        {Array.from({ length: q.points + 1 }, (_, i) => <option key={i} value={i}>{i}点</option>)}
                      </select>
                      / {q.points}点
                    </label>
                  ) : (
                    <div className="ans">正解: <b>{correctText}</b></div>
                  )}
                  <div className="exp">{q.explanation}</div>
                  <QuestionFeedback examId={exam.id} questionId={q.id} attemptRef={a.attemptId} />
                </div>
              );
            })}
          </div>
        );
      })}
      <NextExams exam={exam} />
    </>
  );
}

/** 模試の復習: 失点の多い分野を練習できる大問演習をすすめる。対応する演習がない科目（今は論文テスト）では何も出さない */
function ReviewPractice({ exam, categories, best }: { exam: AttemptReview["exam"]; categories: PartScore[]; best: BestMap }) {
  const exams = useAsync(() => api.exams(), []);
  const practice = (exams.data ?? []).filter((e) => e.kind === "practice" && e.subject === exam.subject && e.university === exam.university && e.faculty === exam.faculty);
  const picks = reviewPicks(categories, practice, best);
  if (!picks.length) return null;
  return (
    <section className="review-practice no-print" aria-labelledby="rp-h">
      <h2 id="rp-h">復習におすすめの大問演習</h2>
      <p className="small muted">失点の多かった分野を、別の問題で練習できます。</p>
      <div className="next-rows">
        {picks.map(({ exam: e, fields, retry }) => (
          <Link key={e.id} to={`/exams/${e.id}`} className="rp-row" onClick={() => track("practice_link", { from: "result", exam_id: e.id })}>
            <Sticker exam={e} got={!!best[e.id]} />
            <span className="rp-body">
              <small>{e.practiceType}・{e.durationMin}分{retry && "・解き直し"}</small>
              <b>{shortName(e)}</b>
              <span>{fields.slice(0, 2).map((f) => `${f.label} −${f.lost}点`).join("、")}</span>
            </span>
          </Link>
        ))}
      </div>
      <Link className="next-more" to={`/practice?subject=${encodeURIComponent(exam.subject)}`}>大問演習（{exam.subject}）の一覧へ →</Link>
    </section>
  );
}

/** 初めて解いた回に、獲得したステッカーを見せる。演習は絵柄、模試は点数入りの記念ステッカー */
function StickerAward({ exam, score, best }: { exam: AttemptReview["exam"]; score: number; best: BestMap }) {
  const exams = useAsync(() => api.exams(), []);
  const practice = exam.kind === "practice";
  const same = (exams.data ?? []).filter((e) => e.subject === exam.subject && (e.kind === "practice") === practice);
  const got = same.filter((e) => best[e.id]).length;
  return (
    <section className="award" aria-label="獲得したステッカー">
      {practice ? <Sticker exam={exam} got big /> : <span className="mock-card got" aria-hidden><span>{exam.edition}</span><b>{score}</b><small>/ {exam.totalPoints}点</small></span>}
      <div>
        <h2>ステッカー獲得</h2>
        {same.length > 0 && <p>{exam.subject}の{practice ? "大問演習" : "模試"}は {got} / {same.length}枚。{got === same.length ? "全部そろいました。" : `あと${same.length - got}枚です。`}</p>}
        <Link to={listLink(exam)}>{practice ? "大問演習" : "模試"}の一覧を見る</Link>
      </div>
    </section>
  );
}

/** 「また受けたいか」の5段階評価（受験ごとに1回だけ聞く） */
function Rating({ examId, attemptRef, kind }: { examId: string; attemptRef: string; kind: string }) {
  const key = `moshi.rated.${attemptRef}`;
  const [done, setDone] = useState(() => !!store.get<boolean>(key));
  const [value, setValue] = useState(0);
  const [text, setText] = useState("");
  const [busy, setBusy] = useState(false);
  if (done) return null;
  const send = async () => {
    setBusy(true);
    try {
      await api.feedback({ type: "rating", examId, attemptRef, rating: value, text: text.trim() || undefined, clientId: clientId() });
      track("rating_submit", { exam_id: examId, rating: value });
    } catch {
      /* 送れなくても受験の邪魔はしない */
    }
    store.set(key, true);
    setDone(true);
  };
  return (
    <section className="card rating no-print" aria-label="ご感想">
      <p className="rating-q">この{kind === "practice" ? "演習" : "模試"}を、また受けたいと思いますか？</p>
      <div className="rating-scale" role="radiogroup" aria-label="5段階">
        {[1, 2, 3, 4, 5].map((n) => (
          <button key={n} role="radio" aria-checked={value === n} aria-label={`${n}`} className={`rating-btn ${value === n ? "on" : ""}`} onClick={() => setValue(n)}>
            <span className="ms-o">{n}</span>
          </button>
        ))}
      </div>
      <div className="rating-legend small muted"><span>受けたくない</span><span>ぜひ受けたい</span></div>
      {value > 0 && (
        <div className="grid" style={{ gap: 8 }}>
          <input type="text" maxLength={200} placeholder="ひとこと（任意）" value={text} onChange={(e) => setText(e.target.value)} />
          <button className="btn btn-primary" disabled={busy} onClick={send}>送る</button>
        </div>
      )}
    </section>
  );
}

/** 問題ごとの意見。普段は小さなアイコンだけを出し、押したときだけ入力欄を開く */
function QuestionFeedback({ examId, questionId, attemptRef }: { examId: string; questionId: string; attemptRef: string }) {
  const [open, setOpen] = useState(false);
  const [reason, setReason] = useState<FeedbackReason>("explanation");
  const [text, setText] = useState("");
  const [sent, setSent] = useState(false);
  const [busy, setBusy] = useState(false);
  if (sent) return <p className="qfb-thanks small muted">ありがとうございます。確認して改善します。</p>;
  const send = async () => {
    setBusy(true);
    try {
      await api.feedback({ type: "question", examId, questionId, attemptRef, reason, text: text.trim() || undefined, clientId: clientId() });
      track("question_feedback", { exam_id: examId, reason });
      setSent(true);
    } catch {
      setBusy(false);
    }
  };
  return (
    <div className="qfb no-print">
      <button className="qfb-icon" aria-label="この問題について知らせる" title="この問題について知らせる" aria-expanded={open} onClick={() => setOpen((v) => !v)}>
        <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden>
          <path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z" />
        </svg>
      </button>
      {open && (
        <div className="qfb-form">
          <select value={reason} onChange={(e) => setReason(e.target.value as FeedbackReason)} aria-label="内容">
            {Object.entries(FEEDBACK_REASONS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
          </select>
          <textarea rows={2} maxLength={500} placeholder="詳しく（任意）" value={text} onChange={(e) => setText(e.target.value)} />
          <button className="btn" disabled={busy} onClick={send}>送る</button>
        </div>
      )}
    </div>
  );
}

/**
 * 結果のはんこ。満点・高得点（8割以上）・自己ベスト・クリア（初めて解いた回）の順に、当てはまる1つを押す。
 * 結果を開いた最初の1回だけ動かし、動きを減らす設定の人には動かさずに見せる。
 */
function Stamp({ pct, isBest, cleared }: { pct: number; isBest: boolean; cleared: boolean }) {
  const text = pct >= 1 ? "満点" : pct >= 0.8 ? "高得点" : isBest ? "自己ベスト" : cleared ? "クリア" : null;
  if (!text) return null;
  const loud = pct >= 0.8;
  return (
    <div className="stamp" role="img" aria-label={loud ? `${text}！` : text}>
      <span className="stamp-text">{text === "自己ベスト" ? <>自己<br />ベスト</> : text}{loud && <em>！！</em>}</span>
      {[0, 1, 2, 3, 4, 5].map((i) => <i key={i} className="spark" style={{ ["--a" as string]: `${i * 60 + 15}deg` }} />)}
    </div>
  );
}
