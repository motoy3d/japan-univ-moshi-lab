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
        "Because buyers cannot tell good cars from bad ones, owners of good cars stop selling them, so mainly poor cars remain on sale.",
        "Dishonest dealers deliberately buy up good cars in order to remove them from the market.",
        "Good cars become so expensive that only the wealthiest buyers can afford to remain in the market.",
        "Laws against selling defective cars have driven honest sellers out of business.",
    ], 1, "平均の値段しかつかないので良い車の持ち主が売るのをやめ、残る車の質が下がり、さらに値が下がる…という悪循環の結果、良い車が市場から追い出される。{c1} が一致。{c2}・{c4} は本文にない。{c3} は値段が上がる話で、本文（値が下がっていく）と逆。",
          "Which one of the following best explains underlined (5)?"),
    uline(6, [
        "Warranties are convincing because every manufacturer that offers one spends a great deal on repairs each year.",
        "A generous warranty is believable because a maker of unreliable goods could not afford to offer the same promise.",
        "Consumers trust warranties mainly because they are guaranteed by the government.",
        "Warranties persuade buyers only when they cost more than the product itself.",
    ], 2, "信頼できる製品の作り手には保証の請求がほとんど来ないので安く出せるが、壊れやすい製品の作り手には高くつきすぎて『まねできない』。だから保証が品質の証拠になる。{c2} が一致。{c1} は逆で、信頼できる作り手には修理代はほとんどかからない。{c3}・{c4} は本文にない。",
          "What does the author mean by underlined (6)?"),
    uline(7, [
        "markets can never function properly without strict regulation by governments",
        "some apparently wasteful practices exist because they help to create trust when quality is uncertain",
        "signals always become cheaper to imitate as time goes by",
        "economists have greatly exaggerated the costs caused by uncertainty",
    ], 2, "コロン以下が中身。市場の費用の多くは不確実さの代償で、むだに見える制度の一部は信頼を可能にするから存在する。{c2} が一致。{c1} は本文にない。{c3} は「まねが安くなると」という条件の話を always と言い過ぎている。{c4} は逆で、不確実さの代償は大きいと述べている。",
          "Underlined (7) refers to the conclusion that ___."),
    detail("According to the passage, how was Akerlof's paper first received?", [
        "It was immediately recognized as a major contribution to economics.",
        "Some reviewers are said to have considered it unimportant or wrong.",
        "It was criticized mainly for ignoring the market for insurance.",
        "It was praised by Spence but rejected by Stiglitz.",
    ], 2, "{p:reviewers at more than one journal} reviewers at more than one journal reportedly regarded it as trivial or mistaken と一致する {c2}。{c1} は「当初は懐疑的に受け止められ、重要性は徐々に認められた」と矛盾。{c3}・{c4} は本文にない。"),
    detail("Which one of the following is NOT given in the passage as an example of a costly signal?", [
        "A generous warranty offered by a manufacturer.",
        "Expensive advertising that contains little factual information.",
        "An imposing headquarters built by a bank.",
        "A discount offered to customers who buy in large quantities.",
    ], 4, "{p:can offer a generous warranty}・{p:imposing headquarters with marble floors}に、気前のよい保証、事実情報のほとんどない広告、大理石の床の立派な本店、仕事とあまり関係のない資格が挙がっている。大量購入の割引は述べられていないので {c4}。"),
    title([
        "A Short History of the Used-Car Market",
        "Why Education Does Not Make Workers More Productive",
        "Hidden Quality, Costly Signals, and the Foundations of Trust",
        "How Famous Brands Deceive Their Customers",
    ], 3, "品質が見えない市場の問題（レモンの市場）、それに対するシグナル（保証・学歴・広告・ブランド）、その限界と「むだに見える制度が信頼を支える」という結論。{c3} が全体を表す。{c1} は導入の例だけ。{c2} は「教育が何も教えないと考える経済学者は少ない」と矛盾。{c4} はブランドを品質の担保として説明している本文と逆。"),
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
        "the decision to place a large order may have depended partly on chance",
        "the buyer's wife worked as an editor at Penguin before her marriage",
        "Woolworth sold only books that had first been approved by its customers",
        "Penguin books were first sold in shops owned by the buyer's family",
    ], 1, "according to one account（ある話によれば）、買い付け担当者の妻がたまたま本を見て気に入り、それが決定を後押しした。大口注文が偶然に左右されたかもしれない、ということなので {c1}。{c2}・{c3}・{c4} は本文にない。",
          "Underlined (14) suggests that ___."),
    uline(15, [
        "Readers began to choose books because they were Penguins, trusting the publisher's name.",
        "Authors were not allowed to put their names on the covers of Penguin books.",
        "The colors of the covers were chosen by readers in a public vote.",
        "Penguin paid its authors less than other publishers did.",
    ], 1, "表紙をそろえたことで、作家個人ではなく出版社（ペンギン）の名前が読者の信頼するブランドになった。{c1} が一致。{c2} は「中央に書名と著者名」と矛盾。{c3}・{c4} は本文にない。",
          "What does the author mean by underlined (15)?"),
    uline(16, [
        "Readers wanted other publishers to join together and raise their prices.",
        "The good value that worried other publishers was exactly what attracted readers.",
        "Readers agreed with the critics that cheap books lacked dignity.",
        "Readers preferred hardbacks because they lasted longer.",
    ], 2, "直前で、オーウェルは「とてもお買い得なので、ほかの出版社は団結して対抗したほうがよい」と述べた。出版社にとっての脅威（お買い得さ）が、読者にとってはまさに狙い・魅力だった、ということなので {c2}。{c1}・{c3}・{c4} は本文にない。",
          "Which one of the following best explains underlined (16)?"),
    detail("According to the passage, why were established publishers reluctant to cooperate with Lane at first?", [
        "Lane had refused to pay authors for the right to reprint their books.",
        "Paperbacks in Britain were associated with cheap thrillers and poor printing.",
        "They had already sold the rights to their books to the Woolworth chain.",
        "The government had set a minimum price for new books.",
    ], 2, "{p:a reputation for cheap thrillers and poor printing}「イギリスではペーパーバックは安っぽいスリラーと粗い印刷の評判があり、既存の出版社は真面目な本の権利を6ペンスの版に売るのを嫌がった」と一致する {c2}。{c1}・{c3}・{c4} は本文にない。"),
    detail("Which one of the following is NOT mentioned as a feature of the early Penguin covers?", [
        "A band of color across the top and the bottom.",
        "The small figure of a penguin.",
        "Colors that showed what kind of book it was.",
        "A photograph of the author on the back cover.",
    ], 4, "{p:a band of color across the top and the bottom}に、上下の色の帯、ペンギンの小さな絵、種類を示す色が挙がっている。裏表紙の著者の写真は述べられていないので {c4}。"),
    detail("Which one of the following is true according to the passage?", [
        "The first Penguin books were all written by new and unknown authors.",
        "Pelican books dealt with serious subjects such as science and politics.",
        "Paperbacks had completely replaced hardbacks by the end of the 1940s.",
        "Lane got the idea for cheap books while working in a Woolworth store.",
    ], 2, "{p:a series of serious nonfiction}「科学・経済・政治の本格的なノンフィクションの叢書ペリカン」と一致する {c2}。{c1} はヘミングウェイやクリスティの小説が含まれていたので誤り。{c3} は「ハードカバーを滅ぼさなかった」と矛盾。{c4} は駅のホームでの経験と矛盾。"),
]
sections.append(long_section("II", 11, 19, p2, ["sixpence 6ペンス（当時の小額の硬貨）", "thriller スリラー（はらはらさせる小説）", "Woolworth ウールワース（安売りの雑貨店のチェーン）"], q2))

