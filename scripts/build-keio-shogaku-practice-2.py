# 慶應商学部 英語 大問演習（第2弾: 演習7〜12）の原稿 → content/practice/*.json を生成する。
# 大問演習の問題は模試とは別にストックし、模試には再掲しない（npm run validate が重複を検査）。
# 本文・設問はすべてオリジナル。手順は docs/authoring/README.md。
#   python3 scripts/build-keio-shogaku-practice-2.py
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from authoring.keio_shogaku_eigo import *  # noqa: E402,F403

# ───────────────────────── 演習7 長文（論説）: 修繕の価値 ─────────────────────────
p = [
    "Politicians love to cut ribbons. A new bridge, a new hospital wing, or a new railway line offers a visible symbol of progress and a photograph for the next election campaign. Repairing an old bridge offers neither. It is expensive, it causes traffic delays, and when it is done well, nobody notices anything at all. {{b:1}}, many societies have developed a persistent bias toward building new things and neglecting the things they already have. I want to argue that this bias is not merely wasteful but dangerous, and that maintenance deserves far more respect than it receives.",
    "The costs of neglect are rarely visible at first. A road surface develops small cracks; water seeps into them, freezes, and expands; the cracks widen into potholes; and eventually the foundation beneath the road must be rebuilt. Bridges, tunnels, and dams age in similar ways, although their failures are far rarer and far more dangerous. Engineers often say that money spent on timely repair can save several times as much in reconstruction later. Yet because the damage accumulates slowly, it is easy to postpone the work from one budget to the next. {{u:4|Each delay seems reasonable on its own; it is only the sum of them that proves ruinous}}.",
    "The same pattern appears far beyond roads. Water pipes in many older cities lose a significant share of the water they carry through leaks before it reaches any household. School buildings are allowed to deteriorate until repairs cost more than replacement. Even software follows this logic: companies that keep adding new features to a program while neglecting the old code underneath eventually find that every change takes longer and breaks something else. Programmers have a name for this accumulated burden, \"technical debt,\" and the metaphor is apt, because the interest {{b:2}} whether or not anyone is paying attention.",
    "Why does maintenance receive so little attention? Part of the answer lies in how organizations reward their members. An engineer who designs an innovative new structure may win prizes and promotions; an engineer who keeps an old one in good condition for thirty years is unlikely to be celebrated, since her success consists precisely in the absence of events. {{u:5|Disasters that never happen leave no trace in the record}}. Funding systems reinforce the problem. In many countries, governments find it easier to borrow money for new construction than to pay for routine upkeep, which must come out of ordinary annual budgets that are always under pressure.",
    "There is also a cultural dimension. We tend to tell the history of technology as a story of inventions: the steam engine, the telephone, the computer. But for most of the time that any technology is in use, the work that keeps it running is repair, cleaning, and adjustment, performed by people whose names rarely appear in history books. A historian who wishes to understand how a city's water supply actually worked would learn more from the records of its maintenance crews than from the speeches made when the reservoir was opened. Museums proudly display the first examples of famous machines, but rarely the tools that were used to keep them in service.",
    "Some organizations have shown that a different approach is possible. Certain railway companies, for example, monitor the condition of their tracks continuously and schedule repairs before faults develop, rather than waiting for something to break. Such programs require patience and steady funding, and their benefits appear only as an absence of accidents and delays. But when they are sustained over many years, they tend to cost less in total than a cycle of neglect followed by emergency reconstruction.",
    "None of this means that new construction is unnecessary. Growing populations need new homes and new transport, and some old structures are genuinely beyond saving. The point is rather that the choice between building and maintaining should be made openly, on the basis of the full costs over the life of a structure, instead of being {{b:3}} by the attractions of a ribbon-cutting ceremony. Some governments now require that any proposal for a new project include a plan, and a budget, for its upkeep over several decades.",
    "Ordinary citizens can contribute as well. Voters who reward politicians only for new projects encourage the very bias that causes the problem, while voters who ask what is being done to protect existing schools, pipes, and bridges create pressure in the opposite direction. {{u:6|Admiring what lasts is less exciting than admiring what is new}}, but a society that cannot learn to do so will find itself spending ever larger sums to replace things it could have kept.",
]
q = [
    blank(["As a result", "Nevertheless", "For instance", "In contrast"], 1,
          "新しい建設は目に見えて評価され、修繕はうまくいっても誰にも気づかれない。『その結果』、新しい物を作り、すでにある物をおろそかにする偏りが生まれた。As a result。Nevertheless（それにもかかわらず）は逆接、For instance（例えば）・In contrast（対照的に）は前の内容とつながらない。"),
    blank(["disappears", "accumulates", "declines", "pauses"], 2,
          "技術的負債の利子は、誰も注意を払っていなくても『たまっていく』。accumulates。{p:because the damage accumulates slowly}の「損傷はゆっくり積み重なる」とも対応する。disappears（消える）・declines（減る）・pauses（止まる）は「借金の比喩がぴったり」という流れと逆。", category="vocab"),
    blank(["driven", "prevented", "delayed", "rejected"], 1,
          "be driven by ~「〜に突き動かされる・左右される」。建てるか直すかの選択は、テープカットの式典の魅力に『左右されて』ではなく、全期間の費用にもとづいて開かれた形で行うべきだ。prevented（妨げられる）・delayed（遅らされる）・rejected（退けられる）では「式典の魅力」とのつながりが通らない。", category="vocab"),
    uline(4, [
        "every single postponement looks sensible, but together they lead to great damage",
        "repairs that are delayed usually turn out to be unnecessary",
        "engineers deliberately delay repairs in order to increase their budgets",
        "the cost of a repair is the same whenever it is carried out",
    ], 1, "一回ごとの先送りはもっともらしく見えるが、積み重なると破滅的になる、という意味。{c1} が一致。{c2} は「やがて土台から作り直すことになる」と矛盾。{c3} は本文にない。{c4} は「早めの修理は後の再建費用の何倍も節約できる」と矛盾。",
          "Underlined (4) suggests that ___."),
    uline(5, [
        "Engineers who maintain old structures rarely keep written records of their work.",
        "Because good maintenance prevents events from happening, its success is hard to see and rarely rewarded.",
        "Most disasters are never reported in the newspapers.",
        "Historians are not interested in the causes of disasters.",
    ], 2, "古い構造物を30年良い状態に保った技術者の成功は『何も起きないこと』そのものなので、記録に残らず評価されにくい。{c2} が一致。{c1}・{c3}・{c4} は本文にない。",
          "What does the author mean by underlined (5)?"),
    uline(6, [
        "people should stop admiring new buildings altogether",
        "valuing maintenance requires overcoming a natural preference for novelty",
        "old structures are usually more beautiful than new ones",
        "citizens are more interested in maintenance than politicians are",
    ], 2, "長持ちする物を評価するのは、新しい物を評価するより地味だが、それを学ばない社会は保てたはずの物の作り直しに費用をかけ続ける。新しさを好む傾向を乗り越える必要がある、ということなので {c2}。{c1} は「新しい建設が不要というわけではない」と矛盾。{c3}・{c4} は本文にない。",
          "In underlined (6), the author implies that ___."),
    detail("According to the passage, why is it easy to postpone repairs?", [
        "Because the damage develops slowly, so that each year the need seems less urgent.",
        "Because repairs are usually cheaper if they are carried out later.",
        "Because most citizens prefer to keep old structures unchanged.",
        "Because engineers are rarely consulted about the condition of roads.",
    ], 1, "{p:because the damage accumulates slowly}「損傷はゆっくり積み重なるので、予算から予算へと先送りしやすい」と一致する {c1}。{c2} は本文と逆、{c3}・{c4} は本文にない。"),
    detail("Which one of the following is NOT mentioned in the passage as an example of neglected maintenance?", [
        "Water pipes that lose water through leaks.",
        "School buildings that are allowed to deteriorate.",
        "Software whose old code is neglected.",
        "Airports whose runways are left unrepaired.",
    ], 4, "{p:Water pipes in many older cities}に、水道管の漏水、劣化するまで放置される校舎、古いコードを放置したソフトウェアが挙がっている。空港の滑走路は述べられていないので {c4}。"),
    detail("Which one of the following best describes the author's view of new construction?", [
        "It should be banned until all existing structures have been repaired.",
        "It is sometimes necessary, but the decision should take account of the full costs over a structure's life.",
        "It is always more expensive than maintenance.",
        "It is the main cause of traffic delays in modern cities.",
    ], 2, "{p:None of this means that new construction is unnecessary}「新しい建設が不要というわけではない」「建てるか直すかは、構造物の全期間の費用にもとづいて開かれた形で選ぶべきだ」と一致する {c2}。{c1}・{c3} は言い過ぎ、{c4} は本文にない。"),
    title([
        "The Hidden Value of Keeping Things Working",
        "How to Design a Famous Bridge",
        "Why New Railways Are Better Than Old Ones",
        "The History of the Steam Engine",
    ], 1, "新しい物を作ることばかり評価され、修繕が軽んじられる偏りを批判し、修繕の価値を説く文章。{c1} が全体を表す。{c2}・{c3}・{c4} は本文の主張ではない。"),
]
finalize_practice([long_section("III", 1, 10, p, ["pothole 道路の穴", "technical debt 技術的負債（後回しにした手直しの積み重なり）", "reservoir 貯水池"], q)],
                  "keio-shogaku-eigo-p07", "大問演習7 長文（論説）修繕の価値", "長文（論説）", 25, seed=107)

