# 慶應商学部 英語 第4回 予想模試の原稿 → content/exams/keio-shogaku-eigo-04.json を生成する。
# 本文・設問はすべてオリジナル。手順は docs/authoring/README.md、形式は content/profiles/keio-shogaku-eigo.json。
#   python3 scripts/build-keio-shogaku-04.py
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from authoring.keio_shogaku_eigo import *  # noqa: E402,F403

sections = []

# ───────────────────────── I 長文・学術（品質の見えない市場とシグナル） ─────────────────────────
p1 = [
    "In 1970 the economist George Akerlof published a short paper on the market for used cars that would eventually transform the way economists think about exchange. His point of departure was an observation familiar to anyone who has purchased a secondhand vehicle: the seller knows far more about the car's condition than the buyer can discover in a brief inspection. Akerlof called defective cars lemons, and he asked what happens to a market in which buyers, {{b:1}} to distinguish good cars from bad, must offer a price that reflects the average quality on sale.",
    "The answer is unsettling. Owners of good cars, offered only the average price, will be reluctant to sell, since their vehicles are worth more than buyers are prepared to pay. As they withdraw, the average quality of the cars remaining on the market declines, buyers lower their offers accordingly, and still more owners of reasonable cars decide to keep them. In the extreme case, {{u:5|bad cars drive good ones out of the market altogether}}, and transactions that would have benefited both parties never take place. The difficulty lies not in any shortage of willing buyers or sellers but in the uneven distribution of information between them.",
    "Akerlof's argument was initially received with skepticism; reviewers at more than one journal reportedly regarded it as trivial or mistaken. Its significance became apparent only gradually, as economists recognized that the same mechanism operates wherever one party to a transaction possesses information that the other lacks: in the hiring of workers, the lending of money, and the sale of insurance. Markets of this kind do not necessarily collapse, but they {{b:2}} to institutions and practices that reduce the imbalance of information, and these institutions often explain features of economic life that would otherwise appear puzzling.",
    "One such practice is signaling. Michael Spence, who shared the Nobel Prize in economics with Akerlof and Joseph Stiglitz in 2001, observed that a person with favorable private information may be able to convey it by undertaking an action that would be prohibitively costly for someone without that information. A manufacturer confident in the reliability of its products can offer a generous warranty, since the warranty will rarely be claimed; a manufacturer of unreliable goods cannot afford to make the same promise. {{u:6|The warranty is persuasive precisely because it is expensive to fake}}. Spence's original illustration concerned education: if acquiring a degree is less arduous for more capable individuals, employers may treat the degree as evidence of capability, regardless of whether the education itself enhances productivity.",
    "The signaling interpretation of education is contentious, and few economists believe that schooling merely sorts students rather than teaching them anything. {{b:3}}, the theory has proved valuable in explaining conduct that seems wasteful when viewed in isolation. Firms spend lavishly on advertising that conveys almost no factual information about their products; banks erect imposing headquarters with marble floors; applicants for jobs accumulate qualifications that have little bearing on the work they will actually perform. In each case, the expenditure may function less as a direct contribution to value than as a costly declaration of confidence, addressed to observers who cannot verify quality for themselves.",
    "Brands can be understood in similar terms. A company that has invested heavily in cultivating a reputation has a great deal to lose if it sells a defective product, and consumers who recognize this can treat the brand as a kind of bond, forfeited in the event of misconduct. {{b:4}} the brand is valuable, its owner has an incentive to protect it by maintaining quality. This logic helps to explain why consumers will often pay a premium for a familiar name even when an unbranded alternative is physically identical: they are paying not for the product alone but for the assurance that its producer has something to lose. Luxury goods exhibit the same logic in an exaggerated form, since a considerable part of their appeal derives from the very fact that they are expensive to acquire and therefore difficult for others to imitate.",
    "Signals, however, are imperfect remedies. Because they are costly by design, they consume resources that might otherwise be devoted to productive purposes, and a society in which everyone competes to display credentials may end up investing heavily in signals that convey little beyond relative rank. When signals become cheap to imitate, moreover, they lose their informational content, and new and more expensive signals must be devised. {{u:7|The economics of information thus points toward a sobering conclusion}}: many of the costs we attribute to markets are in fact the price of uncertainty, and some of the institutions we regard as wasteful exist because they make trust possible.",
]
q1 = [
    blank(["careful", "unable", "unwilling", "quick"], 2,
          "買い手は良い車と悪い車を『見分けられない』ので、出回っている車の平均的な品質に見合った値段しか出せない。同じ段落の前の文「買い手は短い点検では分からない」とも一致する unable。careful・quick（見分けるのに注意深い・素早い）では平均の値段を出す理由にならず、unwilling（見分ける気がない）は本文の前提（情報の差）と合わない。", category="vocab"),
    blank(["give up", "give rise", "object", "owe"], 2,
          "give rise to ~「〜を生み出す」。情報の差がある市場は必ずしも崩壊せず、その差を減らす制度や慣行を『生み出す』。give up to・object to・owe to では「こうした制度（{p:One such practice is signaling}のシグナル、{p:Brands can be understood}のブランド）が経済の謎を説明する」という流れにつながらない。", category="vocab"),
    blank(["Consequently", "Similarly", "For example", "Nevertheless"], 4,
          "「教育のシグナル解釈には異論が多い」と認めたうえで、「それでも、この理論は一見むだな行動を説明するのに役立ってきた」と続く。譲歩の後の逆接 Nevertheless。Consequently（その結果）は因果、Similarly（同様に）・For example（例えば）は前文の続きにならない。"),
    blank(["Precisely because", "Even if", "Unless", "Whereas"], 1,
          "ブランドに価値が『あるからこそ』、持ち主には品質を保ってブランドを守る動機がある。Precisely because が因果をはっきり示す。Even if（たとえ〜でも）は譲歩で因果が逆、Unless（〜でない限り）は意味が逆、Whereas（〜である一方）は対比で文が成り立たない。"),
    uline(5, [
        "Since offers reflect only average quality, owners of good cars withdraw, and the cars left on sale become worse and worse.",
        "Since buyers value reliability, sellers of bad cars cut their prices until owners of good cars can no longer compete.",
        "Since good cars are worth more than the average price, buyers compete for them until few remain on sale.",
        "Since sellers cannot judge the condition of their own cars, good and bad cars end up being sold at the same price.",
    ], 1, "平均の値段しかつかないので良い車の持ち主が売るのをやめ、残る車の質が下がり、値がさらに下がる、という悪循環で良い車が消える。{c1} が一致。{c2} は値下げ競争の話で、良い車が消えるのは持ち主が自分から売るのをやめるから。{c3} は買い手が殺到する話で逆。{c4} は、売り手は自分の車の状態をよく知っているという前提と矛盾。",
          "Which one of the following best explains underlined (5)?"),
    uline(6, [
        "A warranty convinces buyers because its cost is included in the price of the product.",
        "A warranty convinces buyers because only a maker that is confident in its goods can afford to offer one.",
        "A warranty convinces buyers because an unreliable product costs more to make than a reliable one.",
        "A warranty convinces buyers because makers of reliable goods spend more on repairs than their rivals do.",
    ], 2, "信頼できる製品なら保証を請求されることはまれだが、壊れやすい製品の作り手は同じ約束をする費用に耐えられない。まねが高くつくから、保証が品質の証拠になる。{c2} が一致。{c1} は値段への上乗せの話、{c3} は製造費の話で、どちらも本文にない。{c4} は逆で、信頼できる製品ほど修理の負担は小さい。",
          "What does the author mean by underlined (6)?"),
    uline(7, [
        "most of the costs of markets could be removed if signals were made cheaper to send",
        "some spending that looks wasteful is the price of making trust possible when quality cannot be seen",
        "signals lose their value over time, so firms would do better not to invest in them",
        "uncertainty about quality is a smaller problem for markets than economists once believed",
    ], 2, "コロン以下が結論の中身。市場の費用の多くは不確実さの代償で、むだに見える制度の一部は信頼を可能にするために存在する。{c2} が一致。{c1} は、シグナルは安くまねできるようになると情報としての価値を失う、という説明と矛盾。{c3} は価値を失う場合の話から「投資しないほうがよい」へ飛躍している。{c4} は逆で、不確実さの代償は大きいと述べている。",
          "Underlined (7) refers to the conclusion that ___."),
    detail("Which one of the following would Spence's argument, as described in the passage, best help to explain?", [
        "Employers prefer graduates even for jobs that make no use of what was learned at university.",
        "Buyers offer a higher price for a used car after they have examined it themselves.",
        "A firm stops advertising once its products have become widely known.",
        "Banks lend money on the same terms to every customer, whatever their past record.",
    ], 1, "{p:one party to a transaction possesses information}の情報の差を、高くつく行動で埋めるのがシグナル。{p:employers may treat the degree as evidence of capability}に、教育そのものが生産性を高めるかどうかに関係なく、雇い主は学位を能力の証拠とみなしうるとある。学んだ内容を使わない仕事でも大卒を好むことを説明できるので {c1}。{c2} は買い手が自分で品質を確かめた場合で、シグナルは要らない。{c3} は費用のかかる行動をやめる話、{c4} は相手の情報を区別しない話で、どちらもシグナルでは説明できない。"),
    detail("Which one of the following is NOT given in the passage as an example of a costly signal?", [
        "Advertising that tells customers little about the product.",
        "Qualifications that have little to do with the work itself.",
        "A bank headquarters with marble floors.",
        "A short inspection of a product before it is bought.",
    ], 4, "{p:imposing headquarters with marble floors}に、事実をほとんど伝えない広告、大理石の床の本店、仕事とあまり関係のない資格が挙がっている。購入前の短い点検は、{p:discover in a brief inspection}で、買い手が品質を見抜けない例として出てくるだけで、シグナルではないので {c4}。"),
    title([
        "The Market for Lemons: Why Used Cars Are Never Worth Their Price",
        "A Degree of Doubt: What Employers Really Learn from Education",
        "Hidden Quality, Costly Signals, and the Foundations of Trust",
        "Beyond Signals: How Markets Overcame the Problem of Uncertainty",
    ], 3, "品質が見えない市場の問題、それを補うシグナル（保証・学歴・広告・ブランド）、その限界と「むだに見える制度が信頼を支える」という結論。{c3} が全体を表す。{c1} は導入の中古車、{c2} は教育の例だけを取り上げている。{c4} は「シグナルは不完全な対策」という内容と矛盾。"),
]
sections.append(long_section("I", 1, 10, p1, ["lemon 欠陥品（特に欠陥のある中古車）", "warranty 品質保証", "credential 資格、経歴"], q1))

