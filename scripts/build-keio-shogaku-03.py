# 慶應商学部 英語 第3回 予想模試の原稿 → content/exams/keio-shogaku-eigo-03.json を生成する。
# 本文・設問はすべてオリジナル。手順は docs/authoring/README.md、形式は content/profiles/keio-shogaku-eigo.json。
#   python3 scripts/build-keio-shogaku-03.py
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from authoring.keio_shogaku_eigo import *  # noqa: E402,F403

sections = []

# ───────────────────────── I 長文・学術（保険と見えない情報） ─────────────────────────
p1 = [
    "Insurance rests on a premise that appears simple. If a large number of individuals each face a small probability of a costly misfortune, they can agree to contribute modest sums to a common fund from which the unlucky few will be compensated. The arithmetic is sound, and the practice is ancient: merchants trading across the Mediterranean spread the dangers of trade by sea among multiple investors long before anyone could calculate a probability. {{b:1}}, the arrangement contains a difficulty that its arithmetic conceals, and the history of insurance can be read as a long effort to contain it.",
    "The difficulty arises because the act of insuring alters the conduct of the insured. A shipowner whose vessel is fully covered has less reason to invest in a competent crew or a sound hull; a householder protected against fire may be less careful about putting out candles. Economists refer to this phenomenon as moral hazard, a term that insurers employed long before it entered academic vocabulary, and whose original sense of defective character was gradually displaced by a more neutral emphasis on incentives. The insured need not be dishonest; it suffices that precaution is costly and that its benefits go partly to someone else. {{u:5|Protection, in other words, tends to erode the very vigilance on which its affordability depends}}.",
    "A second difficulty, conceptually distinct but frequently confused with the first, concerns what the insurer can ascertain before a contract is concluded. Individuals typically possess better information about their own risks than any insurer can obtain. If premiums are set at the average level of risk in a population, the policy will appear expensive to those who know themselves to be cautious and inexpensive to those who know themselves to be reckless. The former may decline to purchase coverage, the latter will eagerly accept it, and the average risk of those who remain insured will rise, prompting a further increase in premiums. In the limiting case, this process of adverse selection can cause a market to {{b:2}} entirely, leaving willing buyers and willing sellers unable to agree on any terms of exchange.",
    "Insurers have devised an array of instruments to reduce these problems, and their ingenuity is instructive. Deductibles and co-payments oblige the insured to bear a portion of any loss, thereby restoring some incentive for caution. Inspections, safety requirements, and premiums that reward a record free of claims enable the insurer to monitor conduct it cannot directly observe. Policies that combine price and coverage in different proportions invite customers to disclose their own risks through the options they select: a driver who willingly accepts a substantial deductible in exchange for a lower premium signals, {{b:3}} he intends to or not, a confidence in his own prudence. {{u:6|None of these devices eliminates the underlying asymmetry; each merely renders it tolerable}}.",
    "Compulsory insurance constitutes a more drastic remedy for adverse selection. When every driver is legally required to carry liability coverage, or every resident to enroll in a health plan, the cautious can no longer withdraw from the pool, and the spiral of rising premiums is arrested. The cost of this solution is a loss of choice, and its justification typically rests on the claim that the uninsured impose burdens on others, whether by causing accidents for which they cannot pay or by requiring emergency treatment they cannot afford. Whether such burdens are substantial enough to warrant compulsion is a question that the economics of information can illuminate but cannot resolve, since it ultimately turns on judgments about liberty and fairness.",
    "Contemporary technology promises, or threatens, to transform these arrangements. Devices installed in vehicles can record how fast and how frequently a policyholder drives; wearable monitors can report the exercise habits of those insured against illness. {{b:4}} such information becomes available, the insurer's ignorance, which gave rise to both moral hazard and adverse selection, begins to diminish. Premiums can then be tailored with unprecedented precision to the conduct and characteristics of each individual.",
    "Yet precision of this kind creates a paradox. Insurance is valuable precisely because it pools risks whose distribution among individuals is unknown in advance. A pool in which every member pays exactly the expected cost of his or her own misfortunes is no longer, in any meaningful sense, a pool; it is merely a collection of individual savings accounts. Those whose genetic inheritance, neighborhood, or occupation marks them as hazardous may find coverage priced beyond their reach, {{u:7|not because they have behaved imprudently but because they have become legible}}. The information that remedies one market failure may thereby generate a different and perhaps more troubling form of exclusion, and societies will have to decide which kinds of knowledge insurers should be permitted to use.",
]
q1 = [
    blank(["Yet", "Hence", "Likewise", "Indeed"], 1,
          "前文は「計算は完璧で、慣行も古い」と保険を肯定的に述べ、空所の後で「その仕組みは計算が隠している難点を抱えている」と転じる。逆接の Yet。Hence（それゆえ）は因果、Likewise（同様に）は類似、Indeed（実際）は前文の強調で、いずれも転換にならない。"),
    blank(["prosper", "unravel", "stabilize", "consolidate"], 2,
          "保険料の引き上げ→慎重な人の離脱→さらに引き上げ、という悪循環の行き着く先で、市場が『崩壊する（ほどける）』＝ unravel。直後の「売りたい人と買いたい人がいても取引の条件で合意できない」と一致。prosper（栄える）・stabilize（安定する）・consolidate（強化される）はいずれも逆。", category="vocab"),
    blank(["unless", "as though", "whether", "so that"], 3,
          "whether S V or not「〜であろうとなかろうと」。whether he intends to or not で「意図していようがいまいが」。unless・as though・so that はいずれも直後の or not と結びつかない。", category="vocab"),
    blank(["Even though", "To the extent that", "In case", "As if"], 2,
          "to the extent that ~「〜する程度に応じて・〜する限りにおいて」。情報が手に入るにつれて、その分だけ保険会社の無知が減る、という対応関係。Even though（〜にもかかわらず）は譲歩で論理が逆、In case（〜するといけないから）・As if（まるで〜のように）は意味が通らない。"),
    uline(5, [
        "Insurance companies become less careful about checking claims as they grow larger.",
        "The more completely people are protected, the less careful they tend to be, which makes protection more expensive.",
        "People who are protected by insurance are usually dishonest about the losses they report.",
        "Careful people cannot afford insurance because premiums are based on the average risk.",
    ], 2, "保険で守られるほど、保険を手頃な価格に保つのに必要な『用心深さ』が損なわれる、という意味。{c2} が一致。{c1} は保険会社側の話にすり替えている。{c3} は直前の The insured need not be dishonest と矛盾。{c4} は{p:this process of adverse selection}の逆選択の説明で、下線部（モラルハザード）とは別の問題。",
          "Which one of the following best explains underlined (5)?"),
    uline(6, [
        "Insurers can now observe the behavior of their customers as completely as the customers themselves can.",
        "Deductibles are more effective than inspections in preventing careless behavior by policyholders.",
        "The tools used by insurers reduce the problems caused by unequal information without removing them.",
        "Customers find these devices so inconvenient that many of them refuse to buy insurance at all.",
    ], 3, "asymmetry は保険会社と加入者の情報の差（非対称性）。どの工夫もその差をなくすのではなく『我慢できる程度にする』だけ、という意味なので {c3}。{c1} は eliminates を否定している下線部と矛盾。{c2} は工夫どうしの優劣で、本文にない。{c4} は本文にない。",
          "What does the author mean by underlined (6)?"),
    uline(7, [
        "they have deliberately hidden information about their health from insurers",
        "detailed data now reveal their risks, even though they have done nothing careless",
        "insurers have punished them for driving too fast or for exercising too little",
        "they have failed to read the terms of their insurance policies carefully",
    ], 2, "legible（読み取れる）は、遺伝・住む地域・職業などのデータによって危険が『見えるようになった』こと。不注意にふるまったからではない、と明言しているので {c2}。{c1} は隠しているのではなく逆に見えてしまう話。{c3} はふるまいによる値上げで、not because they have behaved imprudently と矛盾。{c4} は本文にない。",
          "Underlined (7) suggests that some people may lose access to insurance because ___."),
    detail("According to the passage, how does adverse selection differ from moral hazard?", [
        "Adverse selection concerns what the insurer cannot know before a contract is made, while moral hazard concerns changes in behavior once a person is insured.",
        "Adverse selection affects only health insurance, whereas moral hazard affects every kind of insurance equally.",
        "Adverse selection results from the dishonesty of customers, while moral hazard results from the carelessness of insurers.",
        "Adverse selection can be solved by deductibles alone, whereas moral hazard can be solved only by compulsory insurance.",
    ], 1, "{p:refer to this phenomenon as moral hazard}は加入後にふるまいが変わる問題（モラルハザード）、{p:this process of adverse selection}は契約前に保険会社が知り得ない情報の問題（逆選択）。{c1} が一致。{c2} は本文にない。{c3} は「加入者は不正直である必要はない」と矛盾し、保険会社の不注意の話でもない。{c4} は、強制加入は逆選択への対策として述べられており、対応が逆。"),
    detail("Which one of the following is NOT mentioned in the passage as a way in which insurers deal with hidden behavior or hidden risk?", [
        "Requiring policyholders to pay part of any loss themselves.",
        "Offering lower premiums to customers who have made no claims.",
        "Letting customers choose between policies with different deductibles.",
        "Refusing to insure anyone who has made a claim in the past.",
    ], 4, "{p:Deductibles and co-payments oblige}に、自己負担（deductibles, co-payments）、無事故の記録に報いる保険料、価格と補償の組み合わせの違う保険から選ばせること、が挙がっている。過去に保険金を請求した人を一切引き受けない、という方法は述べられていないので {c4}。"),
    title([
        "The Ancient Origins of Maritime Insurance",
        "How Technology Will Make Insurance Unnecessary",
        "Hidden Information and the Limits of Insurance",
        "Why Compulsory Insurance Should Be Abolished",
    ], 3, "保険が抱える二つの情報の問題（モラルハザード・逆選択）、その対策、強制加入、そして新しい技術で情報が増えると別の排除が生まれるという逆説まで、『見えない情報』と保険の限界を一貫して論じている。{c3} が全体を表す。{c1} は{p:merchants trading across the Mediterranean}の一部。{c2} は技術が保険を不要にするとは言っておらず、むしろ『集めること』の意味が失われる懸念。{c4} は筆者の主張ではない（強制加入の是非は経済学だけでは決められないと述べている）。"),
]
sections.append(long_section("I", 1, 10, p1, ["deductible （保険の）免責額、自己負担額", "premium 保険料", "legible 読み取れる"], q1))