# ───────────────────────── 演習8 長文（物語・歴史）: コンテナが変えた港 ─────────────────────────
p = [
    "In the early 1950s, loading a cargo ship was much as it had been for centuries. Goods arrived at the dock in sacks, barrels, crates, and bundles of every shape and size, and gangs of dockworkers carried them aboard one piece at a time, fitting them into the hold like the pieces of a puzzle. A large ship could spend a week or more in port, and the cost of handling cargo often {{b:1}} the cost of carrying it across the ocean. Theft was common, since goods passed through many hands, and damage was frequent. Workers often waited for hours for a ship to arrive, and employment on the docks was irregular and frequently dangerous.",
    "Malcolm McLean was not a sailor. He had little experience of the sea, but he understood the cost of moving goods very well. He had built a successful trucking company in North Carolina, and he spent much of his time watching his trucks wait in long lines at the docks while their loads were unpacked and carried onto ships. According to a story he later told, it occurred to him during one such wait that it would be far simpler to lift the entire body of the truck onto the ship. {{u:4|Whether or not the moment happened exactly as he described it}}, the idea that followed was simple in principle and extremely difficult in practice.",
    "Rather than putting whole trucks on ships, which would waste space on wheels and engines, McLean settled on detachable metal boxes that could be lifted from a truck by a crane and stacked aboard a vessel. To test the idea, he bought a shipping company and converted an old tanker. In April 1956, the ship, named the Ideal X, sailed from Newark, New Jersey, to Houston, Texas, carrying fifty-eight containers on a platform built over its deck. The crane lifted each box from its truck and set it in place in a matter of minutes. The voyage was a success, and the handling costs proved to be {{b:2}} a small fraction of those for conventional cargo.",
    "The early years were nevertheless difficult. Ports had to build new cranes and large open areas for storing containers, and railways and trucking firms had to adapt their equipment. Different companies used boxes of different sizes, and shipping lines, ports, and governments all had reasons to prefer the sizes they already used, so that a container belonging to one line could not easily be handled by another. {{u:5|The container could not deliver its full benefits until it stopped being one company's invention and became everyone's standard}}. In the late 1960s, after lengthy negotiations, international standards for container dimensions and fittings were adopted, allowing boxes to move freely among ships, trains, and trucks around the world.",
    "Demand from an unexpected source also helped. During the Vietnam War, the American military struggled to move supplies through crowded ports, and McLean's company was hired to carry cargo by container. The military was impressed by how quickly the containers could be unloaded and how little of their contents went missing. McLean's ships, which might otherwise have returned empty across the Pacific, began stopping in Japan to collect goods for the American market, an early sign of the trade routes that would later carry vast quantities of Asian manufactured goods to consumers around the world.",
    "The consequences reached far beyond the docks. Because containers required space and deep water, shipping moved away from old harbors in city centers toward new terminals on the outskirts, and waterfront districts that had been busy for generations fell silent. Some of them were later redeveloped as offices, apartments, and parks. The number of dockworkers needed to handle a given amount of cargo fell dramatically, and dockworkers' unions, which had resisted the change, negotiated agreements to protect the incomes of their members as jobs disappeared. Manufacturers, on the other hand, gained the ability to {{b:3}} production in distant countries, confident that parts and finished goods could be moved cheaply and reliably.",
    "Today the container is so familiar that it is easy to overlook. Millions of identical steel boxes cross the oceans every year, and few of the people who buy the goods inside them have any idea how they arrived. {{u:6|Its very ordinariness is a measure of its success}}. Like many of the most influential inventions, it did not create a new product so much as change the cost of doing something old, and in doing so it reshaped where goods are made, where people work, and how cities use their waterfronts.",
]
q = [
    blank(["exceeded", "excused", "followed", "lowered"], 1,
          "荷役の費用が、海を越えて運ぶ費用を『上回る』ことも多かった。exceeded。直前の「1週間以上港に留まる」「一つずつ運び込む」という非効率の説明に合う。excused（許した）・followed（後に続いた）・lowered（下げた）は意味が通らない。", category="vocab"),
    blank(["only", "never", "hardly", "no longer"], 1,
          "航海は成功し、荷役の費用は従来の貨物の『ほんの』一部にすぎなかった。only。never・hardly・no longer では「わずかな割合ではない」ことになり、The voyage was a success と合わない。"),
    blank(["locate", "abandon", "forbid", "restrict"], 1,
          "locate production in ~「生産を〜に置く」。部品や完成品を安く確実に運べると確信できたので、遠い国に生産拠点を置けるようになった。abandon（やめる）・forbid（禁じる）・restrict（制限する）は confident that ~ の内容と合わない。", category="vocab"),
    uline(4, [
        "McLean's story was invented by journalists after his death",
        "the author is not certain that McLean's account of the moment is completely accurate",
        "McLean never actually worked in the trucking industry",
        "McLean was unable to remember when he had the idea",
    ], 2, "「その瞬間が本人の語ったとおりに起きたかどうかはともかく」という言い方で、筆者は話の正確さを保証していない。{c2} が一致。{c1}・{c3}・{c4} は本文にない（{c3} は「トラック会社を築いた」と矛盾）。",
          "By underlined (4), the author suggests that ___."),
    uline(5, [
        "Containers were useful only to the company that had invented them.",
        "The container became truly useful only after boxes of common sizes were adopted by everyone.",
        "Other companies refused to use containers because they were too expensive.",
        "Each company should design containers suited to its own ships.",
    ], 2, "会社ごとに箱の大きさが違い、他社の箱を扱えなかった。寸法と金具の国際規格ができて初めて、船・鉄道・トラックの間を自由に動けるようになった。{c2} が一致。{c1} は言い過ぎ、{c3}・{c4} は本文にない。",
          "What does the author mean by underlined (5)?"),
    uline(6, [
        "Containers are now so common that people no longer notice them, which shows how completely they have succeeded.",
        "Containers are no longer as successful as they once were.",
        "The success of containers depends on their being painted in ordinary colors.",
        "Most people dislike containers because they are ugly.",
    ], 1, "直前の「あまりに身近なので見過ごしやすい」「中の商品を買う人はどう届いたか知らない」を受けて、誰も気に留めないほど当たり前になったこと自体が成功の証しだ、という意味。{c1} が一致。{c2}・{c3}・{c4} は本文にない。",
          "Which one of the following best explains underlined (6)?"),
    detail("Which one of the following is NOT mentioned in the passage as a problem of conventional cargo handling?", [
        "Ships spent a long time in port.",
        "Goods were often stolen.",
        "Goods were frequently damaged.",
        "There were not enough ships to carry the cargo.",
    ], 4, "{p:Theft was common}に、港に1週間以上とどまること、盗難、破損、不規則で危険な雇用が挙がっている。船の不足は述べられていないので {c4}。"),
    detail("According to the passage, why did shipping move away from old harbors in city centers?", [
        "Because city governments banned large ships from their harbors.",
        "Because containers required large areas of space and deep water.",
        "Because dockworkers refused to work in the old harbors.",
        "Because the old harbors had been damaged during the war.",
    ], 2, "{p:Because containers required space and deep water}「コンテナには広い場所と深い水深が必要だったので、海運は都心の古い港から郊外の新しいターミナルへ移った」と一致する {c2}。{c1}・{c3}・{c4} は本文にない。"),
    detail("Which one of the following is true according to the passage?", [
        "Before turning to shipping, McLean had run a trucking business.",
        "The Ideal X was a new ship built specially to carry containers.",
        "International standards for containers were adopted before 1956.",
        "Dockworkers' unions welcomed the introduction of containers.",
    ], 1, "{p:a successful trucking company in North Carolina}「ノースカロライナでトラック会社を築いた」と一致する {c1}。{c2} は「古いタンカーを改造した」と矛盾。{c3} は「1960年代後半」と矛盾。{c4} は「変化に抵抗した」と矛盾。"),
]
finalize_practice([long_section("II", 1, 9, p, ["hold 船倉", "terminal （港の）ターミナル"], q)],
                  "keio-shogaku-eigo-p08", "大問演習8 長文（物語・歴史）コンテナが変えた港", "長文（物語・歴史）", 25, seed=108)

