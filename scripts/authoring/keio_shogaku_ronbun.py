# 慶應義塾大学 商学部 論文テスト（B方式）の模試を組み立てる共通部品。
# 各回の原稿（scripts/build-keio-shogaku-ronbun-NN.py）から使う。形式の根拠は
# content/profiles/keio-shogaku-ronbun.json と docs/authoring/README.md を参照。
#
# 本文と指示文には [[キー]] を書く。キーに対応する設問の種類で、表示が決まる。
#   語群の空欄 … (1)┆(2) の2列 ／ 接続語 … （A） ／ 数値 … 桁数ぶんの列 ／ 抜き出し … （ア）
# マークシートの列の番号は、設問の順（問1 → 問2 → …）に自動で振る。
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
CHOICE_START = 11
A = "解答用紙A（マークシート）"
B = "解答用紙B"


def bank(instruction, words, items):
    """語群（2桁の番号）から選ぶ空欄。words は並べたい順（五十音順）、items は (キー, 正解の語, 配点, 解説)"""
    return {"type": "bank", "instruction": instruction, "choices": words, "choiceStart": CHOICE_START, "category": "ron-vocab",
            "items": [{"key": k, "answer": words.index(a) + 1, "points": p, "explanation": e} for k, a, p, e in items]}


def connectives(instruction, words, items):
    """接続語の空欄（A）〜。1桁の番号でマークする"""
    return {"type": "conn", "instruction": instruction, "choices": words, "category": "ron-connective",
            "items": [{"key": k, "answer": words.index(a) + 1, "points": p, "explanation": e} for k, a, p, e in items]}


def numbers(instruction, items):
    """数値をマークする空欄。items は (キー, 桁数, 正解, 配点, 解説)"""
    return {"type": "num", "instruction": instruction, "category": "ron-calc",
            "items": [{"key": k, "digits": d, "answer": a, "points": p, "explanation": e} for k, d, a, p, e in items]}


def select(instruction, key, choices, answer, points, explanation, figure=None):
    """図や式を選ぶ設問（1桁）。answer は選択肢の番号（1始まり）"""
    return {"type": "select", "instruction": instruction, "category": "ron-model",
            "items": [{"key": key, "answer": answer, "points": points, "explanation": explanation, "choices": choices, "figure": figure}]}


def extract(instruction, items):
    """本文からの抜き出し（ア）〜。items は (キー, 正解, 配点, 解説)"""
    return {"type": "extract", "instruction": instruction, "category": "ron-extract",
            "items": [{"key": k, "answer": [a], "maxChars": len(a), "points": p, "explanation": e} for k, a, p, e in items]}


def essay(label, prompt, frame, max_chars, model, viewpoints, points, why):
    """短い論述（自己採点）。frame は解答欄の前後の言葉（前, 後）"""
    if len(model) > max_chars:
        raise ValueError(f"{label}: 模範解答が {len(model)} 字で {max_chars} 字を超えている: {model}")
    exp = f"【模範解答】{model}（{len(model)}字）\n【採点の観点】" + " ".join(f"{'①②③④'[i]}{v}" for i, v in enumerate(viewpoints)) + f"\n【解説】{why}"
    return {"type": "essay", "instruction": "", "category": "ron-essay",
            "items": [{"label": label, "prompt": f"{prompt}\n{frame[0]}（　　　　　　　　　　　　　　）{frame[1]}", "answer": [model], "maxChars": max_chars, "points": points, "explanation": exp}]}


_n = {"mark": 0, "write": 0, "col": 0}


def section(label, instruction, paragraphs, groups, source=None):
    tokens, labels, out = {}, {}, []
    for g in groups:
        qs = []
        for i, it in enumerate(g["items"]):
            write = g["type"] in ("extract", "essay")
            kind = "write" if write else "mark"
            _n[kind] += 1
            q = {"id": f"{'w' if write else 'm'}{_n[kind]}", "kind": kind, "no": _n[kind]}
            if g["type"] == "essay":
                q["label"] = it["label"]
            elif g["type"] == "extract":
                q["label"] = "アイウエオ"[i]
                tokens[it["key"]] = f"{{{{w:{q['label']}}}}}"
            else:
                n = it.get("digits") or (2 if g["type"] == "bank" else 1)
                first = _n["col"] + 1
                _n["col"] += n
                col = f"{first}-{_n['col']}" if n > 1 else str(first)
                q["label"] = "ABCDEF"[i] if g["type"] == "conn" else col
                tokens[it["key"]] = f"{{{{b:{q['no']}}}}}"
                labels[it["key"]] = (first, _n["col"])
            q["category"] = g["category"]
            for k in ("prompt", "digits", "choices", "figure", "maxChars"):
                if it.get(k):
                    q[k] = it[k]
            if g["type"] == "essay":
                q["selfGrade"] = True
            q.update(points=it["points"], answer=it["answer"], explanation=it["explanation"])
            qs.append(q)
        out.append({k: v for k, v in {"instruction": g["instruction"], "choices": g.get("choices"), "choiceStart": g.get("choiceStart")}.items() if v is not None} | {"questions": qs})
    used = []

    def fill(text):
        def rep(m):
            used.append(m.group(1))
            return tokens[m.group(1)]
        # <キー> は解答欄の番号だけを文字で書く（接続語の「ただし，（A）は (13)」など）
        text = re.sub(r"<(\w+)>", lambda m: f"({labels[m.group(1)][0]})", text)
        return re.sub(r"\[\[(\w+)\]\]", rep, text)

    paras = [fill(p) for p in paragraphs]
    for g in out:
        g["instruction"] = fill(g["instruction"])
    # 同じ空欄が二度出るのはよい（本番にもある）
    need = set(tokens)
    if need - set(used):
        raise ValueError(f"大問{label}: 本文・指示文に出てこない空欄 {sorted(need - set(used))}")
    # 指示文に手で書いた解答欄の番号が、自動で振った番号と合っているか
    for g, src in zip(out, groups):
        if src["type"] in ("bank", "num"):
            first, last = labels[src["items"][0]["key"]][0], labels[src["items"][-1]["key"]][1]
            written = [int(n) for n in re.findall(r"\((\d\d+|[1-9](?=\)\())\)", g["instruction"])]
            if written and (min(written), max(written)) != (first, last):
                raise ValueError(f"大問{label}: 指示文の解答欄 {min(written)}〜{max(written)} が実際の {first}〜{last} と違う")
    passage = {"paragraphs": paras}
    if source:
        passage["source"] = source
    return {"label": label, "instruction": instruction, "passage": passage, "groups": out}


