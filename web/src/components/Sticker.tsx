// 大問演習を1つ解くごとにもらえるステッカー。
// 演習を足したら MOTIFS に絵柄を1つ足す（無いあいだは、演習の種類に合う絵柄で代用する）。
// 絵柄は 64×64 の枠に、[塗りの形, 線] の2つのパスで描く。
import type { ExamListItem } from "../../../shared/types";

type Motif = readonly [fill: string, line: string];

const same = (d: string, extra = ""): Motif => [d, `${d} ${extra}`];
const BOX = "M12 24h40v28H12z";
const BUBBLE = "M10 14h36v24H26l-9 9v-9h-7z";
const PENCIL = "M42 12l10 10-28 28-13 3 3-13z";
const LENS = "M28 12a16 16 0 1 0 0 32 16 16 0 0 0 0-32z";
const SHEET = "M14 10h28l8 8v36H14z";
const BLANK = "M24 24h16v16H24z";

const MOTIFS: Record<string, Motif> = {
  "keio-shogaku-eigo-p01": same(BOX, "M12 24l6-10h28l6 10 M40 38H25 M31 31l-7 7 7 7"), // 返品の箱
  "keio-shogaku-eigo-p02": same("M12 32h40v20H12z", "M18 32V14h28v18 M24 21h16 M12 43h40 M29 47.500h6"), // レジスター
  "keio-shogaku-eigo-p03": same(BLANK, "M18 16h-6v32h6 M46 16h6v32h-6 M32 28v8 M28 32h8"), // 空所
  "keio-shogaku-eigo-p04": same(BUBBLE, "M18 22h20 M18 29h12 M44 44l9 9"), // 短文
  "keio-shogaku-eigo-p05": same(PENCIL, "M36 18l10 10 M36 53h16"), // 記述
  "keio-shogaku-eigo-p06": same("M12 40a20 20 0 0 1 40 0v8H12z", "M32 40l10-11 M19 40h2 M32 27v-1 M45 40h-2"), // 計器
  "keio-shogaku-eigo-p07": same("M40 10a13 13 0 0 0-14 17L11 42l11 11 15-15a13 13 0 0 0 17-14l-8 7-9-9z"), // スパナ
  "keio-shogaku-eigo-p08": same("M16 18h32v18H16z", "M27 18v18 M37 18v18 M8 38h48l-7 12H16z M8 56q6-4 12 0t12 0 12 0 12 0"), // コンテナ船
  "keio-shogaku-eigo-p09": same("M36 24h12v16H36z", "M10 32h18 M10 22h18 M10 42h18 M52 20v24"),
  "keio-shogaku-eigo-p10": same(LENS, "M40 40l13 13 M21 25h14 M21 32h9"),
  "keio-shogaku-eigo-p11": same(SHEET, "M22 24h18 M22 33h18 M22 42h10"),
  "keio-shogaku-eigo-p12": ["M18 20l-8 16h16z M46 20l-8 16h16z", "M32 12v40 M20 52h24 M12 20h40 M18 20l-8 16h16z M46 20l-8 16h16z"], // 天秤
  "keio-shogaku-sekaishi-p01": same("M12 52V20h7v6h7v-6h12v6h7v-6h7v32z", "M27 52V42a5 5 0 0 1 10 0v10 M32 20V9l9 3-9 4"), // 城壁の都市
  "keio-shogaku-sekaishi-p02": same("M12 34h40v18H12z M12 34L32 16l20 18z", "M27 52V41h10v11 M28 16l8-6 M36 16l-8-6"), // 移動式の天幕
  "keio-shogaku-sekaishi-p03": same("M12 24h40v28H12z", "M25 24v-9h14v9 M20 24v28 M44 24v28 M28 38h8"), // 旅行かばん
  "keio-shogaku-sekaishi-p04": same("M8 52v-9h8v-9h8v-9h16v9h8v9h8v9z", "M28 25v-9h8v9 M28 52V34h8v18"), // 階段状の神殿
  "keio-shogaku-sekaishi-p05": same("M32 14c4 7 14 11 14 20 0 4-3 7-6 8H24c-3-1-6-4-6-8 0-9 10-13 14-20z", "M32 14V7 M29 10h6 M23 42v11h18V42 M32 53v-6"), // 玉ねぎ形の屋根
  "keio-shogaku-sekaishi-p06": same("M16 14h32v36H16z", "M12 14h40 M12 50h40 M25 22v20 M32 22v20 M39 22v12"), // 答案の巻物
  "keio-shogaku-ronbun-p01": same("M18 24h28l-3 18a11 11 0 0 1-22 0z", "M18 24q-8 0-9-9q7 0 11 6 M46 24q8 0 9-9q-7 0-11 6 M27 32v2 M37 32v2 M28 44h8"), // 牛
  "keio-shogaku-ronbun-p02": same("M14 26h36L34 54h-4z", "M22 26a6 6 0 1 1 5-9 6 6 0 0 1 10 0 6 6 0 1 1 5 9 M24 42h16"), // 花束
  "keio-shogaku-ronbun-p03": same("M28 8h8v14l18 10v7l-18-5v11l7 5v5l-11-3-11 3v-5l7-5V34l-18 5v-7l18-10z", "M15 33v1 M49 33v1"), // 飛行機
  "keio-shogaku-ronbun-p04": same("M12 30h40v24H12z", "M24 30V12h16v18 M28 20l3 3 6-6 M22 30h20"), // 投票箱
};

const BY_TYPE: [RegExp, Motif][] = [
  [/長文/, same(SHEET, "M22 24h18 M22 32h18 M22 40h18")],
  [/文法/, same(BLANK, "M18 16h-6v32h6 M46 16h6v32h-6")],
  [/短文/, same(BUBBLE, "M18 22h20 M18 29h12")],
  [/記述|論述/, same(PENCIL, "M36 18l10 10")],
];
const DEFAULT_MOTIF = same("M32 10l7 14 15 2-11 11 3 15-14-7-14 7 3-15-11-11 15-2z"); // 星

type StickerExam = Pick<ExamListItem, "id" | "practiceType">;

export const hasOwnMotif = (id: string) => id in MOTIFS;

function motifOf(e: StickerExam): Motif {
  return MOTIFS[e.id] ?? BY_TYPE.find(([re]) => re.test(e.practiceType ?? ""))?.[1] ?? DEFAULT_MOTIF;
}

/** 演習の番号から、色と傾きを決める（同じ演習はいつも同じ見た目） */
const numberOf = (id: string) => Number(id.match(/(\d+)$/)?.[1] ?? 1) - 1;

export function Sticker({ exam, got, big }: { exam: StickerExam; got: boolean; big?: boolean }) {
  const [fill, line] = motifOf(exam);
  const n = numberOf(exam.id);
  return (
    <span className={`stk-art ${got ? `got c${n % 4} r${n % 5}` : ""} ${big ? "big" : ""}`} aria-hidden>
      <svg viewBox="0 0 64 64">
        <path className="stk-fill" d={fill} />
        <path className="stk-line" d={line} />
      </svg>
    </span>
  );
}