# ───────────────────────── 演習9 文法・語法（7問）＋ 中文空所（6問） ─────────────────────────
iv = grammar_section([
    grammar("Hardly had the meeting begun _____ the fire alarm went off.", ["than", "when", "that", "then"], 2,
            "Hardly had S p.p. when ~「〜するとすぐに…」。否定の副詞 Hardly が文頭に出て倒置になっている。than は No sooner と組む。"),
    grammar("The doctor suggested that he _____ more exercise.", ["to take", "taking", "take", "having taken"], 3,
            "suggest that S (should) + 原形。提案・要求を表す動詞の後の that 節では、主語が he でも動詞の原形を使う。that 節の中には主語に続く述語動詞が必要なので、to take・taking・having taken は入らない。"),
    grammar("I would rather you _____ anything about this to the others yet.", ["didn't say", "not saying", "won't say", "to say"], 1,
            "would rather S + 過去形「S に〜してほしい」。現在のことでも仮定法過去を使うので didn't say。主語 you の後には述語動詞が必要なので not saying・to say は入らず、未来の will も使わない。"),
    grammar("This is the village _____ my grandmother grew up.", ["which", "where", "what", "whose"], 2,
            "後ろが my grandmother grew up で完全な文（目的語が欠けていない）なので関係副詞 where。which にするなら in which。"),
    grammar("He is used to _____ up early, so the 6 a.m. flight does not bother him.", ["get", "getting", "got", "have got"], 2,
            "be used to -ing「〜するのに慣れている」。to は前置詞。used to + 原形（以前は〜したものだ）と区別する。"),
    grammar("Neither the manager nor the employees _____ aware of the problem.", ["was", "is", "were", "has been"], 3,
            "neither A nor B が主語のとき、動詞は B（近い方）に合わせる。the employees は複数なので were。"),
    grammar("The doctor advised him to cut _____ on sugar and salt.", ["down", "off", "out", "in"], 1,
            "cut down on ~「〜を減らす」。cut off（切り離す）・cut out（切り取る・やめる）は on と組まない。cut in（割り込む）も意味が合わない。"),
], first=1, last=7)
v = cloze_section([
    "When people estimate how long a task will take, they are usually too {{b:8}}. Students predict that they will finish essays days before the deadline and then submit them at the last minute; governments announce that a new stadium will open in three years and cut the ribbon after six. Psychologists call this tendency the planning fallacy, and it is remarkably {{b:9}}: people continue to underestimate even after repeated experience of being late.",
    "One explanation is that, when we plan, we imagine the task going smoothly. We picture the steps we intend to take, but we fail to {{b:10}} for interruptions, illnesses, and the many small problems that are individually unlikely but collectively almost certain to occur. Our own past delays, meanwhile, are easy to explain away as the result of unusual circumstances.",
    "A useful remedy is to look outward rather than inward. Instead of asking how long this particular project should take, planners can ask how long similar projects have actually taken in the past, and use that figure as a starting point. This approach, sometimes called taking the outside view, feels less {{b:11}}, since it ignores everything we believe is special about our own case. Yet the evidence suggests that it {{b:12}} far more accurate forecasts.",
    "Another simple technique is to break a task into small parts and estimate each one separately, which makes forgotten steps easier to notice. None of these methods eliminates the problem entirely, but even a modest improvement can {{b:13}} considerable frustration and expense.",
], [
    cloze(["optimistic", "pessimistic", "anxious", "punctual"], 1,
          "optimistic「楽観的な」。レポートは締め切りぎりぎり、競技場は3年の予定が6年。時間を少なく見積もりすぎるのは楽観的すぎるから。pessimistic（悲観的な）・anxious（心配性の）なら多めに見積もるはずで逆。punctual（時間を守る）は例と矛盾。"),
    cloze(["persistent", "rare", "harmless", "recent"], 1,
          "persistent「しつこい・なかなか消えない」。遅れた経験を何度しても過小評価を続ける、というコロン以下の説明に合う。rare（まれな）・harmless（無害な）・recent（最近の）はコロン以下と結びつかない。"),
    cloze(["allow", "apologize", "compete", "qualify"], 1,
          "allow for ~「〜を考慮に入れる」。中断や病気など、一つ一つは起こりにくいが全体としてはほぼ確実に起こる問題を見込んでいない。apologize for（謝る）・compete for（競う）・qualify for（資格を得る）は意味が通らない。"),
    cloze(["satisfying", "expensive", "common", "dangerous"], 1,
          "feel less satisfying「あまり満足感がない」。自分の計画の特別な点をすべて無視するので、気持ちの上では納得しにくい。直後の Yet（しかし実際には予測がずっと正確になる）との対比にも合う。expensive・common・dangerous は since 以下の理由と結びつかない。"),
    cloze(["produces", "prevents", "postpones", "pretends"], 1,
          "produce more accurate forecasts「より正確な予測を生む」。prevents（妨げる）は Yet の逆接と合わず、postpones（延期する）・pretends（ふりをする）は意味が通らない。"),
    cloze(["save", "spend", "cause", "raise"], 1,
          "save frustration and expense「いらだちと出費を省く」。わずかな改善でもかなりの手間と費用が省ける。spend・cause・raise では改善がいらだちや出費を生むことになり逆。"),
], first=8, last=13)
finalize_practice([iv, v], "keio-shogaku-eigo-p09", "大問演習9 文法・語法と中文の空所補充 その2", "文法・語法／中文空所", 15, seed=109)