# ───────────────────────── II 長文・物語／歴史（ペーパーバック） ─────────────────────────
p2 = [
    "One weekend in 1934, the British publisher Allen Lane found himself waiting on a railway platform in Exeter with nothing to read. He had been visiting the crime writer Agatha Christie, and before the journey home he searched the station bookstall for something worth buying. He found only expensive hardback books and cheap magazines of poor quality. The experience, as he later told the story, {{b:11}} him that there must be a market for good books sold at about the price of a packet of cigarettes.",
    "Lane worked for his family's publishing firm, the Bodley Head, and its directors were doubtful. Paperback editions were not new, but in Britain they had a reputation for cheap thrillers and poor printing, and established publishers were reluctant to sell the rights to serious books for an edition priced at only sixpence. Booksellers feared that cheap books would {{b:12}} sales of the more profitable hardbacks. Lane persisted, and in 1935 he launched the first ten Penguin books, which included novels by Ernest Hemingway and Agatha Christie herself. The following year, together with his brothers Richard and John, he set up Penguin as a separate company, free from the caution of the older firm.",
    "To make money at such a low price, Lane had to sell in enormous quantities, and he needed each title to sell tens of thousands of copies. The decisive moment came when a buyer for the Woolworth chain of stores, whose shops had never sold books of this kind, placed a large order. {{u:14|According to one account, the buyer's wife happened to see the books and liked them}}, and her opinion helped to tip the decision. Within a year, Penguin had sold millions of copies, and other publishers who had refused to cooperate began to look again at the young man's experiment. Booksellers who had predicted disaster discovered that the cheap editions brought new customers into their shops, many of whom went on to buy more expensive books as well. Lane even tried selling books from a vending machine in central London, an idea that attracted more attention than customers.",
    "The design of the books was part of their appeal. Every cover followed the same simple pattern: a band of color across the top and the bottom, the title and the author's name in plain type in the middle, and the small figure of a penguin, drawn by a young member of staff who had been sent to London Zoo to sketch the birds. The colors {{b:13}} the type of book, orange for fiction, green for crime, and dark blue for biography, so that a customer could find the kind of book he wanted at a glance. {{u:15|The uniform look turned the publisher, rather than the individual author, into the name that readers trusted}}.",
    "Lane soon expanded the idea. In 1937 he launched Pelican, a series of serious nonfiction that brought works on science, economics, and politics to readers who had never set foot in a university. The success of the early Pelicans surprised many critics, who had assumed that working people would not buy demanding books. During the Second World War, paperbacks proved light and cheap enough to be sent to soldiers overseas, and many readers whose schooling had ended early encountered serious literature for the first time in this form.",
    "Not everyone welcomed the change. Some authors worried that cheap editions would reduce their earnings, and a few critics argued that books sold alongside socks and sweets would lose their dignity. Others welcomed the books as a way of spreading education to people who could never have afforded a hardback, and many teachers encouraged their students to buy them. Within a few years, the sight of an orange cover in a coat pocket had become a familiar part of everyday life in Britain. The writer George Orwell, reviewing some of the early titles, remarked that they were such good value that other publishers would be wise to unite against them. {{u:16|For readers, of course, that was exactly the point}}.",
    "The paperback did not destroy the hardback, as many had predicted. Instead, the two formats came to serve different purposes, with expensive first editions followed months later by cheap reprints for a wider public. The pattern established in the 1930s persists in publishing today, and the conviction that lay behind it, that good books should be within reach of anyone who wants to read them, has outlived the man who acted on it. Lane himself, who had left school at sixteen, never lost his suspicion of the idea that serious reading belonged only to the educated few.",
]
q2 = [
    blank(["deprived", "convinced", "prevented", "accused"], 2,
          "convince O that ~「Oに〜と確信させる」。駅で読む物が見つからなかった経験から『安くて良い本の市場があるはずだ』と確信した。deprive O of ~・prevent O from ~・accuse O of ~ はいずれも that 節をとらず、意味も合わない。", category="vocab"),
    blank(["underwrite", "overlook", "undermine", "outlast"], 3,
          "undermine sales「売り上げを損なう」。安い本が、もうけの大きいハードカバーの売り上げを『食う』と書店は恐れた。underwrite（引き受ける・保証する）・overlook（見落とす）・outlast（〜より長く続く）では『恐れた』理由にならない。", category="vocab"),
    blank(["imitated", "indicated", "invented", "dictated"], 2,
          "色が本の種類を『示していた』（オレンジは小説、緑は推理…）ので一目で探せた。indicate。imitate（まねる）・invent（発明する）は色と種類の関係に合わず、dictate（命じる）では色が種類を決めることになり逆。", category="vocab"),
    uline(14, [
        "the order may have owed something to chance as well as to business judgment",
        "the buyer had already refused the books before his wife saw them",
        "the buyer's wife was responsible for choosing what the stores would sell",
        "the usual story of how the order was won is now known to be false",
    ], 1, "ある話によれば、買い付け担当者の妻がたまたま（happened to）本を見て気に入り、その意見が決定を後押しした。大口の注文には偶然も働いたかもしれない、ということなので {c1}。{c2} の「すでに断っていた」は本文にない。{c3} は意見が後押ししただけで、選ぶ担当だったわけではない。{c4} は according to one account を「誤りと分かっている」と読みすぎている。",
          "Underlined (14) suggests that ___."),
    uline(15, [
        "Because the covers looked alike, readers came to choose a book for the Penguin name rather than for its author.",
        "Because the covers looked alike, readers found it hard to tell one author's work from another's.",
        "Because names appeared in plain type, unknown writers could reach as many readers as famous ones.",
        "Because the publisher designed every cover, authors came to depend on it for their reputation.",
    ], 1, "そろいの見た目によって、読者が信頼する名前が、作家個人ではなく出版社になった。{c1} が一致。{c2} は見分けにくいという話で、色と書名で目当ての本が一目で探せたという説明と合わない。{c3}・{c4} は作家の側の話にすり替えており、本文にない。",
          "What does the author mean by underlined (15)?"),
    uline(16, [
        "Readers hoped that the new books would force other publishers to join together.",
        "The good value that alarmed other publishers was just what readers wanted.",
        "Readers understood that Orwell's remark was meant as a criticism of the books.",
        "Readers cared more about the price of a book than about what it contained.",
    ], 2, "直前で、オーウェルは「とてもお買い得なので、ほかの出版社は団結して対抗したほうがよい」と述べた。出版社にとっての脅威であるお買い得さこそ、読者が求めていたもの。{c2} が一致。{c1} は団結そのものを望んだと取り違えている。{c3} はオーウェルの言葉の受け取り方の話で、本文にない。{c4} は内容より値段、とまでは述べていない。",
          "Which one of the following best explains underlined (16)?"),
    detail("How did the early fears of booksellers compare with what actually happened?", [
        "They expected few people to buy cheap books, but millions of copies were sold.",
        "They expected sales of hardbacks to suffer, but paperbacks brought in people who later bought dearer books too.",
        "They expected to lose customers to Woolworth, and many of their shops did in fact close.",
        "They expected the new books to be badly printed, but the quality proved to be high.",
    ], 2, "{p:Booksellers feared that cheap books}で、書店はもうけの大きいハードカバーの売り上げが落ちることを恐れた。{p:Booksellers who had predicted disaster}では、安い本が新しい客を店に呼び、その多くがもっと高い本も買うようになった。二つを合わせた {c2}。{c1} は、書店が恐れたのは「売れないこと」ではないので誤り。{c3} は本文にない。{c4} の印刷の粗さは、ペーパーバック一般の評判の話で、書店の恐れではない。"),
    detail("Which one of the following is NOT mentioned in the passage as a reaction to cheap paperbacks?", [
        "Concern among some authors that they would earn less.",
        "Doubt that working people would buy demanding books.",
        "Encouragement from teachers for students to buy them.",
        "Complaints from readers that the covers all looked the same.",
    ], 4, "{p:Some authors worried that cheap editions}に、収入が減るという作家の心配と、学生に購入を勧めた教師が、{p:The success of the early Pelicans surprised}に、働く人々は難しい本を買わないと思っていた批評家が出てくる。表紙が同じに見えるという読者の不満は述べられていないので {c4}。"),
    detail("Which one of the following is true according to the passage?", [
        "Woolworth had sold many books of this kind before it placed its large order.",
        "Penguin became a separate company only after the first titles had appeared.",
        "Pelican books were created so that they could be sent to soldiers overseas.",
        "The machine that sold books in London attracted more buyers than attention.",
    ], 2, "{p:in 1935 he launched the first ten Penguin books}に、1935年に最初の10点を出し、翌年に独立した会社にしたとある。{c2} が一致。{c1} は「この種の本を売ったことがなかった」と矛盾。{c3} は、ペリカンは1937年に始まり、兵士に送られたのはその後の戦争中のペーパーバックの話。{c4} は「客よりも注目を集めた」の逆。"),
]
sections.append(long_section("II", 11, 19, p2, ["sixpence 6ペンス（当時の小額の硬貨）", "thriller スリラー（はらはらさせる小説）", "Woolworth ウールワース（安売りの雑貨店のチェーン）"], q2))

