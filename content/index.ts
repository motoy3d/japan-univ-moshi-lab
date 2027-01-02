// 模試データの登録簿。新しい模試・大問演習を追加したらここに1行足す。
// 大問演習（content/practice）の問題は模試には再掲しない（npm run validate が重複を検査する）。
import type { ExamWithKey } from "../shared/types";
import keioShogakuEigo01 from "./exams/keio-shogaku-eigo-01.json";
import keioShogakuEigo02 from "./exams/keio-shogaku-eigo-02.json";
import keioShogakuEigo03 from "./exams/keio-shogaku-eigo-03.json";
import keioShogakuEigo04 from "./exams/keio-shogaku-eigo-04.json";
import keioShogakuEigo05 from "./exams/keio-shogaku-eigo-05.json";
import keioShogakuSekaishi01 from "./exams/keio-shogaku-sekaishi-01.json";
import keioShogakuSekaishi02 from "./exams/keio-shogaku-sekaishi-02.json";
import keioShogakuSekaishi03 from "./exams/keio-shogaku-sekaishi-03.json";
import keioShogakuSekaishi04 from "./exams/keio-shogaku-sekaishi-04.json";
import keioShogakuRonbun01 from "./exams/keio-shogaku-ronbun-01.json";
import keioShogakuEigoP01 from "./practice/keio-shogaku-eigo-p01.json";
import keioShogakuEigoP02 from "./practice/keio-shogaku-eigo-p02.json";
import keioShogakuEigoP03 from "./practice/keio-shogaku-eigo-p03.json";
import keioShogakuEigoP04 from "./practice/keio-shogaku-eigo-p04.json";
import keioShogakuEigoP05 from "./practice/keio-shogaku-eigo-p05.json";
import keioShogakuEigoP06 from "./practice/keio-shogaku-eigo-p06.json";
import keioShogakuEigoP07 from "./practice/keio-shogaku-eigo-p07.json";
import keioShogakuEigoP08 from "./practice/keio-shogaku-eigo-p08.json";
import keioShogakuEigoP09 from "./practice/keio-shogaku-eigo-p09.json";
import keioShogakuEigoP10 from "./practice/keio-shogaku-eigo-p10.json";
import keioShogakuEigoP11 from "./practice/keio-shogaku-eigo-p11.json";
import keioShogakuEigoP12 from "./practice/keio-shogaku-eigo-p12.json";
import keioShogakuSekaishiP01 from "./practice/keio-shogaku-sekaishi-p01.json";
import keioShogakuSekaishiP02 from "./practice/keio-shogaku-sekaishi-p02.json";
import keioShogakuSekaishiP03 from "./practice/keio-shogaku-sekaishi-p03.json";
import keioShogakuSekaishiP04 from "./practice/keio-shogaku-sekaishi-p04.json";
import keioShogakuSekaishiP05 from "./practice/keio-shogaku-sekaishi-p05.json";
import keioShogakuSekaishiP06 from "./practice/keio-shogaku-sekaishi-p06.json";
import keioShogakuRonbunP01 from "./practice/keio-shogaku-ronbun-p01.json";
import keioShogakuRonbunP02 from "./practice/keio-shogaku-ronbun-p02.json";
import keioShogakuRonbunP03 from "./practice/keio-shogaku-ronbun-p03.json";
import keioShogakuRonbunP04 from "./practice/keio-shogaku-ronbun-p04.json";

const MOCKS = [keioShogakuEigo01, keioShogakuEigo02, keioShogakuEigo03, keioShogakuEigo04, keioShogakuEigo05, keioShogakuSekaishi01, keioShogakuSekaishi02, keioShogakuSekaishi03, keioShogakuSekaishi04, keioShogakuRonbun01] as ExamWithKey[];
const PRACTICE = [keioShogakuEigoP01, keioShogakuEigoP02, keioShogakuEigoP03, keioShogakuEigoP04, keioShogakuEigoP05, keioShogakuEigoP06, keioShogakuEigoP07, keioShogakuEigoP08, keioShogakuEigoP09, keioShogakuEigoP10, keioShogakuEigoP11, keioShogakuEigoP12, keioShogakuSekaishiP01, keioShogakuSekaishiP02, keioShogakuSekaishiP03, keioShogakuSekaishiP04, keioShogakuSekaishiP05, keioShogakuSekaishiP06, keioShogakuRonbunP01, keioShogakuRonbunP02, keioShogakuRonbunP03, keioShogakuRonbunP04] as ExamWithKey[];

export const EXAMS: ExamWithKey[] = [...MOCKS, ...PRACTICE];

export function findExam(id: string): ExamWithKey | undefined {
  return EXAMS.find((e) => e.id === id);
}