# ───────────────────────── 演習10 短文の内容推測（4題） ─────────────────────────
vi = short_section([
    ("In the hot summer of 1858, the smell from the River Thames in London became so bad that the episode became known as the Great Stink. For years, much of the city's sewage had flowed into the river, which had long been a source of drinking water for many residents. Members of Parliament, whose building stood beside the river, found the smell almost unbearable, and within weeks they approved funding for a new system of sewers designed by the engineer Joseph Bazalgette. The system carried waste away from the center of the city and took many years to complete. Outbreaks of cholera in London became far less frequent once it was in operation, although at the time many experts believed that the disease was spread by bad air rather than by contaminated water.",
     ["Experts in 1858 generally agreed that cholera was spread by contaminated water.",
      "The new sewers were completed within a few weeks.",
      "The discomfort of lawmakers helped to speed up a decision to improve the city's sewers.",
      "The River Thames was not used as a source of drinking water."],
     3, "議事堂が川沿いにあった議員たちが悪臭に耐えられず、数週間のうちに下水道の資金を承認した。議員の不快さが決定を早めたと推測できるので {c3}。{c1} は「多くの専門家は悪い空気が原因と考えていた」と矛盾。{c2} は「完成に何年もかかった」と矛盾。{c4} は「多くの住民の飲み水の源だった」と矛盾。"),
    ("In salary negotiations, the first number mentioned often has a lasting influence on the final agreement. In a series of well-known experiments, participants who were shown an arbitrary high figure before estimating a price gave consistently higher estimates than those who were shown a low one, even when they knew that the figure had been chosen at random. Negotiation trainers therefore often advise people to make the first offer when they have a good idea of what a fair outcome would be, since a well-chosen opening figure frames the discussion that follows. When people know very little about the value of what is being discussed, however, it may be wiser to let the other side speak first, so that they do not accidentally set an anchor that works against their own interests.",
     ["People are not influenced by numbers that they know were chosen at random.",
      "Whether to make the first offer depends partly on how much one knows about a fair outcome.",
      "Negotiators should always wait for the other side to speak first.",
      "The final agreement in a negotiation is rarely related to the first offer."],
     2, "公正な結果がよく分かっているときは先に提示し、価値がよく分からないときは相手に先に言わせるほうがよい。先に提示するかどうかは知識の量による、という内容なので {c2}。{c1} は「でたらめと知っていても影響された」と矛盾。{c3} は always が言い過ぎ。{c4} は「最初の数字が最終合意に影響し続ける」と矛盾。"),
    ("Public libraries are often described as relics of an age before the internet, institutions whose purpose has been taken over by search engines and online shops. This view misunderstands what libraries actually do. On any weekday, a large public library may be helping job seekers fill out applications, offering a quiet place to study to students who have none at home, running reading groups for young children, and providing free internet access to people who cannot afford it at home. It is one of the few indoor public spaces where nobody is expected to buy anything. Cutting library budgets because books can now be found online is a little like closing parks because people can now look at pictures of trees on their screens.",
     ["Libraries should stop lending books and offer only internet access.",
      "Public libraries provide important services that go well beyond lending books.",
      "Search engines have made public libraries unnecessary.",
      "Parks are more important to cities than libraries."],
     2, "図書館は求職者の手助け、勉強場所、子どもの読書会、無料のネット接続など、本の貸し出しを超える役割を担い、何も買わなくてよい数少ない屋内の公共空間だ、という主張。{c2} に同意するはず。{c1} は本文にない、{c3} は筆者が退ける見方、{c4} は比喩を取り違えている。"),
    ("On hot summer days, the center of a large city can be several degrees warmer than the surrounding countryside. Dark roofs and roads absorb sunlight during the day and release the heat slowly at night, while tall buildings block the wind and vehicles and air conditioners add heat of their own. This difference, known as the urban heat island effect, is not merely a matter of comfort: during heat waves, it can increase the risk of illness and death, especially among elderly people living alone. Cities are therefore experimenting with lighter-colored roofs and pavements that reflect more sunlight, and with planting trees, which provide shade and cool the air as water evaporates from their leaves.",
     ["Cities are warmer than the countryside only during the day.",
      "Air conditioners are the main cause of high temperatures in cities.",
      "The extra heat in cities is a health risk that can be reduced by changes to surfaces and by planting trees.",
      "Trees make cities warmer by blocking the wind."],
     3, "都市の熱は快適さの問題にとどまらず健康の危険があり、明るい色の屋根や舗装、植樹で和らげようとしている、というのが要旨。{c3} が一致。{c1} は「夜にゆっくり熱を放出する」と矛盾。{c2} は原因の一つにすぎない。{c4} は「木は日陰をつくり空気を冷やす」と矛盾。"),
], first=1)
finalize_practice([vi], "keio-shogaku-eigo-p10", "大問演習10 短文の内容推測 その2", "短文の内容推測", 15, seed=110)