# ───────────────────────── II 長文・物語／歴史（氷の交易） ─────────────────────────
p2 = [
    "In 1805, a young man from a well-to-do Boston family began to take seriously an idea that most of his acquaintances {{b:11}} as a joke. Frederic Tudor proposed to cut ice from the frozen ponds of New England, pack it into the holds of ships, and sell it in the Caribbean, where the heat lasted all year and ice was almost unknown. To the people of Boston, ice was a nuisance to be cleared from doorsteps, not a product that anyone would pay for. Tudor, who was only in his early twenties and had little experience of business, saw it differently. Ice cost almost nothing to produce, and in the right place, he believed, it might be worth a great deal.",
    "His first voyage, in 1806, was a commercial disaster. A ship carrying his ice reached the island of Martinique, but Tudor had no place to store the cargo and no customers who knew what to do with it. Much of the ice melted while he tried to explain its uses, and the venture lost money. Years of further losses followed. Lenders refused to support him, and at one point his debts were so large that he was briefly held in a debtors' prison. {{u:14|Most of his contemporaries concluded that he had simply chosen the wrong thing to sell}}.",
    "Tudor, however, drew a different lesson. The problem, he decided, was not the product but everything around it. Ice could not be sold until buyers had somewhere to keep it, so he built insulated ice houses in the ports he supplied. It could not be sold until people wanted it, so he persuaded bartenders to serve cold drinks at the same price as warm ones, confident that customers who had tasted them would never want to go back. He experimented with ways of reducing melting at sea and eventually found that sawdust, a waste product that lumber mills were glad to give away, made a cheap and effective insulator. Each of these steps either lowered his costs or {{b:12}} his market, and by the 1820s the business had begun to show a profit.",
    "The supply side of the trade was transformed as well. Cutting ice by hand with saws and axes was slow, and it produced blocks of irregular size that were difficult to stack. In the mid-1820s, Nathaniel Wyeth, one of Tudor's suppliers, introduced a horse-drawn cutter that scored the frozen surface of a pond into a grid, allowing workers to split it into blocks of the same size. {{u:15|Uniform blocks could be packed tightly together, and tightly packed ice melted far more slowly}}. Within a few years the harvest had become something close to an industrial operation, employing large crews of seasonal workers on ponds across New England.",
    "The most remarkable demonstration of what the system could achieve came in 1833, when a ship loaded with New England ice sailed from Boston to Calcutta, a voyage of about four months that took it twice across the equator. A large part of the cargo survived the journey, and its arrival caused a sensation among residents of a city that had never had a reliable supply of ice. For decades afterward, ice from Massachusetts was a regular import in India.",
    "By the middle of the century, ice had changed from a luxury into something close to a necessity in many American cities. Households kept perishable food in wooden iceboxes; brewers used ice to make beer in summer; and before long, railroad cars cooled with ice would allow meat and fruit to travel hundreds of miles to market. Fishing fleets packed their catch in ice so that it could be sold far from the coast, and hotels and hospitals came to depend on regular deliveries. The writer Henry David Thoreau, living beside Walden Pond in the 1840s, watched teams of laborers harvest its ice and {{b:13}} on the thought that water from his pond might end up in the glasses of people in distant tropical cities.",
    "The natural ice trade did not last. Mechanical refrigeration, developed during the second half of the nineteenth century, allowed ice to be manufactured anywhere and in any season, and growing concern about pollution made consumers suspicious of ice cut from ponds near expanding towns. Ice companies tried for a time to compete by stressing the purity of their product, but the expense of cutting, storing, and shipping natural ice could not match the convenience of a machine. By the early twentieth century, the great harvests had largely come to an end. {{u:16|Yet the habits that Tudor had worked so hard to create outlived the industry that created them}}: the expectation of cold drinks in hot weather, fresh food carried over long distances, and kitchens organized around keeping things cool.",
]
q2 = [
    blank(["praised", "dismissed", "confessed", "financed"], 2,
          "dismiss A as B「AをBとして退ける・一蹴する」。周りの人は冗談だと一蹴したが、本人は本気で考え始めた、という対比。praised as a joke（冗談としてほめた）・confessed・financed as a joke は意味が通らない。", category="vocab"),
    blank(["exhausted", "concealed", "expanded", "restricted"], 3,
          "either lowered his costs or ___ his market で、費用を下げるか『市場を広げた』か。冷たい飲み物の需要づくりや貯蔵庫の建設は市場の拡大にあたる。exhausted（使い果たした）・concealed（隠した）・restricted（制限した）は逆か無関係。", category="vocab"),
    blank(["reflected", "objected", "embarked", "collided"], 1,
          "reflect on ~「〜についてじっくり考える」。池の水が熱帯の遠い都市のグラスに入るかもしれない、という思いに思いをめぐらせた。object to・embark on（乗り出す）・collide with は前置詞も意味も合わない。", category="vocab"),
    uline(14, [
        "People thought the failure showed that ice could never become a profitable product.",
        "People believed Tudor should have sold his ice in Boston rather than in the Caribbean.",
        "People blamed the failure on the poor quality of the ice from New England.",
        "People suspected that Tudor had been cheated by the merchants of Martinique.",
    ], 1, "the wrong thing to sell は『売る物の選び方を誤った』、つまり氷はそもそも商売にならないと考えた、ということ。{p:was not the product but everything around it}でテューダーは「問題は商品ではなくその周り」と別の教訓を引き出しており、それと対比されている。{c1} が一致。{c2}・{c3}・{c4} は本文にない。",
          "What does the author mean by underlined (14)?"),
    uline(15, [
        "Blocks of the same size made it easier for sellers to calculate prices.",
        "Regular blocks reduced the amount of ice lost during storage and transport.",
        "Horse-drawn cutters made it possible to harvest ice in summer as well as winter.",
        "Bartenders preferred uniform blocks because they fit easily into glasses.",
    ], 2, "形のそろった塊はすき間なく積めて、すき間なく積んだ氷は溶けにくい。つまり保管・輸送中に失う氷が減ったので {c2}。{c1}・{c4} は本文にない。{c3} は冬の池の氷を切る話と矛盾。",
          "Which one of the following best explains why the change described in underlined (15) was important?"),
    uline(16, [
        "the ice industry continued to grow even after mechanical refrigeration was invented",
        "consumers stopped wanting cold drinks once natural ice was no longer sold",
        "the demand that the ice trade had created continued after the trade itself disappeared",
        "Tudor's company later became one of the largest makers of refrigerators",
    ], 3, "テューダーが苦心して作り出した習慣（暑いときの冷たい飲み物、遠くから運ぶ新鮮な食品など）は、天然氷の産業がなくなった後も残った、という意味。{c3} が一致。{c1} は「長くは続かなかった」と矛盾、{c2} は逆、{c4} は本文にない。",
          "Underlined (16) suggests that ___."),
    detail("According to the passage, why did Tudor's first voyage fail?", [
        "The ice melted because the ship took much longer than expected to reach Martinique.",
        "There was nowhere to store the ice, and no one there knew how to use it.",
        "The authorities in Martinique did not allow ice to be brought onto the island.",
        "Bartenders refused to serve cold drinks at the same price as warm ones.",
    ], 2, "{p:no place to store the cargo} Tudor had no place to store the cargo and no customers who knew what to do with it と一致する {c2}。{c1}・{c3} は本文にない。{c4} は後にテューダーが取った対策の話で、しかもバーテンダーが拒んだとは書かれていない。"),
    detail("Which one of the following is NOT mentioned in the passage as something Tudor did to develop his business?", [
        "He built insulated storage houses in the ports he supplied.",
        "He encouraged bartenders to offer cold drinks to their customers.",
        "He used sawdust to reduce the melting of ice at sea.",
        "He cut his prices below those of his competitors.",
    ], 4, "{p:persuaded bartenders to serve cold drinks}に、断熱した氷室の建設、バーテンダーへの働きかけ、おがくずによる断熱が挙がっている。競争相手より安く売ったという記述はないので {c4}。"),
    detail("Which one of the following is true according to the passage?", [
        "The voyage to Calcutta in 1833 crossed the equator twice.",
        "Wyeth discovered that sawdust could be used to keep ice from melting.",
        "Thoreau worked as one of the laborers who harvested ice at Walden Pond.",
        "Natural ice remained in common use in American cities until the late twentieth century.",
    ], 1, "{p:took it twice across the equator} a voyage of about four months that took it twice across the equator と一致する {c1}。{c2} のおがくずを見つけたのはテューダーで、ワイエスは馬で引く切断機。{c3} のソローは作業を『見ていた』のであって働いてはいない。{c4} は「20世紀初めまでに大規模な採氷はほぼ終わった」と矛盾。"),
]
sections.append(long_section("II", 11, 19, p2, ["hold （船の）船倉", "debtors' prison 債務者監獄", "score 刻み目をつける", "perishable 腐りやすい"], q2))