# ───────────────────────── III 長文・論説（現金のない社会） ─────────────────────────
p3 = [
    "In several countries, cash is imperceptibly disappearing. Shops display signs announcing that they no longer accept notes and coins, bank branches close their counters, and young people may go weeks without touching money in physical form. Governments and banks generally applaud the trend. Electronic payments, they argue, are faster, easier to record, and harder to use for crime. {{b:20}}, the shift deserves more scrutiny than it has received, because the people who lose most from the decline of cash are those least able to voice their objections.",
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
        "Paying with cash is one of the few remaining ways to make a purchase privately.",
        "Most purchases that are made with cash are illegal.",
        "Banks are no longer allowed to keep records of payments made in cash.",
        "People who pay in cash usually have something to hide.",
    ], 1, "電子決済はすべて記録が残るが、現金は『誰にも知られずに』物を買える数少ない手段の一つ、という意味。{c1} が一致。{c2}・{c4} は直後の「ほとんどの人は隠すものなどない」「正当な活動を守る」と矛盾。{c3} は本文にない。",
          "What does the author mean by underlined (23)?"),
    uline(24, [
        "unlike card payments, spending cash does not involve a fee for the person who uses it",
        "notes and coins are produced by private companies at no cost",
        "shops prefer cash because it costs them nothing to handle",
        "governments should stop collecting taxes on payments made in cash",
    ], 1, "カード決済には取引ごとの手数料がかかり、価格に上乗せされるが、現金は使う人に何の費用もかからない、という対比。{c1} が一致。{c2}・{c4} は本文にない。{c3} は{p:handling cash is itself expensive}の「現金の取り扱い自体に費用がかかる」と矛盾。",
          "Underlined (24) suggests that ___."),
    uline(25, [
        "protecting cash is a hopeless effort to stop a change that cannot be avoided",
        "central banks are printing far more money than the economy needs",
        "shops should be free to refuse cash if they wish",
        "laws requiring shops to accept cash will cause prices to rise sharply",
    ], 1, "hold back the tide「潮の満ち引きを押しとどめる」＝避けられない流れに逆らう無駄な試み。現金を守る法律をそう退ける見方を指している。{c1} が一致。{c2}・{c3}・{c4} は本文にない。",
          "In underlined (25), the author refers to the view that ___."),
    detail("According to the author, who loses most from the decline of cash?", [
        "Banks that have had to close many of their branches.",
        "People who are least able to object, such as the very poor and many elderly people.",
        "Technology firms whose business depends on collecting data.",
        "Shops that have stopped accepting notes and coins.",
    ], 2, "{p:those least able to voice their objections}末「現金の衰退で最も失うのは、最も異議を唱えにくい人々」、{p:those who have no bank account}でその例（口座のない人・とても貧しい人・多くの高齢者・障害のある人）を挙げている。{c2} が一致。{c1}・{c3}・{c4} はむしろ変化を進める側。"),
    detail("How does the author respond to the argument that handling cash is expensive?", [
        "The author denies that cash involves any costs at all.",
        "The author accepts that it may be true but argues that it does not justify letting cash disappear.",
        "The author agrees that cash should be abolished in order to reduce costs.",
        "The author argues that governments should pay all card fees on behalf of customers.",
    ], 2, "That may well be true. と認めたうえで、「それは手数料を低く抑える理由であって、現金を廃止する理由ではない」と述べる。{c2} が一致。{c1}・{c3} は極端で本文と矛盾。{c4} は本文にない。"),
    detail("Which one of the following does the author NOT claim?", [
        "Electronic payments leave records that can be held by private companies.",
        "A technical failure can stop payments across a whole country.",
        "Digital payments offer genuine benefits to most people.",
        "Card payments should be banned in small shops.",
    ], 4, "{c1} は{p:Every electronic payment leaves a record}、{c2} は{p:a single technical malfunction}、{c3} は{p:offer genuine benefits to most people}で述べている。筆者はデジタル決済を否定しておらず、小さな店でのカード払いの禁止は主張していないので {c4}。"),
    title([
        "The End of Cash: A Welcome Change",
        "Why Cash Is Still Worth Keeping",
        "How Card Companies Earn Their Profits",
        "A Brief History of Notes and Coins",
    ], 2, "現金がなくなると、弱い立場の人の排除・プライバシーの喪失・権力とリスクの集中が起きる、だから選択肢として現金を残すべきだ、という主張。{c2} が全体を表す。{c1} は逆、{c3} は{p:Payment companies also charge fees}の一部、{c4} は歴史の話ではない。"),
]
sections.append(long_section("III", 20, 29, p3, ["scrutiny 綿密な吟味", "outage （システムの）停止", "armored 装甲した"], q3))

