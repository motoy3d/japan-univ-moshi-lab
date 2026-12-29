import { useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api";
import { currentUser } from "../auth";
import { useTitle } from "../hooks";
import { CONTACT_TEXT_MAX, CONTACT_TOPICS, type ContactTopic } from "../../../shared/types";

/** お問い合わせ。ログインなしで送れる。運営者は管理画面で読み、メールで返信する */
export function ContactPage() {
  useTitle("お問い合わせ");
  const [topic, setTopic] = useState<ContactTopic>("service");
  const [email, setEmail] = useState(() => currentUser()?.email ?? "");
  const [text, setText] = useState("");
  const [state, setState] = useState<"idle" | "busy" | "sent">("idle");
  const [error, setError] = useState<string>();

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setState("busy");
    setError(undefined);
    try {
      await api.contact({ topic, email, text });
      setState("sent");
    } catch (err) {
      setError((err as Error).message);
      setState("idle");
    }
  };

  return (
    <div style={{ maxWidth: 560 }}>
      <h1>お問い合わせ</h1>
      {state === "sent" ? (
        <p className="notice" role="status">お問い合わせを受け付けました。返信が必要な場合は、入力されたメールアドレスにご連絡します。</p>
      ) : (
        <form className="card grid" style={{ gap: 18 }} onSubmit={submit}>
          <label className="field">
            <span>種類</span>
            <select value={topic} onChange={(e) => setTopic(e.target.value as ContactTopic)}>
              {Object.entries(CONTACT_TOPICS).map(([k, v]) => <option key={k} value={k}>{v}</option>)}
            </select>
          </label>
          <label className="field">
            <span>返信先のメールアドレス</span>
            <input type="email" required maxLength={254} autoComplete="email" value={email} onChange={(e) => setEmail(e.target.value)} />
          </label>
          <label className="field">
            <span>内容</span>
            <textarea required rows={7} maxLength={CONTACT_TEXT_MAX} value={text} onChange={(e) => setText(e.target.value)} />
          </label>
          {error && <p className="error" role="alert">{error}</p>}
          <p className="small muted" style={{ margin: 0 }}>入力された情報は、お問い合わせへの対応に使い、1年後に削除します。詳しくは<Link to="/privacy">プライバシーポリシー</Link>をご覧ください。</p>
          <button className="btn btn-primary" type="submit" disabled={state === "busy"}>{state === "busy" ? "送信中…" : "送信する"}</button>
        </form>
      )}
    </div>
  );
}