# ───────────────────────── III 長文・論説（オープンオフィス） ─────────────────────────
p3 = [
    "Walk into almost any new office building and you will find the same configuration: long rows of desks without walls, a few glass-fronted meeting rooms, and perhaps a kitchen designed to look like a café. The open-plan office is sold to employees as an emblem of a modern, egalitarian workplace, and to managers as a way to foster the impromptu conversations from which new ideas are supposed to emerge. It is also, {{b:20}}, considerably cheaper than giving everyone a room of their own. I want to suggest that the last of these advantages explains its popularity far better than the first two.",
    "The promise of spontaneous collaboration is the most alluring argument for dismantling walls, and it is also the one least supported by evidence. When researchers have measured what actually happens after companies move from enclosed offices to open ones, they have often found that face-to-face conversation declines rather than increases. Workers who know that every word can be overheard tend to withdraw into headphones and messages, preferring a private channel on a screen to a public one across a desk. Some even book meeting rooms simply in order to have an ordinary conversation without an audience. {{u:23|The walls, it turns out, were not what kept people apart}}.",
    "What open offices reliably produce is interruption. Psychologists who study concentration have shown that even a fleeting distraction can carry a cost that outlasts the distraction itself: after answering a colleague's question, a person may need several minutes to recover the train of thought that was broken. In an environment where such questions, along with telephone calls, conversations, and the movement of passing colleagues, arrive constantly, sustained concentration becomes {{b:21}} rather than routine. Many employees respond by arriving early, staying late, or working from home on days when they need to finish something difficult, which is to say that they {{u:24|do their real work in the hours and places the office was not designed for}}.",
    "Defenders of the open plan reply that these costs are a fair price for transparency. In a room without walls, no one can conceal themselves, managers are conspicuous and approachable, and the old hierarchy of corner offices for executives and small cubicles for everyone else disappears. There is something to this argument. But visibility is not the same as equality. Being seen at all times is a very different experience for a senior executive, who can always book a private room, than for a junior employee, who cannot. {{b:22}} the arrangement removes the symbols of hierarchy, it often leaves its substance intact while introducing a subtler form of surveillance.",
    "None of this means that every company should return to private offices. Some kinds of work do benefit from being close together. A small team racing to meet an imminent deadline, or a group of journalists reacting to breaking news, may gain more from constant contact than it forfeits to noise. The mistake is to assume that what suits such teams suits everyone, and to design entire buildings around the needs of a few activities. Work that requires sustained attention, such as writing, analysis, or programming, makes up a large share of what modern offices exist to produce, and it is precisely this kind of work that the open plan handles worst. Even employees who enjoy the energy of a busy room often admit that they save their most demanding tasks for somewhere quieter.",
    "A better approach would begin by asking what employees actually do during the day and designing spaces to accommodate it. Some companies have experimented with a mix of quiet rooms, shared tables, and enclosed spaces for meetings, allowing workers to move between them as their tasks change. Others have adopted rules that protect certain hours of the day from interruption. These solutions cost more than rows of identical desks, but they {{u:25|treat attention as a resource worth paying for}}. A firm that would never leave its expensive equipment out in the rain thinks nothing of exposing its employees' concentration to an incessant stream of noise.",
    "The open-plan office will not disappear soon; the savings are too large and the image of openness too seductive. But companies should at least be candid about why they choose it. If the real reason is cost, they should say so, and weigh that saving against the diminished output of employees who cannot think. They may discover that the cheapest office is not the one that costs least per square meter, but the one in which people can do the work they were hired to do.",
]
q3 = [
    blank(["on the contrary", "not coincidentally", "by no means", "in vain"], 2,
          "社員向け・経営者向けの表向きの利点を挙げたあと、「それに、たまたまではなく、個室よりずっと安い」と付け加え、次の文で『本当の理由はこの最後の利点だ』と述べる。not coincidentally（偶然ではなく）が流れに合う。on the contrary（それどころか）は前の内容の否定、by no means（決して〜ない）では『安くない』になり、in vain（無駄に）は意味が通らない。"),
    blank(["effortless", "compulsory", "exceptional", "inevitable"], 3,
          "中断が絶え間なく起きる環境では、深い集中は『いつものこと（routine）』ではなく『例外的なこと』になる。rather than routine との対比から exceptional。effortless（楽な）・inevitable（避けられない）は逆、compulsory（義務の）は意味が合わない。", category="vocab"),
    blank(["Because", "Although", "Unless", "So that"], 2,
          "階層の『象徴』は取り除くが、階層の『中身』はそのまま残す、という譲歩の関係なので Although。Because では「象徴を除くから中身が残る」という因果になり、Unless・So that は意味が通らない。"),
    uline(23, [
        "Removing walls did not make people talk more, because physical barriers had not been the real obstacle to conversation.",
        "People in enclosed offices had talked to each other far more often than they were willing to admit.",
        "Companies removed walls because their employees preferred to work alone in silence.",
        "Glass meeting rooms have made communication between departments easier than before.",
    ], 1, "壁をなくしても会話は増えず、むしろ減った。人を隔てていたのは壁ではなかった、という意味なので {c1}。{c2} の『認めたがらない』は本文にない。{c3} は壁をなくした理由として述べられておらず、{c4} は本文にない。",
          "What does the author mean by underlined (23)?"),
    uline(24, [
        "employees spend most of their time at the office talking instead of working",
        "employees complete demanding tasks outside normal hours or away from the office",
        "managers now require employees to work longer hours than they did in the past",
        "employees prefer to work in cafés because the coffee is better than at the office",
    ], 2, "直前の「難しい仕事を片づけたい日は、早く来る・遅く残る・在宅で働く」の言い換え。オフィスが想定していない時間と場所で本当の仕事をしている、ということなので {c2}。{c1} は言い過ぎ、{c3} は本文にない（社員が自分でそうしている）、{c4} は本文にない。",
          "Underlined (24) suggests that ___."),
    uline(25, [
        "Employees should pay for the use of quiet rooms out of their own salaries.",
        "Attention can be measured as precisely as the cost of office space.",
        "Such designs recognize that the ability to concentrate is valuable enough to justify extra cost.",
        "Expensive equipment deserves more protection than employees' concentration.",
    ], 3, "割高でも集中を守る設計にするのは、『注意力はお金をかける価値のある資源だ』と扱っているから。{c3} が一致。{c1} は本文にない。{c2} は測定の話で本文にない。{c4} は直後の文が批判している考え方で、筆者の主張とは逆。",
          "Which one of the following best explains underlined (25)?"),
    detail("According to the author, what is the real reason why open-plan offices have become so common?", [
        "They encourage spontaneous conversations that produce new ideas.",
        "They remove the visible symbols of hierarchy within companies.",
        "They cost companies much less than private offices do.",
        "Employees prefer them to enclosed offices once they have tried them.",
    ], 3, "{p:explains its popularity far better}末で「最後の利点（安さ）のほうが前の二つよりずっとよく人気を説明する」と述べ、{p:If the real reason is cost}でも If the real reason is cost と繰り返している。{c3} が一致。{c1}・{c2} は筆者が疑っている表向きの理由。{c4} は本文にない。"),
    detail("How does the author respond to the argument that open offices make workplaces more equal?", [
        "The author dismisses it entirely as a story invented by managers.",
        "The author admits there is something in it but argues that being visible affects junior and senior staff differently.",
        "The author agrees that open offices have removed hierarchy from the workplace.",
        "The author argues that equality matters less to employees than salary does.",
    ], 2, "There is something to this argument. と一部認めたうえで、常に見られることは、個室を予約できる上級幹部と、できない若手とで経験がまったく違うと述べる。{c2} が一致。{c1} は極端。{c3} は「中身はそのまま残す」と矛盾。{c4} は本文にない。"),
    detail("Which one of the following does the author NOT suggest?", [
        "Some teams benefit from working closely together.",
        "Companies can protect certain hours of the day from interruptions.",
        "Every company should return to giving employees private offices.",
        "An interruption can affect concentration for longer than the interruption itself lasts.",
    ], 3, "{p:every company should return to private offices}冒頭 None of this means that every company should return to private offices. と明言しているので {c3} は筆者の主張ではない。{c1} は{p:A small team racing to meet}、{c2} は{p:protect certain hours of the day}、{c4} は{p:a cost that outlasts the distraction itself}の内容。"),
    title([
        "A Short History of Office Architecture",
        "How Open Offices Encourage Collaboration",
        "Why Every Employee Should Work from Home",
        "The Open Office: A Saving That Costs More Than It Seems",
    ], 4, "オープンオフィスの本当の理由は安さで、協働・平等という表向きの利点は疑わしく、集中が損なわれる見えない損失がある、という主張。{c4} が全体を表す。{c1} は歴史の話ではなく、{c2} は筆者が否定する考え方、{c3} は筆者の主張ではない（在宅は社員の対処の一例）。"),
]
sections.append(long_section("III", 20, 29, p3, ["cubicle （仕切られた）小部屋", "surveillance 監視"], q3))