# ───────────────────────── IV 文法・語法 ─────────────────────────
sections.append(grammar_section([
    grammar("He talks about the city as if he _____ there for years, but in fact he visited it only once.", ["has lived", "had lived", "lives", "would live"], 2,
            "as if + 仮定法過去完了「まるで〜したかのように」。実際には一度訪れただけなので事実に反する。主節が現在形（talks）でも、それより前のことの仮定は had lived。"),
    grammar("Many residents have raised objections to _____ a new airport near the town.", ["build", "be built", "building", "have built"], 3,
            "objection to -ing「〜することへの反対」。この to は前置詞なので動名詞が続く。to build と不定詞にしないこと（object to -ing も同じ）。"),
    grammar("The hotel was anything but _____: the rooms were dirty and the staff were rude.", ["comfort", "comfortable", "comfortably", "discomfort"], 2,
            "anything but + 形容詞「決して〜ではない」。was の補語なので形容詞 comfortable。コロン以下（部屋は汚く、従業員は無礼）がその理由。"),
    grammar("This car is far more _____ than our old one; it uses much less fuel.", ["economic", "economical", "economy", "economics"], 2,
            "economical「（費用・燃料などが）経済的な、節約になる」。economic は「経済の・経済学の」（economic growth など）で、燃料の節約を表さない。economy・economics は名詞。"),
    grammar("The museum's new exhibition is well worth _____.", ["visit", "to visit", "being visited", "visiting"], 4,
            "be worth -ing「〜する価値がある」。主語（展覧会）が意味上の目的語になるが、能動形の動名詞 visiting を使う。being visited とはしない。"),
    grammar("She was so tired that she _____ on the sofa and fell asleep within minutes.", ["lay", "laid", "lied", "lain"], 1,
            "lie（横になる）– lay – lain。過去の出来事なので過去形 lay。laid は他動詞 lay（置く・横たえる）の過去形で目的語が必要、lied は lie（うそをつく）の過去形、lain は過去分詞。"),
    grammar("He left the report half _____ and went home without telling anyone.", ["finishing", "finished", "to finish", "finish"], 2,
            "leave O + 過去分詞「Oを〜された状態のままにする」。報告書は『仕上げられる』側なので finished。half finished で「半分しかできていない状態で」。"),
]))