COVER_NOTES = [
    "受験番号と氏名は，解答用紙A（マークシート）と解答用紙Bのそれぞれ所定の欄に必ず記入すること。",
    "解答は，必ず指定された解答用紙の所定の欄に記入ないしマークすること。",
    "解答用紙A（マークシート）にはHBの黒鉛筆を使用すること。(12) と表示のある問いに 3 と解答する場合は，解答欄 (12) の 3 をマークする。",
    "2桁の数字の場合は，たとえば (19)(20) の解答が 36 なら，解答欄 (19) の 3 と，解答欄 (20) の 6 をマークする。3桁以上の場合も同様とする。",
    "字数の指定がある設問では，句読点も1字に数える。",
    "問題冊子の余白は下書きに用いてよい。",
]
DISCLAIMER = "本模試は、過去の出題形式（大問構成・設問形式・分量）を参考に独自に作成したオリジナル問題です。文章も本模試のために書き下ろしました。慶應義塾大学および同大学の入学試験とは一切関係がありません。配点は大学から公表されていないため、本模試独自の想定配点です。論述の設問は自動採点の対象外で、模範解答と採点の観点を見て自己採点します。"


def finalize(sections, exam_id, edition):
    exam = {
        "id": exam_id, "profile": "keio-shogaku-ronbun", "university": "慶應義塾大学", "faculty": "商学部", "subject": "論文テスト",
        "title": "慶應義塾大学 商学部 論文テスト（小論文） 予想模試", "edition": edition, "durationMin": 70, "totalPoints": 100,
        "coverNotes": COVER_NOTES, "disclaimer": DISCLAIMER, "sections": sections,
    }
    out = ROOT / "content" / "exams" / f"{exam_id}.json"
    out.write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for s in sections:
        qs = [q for g in s["groups"] for q in g["questions"]]
        chars = len(re.sub(r"\{\{[bw]:[^}]+\}\}|\{\{u:\w+\||\}\}", "", "".join(s["passage"]["paragraphs"])))
        print(f"大問{s['label']}: 本文 {chars}字 / 設問 {len(qs)} / {sum(q['points'] for q in qs)}点（うち自己採点 {sum(q['points'] for q in qs if q.get('selfGrade'))}点）")
    print(f"→ {out.relative_to(ROOT)}（解答欄 {_n['col']}）")


PRACTICE_DISCLAIMER = "本演習は、過去の出題形式を参考に独自に作成したオリジナル問題です。文章も本演習のために書き下ろしました。慶應義塾大学および同大学の入学試験とは一切関係がありません。模試とは別の問題で、模試に再び出ることはありません。論述の設問は自動採点の対象外で、模範解答と採点の観点を見て自己採点します。"


def finalize_practice(sec, practice_id, title, practice_type, minutes=35):
    """大問演習（大問1つ）を content/practice/<practice_id>.json に書き出す。sec は section() で作った大問。
    番号は演習ごとに1から振るので、次の section() を作る前に呼ぶこと"""
    qs = [q for g in sec["groups"] for q in g["questions"]]
    total = sum(q["points"] for q in qs)
    exam = {
        "id": practice_id, "kind": "practice", "practiceType": practice_type, "profile": "keio-shogaku-ronbun",
        "university": "慶應義塾大学", "faculty": "商学部", "subject": "論文テスト", "title": title, "edition": "大問演習",
        "durationMin": minutes, "totalPoints": total, "coverNotes": COVER_NOTES[1:], "disclaimer": PRACTICE_DISCLAIMER, "sections": [sec],
    }
    out = ROOT / "content" / "practice" / f"{practice_id}.json"
    out.write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    chars = len(re.sub(r"\{\{[bw]:[^}]+\}\}|\{\{u:\w+\||\}\}", "", "".join(sec["passage"]["paragraphs"])))
    print(f"{practice_id}: {practice_type} {minutes}分 本文{chars}字 設問{len(qs)} 解答欄{_n['col']} {total}点（うち自己採点 {sum(q['points'] for q in qs if q.get('selfGrade'))}点）")
    _n.update(mark=0, write=0, col=0)
