/**
 * 公開している科目の並び。題名・共有用の画像などで使う。
 * 科目を足したらここに加え、web/index.html の題名・説明・画像の代替文を直し、`npm run images` で共有用の画像を作り直す
 * （抜けは tests/subjects.test.ts が見つける）。
 */
export const SUBJECT_LABELS: Record<string, string> = { 英語: "英語", 世界史: "世界史", 論文テスト: "小論文" };
export const SUBJECT_LINE = Object.values(SUBJECT_LABELS).join("・");