# ───────────────────────── IV 文法・語法 ─────────────────────────
sections.append(grammar_section([
    grammar("She spoke in a low voice _____ the children should wake up.", ["lest", "unless", "in case of", "so as"], 1,
            "lest S (should) 原形「Sが〜しないように」。子どもが目を覚まさないように小声で話した。unless（〜しない限り）は意味が逆、in case of は名詞が続き、so as は to 不定詞が続くので節をとれない。"),
    grammar("He sat on the bench with his arms _____, watching the boats in the harbor.", ["folding", "folded", "to fold", "fold"], 2,
            "付帯状況の with O + 分詞。腕は『組まれた』状態なので過去分詞 folded（with his arms folded「腕を組んで」）。folding では腕が何かを組むことになる。"),
    grammar("If the factory _____ to close, hundreds of local jobs would be lost.", ["is", "has been", "were", "would be"], 3,
            "If S were to do ~, S would ...「仮に〜するとしたら」（実現の可能性が低い未来の仮定）。主節が would be lost なので、if 節は仮定法の were to。is・has been では主節の would と合わず、if 節に would be は使わない。"),
    grammar("It was very _____ of you to remember my birthday.", ["considerable", "considering", "consideration", "considerate"], 4,
            "It is + 人の性質を表す形容詞 + of 人 + to do。considerate「思いやりのある」。considerable は「かなりの」（量・程度）で人の性質を表さない。considering は前置詞・分詞、consideration は名詞。"),
    grammar("_____ your advice, I would have made a serious mistake.", ["But for", "Except", "In spite of", "Unless"], 1,
            "But for ~「〜がなかったら」（= If it had not been for ~）。主節が would have made（仮定法過去完了）。Except（〜を除いて）・In spite of（〜にもかかわらず）は仮定の意味にならず、Unless は節が続く。"),
    grammar("So complex _____ that even the experts could not agree on what it meant.", ["the report was", "was the report", "the report is", "is the report"], 2,
            "So + 形容詞 + V + S + that ...「とても〜なので…」。So complex が文頭に出ると倒置して was the report。that 節が過去（could not）なので was。"),
    grammar("He is the last person _____ such a careless mistake.", ["making", "made", "to make", "to be made"], 3,
            "the last + 名詞 + to do「最も〜しそうにない…」。彼はそんな不注意な間違いを最もしそうにない人だ。to be made では人が『作られる』ことになる。"),
]))

