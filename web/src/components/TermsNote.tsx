import { Link } from "react-router-dom";

/**
 * 登録せずに使う人への、利用規約の表示。規約ページを置くだけでは契約の内容にならないので（民法548条の2）、
 * 受験・印刷・採点など、利用を始める操作の近くに置く。受験途中の解答を失わないよう、別のタブで開く。
 */
export function TermsNote() {
  return (
    <p className="small muted" style={{ margin: 0 }}>
      受験・印刷・採点などの利用には<Link to="/terms" target="_blank">利用規約</Link>が適用されます。同意のうえご利用ください。情報の取扱いは<Link to="/privacy" target="_blank">プライバシーポリシー</Link>をご覧ください。
    </p>
  );
}