# ───────────────────────── III 長文・論説（現金のない社会） ─────────────────────────
p3 = [
    "In several countries, cash is steadily disappearing. Shops display signs announcing that they no longer accept notes and coins, bank branches close their counters, and young people may go weeks without touching money in physical form. Governments and banks generally applaud the trend. Electronic payments, they argue, are faster, easier to record, and harder to use for crime. {{b:20}}, the shift deserves more scrutiny than it has received, because the people who lose most from the decline of cash are those least able to voice their objections.",
    "The first group consists of those who have no bank account or who struggle to use digital services: the very poor, many elderly people, and some people with disabilities. For them, cash is not a sentimental preference but an indispensable necessity. A shop that refuses cash is, in effect, {{b:21}} them from buying bread. It is often said that such groups will dwindle as digital skills spread, and perhaps they will. But a payment system should serve everyone who lives under it, not only the majority who find it convenient.",
    "A second concern is privacy. Every electronic payment leaves a record, and those records are held by banks, card companies, and, increasingly, technology firms whose business depends on collecting data. {{u:23|Cash is one of the few ways left to buy something without anyone else knowing}}. Most people have nothing to hide when they buy groceries, but the ability to pay anonymously protects many legitimate activities, from a gift kept secret from a partner to a donation to an unpopular cause. Once that ability has disappeared, it will be difficult to restore.",
    "There is also a less obvious cost. Some research suggests that people spend more freely when they pay by card, because handing over physical notes makes the expense feel more tangible. For households living close to the edge of solvency, the mundane discipline of counting out cash may be a valuable safeguard, and the ubiquitous convenience of tapping a card or a phone may quietly erode it. A payment system that makes spending effortless is not neutral; it tilts ordinary decisions in favor of consumption, and those with the least room for error are the most vulnerable to that tilt.",
    "Third, a cashless economy concentrates both power and risk. When nearly all payments pass through a small number of private networks, a single technical malfunction can paralyze commerce across an entire country, as several large outages in recent years have demonstrated. Payment companies also charge fees on every transaction, and shops pass these fees on to customers in the form of higher prices. {{u:24|Cash, by contrast, costs the person who spends it nothing}}.",
    "Defenders of digital payments reply that handling cash is itself expensive, since it requires counting, secure storage, and armored transport, and that card fees are simply the price of convenience. That may well be true. But it is an argument for keeping fees low, not for {{b:22}} the alternative. A country that allows cash to vanish relinquishes its only means of paying that does not depend on the goodwill and reliability of private companies.",
    "Some places have already decided that cash is worth protecting. Laws in a number of cities and countries now require shops to accept cash for ordinary purchases, and some central banks have committed themselves to keeping notes and coins in circulation even as their use declines. Such measures are sometimes dismissed as {{u:25|attempts to hold back the tide}}, but they reflect a reasonable judgment: that a payment system is a piece of public infrastructure, like roads or water supply, and that its design should not be left entirely to the companies that profit from it.",
    "Critics of such laws contend that they impose anachronistic obligations on merchants and stifle innovation. The objection would be more persuasive if the costs were substantial, yet accepting cash requires little more than a till and a modicum of vigilance. The burden of retaining cash falls modestly on businesses; the burden of abolishing it falls disproportionately on the marginalized, who have neither the means nor the political voice to resist.",
    "None of this requires rejecting digital payments, which offer genuine benefits to most people. The question is not whether cards and phones should be used, but whether cash should remain an option for those who need or prefer it. A society can enjoy the convenience of electronic payment while guaranteeing that those who depend on cash are not shut out of ordinary life. What it should not do is allow an important public decision to be made by default, one closed bank branch and one card-only sign at a time, without anyone ever having chosen it.",
]
q3 = [
    blank(["Therefore", "In addition", "Even so", "Similarly"], 3,
          "政府や銀行が歓迎する理由を述べたあと、「それでも、この変化はもっと吟味されるべきだ」と反論に転じる。Even so「そうだとしても」。Therefore（したがって）は前の利点から『吟味が必要』を導けず、In addition（さらに）・Similarly（同様に）は追加・類似で転換にならない。"),
    blank(["exempting", "excluding", "extracting", "excusing"], 2,
          "exclude O from ~「Oを〜から締め出す」。現金を断る店は、口座やデジタルを使えない人がパンを買うことを事実上締め出している。exempt O from（免除する）・excuse O from（〜を免除する・許す）では『買わなくてよい』という意味になり逆、extract O from（抜き取る）は意味が通らない。", category="vocab"),
    blank(["preserving", "abolishing", "examining", "offering"], 2,
          "not A but B の対比で、「手数料を低く抑える理由にはなるが、もう一方の手段（現金）を『廃止する』理由にはならない」。abolishing。preserving（守る）では筆者の主張と同じになり not for と矛盾、examining・offering は意味が通らない。", category="vocab"),
    uline(23, [
        "Cash lets people buy things without leaving a record that others could see.",
        "Cash is now used mainly for purchases that people would be ashamed to admit.",
        "Firms that collect data take little interest in purchases made with cash.",
        "Cash protects buyers because banks are required to keep its use secret.",
    ], 1, "電子決済はすべて記録が残るが、現金なら誰にも知られずに物を買える。{c1} が一致。{c2} は「ほとんどの人は隠すものなどない」「正当な活動を守る」と矛盾。{c3} は企業の関心の話で、本文にない。{c4} は、銀行が秘密を守るからではなく、そもそも記録が残らないからなので誤り。",
          "What does the author mean by underlined (23)?"),
    uline(24, [
        "shops can handle cash at no expense, so they ought to charge less to those who use it",
        "paying in cash adds no charge, whereas card fees are in the end passed on to shoppers",
        "people who pay in cash spend less because handing over money feels more real",
        "making notes and coins is cheaper for society than running electronic networks",
    ], 2, "直前の「決済会社は取引ごとに手数料を取り、店はそれを値上げの形で客に回す」との対比（by contrast）。現金を使う人には、そのような負担がかからない。{c2} が一致。{c1} は、{p:handling cash is itself expensive}で現金の取り扱いにも費用がかかることを認めているので誤り。{c3} は{p:There is also a less obvious cost}の内容としては正しいが、下線部の意味ではない。{c4} は社会全体の費用の話で、本文にない。",
          "Underlined (24) suggests that ___."),
    uline(25, [
        "such laws protect the public from the power of payment companies",
        "such laws are a hopeless effort to stop a change that is bound to come",
        "such laws were passed too early, before the use of cash had begun to fall",
        "such laws will lead shops to raise the prices of ordinary goods",
    ], 2, "「潮を押しとどめようとする試み」は、避けられない流れに逆らうむだな努力のたとえ。dismissed as（〜だと片付けられる）なので、法律に否定的な人の見方。{c2} が一致。{c1} はむしろ筆者の側の考え。{c3} は「使用が減っていく中でも」という説明と矛盾。{c4} は本文にない。",
          "In underlined (25), the author refers to the view that ___."),
    detail("According to the author, why does it matter that paying by card feels effortless?", [
        "It may weaken a habit that helps households with little money to control their spending.",
        "It makes it harder for customers to notice how much shops pay in card fees.",
        "It encourages people to hide what they have bought from members of their family.",
        "It leads shops to display more goods that customers do not really need.",
    ], 1, "{p:the mundane discipline of counting out cash}に、現金を数えて払う習慣は、ぎりぎりの暮らしをする家庭の歯止めになりうるが、カードの手軽さがそれを少しずつ損なうとある。{c1} が一致。{c2} の手数料は別の段落の話で、手軽さの結果とは述べていない。{c3} の内緒の買い物は匿名性の例。{c4} は本文にない。"),
    detail("How does the author respond to the argument that handling cash is expensive?", [
        "The author rejects it, saying that cash costs banks and shops nothing at all.",
        "The author admits that it may be right but says it supports lower fees, not the end of cash.",
        "The author accepts it and concludes that customers who use cash should pay more.",
        "The author ignores it, because the people who make it profit from digital payments.",
    ], 2, "{p:That may well be true}に「その通りかもしれない。しかしそれは手数料を低く抑える理由であって、もう一方の手段を廃止する理由ではない」とある。{c2} が一致。{c1} は「その通りかもしれない」と認めているので誤り。{c3}・{c4} は本文にない。"),
    detail("Which one of the following does the author NOT claim?", [
        "The number of people who struggle with digital services may fall.",
        "A payment system should be thought of as public infrastructure.",
        "Most people would be better off without digital payments.",
        "A fault in a private network can bring trade to a halt.",
    ], 3, "{p:which offer genuine benefits to most people}に「デジタル決済を拒む必要はなく、ほとんどの人に本物の利益がある」とあるので、{c3} は筆者の主張と逆。{c1} は{p:such groups will dwindle}、{c2} は{p:a piece of public infrastructure}、{c4} は{p:a single technical malfunction can paralyze commerce}にある。"),
    title([
        "The End of Cash: Why Resistance Is Pointless",
        "A Choice Worth Keeping: Who Loses When Cash Disappears",
        "Hidden Fees: How Card Companies Profit from Shoppers",
        "From Coins to Phones: How Payment Became a Public Service",
    ], 2, "現金がなくなると、弱い立場の人の排除・プライバシーの喪失・権力とリスクの集中が起きる、だから選択肢として残すべきだ、という主張。{c2} が全体を表す。{c1} は筆者の主張と逆。{c3} は手数料の話だけ。{c4} は、決済が民間の会社に握られつつあるという問題意識と合わない。"),
]
sections.append(long_section("III", 20, 29, p3, ["scrutiny 綿密な吟味", "outage （システムの）停止", "armored 装甲した"], q3))