# ───────────────────────── V 中文空所補充（クラウドファンディング） ─────────────────────────
sections.append(cloze_section([
    "Crowdfunding platforms allow anyone with an idea to ask the public for money. A designer who has invented a new kind of backpack, for example, can post a video describing the product and invite strangers to {{b:37}} money in advance in exchange for an early copy. If enough people contribute, the project goes ahead; if not, the money is returned. Supporters of this model argue that it gives inventors access to capital that banks and investors would never provide.",
    "Yet the arrangement places most of the risk on the people least able to {{b:38}} it. Backers are not investors: they receive no share of the profits if the product succeeds, and they have little legal protection if it fails. Studies of completed campaigns have found that many projects deliver their rewards late, and that some never deliver at all. Because platforms usually take a percentage of the money raised regardless of the outcome, they have limited {{b:39}} to examine projects carefully before they are launched.",
    "Crowdfunding also changes the relationship between maker and customer. Backers often feel a personal {{b:40}} to the projects they support, offering suggestions, spreading the word, and forgiving delays that they would never accept from an ordinary shop. This loyalty is valuable, but it can also be exploited. Creators who {{b:41}} the difficulty of manufacturing may continue to collect money long after it has become clear that the promised product cannot be made at the promised price.",
    "None of this makes crowdfunding {{b:42}}. For small creative projects, such as an album or a short film, the model works well, and the risks are modest. But backers of more ambitious products would do well to remember that they are not shopping. They are handing over money in advance, with no guarantee of a return, to strangers, on the strength of a video.",
], [
    cloze(["plead", "pledge", "pluck", "please"], 2,
          "pledge money「お金（の拠出）を約束する」。完成前に、早期の製品と引き換えにお金を出すと約束してもらう。plead（嘆願する）・pluck（摘む）・please（喜ばせる）は money を目的語にとって意味が通らない。"),
    cloze(["access", "assert", "assess", "assign"], 3,
          "assess the risk「リスクを評価する」。リスクの大半を、それを最も評価しにくい人々（出資者）に負わせている。access（利用する）・assert（主張する）・assign（割り当てる）は形が似ているだけで文脈に合わない。"),
    cloze(["incident", "instinct", "insistence", "incentive"], 4,
          "have limited incentive to do「〜する動機がほとんどない」。結果に関係なく手数料が入るので、事前にしっかり審査する動機が弱い。incident（出来事）・instinct（本能）・insistence（主張）は意味が合わない。"),
    cloze(["attachment", "attainment", "appointment", "assortment"], 1,
          "feel an attachment to ~「〜に愛着を感じる」。提案や口コミ、遅れへの寛容がその表れ。attainment（達成）・appointment（約束・任命）・assortment（詰め合わせ）は前置詞 to とも意味とも合わない。"),
    cloze(["undertake", "undermine", "underestimate", "underline"], 3,
          "underestimate the difficulty「困難さを過小評価する」。製造の難しさを甘く見た作り手が、約束の価格で作れないと分かった後もお金を集め続ける。undertake（引き受ける）・undermine（損なう）・underline（強調する）は the difficulty と組み合わせて文脈に合わない。"),
    cloze(["worthwhile", "worthless", "priceless", "invaluable"], 2,
          "None of this makes crowdfunding worthless.「だからといって無価値になるわけではない」。直後に「小さな創作プロジェクトではうまく機能する」と続く。worthwhile・invaluable（非常に価値がある）・priceless では『価値がないわけではない』の否定にならず、{p:Creators who}の批判ともつながらない。"),
]))

