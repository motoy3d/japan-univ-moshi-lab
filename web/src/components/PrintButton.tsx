import { useEffect, useRef, useState } from "react";

const FONT_WAIT_MS = 3000;
/** 印刷を呼んでから、この時間内に印刷画面が開かなければ案内を出す */
const NO_DIALOG_MS = 1500;

/**
 * 印刷ボタン。
 * - 書体の読み込み中はその旨を表示し、押せるのは準備ができてから。押した処理の中で待つと、
 *   操作から外れた印刷として無視するブラウザがある
 * - 印刷機能のないブラウザ（LINE・X などのアプリ内）では window.print() が黙って無視されるので、開き方を案内する
 */
export function PrintButton() {
  const [ready, setReady] = useState(false);
  const [failed, setFailed] = useState(false);
  const [copied, setCopied] = useState(false);
  const timer = useRef<number | undefined>(undefined);

  // 用紙や中身を切り替えると追加の書体を読むので、そのたびに待つ。届かないときは待たずに印刷できるようにする
  useEffect(() => {
    let wait: number | undefined;
    const done = () => {
      window.clearTimeout(wait);
      setReady(true);
    };
    const loading = () => {
      setReady(false);
      window.clearTimeout(wait);
      wait = window.setTimeout(done, FONT_WAIT_MS);
    };
    const fonts = document.fonts;
    if (fonts?.status === "loading") loading();
    else done();
    fonts?.addEventListener?.("loading", loading);
    fonts?.addEventListener?.("loadingdone", done);
    return () => {
      window.clearTimeout(wait);
      fonts?.removeEventListener?.("loading", loading);
      fonts?.removeEventListener?.("loadingdone", done);
    };
  }, []);

  useEffect(() => {
    const opened = () => {
      window.clearTimeout(timer.current);
      setFailed(false);
    };
    window.addEventListener("beforeprint", opened);
    return () => {
      window.clearTimeout(timer.current);
      window.removeEventListener("beforeprint", opened);
    };
  }, []);

  const print = () => {
    setFailed(false);
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => setFailed(true), NO_DIALOG_MS);
    try {
      window.print();
    } catch {
      setFailed(true);
    }
  };
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(location.href);
      setCopied(true);
    } catch {
      setCopied(false);
    }
  };

  return (
    <>
      <button className="btn btn-primary" style={{ marginLeft: "auto" }} onClick={print} disabled={!ready}>
        {ready ? "印刷 / PDFで保存" : "印刷の準備中…"}
      </button>
      {failed && (
        <div className="print-help" role="alert">
          <b>印刷画面が開かないときは</b>
          <ul>
            <li>LINE・X・Instagram などのアプリの中で開いていると印刷できません。メニューから「ブラウザで開く」を選ぶか、リンクをコピーして Safari や Chrome で開いてください。</li>
            <li>iPhone・iPad の Safari では、共有ボタン →「プリント」でも印刷・PDF保存ができます。</li>
          </ul>
          <button className="btn" onClick={copy}>{copied ? "コピーしました" : "このページのリンクをコピー"}</button>
        </div>
      )}
    </>
  );
}