# ───────────────────────── IV 文法・語法 ─────────────────────────
sections.append(grammar_section([
    grammar("Online sales now _____ nearly half of the company's total revenue.", ["account for", "consist of", "belong to", "make out"], 1,
            "account for ~「（割合）を占める」。consist of ~ は「〜から成る」で、後ろには構成要素が来る。belong to ~ は「〜に属する」。「占める」は make up で、make out（理解する・見分ける）ではない。"),
    grammar("The sequel did not _____ the high expectations created by the first film.", ["look up to", "come up with", "live up to", "put up with"], 3,
            "live up to ~「（期待など）に応える」。look up to ~「〜を尊敬する」、come up with ~「（考えなど）を思いつく」、put up with ~「〜を我慢する」は expectations と結びついて文意が通らない。"),
    grammar("Please _____ us of any change in your address as soon as possible.", ["announce", "notify", "report", "explain"], 2,
            "notify O of ~「Oに〜を知らせる」。announce・report・explain は「知らせる内容」を目的語にとり、相手は to ~ で表すので、「動詞＋人＋of ~」の形にならない。inform O of ~ も同じ型。"),
    grammar("The new bridge is nowhere _____ finished, although work on it began three years ago.", ["nearly", "almost", "far", "near"], 4,
            "nowhere near ~「〜にはほど遠い、まったく〜ない」。3年前に着工したのに、完成にはほど遠い。nearly・almost は「ほとんど」という意味の副詞で nowhere とは組み合わせない。far は far from finished の形なら同じ意味になるが、nowhere far とは言わない。"),
    grammar("This car is far more _____ than our old one; it uses much less fuel.", ["economic", "economical", "economy", "economics"], 2,
            "economical「（費用・燃料などが）経済的な、節約になる」。economic は「経済の・経済学の」（economic growth など）で、燃料の節約を表さない。economy・economics は名詞。"),
    grammar("They hurried to the airport, only _____ that their flight had been canceled.", ["learned", "having learned", "to learn", "learn"], 3,
            "only to do「（〜したが）結局…しただけだった」という、期待外れの結果を表す不定詞。learned・learn では動詞が接続詞なしで並んでしまい、having learned は「空港へ急ぐ前に知っていた」ことになって文意に合わない。"),
    grammar("The situation is bad enough _____, so please do not make it any worse.", ["as it does", "what it is", "how it is", "as it is"], 4,
            "as it is「現状のままで、今のままでも」。「今のままでも十分悪い」。is を受けるので as it does にはならない。what it is・how it is は名詞のはたらきをする節で、副詞として文末に付けられない。"),
]))