# ───────────────────────── VI 短文の内容推測 ─────────────────────────
sections.append(short_section([
    ("Countries differ widely in the proportion of citizens registered as organ donors, and the differences are difficult to explain by culture or religion alone. In several European countries where citizens are automatically counted as donors unless they choose to opt out, registration rates are very high, often above ninety percent. In neighboring countries with similar populations, where citizens must take action to sign up, the rates are far lower. Surveys suggest that people in the two groups of countries hold similar views about organ donation. What differs is mainly the option that applies to those who never make a decision at all.",
     ["Citizens of countries with high registration rates are more generous than their neighbors.",
      "The way a choice is set up can strongly affect what people end up doing.",
      "Most people in Europe are opposed to organ donation for religious reasons.",
      "Requiring people to sign up actively is the most effective way to increase donations."],
     2, "考え方は似ているのに、何もしない人がどちらに数えられるか（初期設定）で登録率が大きく違う。選択の仕組み方が人の行動を大きく左右すると推測できる {c2}。{c1} は「意見は似ている」と矛盾。{c3} は本文にない。{c4} は自分で登録する方式の国のほうが率が低いので逆。"),
    ("In 1950, a New York businessman founded a company that allowed members to eat at participating restaurants without paying cash. Instead, members signed for their meals, and the company paid the restaurants and sent members a single bill at the end of each month, which had to be paid in full. The early cards were made of cardboard and were accepted by only a small number of restaurants in the city. Restaurants paid the company a percentage of each bill, accepting the charge because members tended to spend more freely when they did not have to hand over money at the table.",
     ["Members of the early program could repay their bills over several years.",
      "The cards were accepted by most restaurants in New York from the start.",
      "Restaurants were willing to pay a fee because the system encouraged customers to spend more.",
      "The company earned its income mainly by charging interest to its members."],
     3, "店が手数料を払ったのは、会員がその場で現金を渡さないとより気前よく使う傾向があったから。{c3} と一致。{c1} は「毎月全額を支払う」と矛盾。{c2} は「ごく少数の店」と矛盾。{c4} は収入源として店の手数料が書かれており、利息の話はない。"),
    ("Online reviews are often treated as a simple measure of quality, but the way they are collected distorts the picture. People who are extremely pleased or extremely angry are far more likely to write a review than those whose experience was merely adequate, so the average rating reflects the most emotional customers rather than the typical one. Platforms add to the problem by displaying products with many reviews more prominently, which makes popular products more popular regardless of their merits. A shopper who wants a reliable judgment would do better to read the content of a few moderate reviews than to trust a star rating.",
     ["Star ratings are a dependable guide to the typical customer's experience.",
      "Products with the most reviews are usually the best products available.",
      "Platforms should stop displaying reviews altogether.",
      "Moderate reviews may tell shoppers more than the average rating does."],
     4, "評価の平均は最も感情的な客を反映し、プラットフォームは人気をさらに強める。だから星の数より、中程度のレビューの中身を読むほうがよいと述べる。{c4} に同意するはず。{c1}・{c2} は筆者が否定する見方、{c3} は本文にない（言い過ぎ）。"),
    ("Self-service checkouts were introduced in supermarkets with the promise of shorter lines and lower costs. In practice, they have shifted work from paid staff to customers, who now scan, bag, and solve problems with the machines themselves. Stores have also found that errors and theft are more common at these checkouts, and many now employ attendants to watch over them, which reduces the expected savings. Some customers like the speed and privacy; others resent doing unpaid labor for a company that once did it for them. The machines are neither the triumph nor the disaster they are sometimes said to be; they are a trade-off that stores should evaluate honestly.",
     ["Self-service checkouts are a trade-off whose costs and benefits should be judged honestly.",
      "Self-service checkouts have failed and should be removed from supermarkets.",
      "Customers universally prefer self-service checkouts to staffed ones.",
      "Self-service checkouts have eliminated the need for supermarket staff."],
     1, "最後の文で「大成功でも大失敗でもなく、正直に評価すべき trade-off（得失の交換）だ」とまとめている。{c1} が主張。{c2} は disaster と言い過ぎ、{c3} は好き嫌いが分かれると矛盾、{c4} は監視の係員を雇っていると矛盾。"),
]))