# ───────────────────────── 演習11 記述: 動詞の語形（6問）＋ 名詞形（5問） ─────────────────────────
VII_FORMS = {
    "baffle": ["baffle", "baffles", "baffled", "baffling"],
    "devote": ["devote", "devotes", "devoted", "devoting"],
    "dig": ["dig", "digs", "dug", "digging"],
    "divide": ["divide", "divides", "divided", "dividing"],
    "lie": ["lie", "lies", "lay", "lain", "lying", "lied"],
    "mistake": ["mistake", "mistakes", "mistook", "mistaken", "mistaking"],
}
vii = verb_section([
    "The Rosetta Stone was discovered in 1799 by French soldiers who were {{w:a}} the foundations of a fort near the town of Rashid, in Egypt. The stone carried the same official decree written in three scripts: Egyptian hieroglyphs, a later Egyptian script known as demotic, and ancient Greek. Scholars had long been {{w:b}} by hieroglyphs, and since Greek could still be understood, many hoped that the stone would quickly reveal their meaning. In fact, the task would take more than twenty years.",
    "Part of the difficulty {{w:c}} in a widely shared assumption. For centuries, European writers had {{w:d}} hieroglyphs for purely symbolic pictures, each standing for an idea rather than a sound. The French scholar Jean-François Champollion, who had {{w:e}} himself for years to the study of ancient languages, including Coptic, showed in 1822 that many of the signs represented sounds. The English scientist Thomas Young had made important progress earlier, and the question of how much credit each man deserves has {{w:f}} historians ever since.",
], list(VII_FORMS), VII_FORMS, [
    write("a", ["digging"], "were + -ing（過去進行形）。dig the foundations「土台を掘る」。dig – dug – dug、-ing 形は g を重ねて digging。"),
    write("b", ["baffled"], "had been + 過去分詞（過去完了の受動態）。be baffled by ~「〜に当惑する・お手上げである」。"),
    write("c", ["lay"], "lie in ~「〜にある」の過去形。lie – lay – lain。他動詞 lay（置く）の過去形 laid と混同しない。"),
    write("d", ["mistaken"], "had + 過去分詞（過去完了）。mistake A for B「A を B と取り違える」。mistake – mistook – mistaken。"),
    write("e", ["devoted"], "had + 過去分詞。devote oneself to ~「〜に専念する」。"),
    write("f", ["divided"], "has + 過去分詞（現在完了）。divide historians「歴史家の意見を二分してきた」。"),
])
VIII_FORMS = {
    "explain": ["explanation", "explanations"],
    "fail": ["failure", "failures"],
    "maintain": ["maintenance"],
    "persist": ["persistence", "persistency"],
    "pronounce": ["pronunciation", "pronunciations"],
}
viii = noun_section([
    "Adults who begin learning a foreign language often worry that they have started too late. It is true that children usually acquire a more native-like {{w:a}}, but adults have advantages of their own: they can follow a grammatical {{w:b}}, use dictionaries efficiently, and plan their study in ways that young children cannot. Many adults also have a clear sense of why they want to learn, which can carry them through difficult periods.",
    "What matters most is {{w:c}}. Many learners give up after a few months, treating their first {{w:d}} to understand a real conversation as proof that they lack talent. Those who succeed tend to accept such moments as a normal part of learning. They also understand that a language, once learned, requires {{w:e}}: skills that are not used regularly gradually fade, and even fluent speakers who stop practicing for several years may find themselves searching for words they once knew well. Short, regular practice, even ten minutes a day, tends to work better than occasional long sessions.",
], list(VIII_FORMS), VIII_FORMS, [
    write("a", ["pronunciation"], "a more native-like + 名詞。pronounce → pronunciation「発音」。つづりが pronounce から変わり o が落ちる点に注意。", category="noun-form"),
    write("b", ["explanation"], "a grammatical + 名詞。explain → explanation「説明」。つづりの i が落ちる点に注意。", category="noun-form"),
    write("c", ["persistence", "persistency"], "What matters most is + 名詞。persist → persistence「粘り強さ」。直後の「数か月であきらめる人が多い」と対比。", category="noun-form"),
    write("d", ["failure"], "their first + 名詞 + to do。fail → failure「（〜し）損なうこと」。初めて会話が分からなかったことを才能がない証拠と受け取る。", category="noun-form"),
    write("e", ["maintenance"], "requires + 名詞。maintain → maintenance「維持」。ai が e に変わる点に注意。使わない技能は衰える、とコロン以下で説明。", category="noun-form"),
], example="例： arrive → arrival")
finalize_practice([vii, viii], "keio-shogaku-eigo-p11", "大問演習11 記述（動詞の語形・名詞形） その2", "記述（語形・名詞形）", 15, seed=111)