# ───────────────────────── V 中文空所補充（料理の配達アプリ） ─────────────────────────
sections.append(cloze_section([
    "Food delivery apps have changed the way millions of people eat, allowing customers to order from dozens of restaurants with a few taps on a phone. For restaurants, the apps offer access to customers who might never have walked through the door. Yet many owners now speak of the apps with mixed feelings, and some have begun to {{b:37}} their use altogether.",
    "The main complaint concerns the commission. Apps typically charge restaurants a percentage of each order, often a {{b:38}} share, which can exceed the restaurant's entire profit on the meal. Restaurants that raise their prices on the apps to cover the fee risk losing customers, while those that do not may find that every delivered meal costs them money.",
    "The apps also control the relationship with the customer. Because orders pass through the platform, the restaurant often does not even learn the customer's name, let alone the {{b:39}} details that would allow it to offer discounts directly. A loyal customer of a small restaurant may, in effect, belong to the app.",
    "For delivery riders, the arrangement offers flexibility but little {{b:40}}. They are usually treated as independent contractors rather than employees, which means that they receive no paid holidays and must cover the cost of their own vehicles. Courts in several countries have {{b:41}} whether this classification is fair, with differing results.",
    "None of this means that delivery apps will disappear; customers value them too highly for that. But the current arrangement, in which the platform captures much of the value while restaurants and riders bear much of the risk, may prove difficult to {{b:42}} for long.",
], [
    cloze(["postpone", "discontinue", "resume", "tolerate"], 2,
          "discontinue their use altogether「利用をすっかりやめる」。複雑な思いから、利用をやめ始めた店もある。altogether（すっかり）と合うのはこれだけ。postpone（延期する）・resume（再開する）・tolerate（我慢する）は altogether と合わず、利用をめぐる不満の流れにもつながらない。"),
    cloze(["negligible", "tentative", "substantial", "superficial"], 3,
          "a substantial share「かなりの割合」。料理1食分の利益を丸ごと上回ることもある、という続きと合う。negligible（取るに足りない）は逆の意味。tentative（仮の）・superficial（表面的な）は割合の大きさを表さない。"),
    cloze(["contract", "contact", "contest", "context"], 2,
          "contact details「連絡先」。店は客の名前すら知らず、まして直接割引を案内するための連絡先は分からない。contract（契約）・contest（競争）・context（文脈）では、直接割引を案内できるようにはならない。"),
    cloze(["security", "severity", "prestige", "supervision"], 1,
          "flexibility but little security「柔軟性はあるが安定（保障）はほとんどない」。直後の「有給休暇がなく、車両の費用も自分持ち」がその中身。prestige（名声）・supervision（監督）は文の形は成り立つが、直後の説明と合わない。severity（厳しさ）は意味が通らない。"),
    cloze(["persuaded", "examined", "insisted", "assumed"], 2,
          "examine whether ~「〜かどうかを検討する」。各国の裁判所がこの分類（個人事業主扱い）が公正かを検討し、結論は分かれた。persuade は人を目的語にとる。insist・assume は that 節をとり、whether 節は続かない。"),
    cloze(["abolish", "sustain", "suspend", "recover"], 2,
          "difficult to sustain for long「長く維持するのは難しい」。価値はアプリの会社が取り、リスクは店と配達員が負う今の仕組みは、長くは続かないかもしれない。abolish（廃止する）・suspend（一時停止する）・recover（取り戻す）は、今の仕組みの行き詰まりを述べる流れに合わない。"),
]))

