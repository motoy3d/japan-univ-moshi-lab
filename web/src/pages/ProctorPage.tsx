// 試験監督モード: 紙で解く人のための時計。開始・残り10分・終了を音と声で知らせ、そのまま答えの入力へ進める
import { useCallback, useEffect, useRef, useState } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";
import { api } from "../api";
import { track } from "../analytics";
import { ExamCrumbs, examHeading } from "../components/ExamNav";
import { TermsNote } from "../components/TermsNote";
import { useAsync, useTitle } from "../hooks";
import { clearProctor, dueCue, loadProctor, minutesTaken, phaseOf, saveProctor, todayAt, type Cue, type ProctorState } from "../proctor";
import type { Exam } from "../../../shared/types";

const clock = (t: number) => new Date(t).toLocaleTimeString("ja-JP", { hour: "numeric", minute: "2-digit" });
const mmss = (ms: number) => {
  const s = Math.max(0, Math.ceil(ms / 1000));
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
};

const SPEECH: Record<Cue, string> = { start: "始めてください。", ten: "残り10分です。", end: "終了です。筆記用具を置いてください。" };

/** 音と声。ブラウザは操作の前に音を出せないので、ボタンを押したときに unlock を呼ぶ */
function useSound() {
  const ctx = useRef<AudioContext | null>(null);
  const [ready, setReady] = useState(false);
  const say = useCallback((text: string) => {
    if (!("speechSynthesis" in window)) return;
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "ja-JP";
    speechSynthesis.cancel();
    speechSynthesis.speak(u);
  }, []);
  const chime = useCallback((times: number) => {
    const c = ctx.current;
    if (!c) return;
    for (let i = 0; i < times; i++) {
      const t = c.currentTime + i * 0.7;
      const osc = c.createOscillator();
      const gain = c.createGain();
      osc.frequency.value = i % 2 ? 659 : 880;
      gain.gain.setValueAtTime(0.0001, t);
      gain.gain.exponentialRampToValueAtTime(0.5, t + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.65);
      osc.connect(gain).connect(c.destination);
      osc.start(t);
      osc.stop(t + 0.7);
    }
  }, []);
  const unlock = useCallback(() => {
    try {
      ctx.current ??= new AudioContext();
      void ctx.current.resume();
    } catch {
      /* 音が使えない端末では、画面の表示だけで進める */
    }
    setReady(true);
  }, []);
  const ring = useCallback((cue: Cue) => {
    void ctx.current?.resume();
    chime(cue === "end" ? 4 : 2);
    setTimeout(() => say(SPEECH[cue]), cue === "end" ? 2800 : 1400);
  }, [chime, say]);
  useEffect(() => () => {
    void ctx.current?.close();
    if ("speechSynthesis" in window) speechSynthesis.cancel();
  }, []);
  return { ready, unlock, ring, say, chime };
}

/** 試験中は画面を消さない（対応していない端末では false を返す） */
function useWakeLock(on: boolean) {
  const [held, setHeld] = useState(false);
  useEffect(() => {
    if (!on || !("wakeLock" in navigator)) return;
    let lock: WakeLockSentinel | undefined;
    let alive = true;
    const get = () => {
      if (document.visibilityState !== "visible") return;
      navigator.wakeLock.request("screen").then(
        (l) => {
          if (!alive) return void l.release();
          lock = l;
          setHeld(true);
          l.addEventListener("release", () => alive && setHeld(false));
        },
        () => alive && setHeld(false),
      );
    };
    get();
    document.addEventListener("visibilitychange", get); // 別のアプリから戻ると解除されているので、取り直す
    return () => {
      alive = false;
      document.removeEventListener("visibilitychange", get);
      void lock?.release();
    };
  }, [on]);
  return held;
}

export function ProctorPage() {
  const { id = "" } = useParams();
  const exam = useAsync(() => api.exam(id), [id]);
  useTitle(exam.data ? `${examHeading(exam.data)} 試験監督モード` : undefined);
  if (exam.error) return <div className="container"><p className="error">{exam.error}</p></div>;
  if (!exam.data) return <div className="container"><p className="muted">読み込み中…</p></div>;
  return <Proctor exam={exam.data} />;
}