# ───────────────────────── 演習12 長文（学術）: 二つの側をもつ市場 ─────────────────────────
p = [
    "Many of the most valuable firms of recent decades share a peculiar structure. Rather than manufacturing commodities themselves, they operate platforms that bring together distinct groups of users who derive benefits from one another's participation: buyers and sellers in an online marketplace, drivers and passengers in a ride-hailing service, advertisers and searchers on a search engine. Economists describe such arrangements as two-sided markets, and their analysis has {{b:1}} several long-standing assumptions about competition and pricing.",
    "The defining feature of a two-sided market is the presence of indirect network effects. The utility of the platform to members of one group is contingent on the number of participants in the other: a marketplace with many sellers attracts buyers, and a marketplace with many buyers attracts sellers. {{b:2}}, a platform that gains an early advantage may find that its growth becomes self-sustaining, while a rival with a smaller network struggles to entice either side. Economists characterize such markets as exhibiting positive feedback, in which incremental advantages are amplified rather than dissipated. This dynamic illuminates why such markets are frequently dominated by one or two firms.",
    "The concept was formalized in the early 2000s, partly in response to puzzles in the payment card industry. A card network must induce consumers to carry its cards and merchants to accept them, and neither group has much reason to participate unless the other already does. The fees that merchants pay, which consumers rarely see, have long been a source of controversy, and economists found that the standard tools for assessing whether such fees were excessive did not adequately capture the interdependence of the two sides.",
    "The pricing strategies of platforms can appear irrational when viewed through the lens of conventional economics. Many platforms charge one side nothing at all, or even subsidize it, while recovering their costs from the other. Newspapers often sold copies at prices below the cost of printing them, relying on advertisers to offset the deficit; manufacturers of game consoles have sometimes sold consoles at a loss and earned their profits from fees paid by game developers. {{u:5|What looks like generosity toward one group is better understood as an investment in attracting the other}}. The side that is more sensitive to price, or whose presence is more valuable to the other side, is typically the one that receives preferential treatment.",
    "Launching a platform presents a distinctive difficulty, often described as the chicken-and-egg problem. Buyers will not join a marketplace without sellers, and sellers will not join without buyers. Successful platforms have circumvented this dilemma in various ways: by initially supplying one side themselves, by concentrating on a small community in which both sides could be recruited simultaneously, or by offering substantial inducements to early participants. {{b:3}} such strategies are expensive, they are frequently the only means of reaching the point at which network effects begin to operate.",
    "For antitrust authorities, two-sided markets pose genuine analytical challenges. A conventional test of market power asks whether a firm can profitably raise prices above costs, but a platform that charges consumers nothing may nonetheless exercise considerable power over the businesses that depend on it for access to those consumers. {{u:6|A price of zero is not necessarily evidence of a competitive market}}. Moreover, conduct that would arouse suspicion in a conventional industry, such as selling below cost, may be a legitimate response to the structure of a two-sided market, while conduct that appears harmless may serve to entrench a dominant position.",
    "Some economists argue that the dominance of a single platform is partly beneficial, since users on both sides gain from being part of the largest possible network. Others contend that this argument is exaggerated, pointing out that users frequently participate in several platforms simultaneously, a practice known as multihoming, which limits the advantages of size. Where multihoming is inexpensive, as when a driver can easily work for two ride-hailing services, competition among platforms may remain vigorous. {{b:4}} switching is costly, because users' data, reputations, or social connections cannot easily be transferred, a dominant platform may face little effective challenge.",
    "These considerations have prompted proposals to require that platforms allow users to transfer their data, or to operate in ways that are compatible with competitors. {{u:7|Such measures aim not to eliminate network effects but to prevent them from becoming permanent barriers}}. Proponents point to telecommunications, where rules allowing customers to keep their telephone numbers when changing providers reduced the cost of switching without undermining the networks themselves. Whether similar measures can succeed without diminishing the benefits that large digital networks provide remains one of the central questions in the economics of platforms.",
]
q = [
    blank(["unsettled", "confirmed", "invented", "simplified"], 1,
          "二つの側をもつ市場の分析は、競争と価格についての長年の前提を『揺るがした』。{p:can appear irrational when viewed}で従来の経済学では不合理に見える価格設定、{p:A conventional test of market power}で従来の市場支配力の検査が当てはまらないことが述べられる。unsettled。confirmed（裏づけた）は逆、invented（作り出した）・simplified（単純にした）も後の内容と合わない。", category="vocab"),
    blank(["Consequently", "Nonetheless", "Conversely", "Meanwhile"], 1,
          "一方の側の価値がもう一方の人数で決まる『結果として』、早く優位に立った基盤は自然に成長し続ける。Consequently。Nonetheless（それでも）は逆接、Conversely（逆に）・Meanwhile（その間に）は因果を表さない。"),
    blank(["Although", "Because", "Unless", "Once"], 1,
          "「これらの戦略は費用がかかる『が』、ネットワーク効果が働き始める地点に達する唯一の手段であることが多い」という譲歩。Although。Because では因果になり、Unless・Once では意味が通らない。"),
    blank(["Even if", "Unless", "Where", "So that"], 3,
          "前文の Where multihoming is inexpensive（複数の基盤の併用が安くすむ場合）と対になる『乗り換えの費用が高い場合には』。Where。Even if・Unless では「支配的な基盤への挑戦がほとんどない」という結論と論理が合わず、So that は文が成り立たない。"),
    uline(5, [
        "Platforms often give money to charities in order to improve their reputation.",
        "Charging one group little or nothing is a deliberate strategy to attract the other group.",
        "Platforms usually lose money on both sides of the market.",
        "Advertisers are more generous than readers.",
    ], 2, "片方を無料にしたり補助したりするのは、気前のよさではなく、もう片方を引きつけるための投資だ、という意味。{c2} が一致。{c1}・{c4} は本文にない。{c3} は「もう一方の側から費用を回収する」と矛盾。",
          "What does the author mean by underlined (5)?"),
    uline(6, [
        "a platform that charges consumers nothing may still have great power in the market",
        "free services are always of lower quality than paid ones",
        "competition authorities should require platforms to charge consumers",
        "markets in which prices are zero cannot be studied by economists",
    ], 1, "直前の「消費者から何も取らない基盤でも、消費者に届くために依存する事業者に対しては大きな力をふるいうる」の言い換え。{c1} が一致。{c2}・{c3}・{c4} は本文にない。",
          "Underlined (6) suggests that ___."),
    uline(7, [
        "The proposals are intended to stop large networks from forming at all.",
        "The proposals try to keep the benefits of network effects while making it easier for rivals to compete.",
        "The proposals would force all platforms to merge into a single network.",
        "The proposals aim to make it harder for users to leave a platform.",
    ], 2, "ネットワーク効果そのものをなくすのではなく、それが恒久的な参入の壁になるのを防ぐのがねらい。電話番号を持ち運べる制度の例も「乗り換えの費用を下げつつ、ネットワークは損なわなかった」。{c2} が一致。{c1} は not to eliminate と矛盾、{c3}・{c4} は逆。",
          "Which one of the following best explains underlined (7)?"),
    detail("According to the passage, what is the \"chicken-and-egg problem\" faced by new platforms?", [
        "Each group of users is unwilling to join until the other group is already present.",
        "Platforms cannot decide which product to sell first.",
        "Early participants usually leave as soon as the platform becomes popular.",
        "Competition authorities refuse to approve new platforms.",
    ], 1, "{p:Buyers will not join a marketplace without sellers}「売り手がいなければ買い手は参加せず、買い手がいなければ売り手は参加しない」と一致する {c1}。{c2}・{c3}・{c4} は本文にない。"),
    detail("Which one of the following is NOT mentioned in the passage as a way in which platforms have solved the problem of launching?", [
        "Supplying one side of the market themselves at first.",
        "Concentrating on a small community where both sides can be recruited together.",
        "Offering large incentives to early participants.",
        "Merging with an established rival platform.",
    ], 4, "{p:by initially supplying one side themselves}に、最初は片方を自ら供給する、両方を同時に集められる小さな共同体に絞る、初期の参加者に大きな誘因を与える、の三つが挙がっている。既存の競合との合併は述べられていないので {c4}。"),
    title([
        "How to Start a Successful Online Business",
        "The Economics of Platforms That Serve Two Groups at Once",
        "Why Newspapers Lost Their Advertisers",
        "The History of the Payment Card",
    ], 2, "二つの利用者集団をつなぐ基盤の仕組み（間接的ネットワーク効果）、価格設定、立ち上げの難しさ、競争政策の課題を論じた文章。{c2} が全体を表す。{c1} は実用の助言ではない。{c3}・{c4} は一部の例にすぎない。"),
]
finalize_practice([long_section("I", 1, 10, p, ["ride-hailing 配車サービス", "inducement 誘因", "entrench 固定化する、根づかせる"], q)],
                  "keio-shogaku-eigo-p12", "大問演習12 長文（学術）二つの側をもつ市場", "長文（学術）", 25, seed=112)
