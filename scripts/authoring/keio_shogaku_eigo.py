# 慶應義塾大学 商学部 英語 の模試を組み立てる共通部品。
# 各回の原稿スクリプト（scripts/build-keio-shogaku-NN.py）から使う。形式の根拠は
# content/profiles/keio-shogaku-eigo.json と docs/authoring/README.md を参照。
import hashlib
import json
import pathlib
import random
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]

# 配点（大学は非公表。予備校の想定配点を参考にした本模試の配点）
BLANK = 3   # 長文の空所補充
READ = 5    # 長文の下線部・内容一致・表題
GRAMMAR = 2  # IV
CLOZE = 2   # V
INFER = 4   # VI
WRITE = 3   # VII・VIII

SOURCE = "[Original passage written for this mock exam]"
SHEET_A = "解答用紙A（マークシート）"
TITLE_PROMPT = "Which one of the following titles best captures the main idea of the passage?"
VI_PROMPTS = [
    "Which one of the following can be inferred from the passage?",
    "Which one of the following statements is consistent with the content of the passage?",
    "With which one of the following statements would the author most likely agree?",
    "Which one of the following statements best captures the main argument of the passage?",
]


# ---------- 設問 ----------
# 設問番号は finalize() でまとめて振る（本番と同じく、長文は「空所 → その他」の順に番号を付けるため）
def mark(category, choices, answer, explanation, prompt=None, points=None):
    q = {"id": None, "kind": "mark", "no": None, "category": category}
    if prompt:
        q["prompt"] = prompt
    q.update({"choices": choices, "points": points, "answer": answer, "explanation": explanation})
    return q


def write(label, answers, explanation, points=WRITE, category="verb-form"):
    return {
        "id": None, "kind": "write", "no": None, "label": label, "category": category,
        "points": points, "answer": answers, "explanation": explanation,
    }


def blank(choices, answer, exp, category="logic"):
    """長文の空所（本文に {{b:N}}）。category: logic（論理・接続）/ vocab（語彙・語法）"""
    return mark(category, choices, answer, exp, points=BLANK)


def uline(no_hint, choices, answer, exp, prompt):
    """長文の下線部の設問（本文に {{u:N|...}}、prompt に underlined (N)）"""
    return mark("paraphrase", choices, answer, exp, prompt=prompt, points=READ)


def detail(prompt, choices, answer, exp):
    return mark("detail", choices, answer, exp, prompt=prompt, points=READ)


def title(choices, answer, exp, prompt=TITLE_PROMPT):
    return mark("main-idea", choices, answer, exp, prompt=prompt, points=READ)


def grammar(prompt, choices, answer, exp):
    """IV。prompt の空所は _____"""
    return mark("grammar", choices, answer, exp, prompt=prompt, points=GRAMMAR)


def cloze(choices, answer, exp):
    """V（本文に {{b:N}}）"""
    return mark("vocab", choices, answer, exp, points=CLOZE)


# ---------- 大問 ----------
def mark_instruction(first, last, what="の設問について最も適切なものを"):
    return f"次の英文を読み、（{first}）〜（{last}）{what}選択肢 1〜4 から選び、その番号を{SHEET_A}の解答欄（{first}）〜（{last}）にマークしなさい。"


def long_section(label, first, last, paragraphs, notes, questions):
    # 本番どおり (i) 空所の設問 → (ii) その他の設問。番号もこの順に振る
    blanks = [q for q in questions if not q.get("prompt")]
    others = [q for q in questions if q.get("prompt")]
    return {
        "label": label,
        "instruction": mark_instruction(first, last),
        "passage": {"paragraphs": paragraphs, "notes": notes, "source": SOURCE},
        "groups": [
            {"instruction": "(i) In the context of this passage, choose the most suitable expression to fill in each blank.", "answerLine": True, "questions": blanks},
            {"instruction": "(ii) In the context of this passage, choose the best answer for each question.", "answerLine": True, "questions": others},
        ],
    }


def grammar_section(questions, first=30, last=36):
    return {
        "label": "IV",
        "instruction": f"次の英文（{first}）〜（{last}）の空所に入る最も適切なものを選択肢 1〜4 から選び、その番号を{SHEET_A}の解答欄（{first}）〜（{last}）にマークしなさい。",
        "groups": [{"instruction": "", "questions": questions}],
    }


def cloze_section(paragraphs, questions, first=37, last=42):
    return {
        "label": "V",
        "instruction": f"次の英文の空所（{first}）〜（{last}）に入る最も適切なものを選択肢 1〜4 から選び、その番号を{SHEET_A}の解答欄（{first}）〜（{last}）にマークしなさい。",
        "passage": {"paragraphs": paragraphs, "source": SOURCE},
        "groups": [{"instruction": "", "questions": questions}],
    }