# ───────────────────────── V 中文空所補充（料理の配達アプリ） ─────────────────────────
sections.append(cloze_section([
    "Food delivery apps have changed the way millions of people eat, allowing customers to order from dozens of restaurants with a few taps on a phone. For restaurants, the apps offer access to customers who might never have walked through the door. Yet many owners now speak of the apps with mixed feelings, and some have begun to {{b:37}} their use altogether.",
    "The main complaint concerns the commission. Apps typically charge restaurants a percentage of each order, often a {{b:38}} share, which can exceed the restaurant's entire profit on the meal. Restaurants that raise their prices on the apps to cover the fee risk losing customers, while those that do not may find that every delivered meal costs them money.",
    "The apps also control the relationship with the customer. Because orders pass through the platform, the restaurant often does not even learn the customer's name, let alone the {{b:39}} details that would allow it to offer discounts directly. A loyal customer of a small restaurant may, in effect, belong to the app.",
    "For delivery riders, the arrangement offers flexibility but little {{b:40}}. They are usually treated as independent contractors rather than employees, which means that they receive no paid holidays and must cover the cost of their own vehicles. Courts in several countries have {{b:41}} whether this classification is fair, with differing results.",
    "None of this means that delivery apps will disappear; customers value them too highly for that. But the current arrangement, in which the platform captures much of the value while restaurants and riders bear much of the risk, may prove difficult to {{b:42}} for long.",
], [
    cloze(["discount", "discontinue", "discover", "distribute"], 2,
          "discontinue their use altogether「利用をすっかりやめる」。複雑な気持ちから、利用をやめ始めた店もある。discount（割り引く・軽視する）・discover（発見する）・distribute（配る）は altogether（すっかり）と合わず意味も通らない。"),
    cloze(["subtle", "substitute", "substantial", "subsidiary"], 3,
          "a substantial share「かなりの割合」。料理1食分の利益を丸ごと上回ることもある、という続きと合う。subtle（微妙な）・substitute（代わりの）・subsidiary（補助的な）は割合の大きさを表さない。"),
    cloze(["contract", "contact", "contest", "context"], 2,
          "contact details「連絡先」。店は客の名前すら知らず、まして直接割引を案内するための連絡先は分からない。contract（契約）・contest（競争）・context（文脈）は形が似ているだけ。"),
    cloze(["security", "severity", "sincerity", "scarcity"], 1,
          "flexibility but little security「柔軟性はあるが安定（保障）はほとんどない」。直後の「有給休暇がなく、車両の費用も自分持ち」がその中身。severity（厳しさ）・sincerity（誠実さ）・scarcity（不足）は意味が合わない。"),
    cloze(["exempted", "examined", "exhausted", "exceeded"], 2,
          "examine whether ~「〜かどうかを審理する・検討する」。各国の裁判所がこの分類（個人事業主扱い）が公正かを審理し、結論は分かれた。exempt・exhaust・exceed は whether 節を目的語にとって意味が通らない。"),
    cloze(["suspect", "sustain", "suspend", "subscribe"], 2,
          "difficult to sustain「長く維持するのは難しい」。価値はプラットフォームが取り、リスクは店と配達員が負う今の仕組みは、長くは続かないかもしれない。suspect（疑う）・suspend（一時停止する）・subscribe（購読する）は for long と合わず文脈にも合わない。"),
]))