# ───────────────────────── VII 記述：動詞の語形変化 ─────────────────────────
VII_FORMS = {
    "bear": ["bear", "bears", "bore", "borne", "born", "bearing"],
    "forbid": ["forbid", "forbids", "forbade", "forbad", "forbidden", "forbidding"],
    "lend": ["lend", "lends", "lent", "lending"],
    "shrink": ["shrink", "shrinks", "shrank", "shrunk", "shrunken", "shrinking"],
    "thrive": ["thrive", "thrives", "thrived", "throve", "thriven", "thriving"],
    "undo": ["undo", "undoes", "undid", "undone", "undoing"],
}
sections.append(verb_section([
    "Before the middle of the nineteenth century, shopping in most cities was a tense affair. Prices were rarely displayed, customers were expected to bargain, and many shopkeepers {{w:a}} visitors to handle goods that they had not yet agreed to buy. The department stores that appeared in Paris, London, and New York changed these habits. Prices were fixed and marked on every item, customers could wander through the building without any obligation to purchase, and unwanted goods could be returned.",
    "The new stores {{w:b}} because they turned shopping into a form of entertainment, with reading rooms, restaurants, and seasonal displays. Some even {{w:c}} money to regular customers, allowing them to pay for expensive goods over several months. The cost of maintaining enormous buildings and large staffs was {{w:d}} by the profits from selling in great volume. In the twentieth century, as shoppers moved to the suburbs and later online, many of the great stores {{w:e}} in size or closed altogether. Yet much of what they started has never been {{w:f}}: we still expect prices to be marked, and we still assume we may look without buying.",
], list(VII_FORMS), VII_FORMS, [
    write("a", ["forbade", "forbad"], "forbid O to do「Oが〜するのを禁じる」の過去形。forbid – forbade – forbidden。前後の文（were rarely displayed / were expected）と同じ過去の習慣。"),
    write("b", ["thrived", "throve"], "百貨店が娯楽の場に変えたので『繁盛した』。自動詞 thrive の過去形 thrived（throve も可）。"),
    write("c", ["lent"], "lend money to ~「〜に金を貸す」の過去形 lent。lend – lent – lent。分割払いを認めた、という内容と一致。"),
    write("d", ["borne"], "was + 過去分詞（受動態）。bear the cost「費用を負担する」の過去分詞 borne。born は「生まれる」の意味でだけ使うので不可。"),
    write("e", ["shrank", "shrunk"], "郊外化・ネット化で大きな店が『縮小した』。shrink – shrank – shrunk。過去形 shrank（shrunk も過去形として使われることがあるので可）。"),
    write("f", ["undone"], "has never been + 過去分詞（現在完了の受動態）。undo「元に戻す・取り消す」– undid – undone。百貨店が始めた習慣は一度も覆されていない。"),
]))

