import { Link, Navigate, useLocation } from "react-router-dom";
import { api } from "../api";
import { getConfig } from "../config";
import { currentUser } from "../auth";
import { guestBest, localResults } from "../guest";
import { track } from "../analytics";
import { mergeBest, type BestMap } from "../progress";
import { Skeletons, bySubject, minutesLabel } from "../components/ExamList";
import { fmtDate, store, useAsync, useTitle } from "../hooks";
import type { AttemptSummary, ExamListItem } from "../../../shared/types";
import { Ring, daysUntil, opportunities } from "../components/Motivation";
import { deviationScore, scoreForDeviation } from "../../../shared/stats";
import { jpDate, jpDateTime, nextDeadline, primaryExamDate, targetName } from "../targets";

function greeting() {
  const h = new Date().getHours();
  return h < 5 ? "遅くまでお疲れさまです" : h < 11 ? "おはようございます" : h < 18 ? "こんにちは" : "こんばんは";
}

/** 模試の一覧。科目ごとに1枚の枠にまとめる（ログインしていなくても見られる） */
function MockLists({ exams, best, error }: { exams?: ExamListItem[]; best: BestMap; error?: string }) {
  const mocks = (exams ?? []).filter((e) => e.kind !== "practice");
  const schools = [...new Set(mocks.map((e) => `${e.university}${e.faculty}`))];
  return (
    <section className="home-sec" id="mocks" aria-labelledby="mocks-h">
      <header className="home-sec-head">
        <h2 id="mocks-h">模試</h2>
        {exams && <p className="home-sec-meta">全{mocks.length}回</p>}
      </header>
      {error && <p className="error">{error}</p>}
      {schools.map((s) => <p key={s} className="home-sec-claim">{s}の<span>本番と同じ時間・形式</span></p>)}
      <p className="home-sec-lead">本番どおりに受けるなら、印刷して紙で解くのがおすすめです。{getConfig().photoGrading ? "解答用紙は撮影して採点できます。" : "解き終えた答えを入力すると採点できます。"}</p>
      {!exams && !error && <div className="grid-mocks"><Skeletons n={5} cls="mock-skel" /></div>}
      <Link className="full-banner" to="/full"><b>1日通し模試（B方式）→</b><span>入試当日と同じ時間割で3科目を受け、合計点を合格最低点と比べます。</span></Link>
      <div className="mock-subjects">
        {bySubject(mocks).map(([sub, items]) => (
          <section key={sub} className="mock-subject-card" aria-label={`${sub}の模試`}>
            <h3>{sub}<small>{minutesLabel(items)}・{items[0].totalPoints}点満点</small></h3>
            <div className="grid-mocks">
              {items.map((e) => (
                <Link key={e.id} to={`/exams/${e.id}`} className={`mock-card ${best[e.id] ? "got" : ""}`} aria-label={`${e.edition} ${e.subject} 予想模試 ${best[e.id] ? `自己ベスト ${best[e.id].score} / ${best[e.id].max}点` : `未受験 ${e.durationMin}分`}`}>
                  <span>{e.edition}</span>
                  {best[e.id] ? <><b>{best[e.id].score}</b><small>/ {best[e.id].max}点</small></> : <small>{e.durationMin}分</small>}
                </Link>
              ))}
            </div>
          </section>
        ))}
      </div>
    </section>
  );
}

/** 模試の一覧より下: 最近の受験、大問演習への1行のリンク、注記 */
function HomeFoot({ exams, list }: { exams?: ExamListItem[]; list: AttemptSummary[] }) {
  const practice = (exams ?? []).filter((e) => e.kind === "practice");
  const resultLink = (a: AttemptSummary) => (currentUser() ? `/results/${a.attemptId}` : `/results/local/${a.attemptId}`);
  return (
    <>
      {list.length > 0 && (
        <>
          <h2>最近の受験</h2>
          <div className="recent">
            {list.slice(0, 5).map((a) => (
              <Link key={a.attemptId} to={resultLink(a)} className="recent-row">
                <span className="recent-date">{fmtDate(a.createdAt)}</span>
                <span className="recent-title">{shortTitle(a.examTitle)}</span>
                <span className="recent-score">{a.score}<small>/{a.maxScore}</small></span>
              </Link>
            ))}
          </div>
        </>
      )}
      {practice.length > 0 && (
        <p className="home-practice"><Link to="/practice" onClick={() => track("practice_link", { from: "home" })}>復習や短い時間の練習に：大問演習（{minutesLabel(practice)}）→</Link></p>
      )}
      <p className="home-note"><span>過去の出題形式をもとに、</span><span>模試ラボが独自に作成した予想問題です。</span></p>
    </>
  );
}

/** 「第1回 慶應義塾大学 商学部 英語 予想模試」→「第1回 英語 予想模試」。大学・学部が増えたら残す */
function shortTitle(t: string) {
  return t.replace(/慶應義塾大学 商学部\s*/, "");
}

export function HomePage() {
  useTitle(undefined);
  const loc = useLocation();
  // 大問演習がホームにあったころのリンク（/?subject=英語#practice）
  if (loc.hash === "#practice") return <Navigate to={`/practice${loc.search}`} replace />;
  return currentUser() ? <MemberHome /> : <GuestHome />;
}

