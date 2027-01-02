// 大学が公表した入試の得点状況（合格最低点・受験者平均点）。結果画面の「本番と比べる」と、1日通し模試で使う。
// 値は公表資料から転記する。公表がない学部は書かない（推測の値を入れない）。

export interface OfficialResults {
  university: string;
  faculty: string;
  /** 入学年度 */
  year: number;
  /** 合格最低点の満点（全科目の合計） */
  total: number;
  /** 方式ごとの合格最低点（正規合格者の最低総合点）と、その方式で使う科目（模試の科目名） */
  methods: { id: string; name: string; pass: number; subjects: string[] }[];
  /** 科目ごとの受験者平均点。label は公表資料での科目の呼び方が模試と違うとき */
  means: Record<string, { mean: number; max: number; label?: string }>;
  source: { title: string; url: string; checkedAt: string };
}

export const OFFICIAL_RESULTS: OfficialResults[] = [
  {
    university: "慶應義塾大学",
    faculty: "商学部",
    year: 2026,
    total: 400,
    methods: [
      { id: "a", name: "A方式", pass: 279, subjects: ["英語", "世界史"] },
      { id: "b", name: "B方式", pass: 300, subjects: ["英語", "世界史", "論文テスト"] },
    ],
    // 平均点は A方式・B方式の受験者全体。地理歴史は日本史・世界史などを合わせた、得点補正前の値
    means: {
      英語: { mean: 116.9, max: 200 },
      世界史: { mean: 66.73, max: 100, label: "地理歴史全体・補正前" },
      論文テスト: { mean: 62.17, max: 100 },
    },
    source: {
      title: "慶應義塾大学 2026年度 一般選抜 得点状況",
      url: "https://www.keio.ac.jp/files/4b09860d1ae7c06f2c52616e7fc3c44aba80eb28ec3a1fdb39cfe717f5c2ac62",
      checkedAt: "2027-01-02",
    },
  },
];

export const officialFor = (e: { university: string; faculty: string }) => OFFICIAL_RESULTS.find((r) => r.university === e.university && r.faculty === e.faculty);