# ───────────────────────── VI 短文の内容推測 ─────────────────────────
sections.append(short_section([
    ("In a well-known experiment, a grocery store set up a tasting table that offered either six or twenty-four varieties of jam on different days. The larger display led more shoppers to stop and taste. Yet among those who tasted, people who had faced only six choices were far more likely to go on to buy a jar than those who had faced twenty-four. Similar results have been reported for other products, although not every study has found the same effect, and researchers continue to debate when and why it appears. One suggestion is that a very large number of options makes choosing feel difficult, so that some shoppers simply put off the decision.",
     ["Offering more choices does not necessarily lead to more purchases.",
      "Shoppers tend to stay away from displays that offer too many varieties.",
      "Shoppers who take longer to decide usually end up buying more.",
      "Researchers now agree on why large displays reduce sales."],
     1, "品数の多い台のほうが人は集まったが、買う割合は6種類のときのほうがずっと高かった。選択肢を増やしても売り上げが増えるとは限らないので {c1}。{c2} は「多いほうが多くの人が足を止めた」と矛盾。{c3} は、難しいと決めるのを先延ばしにするという説明と合わない。{c4} は「いつ、なぜ起きるのかを議論し続けている」と矛盾。"),
    ("In 1967, a bank branch in a suburb of London installed one of the world's first machines that dispensed cash automatically. Customers did not use plastic cards. Instead, they obtained special paper vouchers from the bank in advance, inserted one into the machine, and entered a personal number, after which the machine paid out a fixed sum of ten pounds. The voucher was later charged to the customer's account, much like a cheque. The machine allowed customers to obtain money when the branch was closed, but it was some years before machines that used reusable cards became common. Newspapers at the time treated the machine as a novelty, and few people predicted how ordinary such machines would one day become.",
     ["It paid out the same amount of money every time.",
      "It could be used when the branch was closed.",
      "It required customers to enter a number.",
      "It allowed the bank to employ fewer clerks."],
     4, "決まった10ポンドが出る、支店が閉まっていても使える、個人の番号を入力する、の三つは本文にある。銀行が窓口の人員を減らせたとは述べられていないので {c4}。",
     "Which one of the following is NOT stated in the passage about the machine?"),
    ("Many organizations schedule meetings in blocks of thirty or sixty minutes simply because that is how calendar software divides the day. The result is that discussions expand to fill the time available, whether or not the subject requires it. A meeting that could have been settled in ten minutes becomes an hour of repetition, and every participant loses an hour of other work. Setting a shorter default, and asking organizers to justify anything longer, costs nothing and would return a large amount of time to people whose real work happens outside the meeting room. Shorter meetings also oblige organizers to prepare an agenda and to decide in advance what the meeting is for.",
     ["Organizers should be free to decide how long a meeting lasts without giving a reason.",
      "Meetings that take an hour should be divided into several shorter ones.",
      "Organizations would benefit from making meetings shorter by default.",
      "Written reports are a better way of sharing information than meetings."],
     3, "会議の長さはカレンダーの区切りで決まり、議論は時間いっぱいに膨らむ。既定の時間を短くすれば、多くの時間が戻るという主張なので {c3}。{c1} は「長くするなら理由を求める」と逆。{c2} は分割の話で、本文にない。{c4} の報告書との比較も本文にない。"),
    ("Tipping was once confined largely to restaurants and a few other services in which a worker provided personal attention. Today, payment screens at bakeries, ticket counters, and even self-service kiosks routinely suggest a tip of fifteen or twenty percent. The custom has spread not because the work has changed but because the technology makes asking effortless and refusing awkward. Customers who feel pressured are unlikely to complain, but many quietly resent the practice, and some avoid the businesses that use it. A business that wants to pay its staff more would do better to raise its prices openly than to rely on the discomfort of its customers.",
     ["Workers at counters and kiosks now give customers more personal attention than before.",
      "Raising prices openly is a better way to fund pay than pressing customers for tips.",
      "Customers tip more willingly when a screen suggests the amount, which benefits both sides.",
      "Customers who dislike being asked for tips should complain to businesses more openly."],
     2, "技術のせいで頼みやすく、断りにくくなってチップの要求が広がり、客はひそかに不満を持っている、と述べたうえで、給料を上げたいなら、客の気まずさに頼るより値段を公然と上げるほうがよい、と結ぶ。{c2} が一致。{c1} は「仕事が変わったからではない」と矛盾。{c3} は「ひそかに不満を持つ」と矛盾。{c4} は、客は不満を言いそうにないと述べているだけで、言うべきだとは主張していない。"),
]))

