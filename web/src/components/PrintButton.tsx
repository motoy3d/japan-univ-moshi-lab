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
export function PrintButton({ pdf }: { /** 同じ中身の PDF の名前（scripts/build-pdf.ts が作る） */ pdf: string }) {
  return isHomeScreenApp() ? <SharePdfButton name={pdf} /> : <DialogPrintButton />;
}

/** iPhone・iPad のホーム画面に追加して開いたアプリか（この値は iOS にしかない） */
export const isHomeScreenApp = () => (navigator as { standalone?: boolean }).standalone === true;

/**
 * ホーム画面のアプリ用。iOS はここで window.print() を無視するので、できあがった PDF を共有の画面に渡す
 * （共有の画面に「プリント」と「“ファイル”に保存」がある）。
 * 共有は押した操作の中で呼ばないと断られるので、PDF は先に読み込んでおく
 */
function SharePdfButton({ name }: { name: string }) {
  const [file, setFile] = useState<File | "loading" | "failed">("loading");
  const [failed, setFailed] = useState(false);
  useEffect(() => {
    const ctl = new AbortController();
    setFile("loading");
    setFailed(false);
    fetch(`/pdf/${name}.pdf`, { signal: ctl.signal })
      .then(async (r) => {
        const blob = await r.blob();
        // ファイルがないとき、画面の HTML が 200 で返ることがあるので中身を確かめる
        if (!r.ok || (await blob.slice(0, 5).text()) !== "%PDF-") throw new Error("PDF がない");
        const f = new File([blob], `${(document.title || name).replace(/[/\\:]/g, "・")}.pdf`, { type: "application/pdf" });
        setFile(navigator.canShare?.({ files: [f] }) ? f : "failed");
      })
      .catch(() => ctl.signal.aborted || setFile("failed"));
    return () => ctl.abort();
  }, [name]);

  const key = /^(.+)-(key|ja)$/.exec(name);
  const share = async () => {
    if (typeof file === "string") return;
    try {
      await navigator.share({ files: [file] });
    } catch (e) {
      if ((e as Error).name !== "AbortError") setFailed(true); // 共有の画面を閉じただけなら何もしない
    }
  };
  return (
    <>
      <button className="btn btn-primary" style={{ marginLeft: "auto" }} onClick={share} disabled={typeof file === "string"}>
        {file === "loading" ? "PDFを準備中…" : "PDFを共有・印刷"}
      </button>
      {(failed || file === "failed") && (
        <div className="print-help" role="alert">
          <b>このアプリからは印刷できませんでした</b>
          <p style={{ margin: "4px 0 8px" }}>リンクをコピーして Safari のアドレス欄に貼り付けて開くと、印刷・PDF保存ができます。</p>
          {/* 結果の画面はこのアプリの中の記録を使い Safari では開けないので、だれでも開ける解答・解説のページを渡す */}
          <CopyLink path={key ? `/exams/${key[1]}/answer-key${key[2] === "ja" ? "?view=translation" : ""}` : undefined} />
        </div>
      )}
    </>
  );
}

function CopyLink({ path }: { path?: string }) {
  const [copied, setCopied] = useState(false);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(path ? location.origin + path : location.href);
      setCopied(true);
    } catch {
      setCopied(false);
    }
  };
  return <button className="btn" onClick={copy}>{copied ? "コピーしました" : "このページのリンクをコピー"}</button>;
}

function DialogPrintButton() {
  const [ready, setReady] = useState(false);
  const [failed, setFailed] = useState(false);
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
          <CopyLink />
        </div>
      )}
    </>
  );
}