def short_section(items, first=43):
    """VI。items = [(本文, 選択肢, 正解, 解説[, 設問文]), ...]（4題）。設問文を省くと VI_PROMPTS の順。
    本番は年によって NOT や「続く文を選ぶ」も出るので、回ごとに1題は設問文を変える"""
    groups = []
    for i, (text, choices, ans, exp, *prompt) in enumerate(items):
        q = mark("inference", choices, ans, exp, prompt=prompt[0] if prompt else VI_PROMPTS[i], points=INFER)
        groups.append({"instruction": "", "answerLine": True, "passage": {"label": f"({first + i})", "paragraphs": [text], "source": SOURCE}, "questions": [q]})
    return {
        "label": "VI",
        "instruction": f"次の英文（{first}）〜（{first + len(items) - 1}）を読み、それぞれの設問について最も適切なものを選択肢 1〜4 から選び、その番号を{SHEET_A}の解答欄（{first}）〜（{first + len(items) - 1}）にマークしなさい。",
        "groups": groups,
    }


def verb_section(paragraphs, words, forms, questions):
    """VII。words は語群（アルファベット順）、forms は {動詞: [語形...]}（二回使用の判定用）"""
    return {
        "label": "VII",
        "instruction": "次の英文を読み、空所（a）〜（f）に入る、文脈の上で最も適した動詞を下記の語群から選び、必要に応じて語形を変えて解答用紙Bの解答欄に記入しなさい。ただし、各解答欄に記入する語は一語のみとし、同じ動詞を二回以上選んではいけない。同じ動詞を二回以上選んだ場合は、正解が含まれていてもその解答は得点にならない。",
        "sheetNotice": "ここからは解答用紙Bを使用しなさい。",
        "passage": {"paragraphs": paragraphs, "source": SOURCE},
        "groups": [{"instruction": "", "wordBox": sorted(words), "wordForms": forms, "questions": questions}],
    }


def noun_section(paragraphs, words, forms, questions, example="例： decide → decision"):
    """VIII。動詞の名詞形のみ（〜ing 形は不可）"""
    return {
        "label": "VIII",
        "instruction": "次の英文を読み、空所（a）〜（e）に入る、文脈の上で最も適した名詞を解答用紙Bの解答欄に記入しなさい。下記の動詞の最も適切な名詞形のみを使用すること。ただし、〜ing 形は使用してはいけない。また、同じ動詞を二回以上選んではいけない。同じ動詞を二回以上選んだ場合は、正解が含まれていてもその解答は得点にならない。",
        "example": example,
        "passage": {"paragraphs": paragraphs, "source": SOURCE},
        "groups": [{"instruction": "", "wordBox": sorted(words), "wordForms": forms, "questions": questions}],
    }


# ---------- 仕上げ ----------
# 解説・設問文に出てくる番号は、原稿に直接書かない。原稿には次の印を書き、番号はここで計算して埋める。
#   {c2}        選択肢の番号（原稿での並びの2番目）→ 正解の位置を入れ替えたあとの番号
#   {p:英文}    その英文がある段落 → 「第5段落」
#   {nth:英文}  同じく、英語の設問文で使う序数 → "fifth"
# 番号を直接書いた解説（「3 が一致」「第5段落」「次の段落」）と、本文にない・複数の段落にある英文は、ここで止める。
# 段落を足す・選択肢を並べ替えると番号がずれるのに、直し漏れが公開まで残ったことがあるため（2026-12）
ORDINALS = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]
_TOKEN = re.compile(r"\{(c|p:|nth:)([^{}]+)\}")
_RAW_CHOICE = re.compile(r"(?<![0-9０-９第.\-(（A-Za-z$約])[1-4](?=\s*(?:は|が|・|。|も|で|の|に|を|、|）|\)|$|と))")
_RAW_PARA = re.compile(r"第[0-9０-９一二三四五六七八九十・]+段落|(?:前|次|後|直前|直後|最初|最終|冒頭|末尾)の?段落")
_RAW_ORDINAL = re.compile(r"\b(?:%s|last|final|next|previous|\d+(?:st|nd|rd|th))\s+paragraph" % "|".join(ORDINALS), re.I)


def plain(text):
    """本文の印（空所・下線部）を外した英文"""
    return re.sub(r"\{\{[bw]:\w+\}\}", "___", re.sub(r"\{\{u:\w+\|(.*?)\}\}", r"\1", text))