# ───────────────────────── VII 記述：動詞の語形変化 ─────────────────────────
VII_FORMS = {
    "cling": ["cling", "clings", "clung", "clinging"],
    "slide": ["slide", "slides", "slid", "sliding"],
    "spring": ["spring", "springs", "sprang", "sprung", "springing"],
    "stimulate": ["stimulate", "stimulates", "stimulated", "stimulating"],
    "undertake": ["undertake", "undertakes", "undertook", "undertaken", "undertaking"],
    "weave": ["weave", "weaves", "wove", "woven", "weaving"],
}
sections.append(verb_section([
    "The zipper took decades to become the ordinary object it is today. An early version, patented in the 1890s, was clumsy and unreliable: its fastenings would suddenly {{w:a}} open at awkward moments, and few people saw any reason to trust it. Tailors, in particular, {{w:b}} to buttons, which had served them well for centuries and which customers already knew how to use without any instruction.",
    "Progress came from an engineer named Gideon Sundback, who had {{w:c}} the task of improving the device and who produced a far more reliable design around 1913. In his version, a pull was drawn along two rows of small teeth, each tooth {{w:d}} smoothly into the gap opposite it. The new fastener was used at first mainly on boots and tobacco pouches, and it became common in clothing only in the 1930s, when fashion designers, by showing it off rather than hiding it, helped to {{w:e}} demand. Today zippers are made in countless sizes and colors and attached to fabrics {{w:f}} from cotton, wool, and plastic fibers.",
], list(VII_FORMS), VII_FORMS, [
    write("a", ["spring"], "would + 原形（過去によく起きたこと）。spring open「ぱっと開く」。suddenly（突然）と合う。語形は変えない。"),
    write("b", ["clung"], "cling to ~「〜にしがみつく・固執する」の過去形 clung。仕立て屋は何世紀も使ってきたボタンに固執した。"),
    write("c", ["undertaken"], "had + 過去分詞（過去完了）。undertake the task「その仕事を引き受ける」。undertake – undertook – undertaken。"),
    write("d", ["sliding"], "each tooth を意味上の主語とする分詞構文。「それぞれの歯が、向かいのすき間へなめらかに『滑り込みながら』」。前の文とのあいだに接続詞がないので、過去形 slid ではなく sliding。"),
    write("e", ["stimulate"], "help to + 原形。stimulate demand「需要を刺激する」。隠さずに見せたことが需要を高めた。語形は変えない。"),
    write("f", ["woven"], "fabrics woven from ~「〜から織られた布地」。過去分詞の後置修飾。weave – wove – woven。"),
]))

