// 1日通し模試: 入試当日の時間割で全科目を受け、合計点を大学公表の合格最低点と比べる
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { track } from "../analytics";
import { currentUser } from "../auth";
import { guestBest, localResults } from "../guest";
import { useAsync, useTitle } from "../hooks";
import { mergeBest } from "../progress";
import { FULL_TARGET, attemptIn, clearRun, defaultPick, loadRun, saveRun, timetable, type FullRun, type Slot } from "../fullmock";
import { clearProctor, loadProctor, phaseOf } from "../proctor";
import { fullScore, loadSelf } from "../selfgrade";
import { findTarget, jpDate } from "../targets";
import { officialFor } from "../../../content/official-results";
import { allQuestions } from "../../../shared/scoring";
import type { AttemptSummary, Exam, ExamListItem } from "../../../shared/types";

const SLOTS = timetable();
const T = findTarget(FULL_TARGET)!;
const METHOD = T.method.name.replace(/（.*）/, "");

export function FullMockPage() {
  useTitle(`1日通し模試（${T.admission.shortName}${T.faculty.name} ${METHOD}）`);
  const [run, setRun] = useState<FullRun | null>(loadRun);
  const data = useAsync(async () => {
    const [exams, attempts] = await Promise.all([api.exams(), currentUser() ? api.attempts() : localResults().map((r) => r.review.attempt as AttemptSummary)]);
    return { exams, attempts, best: currentUser() ? mergeBest({}, attempts) : guestBest() };
  }, []);
  return (
    <>
      <nav aria-label="現在の位置"><ol className="crumbs"><li><Link to="/">ホーム</Link></li><li aria-current="page">1日通し模試</li></ol></nav>
      <div className="exam-title">
        <p>{T.admission.name} {T.faculty.name} {METHOD}</p>
        <h1>1日通し模試</h1>
      </div>
      <p>入試当日と同じ時間割で{SLOTS.length}科目を受け、{SLOTS.reduce((t, s) => t + s.points, 0)}点満点の合計を出します。長い休み時間の過ごし方や、最後の科目まで集中が続くかも試せます。</p>
      {data.error && <p className="error">{data.error}</p>}
      {!data.data && !data.error && <p className="muted">読み込み中…</p>}
      {data.data && (run
        ? <Running run={run} exams={data.data.exams} attempts={data.data.attempts} onReset={() => { clearRun(); setRun(null); }} />
        : <Setup exams={data.data.exams} taken={(id) => !!data.data!.best[id]} onStart={(r) => { r.examIds.forEach(clearProctor); saveRun(r); setRun(r); track("full_start", { exams: r.examIds.join(",") }); }} />)}
      <p className="small muted" style={{ marginTop: 24 }}>
        時間割の出典：<a href={T.admission.source.url} target="_blank" rel="noopener noreferrer">{T.admission.source.title}</a>。当日は{T.faculty.stages[0].gather}集合です。A方式の数学と、日本史・地理の模試はまだありません。
      </p>
    </>
  );
}

function Setup({ exams, taken, onStart }: { exams: ExamListItem[]; taken: (id: string) => boolean; onStart: (r: FullRun) => void }) {
  const [picks, setPicks] = useState(() => SLOTS.map((s) => defaultPick(exams, s.subject, taken) ?? ""));
  return (
    <section className="card" aria-labelledby="full-setup">
      <h2 id="full-setup" style={{ marginTop: 0 }}>受ける回を選ぶ</h2>
      <ol className="full-list">
        {SLOTS.map((s, i) => (
          <li key={s.subject}>
            <SlotHead slot={s} />
            <select aria-label={`${s.subject}の回`} value={picks[i]} onChange={(e) => setPicks((p) => p.map((v, j) => (j === i ? e.target.value : v)))}>
              {exams.filter((e) => e.kind !== "practice" && e.subject === s.subject).map((e) => <option key={e.id} value={e.id}>{e.edition}{taken(e.id) ? "（受験済み）" : ""}</option>)}
            </select>
          </li>
        ))}
      </ol>
      <p className="small muted">まだ受けていない回を選んであります。初めて見る問題で受けると、本番に近い結果になります。</p>
      <button className="btn btn-primary btn-block" disabled={picks.some((p) => !p)} onClick={() => onStart({ startedAt: Date.now(), examIds: picks })}>この組み合わせで準備する</button>
    </section>
  );
}

function SlotHead({ slot }: { slot: Slot }) {
  return <div className="full-slot"><span>{slot.start}〜{slot.end}</span><b>{slot.subject}</b><small>{slot.points}点</small></div>;
}

