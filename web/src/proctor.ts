// 試験監督モードの時刻の計算と保存。時間は「開始した時刻」だけから求めるので、画面を閉じても、端末が眠ってもずれない
import { store } from "./hooks";

export interface ProctorState {
  /** 開始時刻（ミリ秒）。先の時刻なら、その時刻に始まるのを待っている */
  startedAt: number;
  /** 早く解き終えて止めた時刻 */
  endedAt?: number;
}

const key = (examId: string) => `moshi.proctor.${examId}`;
export const loadProctor = (examId: string) => store.get<ProctorState>(key(examId));
export const saveProctor = (examId: string, s: ProctorState) => store.set(key(examId), s);
export const clearProctor = (examId: string) => store.del(key(examId));

export type Phase = "ready" | "waiting" | "running" | "ended";

export function phaseOf(s: ProctorState | null, now: number, durationMin: number): Phase {
  if (!s) return "ready";
  if (now < s.startedAt) return "waiting";
  return s.endedAt || now >= s.startedAt + durationMin * 60_000 ? "ended" : "running";
}

/** 解くのにかかった分（1〜試験時間）。まだ終わっていなければ null */
export function minutesTaken(s: ProctorState | null, now: number, durationMin: number): number | null {
  if (!s || phaseOf(s, now, durationMin) !== "ended") return null;
  const ms = (s.endedAt ?? Infinity) - s.startedAt;
  return Math.max(1, Math.min(durationMin, Math.round(ms / 60_000)));
}

export type Cue = "start" | "ten" | "end";

/** prev より後、now までに来た合図のうち最後のもの。端末が眠っていて遅れた「開始」「残り10分」は鳴らさない */
export function dueCue(prev: number, now: number, startedAt: number, durationMin: number): Cue | null {
  const end = startedAt + durationMin * 60_000;
  const cues: [Cue, number][] = [["end", end], ["ten", end - 600_000], ["start", startedAt]];
  for (const [cue, at] of cues) if (prev < at && at <= now && (cue === "end" || now - at < 5_000)) return cue;
  return null;
}

/** 今日の "10:00" の時刻 */
export function todayAt(hhmm: string, now: number): number {
  const [h, m] = hhmm.split(":").map(Number);
  return new Date(now).setHours(h, m, 0, 0);
}