def _paragraph_of(quote, paragraphs, where):
    hits = [i for i, p in enumerate(paragraphs) if quote in plain(p)]
    if len(hits) != 1:
        raise SystemExit(f"{where}: 根拠の英文「{quote}」が、本文の{'どの段落にもない' if not hits else f'{len(hits)}つの段落にある'}")
    return hits[0]


def fill_numbers(text, paragraphs, order, where, prompt=False):
    """印を番号に置き換える。order[i] は、原稿の選択肢 i+1 の、並べ替え後の番号"""
    raw = _TOKEN.sub("＃", text)
    bad = [m.group(0) for m in _RAW_PARA.finditer(raw)] + [m.group(0) for m in _RAW_ORDINAL.finditer(raw)]
    if order and not prompt:
        bad += [m.group(0) for m in _RAW_CHOICE.finditer(raw)]
    if bad:
        raise SystemExit(f"{where}: 番号が直接書かれている（{'、'.join(bad)}）。{{c2}} {{p:英文}} {{nth:英文}} で書く: {text}")

    def sub(m):
        kind, v = m.groups()
        if kind == "c":
            if not order or not v.isdigit() or not 1 <= int(v) <= len(order):
                raise SystemExit(f"{where}: 選択肢の印 {m.group(0)} が不正")
            return str(order[int(v) - 1])
        n = _paragraph_of(v, paragraphs, where)
        return f"第{n + 1}段落" if kind == "p:" else ORDINALS[n]

    return _TOKEN.sub(sub, text)


