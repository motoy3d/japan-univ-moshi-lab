// 大問演習の一覧。模試のあとの復習や、90分取れない日の練習に使うページ（ホームは模試だけにしている）
import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api } from "../api";
import { currentUser } from "../auth";
import { guestBest } from "../guest";
import { mergeBest, weakBoss } from "../progress";
import { shortName } from "../components/ExamNav";
import { Skeletons, bySubject, minutesLabel } from "../components/ExamList";
import { Sticker } from "../components/Sticker";
import { store, useAsync, useTitle } from "../hooks";

const SUBJECT_KEY = "moshi.subject";

/** 一覧の科目の絞り込み。?subject= があればそれ、無ければ前に選んだもの（無ければ「すべて」） */
function useSubject(subjects: string[]) {
  const [params] = useSearchParams();
  const fromUrl = params.get("subject");
  const [subject, setSubject] = useState<string>(() => fromUrl ?? store.get<string>(SUBJECT_KEY) ?? "all");
  useEffect(() => {
    if (fromUrl) setSubject(fromUrl);
  }, [fromUrl]);
  const choose = (v: string) => {
    setSubject(v);
    store.set(SUBJECT_KEY, v);
  };
  const current = subject !== "all" && subjects.length > 0 && !subjects.includes(subject) ? "all" : subject;
  return [current, choose] as const;
}

export function PracticePage() {
  useTitle("大問演習");
  const exams = useAsync(() => api.exams(), []);
  const attempts = useAsync(() => (currentUser() ? api.attempts() : Promise.resolve(null)), []);
  const best = currentUser() ? mergeBest({}, attempts.data ?? []) : guestBest();
  const all = exams.data?.filter((e) => e.kind === "practice");
  const subjects = [...new Set((all ?? []).map((e) => e.subject))];
  const [subject, setSubject] = useSubject(subjects);
  const practice = (all ?? []).filter((e) => subject === "all" || e.subject === subject);
  const showSubjectHeads = subject === "all" && subjects.length > 1;
  const boss = weakBoss(practice, best);
  return (
    <>
      <nav aria-label="現在の位置">
        <ol className="crumbs">
          <li><Link to="/">ホーム</Link></li>
          <li aria-current="page">大問演習</li>
        </ol>
      </nav>
      <header className="home-sec-head">
        <h1 style={{ margin: 0 }}>大問演習</h1>
        <p className="home-sec-meta" id="practice-count">{all ? `${practice.filter((e) => best[e.id]).length} / ${practice.length} クリア` : ""}</p>
      </header>
      <p className="home-sec-lead">模試のあとの復習や、時間が取れない日の練習に。大問を1つ解くと、ステッカーが1枚もらえます{practice.length > 0 && `（${minutesLabel(practice)}）`}。模試とは別の問題なので、演習で解いた問題が模試に出ることはありません。</p>
      {exams.error && <p className="error">{exams.error}</p>}
      {subjects.length > 1 && (
        <div className="subject-tabs" role="tablist" aria-label="科目で絞り込む" style={{ margin: "4px 0 18px" }}>
          {["all", ...subjects].map((s) => (
            <button key={s} role="tab" aria-selected={subject === s} className={subject === s ? "on" : ""} onClick={() => setSubject(s)}>
              {s === "all" ? "すべて" : s}
            </button>
          ))}
        </div>
      )}
      {!all && !exams.error && <div className="stk-grid"><Skeletons n={6} cls="stk-skel" /></div>}
      {bySubject(practice).map(([sub, items]) => (
        <div key={sub} className="subject-group">
          {showSubjectHeads && <h2 className="subject-head">{sub}<small>{items.filter((e) => best[e.id]).length} / {items.length} クリア</small></h2>}
          <div className="stk-grid">
            {items.map((e) => (
              <Link key={e.id} to={`/exams/${e.id}`} className="stk">
                <Sticker exam={e} got={!!best[e.id]} />
                <span className="stk-type">{e.practiceType}</span>
                <b>{shortName(e)}</b>
                <span className={`stk-meta ${best[e.id] ? "done" : ""}`}>{best[e.id] ? `済 ${best[e.id].score} / ${best[e.id].max}点` : `${e.durationMin}分`}</span>
              </Link>
            ))}
          </div>
        </div>
      ))}
      {boss && (
        <aside className="boss" aria-labelledby="boss-h">
          <h2 id="boss-h">苦手ボス：{boss.type}</h2>
          <p>得点率 {Math.round(boss.rate * 100)}%。解いた種類のうち、いちばんの伸びしろです。</p>
          <Link className="btn btn-hero" to={`/exams/${boss.next.id}`}>「{shortName(boss.next)}」{boss.retry ? "にもう一度挑む" : "で挑む"}（{boss.next.durationMin}分）</Link>
        </aside>
      )}
    </>
  );
}