function Proctor({ exam }: { exam: Exam }) {
  const [params] = useSearchParams();
  const at = params.get("at"); // 1日通し模試: 本番の開始時刻（"10:00"）
  const [state, setState] = useState<ProctorState | null>(() => loadProctor(exam.id));
  const [now, setNow] = useState(Date.now());
  const [clockOnly, setClockOnly] = useState(false);
  const [stopping, setStopping] = useState(false);
  const prev = useRef(Date.now());
  const { ready, unlock, ring, say, chime } = useSound();
  const phase = phaseOf(state, now, exam.durationMin);
  const active = phase === "waiting" || phase === "running";
  const awake = useWakeLock(active);

  useEffect(() => {
    if (!active || !state) return;
    const tick = () => {
      const t = Date.now();
      const cue = dueCue(prev.current, t, state.startedAt, exam.durationMin);
      prev.current = t;
      setNow(t);
      if (cue) ring(cue);
    };
    const timer = setInterval(tick, 250);
    return () => clearInterval(timer);
  }, [active, state, exam.durationMin, ring]);

  const begin = (startedAt: number, scheduled: boolean) => {
    unlock();
    const s = { startedAt };
    saveProctor(exam.id, s);
    setState(s);
    setNow(Date.now());
    prev.current = startedAt - 1;
    if (scheduled) {
      prev.current = Date.now();
      say(`${clock(startedAt)}に始めます。`);
    }
    track("exam_start", { exam_id: exam.id, kind: exam.kind ?? "mock", mode: "paper" });
  };
  const reset = () => {
    clearProctor(exam.id);
    setState(null);
    setStopping(false);
  };
  const finish = () => {
    if (!state) return;
    const s = { ...state, endedAt: Date.now() };
    saveProctor(exam.id, s);
    setState(s);
    setNow(Date.now());
    setStopping(false);
  };

  if (phase === "ready") {
    const scheduled = at && /^\d{1,2}:\d{2}$/.test(at) ? todayAt(at, Date.now()) : null;
    const canWait = scheduled !== null && scheduled > Date.now();
    return (
      <div className="container" style={{ maxWidth: 640 }}>
        <ExamCrumbs exam={exam} tail="試験監督モード" />
        <h1>{examHeading(exam)}<br />試験監督モード</h1>
        <div className="card">
          <p style={{ marginTop: 0 }}>紙で解くあいだ、この画面を机に立てておくと、開始・残り10分・終了を音と声で知らせます。</p>
          <ol className="proctor-steps">
            <li><Link to={`/exams/${exam.id}/print`}>問題冊子と解答用紙を印刷</Link>し、机に筆記用具と並べます。</li>
            <li>消音モードを切って、音量を確かめます。
              <div style={{ marginTop: 6 }}><button className="btn" onClick={() => { unlock(); chime(2); setTimeout(() => say("音のテストです。"), 1400); }}>音を鳴らしてみる</button></div>
            </li>
            <li>始めたら、この画面を開いたままにします。ほかのアプリに移ると、音が鳴らないことがあります。</li>
          </ol>
          <div className="grid" style={{ gap: 10 }}>
            {canWait && <button className="btn btn-primary btn-block" onClick={() => begin(scheduled, true)}>{at}に始める（本番と同じ時刻）</button>}
            <button className={`btn btn-block ${canWait ? "" : "btn-primary"}`} onClick={() => begin(Date.now(), false)}>今すぐ始める（{exam.durationMin}分）</button>
          </div>
          <div style={{ marginTop: 12 }}><TermsNote /></div>
        </div>
      </div>
    );
  }

  const s = state!;
  const end = s.startedAt + exam.durationMin * 60_000;
  if (phase === "ended") {
    return (
      <div className="proctor">
        <p className="proctor-sub">{examHeading(exam)}</p>
        <h1>終了です</h1>
        <p>筆記用具を置いてください。かかった時間は <b>{minutesTaken(s, now, exam.durationMin)}分</b> です。</p>
        <div className="grid" style={{ gap: 10 }}>
          <Link className="btn btn-primary" to={`/exams/${exam.id}/take?mode=paper`}>答えを入力して採点</Link>
          {at && <Link className="btn" to="/full">1日通し模試に戻る（採点はあとで）</Link>}
          <button className="btn" onClick={reset}>時計を最初に戻す</button>
        </div>
      </div>
    );
  }

  return (
    <div className="proctor">
      <p className="proctor-sub">{examHeading(exam)}</p>
      <h1 className="proctor-label">{phase === "waiting" ? "開始まで" : clockOnly ? "現在の時刻" : "残り時間"}</h1>
      <p className={`proctor-time ${phase === "running" && end - now <= 600_000 ? "low" : ""}`} role="timer">
        {phase === "waiting" ? mmss(s.startedAt - now) : clockOnly ? clock(now) : mmss(end - now)}
      </p>
      <p className="proctor-sub">試験時間 {clock(s.startedAt)}〜{clock(end)}{!clockOnly && <>　現在 {clock(now)}</>}</p>
      {phase === "waiting" && <p>問題冊子を閉じたまま、時間になるのを待ちます。</p>}
      {!ready && <p><button className="btn btn-primary" onClick={() => { unlock(); chime(2); }}>音を有効にする</button><br /><small>画面を開き直したので、音が止まっています。</small></p>}
      {!awake && <p><small>この端末では画面が自動で消えることがあります。自動ロックを切っておくと確実です。</small></p>}
      {stopping ? (
        <div className="proctor-actions" role="group" aria-label="終了の確認">
          <p>{phase === "waiting" ? "開始を取り消しますか？" : "ここで終わりにしますか？"}</p>
          {phase === "running" && <button className="btn btn-primary" onClick={finish}>解き終えた</button>}
          <button className="btn" onClick={reset}>{phase === "waiting" ? "取り消す" : "中止して最初に戻す"}</button>
          <button className="btn" onClick={() => setStopping(false)}>続ける</button>
        </div>
      ) : (
        <div className="proctor-actions">
          {phase === "running" && <button className="btn" onClick={() => setClockOnly((v) => !v)}>{clockOnly ? "残り時間を出す" : "時計だけにする"}</button>}
          <button className="btn" onClick={() => setStopping(true)}>{phase === "waiting" ? "取り消す" : "終わりにする"}</button>
        </div>
      )}
    </div>
  );
}