# ───────────────────────── VI 短文の内容推測 ─────────────────────────
sections.append(short_section([
    ("In a well-known experiment, a grocery store set up a tasting table that offered either six or twenty-four varieties of jam on different days. The larger display attracted more shoppers to stop and taste. Yet among those who tasted, people who had faced only six choices were far more likely to go on to buy a jar than those who had faced twenty-four. Similar results have been reported for other products, although not every study has found the same effect, and researchers continue to debate when and why it appears. One suggestion is that a very large number of options makes choosing feel difficult, so that some shoppers simply put off the decision.",
     ["Offering more choices does not necessarily lead to more purchases.",
      "Shoppers prefer stores that offer a small number of products.",
      "The more varieties a store displays, the more products it sells.",
      "Every study has confirmed that large displays reduce sales."],
     1, "品数の多い台のほうが人は集まったが、買う割合は6種類のときのほうがずっと高かった。選択肢を増やしても売り上げが増えるとは限らない、と推測できるので {c1}。{c2} は店の好みの話で本文にない。{c3} は逆。{c4} は「すべての研究が同じ結果ではない」と矛盾。"),
    ("In 1967, a bank branch in a suburb of London installed one of the world's first machines that dispensed cash automatically. Customers did not use plastic cards. Instead, they obtained special paper vouchers from the bank in advance, inserted one into the machine, and entered a personal number, after which the machine paid out a fixed sum of ten pounds. The voucher was later returned to the customer's account, much like a cheque. The machine allowed customers to obtain money when the branch was closed, but it was some years before machines that used reusable cards became common. Newspapers at the time treated the machine as a novelty, and few people predicted how ordinary such machines would one day become.",
     ["Early users of the machine could choose how much money to withdraw.",
      "The first machines could be used only while the bank was open.",
      "Customers needed a document from the bank before they could use the machine.",
      "Plastic cards were introduced at the same time as the first machines."],
     3, "事前に銀行から専用の紙の引換券を受け取り、それを機械に入れた。機械を使う前に銀行からの書類が必要だったので {c3}。{c1} は「決まった10ポンド」と矛盾。{c2} は「支店が閉まっているときにも」と矛盾。{c4} は「再利用できるカードが普及したのは数年後」と矛盾。"),
    ("Many organizations schedule meetings in blocks of thirty or sixty minutes simply because that is how calendar software divides the day. The result is that discussions expand to fill the time available, whether or not the subject requires it. A meeting that could have been settled in ten minutes becomes an hour of repetition, and every participant loses an hour of other work. Setting a shorter default, and asking organizers to justify anything longer, costs nothing and would return a large amount of time to people whose real work happens outside the meeting room. Shorter meetings also oblige organizers to prepare an agenda and to decide in advance what the meeting is for.",
     ["Calendar software should be redesigned so that it can no longer schedule meetings.",
      "Most meetings are unnecessary and should be replaced by written reports.",
      "Organizations would benefit from making meetings shorter by default.",
      "Meetings of an hour are the most efficient way to settle difficult questions."],
     3, "会議の長さはカレンダーの区切りで決まり、議論は時間いっぱいに膨らむ。既定の時間を短くし、長くするなら理由を求めれば、多くの時間が戻る、という主張。{c3} に同意するはず。{c1}・{c2} は本文にない（言い過ぎ）。{c4} は逆。"),
    ("Tipping was once confined largely to restaurants and a few other services in which a worker provided personal attention. Today, payment screens at bakeries, ticket counters, and even self-service kiosks routinely suggest a tip of fifteen or twenty percent. The custom has spread not because the work has changed but because the technology makes asking effortless and refusing awkward. Customers who feel pressured are unlikely to complain, but many quietly resent the practice, and some avoid the businesses that use it. A business that wants to pay its staff more would do better to raise its prices openly than to rely on the discomfort of its customers.",
     ["Tipping should be abolished in restaurants as well as in other businesses.",
      "The spread of tip requests reflects the ease of asking rather than any change in the service provided.",
      "Customers generally welcome the chance to tip at self-service kiosks.",
      "Businesses should reduce the wages of staff who receive tips."],
     2, "チップの要求が広がったのは、仕事が変わったからではなく、技術で頼むのが簡単になり断りにくくなったからだ、というのが主張の中心。{c2} が一致。{c1} はレストランについては述べておらず言い過ぎ。{c3} は「ひそかに不満を持つ」と矛盾。{c4} は本文にない（むしろ値上げで賃金を上げるべきと述べる）。"),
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
    "The zipper took decades to become the ordinary object it is today. An early version, patented in the 1890s, was clumsy and unreliable: its fastenings often {{w:a}} open at awkward moments, and few people saw any reason to trust it. Tailors, in particular, {{w:b}} to buttons, which had served them well for centuries and which customers already knew how to use without any instruction.",
    "Progress came from an engineer named Gideon Sundback, who had {{w:c}} the task of improving the device and who produced a far more reliable design around 1913. In his version, two rows of small interlocking teeth {{w:d}} together smoothly as a pull was drawn along them. The new fastener was used at first mainly on boots and tobacco pouches, and its adoption in clothing was {{w:e}} only in the 1930s, when fashion designers began to show it off rather than hide it. Today zippers are made in countless sizes and colors and attached to fabrics {{w:f}} from cotton, wool, and plastic fibers.",
], list(VII_FORMS), VII_FORMS, [
    write("a", ["sprang", "sprung"], "spring open「ぱっと開く」の過去形（often の過去の習慣）。spring – sprang – sprung（米語では過去形に sprung も使う）。"),
    write("b", ["clung"], "cling to ~「〜にしがみつく・固執する」の過去形 clung。仕立て屋は何世紀も使ってきたボタンに固執した。"),
    write("c", ["undertaken"], "had + 過去分詞（過去完了）。undertake the task「その仕事を引き受ける」。undertake – undertook – undertaken。"),
    write("d", ["slid"], "歯が引き手に沿ってなめらかに『かみ合っていった』。自動詞 slide together の過去形 slid（slide – slid – slid）。"),
    write("e", ["stimulated"], "was + 過去分詞（受動態）。stimulate「刺激する・促す」。衣服への採用は1930年代になって（デザイナーによって）促された。"),
    write("f", ["woven"], "fabrics woven from ~「〜から織られた布地」。過去分詞の後置修飾。weave – wove – woven。"),
]))