def _number_and_balance(sections, exam_id, seed):
    """番号を振り、正解の位置を 1〜4 に均等に散らし（作問時は正解を2番目に置きがちなため）、解説の印を番号にする"""
    n_mark = n_write = 0
    for sec in sections:
        for g in sec["groups"]:
            for q in g["questions"]:
                if q["kind"] == "mark":
                    n_mark += 1
                    q["id"], q["no"] = f"m{n_mark}", n_mark
                else:
                    n_write += 1
                    q["id"], q["no"] = f"w{n_write}", n_write
    marks = [q for sec in sections for g in sec["groups"] for q in g["questions"] if q["kind"] == "mark"]
    targets = ([1, 2, 3, 4] * (len(marks) // 4 + 1))[: len(marks)]
    random.Random(seed).shuffle(targets)
    order = {}
    for q, t in zip(marks, targets):
        a, ch = q["answer"], q["choices"]
        o = list(range(1, len(ch) + 1))
        ch[a - 1], ch[t - 1] = ch[t - 1], ch[a - 1]
        o[a - 1], o[t - 1] = t, a
        q["answer"], order[q["id"]] = t, o
    for sec in sections:
        for g in sec["groups"]:
            paras = (g.get("passage") or sec.get("passage") or {}).get("paragraphs", [])
            for q in g["questions"]:
                where = f"{exam_id} 大問{sec['label']} {q['id']}"
                q["explanation"] = fill_numbers(q["explanation"], paras, order.get(q["id"]), where)
                if q.get("prompt"):
                    q["prompt"] = fill_numbers(q["prompt"], paras, order.get(q["id"]), where, prompt=True)
    return n_mark, n_write


COVER_NOTES = [
    "受験番号と氏名は、解答用紙A（マークシート）と解答用紙Bのそれぞれ所定の欄に必ず記入すること。さらに、解答用紙A（マークシート）の受験番号欄をマークすること。",
    "解答は、すべて指定された解答用紙の所定の欄に記入またはマークすること。I〜VI は解答用紙A（マークシート）、VII・VIII は解答用紙Bを使用する。",
    "解答用紙A（マークシート）への記入に先立って、用紙上に記載された注意事項を必ず読むこと。",
    "解答用紙A（マークシート）にはHBの黒鉛筆を使用し、たとえば（12）と表示のある問いに対して 3 と解答する場合は、解答欄（12）の 3 をマークすること。",
    "問題冊子の余白は下書きに用いてよい。",
    "試験開始の合図とともに全てのページが揃っているか確認し、ページの抜けや重複があった場合は直ちに監督者に申し出ること。",
]
DISCLAIMER = "本模試は、過去の出題形式（大問構成・設問形式・分量）を参考に独自に作成したオリジナル問題です。慶應義塾大学および同大学の入学試験とは一切関係がありません。配点は大学から公表されていないため、本模試独自の想定配点です。"


# ---------- 全訳 ----------
def _hash(paragraphs):
    return hashlib.sha256("\n".join(paragraphs).encode()).hexdigest()[:12]


def passages_of(sections):
    """本文と、訳のファイルでの見出し（大問の番号。短文は VI-43 のように問題番号を付ける）"""
    for s in sections:
        if s.get("passage"):
            yield s["label"], s["passage"]
        for g in s["groups"]:
            if g.get("passage"):
                yield f"{s['label']}-{g['passage']['label'].strip('()')}", g["passage"]


def attach_translation(sections, exam_id):
    """content/translations/<exam_id>.json があれば、本文に全訳（段落ごと）を付ける。
    英文が訳を作ったときと違っていたら止める（訳を見直してから source を書き換える）"""
    path = ROOT / "content/translations" / f"{exam_id}.json"
    if not path.exists():
        return
    data = json.loads(path.read_text(encoding="utf-8"))
    for key, passage in passages_of(sections):
        t = data.pop(key, None)
        if t is None:
            raise SystemExit(f"{path.name}: {key} の訳がない")
        now = _hash(passage["paragraphs"])
        if t["source"] != now:
            raise SystemExit(f"{path.name}: {key} の英文が、訳を作ったときから変わっている。訳を見直したら source を {now} にする")
        passage["translation"] = t["paragraphs"]
    if data:
        raise SystemExit(f"{path.name}: 対応する本文がない訳: {', '.join(data)}")


def finalize(sections, exam_id, edition, seed):
    """番号を振り、正解の位置を均等化して content/exams/<exam_id>.json に書き出す"""
    n_mark, n_write = _number_and_balance(sections, exam_id, seed)

    attach_translation(sections, exam_id)
    exam = {
        "id": exam_id,
        "profile": "keio-shogaku-eigo",
        "university": "慶應義塾大学",
        "faculty": "商学部",
        "subject": "英語",
        "title": "慶應義塾大学 商学部 英語 予想模試",
        "edition": edition,
        "durationMin": 90,
        "totalPoints": 200,
        "coverNotes": COVER_NOTES,
        "disclaimer": DISCLAIMER,
        "sections": sections,
    }
    out = ROOT / "content/exams" / f"{exam_id}.json"
    out.write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for s in sections:
        texts = list(s.get("passage", {}).get("paragraphs", []))
        for g in s["groups"]:
            texts += g.get("passage", {}).get("paragraphs", [])
        words = len(re.sub(r"\{\{[buw]:\w+\|?|\}\}", " ", " ".join(texts)).split())
        qs = [q for g in s["groups"] for q in g["questions"]]
        print(f"{s['label']:>4}: {words:4d} words, {len(qs):2d} 問, {sum(q['points'] for q in qs):3d} 点")
    print("mark", n_mark, "write", n_write, "total", sum(q["points"] for s in sections for g in s["groups"] for q in g["questions"]))
    return exam


PRACTICE_DISCLAIMER = "本演習は、過去の出題形式を参考に独自に作成したオリジナル問題です。慶應義塾大学および同大学の入学試験とは一切関係がありません。模試（第1回・第2回…）とは別の問題で、模試に再び出ることはありません。"


def finalize_practice(sections, practice_id, title, practice_type, minutes, seed):
    """大問演習を content/practice/<practice_id>.json に書き出す。
    番号は 1 から振り直す（本文の {{b:N}} などは演習内の番号で書く）。正解の位置は模試と同じく均等化する"""
    n_mark, n_write = _number_and_balance(sections, practice_id, seed)
    total = sum(q["points"] for s in sections for g in s["groups"] for q in g["questions"])
    attach_translation(sections, practice_id)
    exam = {
        "id": practice_id,
        "kind": "practice",
        "practiceType": practice_type,
        "profile": "keio-shogaku-eigo",
        "university": "慶應義塾大学",
        "faculty": "商学部",
        "subject": "英語",
        "title": title,
        "edition": "大問演習",
        "durationMin": minutes,
        "totalPoints": total,
        "coverNotes": ["解答は、マークの設問は番号を、記述の設問は英単語を解答欄に記入すること。", "問題冊子の余白は下書きに用いてよい。"],
        "disclaimer": PRACTICE_DISCLAIMER,
        "sections": sections,
    }
    out = ROOT / "content/practice" / f"{practice_id}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    words = sum(len(re.sub(r"\{\{[buw]:\w+\|?|\}\}", " ", " ".join(s.get("passage", {}).get("paragraphs", []) + [p for g in s["groups"] for p in g.get("passage", {}).get("paragraphs", [])])).split()) for s in sections)
    print(f"{practice_id}: {practice_type} {minutes}分 マーク{n_mark} 記述{n_write} {total}点 本文{words}語")
    return exam