function Running({ run, exams, attempts, onReset }: { run: FullRun; exams: ExamListItem[]; attempts: AttemptSummary[]; onReset: () => void }) {
  const [now, setNow] = useState(Date.now());
  const [asking, setAsking] = useState(false);
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 10_000);
    return () => clearInterval(t);
  }, []);
  // 論述の設問と配点を知るために、問題（正解なし）を読む
  const detail = useAsync(() => Promise.all(run.examIds.map((id) => api.exam(id))), [run.startedAt]);
  const rows = SLOTS.map((slot, i) => {
    const id = run.examIds[i];
    const a = attemptIn(run, id, attempts);
    const essays = detail.data ? allQuestions(detail.data[i] as Exam).filter((q) => q.selfGrade) : [];
    return { slot, id, edition: exams.find((e) => e.id === id)?.edition ?? "", duration: exams.find((e) => e.id === id)?.durationMin ?? 0, a, full: a && fullScore(a, essays, loadSelf(a.attemptId)) };
  });
  const allDone = rows.every((r) => r.a);
  return (
    <>
      {allDone && detail.data && <Total rows={rows.map((r) => r.full!)} />}
      <section className="card" aria-labelledby="full-run">
        <h2 id="full-run" style={{ marginTop: 0 }}>時間割</h2>
        <ol className="full-list">
          {rows.map(({ slot, id, edition, duration, a, full }) => {
            const phase = phaseOf(loadProctor(id), now, duration);
            const resultTo = a && `${currentUser() ? "/results/" : "/results/local/"}${a.attemptId}`;
            return (
              <li key={id}>
                <SlotHead slot={slot} />
                <p className="full-state">{edition}・{a ? <b>{full!.score} / {full!.max}点{full!.pending > 0 && `（論述 ${full!.pending}点分が未採点）`}</b> : phase === "running" ? "試験中" : phase === "waiting" ? "開始待ち" : phase === "ended" ? "解き終えた（採点待ち）" : "これから"}</p>
                <div className="row">
                  {resultTo ? (
                    <Link className="btn" to={resultTo}>{full!.pending > 0 ? "結果を見て論述を採点" : "結果を見る"}</Link>
                  ) : (
                    <>
                      {phase === "ready" && <Link className="btn" to={`/exams/${id}/print`}>印刷</Link>}
                      {phase !== "ended" && <Link className="btn btn-primary" to={`/exams/${id}/proctor?at=${slot.start}`}>{phase === "ready" ? "試験監督モードで受ける" : "時計に戻る"}</Link>}
                      {phase === "ended" && <Link className="btn btn-primary" to={`/exams/${id}/take?mode=paper`}>答えを入力して採点</Link>}
                    </>
                  )}
                </div>
              </li>
            );
          })}
        </ol>
        {!allDone && (
          <p className="small muted">
            前の日までに{SLOTS.length}科目とも印刷しておくと、当日あわてません。採点は、全部解き終えてからまとめてするのがおすすめです。
          </p>
        )}
        {asking ? (
          <div className="row" role="group" aria-label="やり直しの確認">
            <span className="small">この通し模試の記録を閉じますか？ 各科目の結果は残ります。</span>
            <button className="btn" onClick={onReset}>閉じて選び直す</button>
            <button className="btn" onClick={() => setAsking(false)}>やめる</button>
          </div>
        ) : (
          <button className="link-btn small" onClick={() => setAsking(true)}>{allDone ? "新しい通し模試を始める" : "組み合わせを選び直す"}</button>
        )}
      </section>
    </>
  );
}

/** 合計点と、大学公表の合格最低点との差 */
function Total({ rows }: { rows: { score: number; max: number; pending: number }[] }) {
  const sum = (k: "score" | "max" | "pending") => rows.reduce((t, r) => t + r[k], 0);
  const [score, pending] = [sum("score"), sum("pending")];
  const total = sum("max") + pending;
  const o = officialFor({ university: T.admission.name, faculty: T.faculty.name });
  const pass = o?.methods.find((m) => m.id === FULL_TARGET.methodId)?.pass;
  return (
    <section className="card full-total" aria-labelledby="full-total">
      <h2 id="full-total">{SLOTS.length}科目の合計</h2>
      <p className="full-score"><b>{score}</b> / {total}点</p>
      {pending > 0 && <p>論述 {pending}点分がまだ入っていません。各科目の結果で自己採点すると、合計に加わります。</p>}
      {o && pass !== undefined && (
        <p>
          {score >= pass
            ? <>{o.year}年度の{METHOD}の合格最低点 {pass}点を<b>{score === pass ? "ちょうど満たしています" : `${score - pass}点上回っています`}</b>。</>
            : <>{o.year}年度の{METHOD}の合格最低点 {pass}点まで<b>あと{pass - score}点</b>です。</>}
        </p>
      )}
      {o && (
        <p className="small muted">
          本番の地理歴史は得点が補正されます。また、模試の難しさが本番と同じかは確かめられていないため、参考としてご覧ください。出典：<a href={o.source.url} target="_blank" rel="noopener noreferrer">{o.source.title}</a>（{T.admission.year}年度の試験日は{jpDate(T.faculty.stages[0].date)}）
        </p>
      )}
    </section>
  );
}