/** ログインしていない人のホーム: 何のサイトかを2行で伝え、すぐ下の模試の一覧へ */
function GuestHome() {
  const exams = useAsync(() => api.exams(), []);
  const list = localResults().map((r) => r.review.attempt);
  return (
    <>
      <section className="hero hero-guest">
        <div className="hero-main">
          <p className="hero-greet">慶應義塾大学 商学部の</p>
          <h1 className="hero-title">本番と同じ形の予想模試</h1>
          <p className="hero-sub">英語・世界史・論文テスト（小論文）とも、大問の並びと設問の数を本番に合わせて作っています。<b>無料・登録なし</b>で、すぐ受けられます。</p>
          <div className="row" style={{ marginTop: 14 }}>
            <a className="btn btn-hero" href="#mocks">模試を選ぶ</a>
          </div>
          <p className="hero-more"><Link to="/about">模試ラボのこだわり →</Link></p>
        </div>
      </section>
      <MockLists exams={exams.data} best={guestBest()} error={exams.error} />
      <HomeFoot exams={exams.data} list={list} />
    </>
  );
}

function MemberHome() {
  const exams = useAsync(() => api.exams(), []);
  const attempts = useAsync(() => api.attempts(), []);
  const me = useAsync(() => api.me(), []);
  // 上の枠の数字は模試だけで出す（16点満点の演習と200点満点の模試を混ぜない）
  const mockIds = new Set((exams.data ?? []).filter((e) => e.kind !== "practice").map((e) => e.id));
  const firstExamId = exams.data?.find((e) => e.kind !== "practice")?.id;
  const list = attempts.data ?? [];
  const mocks = list.filter((a) => mockIds.has(a.examId));
  const latest = mocks[0];
  const statsId = latest?.examId ?? firstExamId;
  const stats = useAsync(() => (statsId ? api.stats(statsId) : Promise.resolve(undefined)), [statsId]);
  const user = currentUser();
  const name = me.data?.nickname || user?.name;
  // 満点が科目で違う（200点と100点）ので、自己ベストは得点率で比べる
  const best = mocks.length ? Math.max(...mocks.map((a) => a.score / a.maxScore)) : null;
  const primary = me.data?.targets?.[0];
  const days = daysUntil(primaryExamDate(me.data?.targets, me.data?.examDate));
  const deadline = nextDeadline(primary);
  const goal = me.data?.goalDeviation;
  const latestDev = latest && stats.data ? deviationScore(latest.score, stats.data) : null;
  const goalScore = goal && stats.data ? scoreForDeviation(goal, stats.data) : null;
  const opp = latest ? opportunities(latest.categories, 1)[0] : undefined;

  return (
    <>
      <section className="hero">
        <div className="hero-main">
          <p className="hero-greet">{greeting()}、{name} さん</p>
          {days !== null && days >= 0 ? (
            <>
              {primary && <p className="hero-target">{targetName(primary, true)}　{jpDate(primaryExamDate(me.data?.targets)!)}</p>}
              <h1 className="hero-title">本番まで <span className="hero-num">{days}</span> 日</h1>
            </>
          ) : (
            <h1 className="hero-title">今日も1セット、積み上げよう</h1>
          )}
          <p className="hero-sub">
            {latest
              ? opp
                ? `次の一手：「${opp.label}」の失点 ${opp.lost}点 が最大の伸びしろです。`
                : "前回は満点。次は時間を短縮して精度を保ちましょう。"
              : "まずは1回、本番と同じ時間で現在地を測りましょう。"}
          </p>
          {deadline && (
            <p className="hero-deadline">
              {deadline.label.replace(/（.*）/, "")}：{jpDateTime(deadline.start)} 〜 <b>{jpDateTime(deadline.end)}</b>
            </p>
          )}
          <div className="row" style={{ marginTop: 14 }}>
            {firstExamId && (
              <Link className="btn btn-hero" to={`/exams/${firstExamId}${latest ? "" : "/take"}`}>
                {latest ? "模試に取り組む" : "最初の模試を始める"}
              </Link>
            )}
            {(!goal || (!primary && !me.data?.examDate)) && (
              <Link className="btn btn-ghost" to="/settings">{primary ? "目標偏差値を設定" : "志望校を設定（30秒）"}</Link>
            )}
          </div>
        </div>
        <div className="hero-side">
          {goal ? (
            <Ring
              value={latestDev ?? 0}
              max={goal}
              label={latestDev !== null ? latestDev.toFixed(1) : "—"}
              sub={`目標 偏差値${goal}`}
            />
          ) : (
            <Ring value={latest ? latest.score : 0} max={latest?.maxScore ?? 200} label={latest ? `${latest.score}` : "—"} sub="最新の得点" />
          )}
          {goal && goalScore !== null && (
            <p className="hero-goal">
              {latest && latest.score >= goalScore ? "目標ライン到達！" : <>目標まで あと <b>{Math.max(0, goalScore - (latest?.score ?? 0))}</b> 点</>}
              <span>（{goalScore}点 ≒ 偏差値{goal}）</span>
            </p>
          )}
        </div>
      </section>

      <div className="kpis">
        <div className="kpi"><span>模試の受験</span><b>{mocks.length}</b><small>回</small></div>
        <div className="kpi"><span>自己ベスト</span><b>{best !== null ? Math.round(best * 100) : "—"}</b><small>{best !== null ? "%" : ""}</small></div>
        <div className="kpi"><span>最新の偏差値</span><b>{latestDev?.toFixed(1) ?? "—"}</b></div>
      </div>

      <MockLists exams={exams.data} best={mergeBest({}, list)} error={exams.error} />
      <HomeFoot exams={exams.data} list={list} />
    </>
  );
}