# ───────────────────────── VIII 記述：名詞形 ─────────────────────────
VIII_FORMS = {
    "deceive": ["deception", "deceptions", "deceit"],
    "intend": ["intention", "intentions", "intent"],
    "persuade": ["persuasion"],
    "pursue": ["pursuit", "pursuits"],
    "resist": ["resistance"],
}
sections.append(noun_section([
    "Advertising has always involved a degree of {{w:a}}: its purpose is not merely to inform customers but to change their minds. Most people accept this, and few would regard a cheerful slogan or an attractive photograph as an act of {{w:b}}. We know that the advertiser wants to sell us something, and we discount the message accordingly, much as we would discount the praise of a salesperson.",
    "Problems arise, however, when the commercial {{w:c}} behind a message is hidden. Posts by online influencers, for example, may look like personal recommendations even when a company has paid for them, and followers who trust the person may not realize that they are reading an advertisement. Regulators in many countries now require such posts to be clearly labeled. The rules have met {{w:d}} from some creators, who argue that labeling every post interferes with the {{w:e}} of a legitimate livelihood. Yet the requirement asks very little: it does not forbid paid posts, but simply asks that readers be told what they are reading.",
], list(VIII_FORMS), VIII_FORMS, [
    write("a", ["persuasion"], "a degree of + 名詞。persuade → persuasion「説得」。情報を伝えるだけでなく考えを変えさせることが目的、というコロン以下の説明と一致。", category="noun-form"),
    write("b", ["deception", "deceit"], "an act of + 名詞。deceive → deception「欺くこと」（deceit も可）。明るい宣伝文句を『欺く行為』とは思わない。", category="noun-form"),
    write("c", ["intention", "intent"], "the commercial + 名詞 + behind a message。intend → intention「意図」（intent も可）。広告であるという商業的な意図が隠されると問題になる。", category="noun-form"),
    write("d", ["resistance"], "meet resistance from ~「〜からの抵抗に遭う」。resist → resistance。", category="noun-form"),
    write("e", ["pursuit"], "the + 名詞 + of a livelihood。pursue → pursuit「追求・従事」。正当な生計の手段を追うことの妨げになる、という作り手の言い分。", category="noun-form"),
], example="例： refuse → refusal"))

finalize(sections, "keio-shogaku-eigo-03", "第3回", seed=2031)