# ───────────────────────── VIII 記述：名詞形 ─────────────────────────
VIII_FORMS = {
    "compete": ["competition", "competitions"],
    "consume": ["consumption"],
    "disappear": ["disappearance", "disappearances"],
    "reduce": ["reduction", "reductions"],
    "survive": ["survival"],
}
sections.append(noun_section([
    "In most markets, fierce {{w:a}} among firms is assumed to benefit consumers, and in the short run it often does. When two supermarket chains fight for the same customers, the most visible result is usually a {{w:b}} in the prices of everyday goods such as bread and milk.",
    "The long-run effects are less certain. Firms that cut prices too far may save money by lowering quality, and a product with an attractive price may turn out to contain less than shoppers expect. Price wars can also encourage the {{w:c}} of goods that people do not really need, simply because they seem too cheap to refuse. Many shoppers fill their trolleys with special offers and end up eating and drinking more than they intended, and this excess is rarely counted as part of the price war. The firms left standing after such contests are not always the most efficient but often the largest, and they may owe their {{w:d}} more to deep pockets than to good management. Meanwhile, the {{w:e}} of small local shops, one after another, can leave customers with fewer choices than they had before the war began.",
], list(VIII_FORMS), VIII_FORMS, [
    write("a", ["competition"], "fierce + 名詞 + among firms。compete → competition「競争」。", category="noun-form"),
    write("b", ["reduction"], "a + 名詞 + in the prices。reduce → reduction「引き下げ」。a reduction in ~「〜の減少」。", category="noun-form"),
    write("c", ["consumption"], "the + 名詞 + of goods。consume → consumption「消費」。安すぎて断れないという理由で、不要な物の消費を促す。", category="noun-form"),
    write("d", ["survival"], "owe A to B「A は B のおかげである」の A。survive → survival「生き残ること」。勝ち残った企業の生き残りは、経営の良さよりも資金力のおかげかもしれない。-tion の形にならないことに注意。", category="noun-form"),
    write("e", ["disappearance"], "the + 名詞 + of small local shops。disappear → disappearance「姿を消すこと」。地元の小さな店が次々に消えると、客の選択肢は減る。", category="noun-form"),
], example="例： argue → argument"))

finalize(sections, "keio-shogaku-eigo-04", "第4回", seed=2034)