# ───────────────────────── VIII 記述：名詞形 ─────────────────────────
VIII_FORMS = {
    "compete": ["competition", "competitions"],
    "consume": ["consumption"],
    "describe": ["description", "descriptions"],
    "recognize": ["recognition"],
    "reduce": ["reduction", "reductions"],
}
sections.append(noun_section([
    "In most markets, fierce {{w:a}} among firms is assumed to benefit consumers, and in the short run it often does. When two supermarket chains fight for the same customers, the most visible result is usually a {{w:b}} in the prices of everyday goods such as bread and milk.",
    "The long-run effects are less certain. Firms that cut prices too far may save money by lowering quality, and a product whose packaging carries an attractive {{w:c}} may turn out to contain less than shoppers expect. Price wars can also encourage the {{w:d}} of goods that people do not really need, simply because they seem too cheap to refuse. Many shoppers fill their trolleys with special offers that they later throw away unopened, and the waste is rarely counted as part of the price war. The firms that survive such contests are not always the most efficient, but often the largest, and the {{w:e}} that customers once gave to small local shops may disappear along with the shops themselves.",
], list(VIII_FORMS), VIII_FORMS, [
    write("a", ["competition"], "fierce + 名詞 + among firms。compete → competition「競争」。", category="noun-form"),
    write("b", ["reduction"], "a + 名詞 + in the prices。reduce → reduction「引き下げ」。a reduction in ~「〜の減少」。", category="noun-form"),
    write("c", ["description"], "an attractive + 名詞。describe → description「（商品の）説明」。包装の魅力的な説明のわりに中身が少ない。", category="noun-form"),
    write("d", ["consumption"], "the + 名詞 + of goods。consume → consumption「消費」。安すぎて断れないという理由で不要な物の消費を促す。", category="noun-form"),
    write("e", ["recognition"], "the + 名詞 + that customers once gave to ~。recognize → recognition「（価値を）認めること・評価」。かつて客が地元の店に与えていた評価が、店とともに消える。", category="noun-form"),
], example="例： argue → argument"))

finalize(sections, "keio-shogaku-eigo-04", "第4回", seed=2034)
