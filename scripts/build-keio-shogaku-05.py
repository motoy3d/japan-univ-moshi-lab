# 慶應商学部 英語 第5回 予想模試の原稿 → content/exams/keio-shogaku-eigo-05.json を生成する。
# 本文・設問はすべてオリジナル。手順は docs/authoring/README.md、形式は content/profiles/keio-shogaku-eigo.json。
#   python3 scripts/build-keio-shogaku-05.py
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from authoring.keio_shogaku_eigo import *  # noqa: E402,F403

sections = []

# ───────────────────────── I 長文・学術（産業が集まる理由） ─────────────────────────
p1 = [
    "Economic activity is distributed across space with conspicuous unevenness. Financial services cluster in a handful of global cities, film production in a few districts of Los Angeles and Mumbai, and the design of semiconductors in a narrow corridor south of San Francisco. Such concentration is puzzling at first sight, since the costs of operating in crowded places are considerable: land is expensive, wages are high, and congestion imposes delays on every journey. {{b:1}} these disadvantages, firms persistently choose to locate near one another, and economists have devoted considerable effort to explaining why.",
    "The classic answer was formulated by Alfred Marshall in his Principles of Economics, first published in 1890. Marshall identified three advantages that firms in the same industry derive from proximity. First, a concentration of firms creates a pooled market for workers with specialized skills: employers can readily find the labor they need, and workers can move between employers without relocating. Second, clustered firms sustain a dense network of specialized suppliers, which no single firm could support on its own. Third, and most elusively, knowledge circulates more readily among neighbors. In Marshall's memorable phrase, the mysteries of a trade \"become no mysteries; but are {{u:5|as it were in the air}}.\"",
    "Of these three mechanisms, the third has attracted the most scholarly attention and proved the most difficult to measure. Ideas leave few traces when they pass from one mind to another, and economists have been obliged to rely on indirect evidence. One ingenious approach examines patent citations: when inventors cite earlier patents, the citations are disproportionately likely to refer to patents originating nearby, even after accounting for the pre-existing concentration of related research. {{b:2}}, such findings suggest that knowledge, despite the apparent ease with which it can now be transmitted, remains stubbornly local.",
    "The first two mechanisms, by contrast, lend themselves more readily to measurement. Studies of labor markets have found that workers in dense clusters change employers more frequently and are less likely to endure prolonged unemployment after a plant closes, precisely because alternative employers are close at hand. Research on manufacturing districts has likewise documented how specialized suppliers, from precision toolmakers to testing laboratories, congregate wherever their customers are numerous enough to sustain them. Such suppliers in turn lower the cost of establishing a new enterprise, since an entrepreneur can purchase services that would otherwise have to be provided internally. The advantages of proximity, in other words, reinforce one another, and their combined effect may considerably exceed the sum of its parts.",
    "Agglomeration, however, is not simply a matter of costs and benefits that individual firms weigh in isolation. Because each firm's decision to locate in a cluster renders the cluster more attractive to others, the process is self-reinforcing, and minor historical accidents can have large and enduring consequences. A region that happens to acquire an early lead in an industry may attract further firms, workers, and suppliers, {{u:6|until its advantage owes more to its own size than to any natural endowment}}. Conversely, a region with excellent fundamentals may never develop a cluster if it fails to attract the first few firms.",
    "This logic has encouraged governments to attempt to create clusters by design, offering subsidies, constructing research parks, and courting prominent firms in the hope of setting the self-reinforcing process in motion. The record of such efforts is decidedly mixed. {{b:3}} some planned clusters have flourished, many have produced little more than expensive buildings occupied by firms that would have prospered elsewhere, or that departed as soon as the subsidies expired. Economists who study these programs caution that the conditions for successful agglomeration, including an ample supply of skilled workers and a culture of exchange among firms, are difficult to manufacture from above.",
    "The rise of remote work has led some observers to predict that agglomeration will weaken, since workers who can collaborate through screens no longer need to live near their employers. The evidence so far is ambiguous. Some activities, such as the routine processing of information, have indeed dispersed, but the most innovative industries have continued to concentrate, and the premium that employers pay for workers in leading cities has not disappeared. {{b:4}} communication has become cheaper, the value of informal, unplanned interaction may actually have increased, because it is the one form of exchange that technology has not succeeded in replicating.",
    "Agglomeration also entails costs that markets do not fully reflect. As clusters grow, housing becomes unaffordable for many residents, commuting times lengthen, and the disparity between prosperous regions and the rest of a country widens. {{u:7|The forces that make clusters productive also make them exclusive}}. Policies that neglect either side of this equation are likely to disappoint: restricting the growth of successful cities may sacrifice productivity, while permitting growth without investment in housing and transport may merely transfer its benefits to those who already own property.",
]
q1 = [
    blank(["Owing to", "Notwithstanding", "Apart from", "In addition to"], 2,
          "notwithstanding ~「〜にもかかわらず」。地価・賃金・渋滞という不利があるにもかかわらず、企業は互いの近くに立地する。Owing to（〜のために）は因果が逆、Apart from（〜は別として）・In addition to（〜に加えて）では「不利にもかかわらず集まる」という逆接にならない。", category="vocab"),
    blank(["By contrast", "Taken together", "Otherwise", "Instead"], 2,
          "特許の引用が近くの特許に偏るという証拠を『まとめると』、知識は今もかたくなに地域にとどまる。Taken together。By contrast（対照的に）・Otherwise（さもなければ）・Instead（その代わりに）は前文との関係が合わない。"),
    blank(["Although", "Because", "Unless", "Lest"], 1,
          "「うまくいった計画的な集積もある『が』、多くは高価な建物にすぎなかった」という譲歩。Although。Because（〜なので）は因果が成り立たず、Unless（〜しない限り）・Lest（〜しないように）は意味が通らない。"),
    blank(["Unless", "Lest", "Even as", "So that"], 3,
          "even as ~「〜しているまさにその時に・〜する一方で」。通信が安くなる一方で、非公式な偶然のやり取りの価値はむしろ高まったかもしれない。Unless・Lest・So that はいずれも主節との意味関係が成り立たない。", category="vocab"),
    uline(5, [
        "the knowledge of an industry spreads easily among people who work close together",
        "factories in crowded industrial districts pollute the air that workers breathe",
        "the secrets of a trade are best protected by hiding them in plain sight",
        "new ideas are often lost because nobody ever writes them down",
    ], 1, "直前の「知識は近所の者どうしでより容易に広まる」の言い換え。業界の秘訣はもはや秘訣ではなく、いわば空気の中にある＝近くにいれば自然に身につく、ということなので {c1}。{c2} は文字どおりの空気の話にすり替えている。{c3} は秘密を守る話で逆。{c4} は本文にない。",
          "What does Marshall mean by underlined (5)?"),
    uline(6, [
        "regions with natural resources will always attract the most industries",
        "a region that gained an early lead may in time succeed mainly because so many firms are already there",
        "a cluster that grows too large will eventually drive its firms away",
        "early leaders usually lose their position to regions with better fundamentals",
    ], 2, "最初に一歩先んじた地域にさらに企業や働き手が集まり、ついには優位が自然の条件よりも『その規模そのもの』から来るようになる。自己強化の過程の説明なので {c2}。{c1} は自然の条件より規模、という本文と逆。{c3} は本文にない。{c4} は「条件の良い地域でも集積が起きないことがある」と逆。",
          "Underlined (6) suggests that ___."),
    uline(7, [
        "The growth that makes clusters successful also raises costs, such as housing, that keep many people out.",
        "Successful clusters deliberately refuse to admit new firms.",
        "Clusters are productive only because they exclude workers from other countries.",
        "Governments make clusters exclusive by giving subsidies only to large firms.",
    ], 1, "集積が大きくなると住宅が手の届かない値段になり、通勤が長くなり、地域間の格差が広がる。生産性を高める力が、同時に人を締め出す。{c1} が一致。{c2}・{c3}・{c4} は本文にない。",
          "Which one of the following best explains underlined (7)?"),
    detail("According to the passage, which one of the following has been used as evidence that knowledge remains local?", [
        "Inventors tend to cite earlier patents that originated near them.",
        "Most inventors move to large cities after they retire.",
        "People who work remotely produce fewer patents than those who work in offices.",
        "Governments spend more on research in regions where firms are clustered.",
    ], 1, "{p:the citations are disproportionately likely}「発明者が引用する先行特許は、近くで生まれたものに不釣り合いに偏る」と一致する {c1}。{c2}・{c3}・{c4} は本文にない。"),
    detail("Which one of the following is NOT mentioned in the passage as one of the advantages of clustering identified by Marshall?", [
        "A shared pool of workers with specialized skills.",
        "A network of specialized suppliers.",
        "The easier circulation of knowledge.",
        "Lower taxes in industrial districts.",
    ], 4, "{p:Marshall identified three advantages}のマーシャルの三つの利点は、専門技能をもつ働き手の共通の市場、専門の供給業者の網、知識の流通。税の安さは挙がっていないので {c4}。"),
    title([
        "Why Remote Work Will End the Age of Great Cities",
        "The Life and Ideas of Alfred Marshall",
        "Why Firms Cluster Together, and What It Costs",
        "How Governments Successfully Create Industrial Clusters",
    ], 3, "企業が集まる理由（マーシャルの三つの利点、知識の局地性、自己強化）と、その代償（住宅・通勤・格差）を論じている。{c3} が全体を表す。{c1} は「証拠はあいまいで、最も革新的な産業は集まり続けている」と矛盾。{c2} は{p:formulated by Alfred Marshall}の一部。{c4} は「計画的な集積の成績はまちまち」と矛盾。"),
]
sections.append(long_section("I", 1, 10, p1, ["agglomeration 集積", "endowment （生まれつきの）資質、資源", "congestion 混雑"], q1))

# ───────────────────────── II 長文・物語／歴史（冷凍食品） ─────────────────────────
p2 = [
    "In the 1910s, a young American named Clarence Birdseye spent several years in Labrador, on the cold northeastern coast of what is now Canada. Winter temperatures there could fall far below zero, and fresh food was scarce for months at a time. He had gone there to trade in furs, but he paid close attention to the way local people preserved their food through the long winters. When fish were pulled from holes in the ice, they froze almost {{b:11}} in the bitter air, and when they were thawed and cooked months later, they tasted nearly as fresh as on the day they were caught.",
    "The observation mattered because frozen food at the time had a poor reputation. Commercial freezing was slow, and slow freezing allowed large ice crystals to form inside the food, damaging its structure so that it became soft and watery when thawed. Most people regarded frozen meat and fish as distinctly inferior, to be eaten only when nothing better was available. Birdseye realized that the difference lay in speed: {{u:14|food frozen very quickly formed only tiny crystals}}, which did far less damage.",
    "After returning to the United States, Birdseye began experimenting with machines that could reproduce the effect of the Arctic air. His first company failed, but in the mid-1920s he developed a method that {{b:12}} the process. Food was packed into cartons and pressed between metal plates cooled to very low temperatures, the plates drawing heat out of the food far faster than the cold air of an ordinary storehouse could. This froze it rapidly and in convenient flat blocks that could be stacked and shipped efficiently. In 1929 his business was bought by a large food company for a sum that made him wealthy.",
    "Producing frozen food, however, was only half the problem. Shops had no freezers in which to display it, and customers had no reason to trust it. When the new frozen foods were first offered for sale in 1930, in a group of stores in Springfield, Massachusetts, the company had to supply special display cabinets, and it {{b:13}} heavily in advertising to persuade shoppers that frozen peas and fish could be as good as fresh ones. Sales grew slowly at first. Few homes had refrigerators with space for frozen food, and the cabinets in the shops were expensive to buy and to run. {{u:15|The product, in other words, had arrived before the equipment needed to use it}}.",
    "The Second World War changed the situation. Metal was needed for military purposes, which made canned food harder to obtain, while frozen food could be packed in cardboard. Because canned goods were rationed, many households that had never considered frozen vegetables tried them for the first time. At the same time, more households acquired refrigerators with small freezer compartments, and after the war the spread of home freezers and large supermarkets created a mass market. Frozen orange juice concentrate, developed during the 1940s, became one of the great commercial successes of the postwar years, and frozen meals soon followed.",
    "Birdseye himself had long since moved on to other projects. He eventually held around three hundred patents on subjects ranging from light bulbs to harpoons, and he continued to experiment until his death in 1956. Yet he never claimed to have invented freezing, which people in cold climates had practiced for centuries. {{u:16|What he contributed was a way of doing it quickly enough, and cheaply enough, to change what ordinary families ate}}.",
    "Historians of technology sometimes use his story to illustrate a broader point. An invention rarely succeeds on its own; it depends on a whole system of supporting equipment and habits, which may take decades to develop. Frozen food needed not only fast freezing but refrigerated trucks and railway cars, freezer cabinets in shops, freezers in homes, and customers willing to change the way they cooked. The individual who devises the central technique usually receives the credit, but the long and costly work of building the surrounding system is done by many people whose names are soon forgotten.",
    "Today, vegetables destined for the freezer are often frozen within hours of being harvested, and some nutritionists point out that they may retain more of certain vitamins than fresh produce that has spent days in transport and storage. The convenience that Birdseye imagined has also changed the shape of daily life, allowing households to shop less often and to eat foods out of season. The lesson of the Labrador winter, transformed by machinery and marketing, now reaches almost every kitchen in the developed world.",
]
q2 = [
    blank(["reluctantly", "gradually", "instantly", "partially"], 3,
          "厳しい寒気の中で魚は『ほとんど瞬時に』凍り、数か月後でも新鮮な味がした。{p:food frozen very quickly formed only tiny crystals}の「速く凍らせると結晶が小さい」という発見の伏線でもある。gradually（徐々に）は逆、reluctantly（しぶしぶ）は意味が通らず、partially（部分的に）では新鮮さが保たれた理由にならない。", category="vocab"),
    blank(["postponed", "complicated", "transformed", "prohibited"], 3,
          "金属板で急速に凍らせ、扱いやすい平たい塊にする方法が、冷凍の工程を『一変させた』。transformed。postponed（延期した）・prohibited（禁止した）は合わず、complicated（複雑にした）は「すばやく、扱いやすい形に凍らせた」という内容と逆。", category="vocab"),
    blank(["involved", "inserted", "invested", "inspired"], 3,
          "invest heavily in ~「〜に多額の投資をする」。冷凍のエンドウ豆や魚も生と同じくらい良いと買い物客に納得させるため、広告に多額を投じた。involved・inserted・inspired は in advertising と組み合わせて意味が通らない。", category="vocab"),
    uline(14, [
        "quickly frozen food kept its quality better than slowly frozen food",
        "food that formed tiny crystals tasted sweeter than other food",
        "slowly frozen food could be stored for longer than quickly frozen food",
        "ice crystals had to be removed from food before it could be sold",
    ], 1, "ゆっくり凍らせると大きな氷の結晶ができて組織を傷め、解凍すると水っぽくなる。速く凍らせると結晶は小さく、傷みが少ない。速く凍らせた食品のほうが質を保つ理由の説明なので {c1}。{c2}・{c3}・{c4} は本文にない。",
          "Underlined (14) explains why ___."),
    uline(15, [
        "Birdseye's product reached the market before those of his competitors.",
        "Frozen food was ready for sale before shops and homes had the freezers needed to keep it.",
        "Shops received deliveries of frozen food before customers had ordered it.",
        "The advertising campaign began before the product had been completed.",
    ], 2, "直前の「冷凍食品を入れられる冷蔵庫のある家は少なく、店の陳列ケースも高価だった」の言い換え。製品が、それを使うための設備より先に世に出てしまった、ということなので {c2}。{c1}・{c3}・{c4} は本文にない。",
          "What does the author mean by underlined (15)?"),
    uline(16, [
        "Birdseye was the first person to discover that food could be preserved by freezing.",
        "Birdseye's achievement was to make quick freezing practical and affordable on a large scale.",
        "Birdseye turned frozen food into a luxury enjoyed mainly by wealthy families.",
        "Birdseye's main contribution was the design of the home refrigerator.",
    ], 2, "直前で「冷凍を発明したとは言わなかった（寒い地方の人々は何世紀も行ってきた）」と述べ、彼の貢献は『速く、安く』行う方法で、普通の家庭の食卓を変えたこと、と続く。{c2} が一致。{c1} は直前の文と矛盾。{c3} は ordinary families と逆。{c4} は本文にない。",
          "Which one of the following best explains underlined (16)?"),
    detail("According to the passage, why did frozen food have a poor reputation before Birdseye's work?", [
        "Slow freezing damaged its structure, making it soft and watery.",
        "It was too expensive for most families to buy.",
        "It was available only in the far north of Canada.",
        "It was believed to contain harmful chemicals.",
    ], 1, "{p:it became soft and watery when thawed}「商業的な冷凍は遅く、大きな氷の結晶が組織を傷め、解凍すると柔らかく水っぽくなった」と一致する {c1}。{c2}・{c3}・{c4} は本文にない。"),
    detail("Which one of the following is NOT mentioned in the passage as a factor in the growth of frozen food?", [
        "A wartime shortage of metal for cans.",
        "An increase in the number of refrigerators with freezer compartments.",
        "The spread of large supermarkets after the war.",
        "Government payments to companies that produced frozen food.",
    ], 4, "{p:Metal was needed for military purposes}に、戦時の金属不足（缶詰が手に入りにくい）、冷凍室つき冷蔵庫の普及、戦後の家庭用冷凍庫と大型スーパーの広がりが挙がっている。政府からの補助金は述べられていないので {c4}。"),
    detail("Which one of the following is true according to the passage?", [
        "Birdseye first went to Labrador in order to work in the fur trade.",
        "Birdseye's first company was an immediate commercial success.",
        "Frozen food was first offered for sale in shops after the Second World War.",
        "Birdseye spent the rest of his life working only on frozen food.",
    ], 1, "{p:He had gone there to trade in furs} He had gone there to trade in furs と一致する {c1}。{c2} は「最初の会社は失敗した」と矛盾。{c3} は1930年に店で売られ始めたので誤り。{c4} は電球から銛まで多くの特許をもち、他の研究に移ったと矛盾。"),
]
sections.append(long_section("II", 11, 19, p2, ["thaw 解凍する", "harpoon 銛（もり）", "concentrate 濃縮物"], q2))

# ───────────────────────── III 長文・論説（無給インターンシップ） ─────────────────────────
p3 = [
    "Every summer, thousands of young people work for months without pay at companies, political offices, and cultural institutions. The arrangement is usually described as a fair exchange: the intern gains experience and contacts that will help in a future career, and the organization gains an enthusiastic helper at no cost. {{b:20}} the exchange is fair to those who take part, I want to argue that it is deeply unfair to those who cannot.",
    "The problem is obvious once it is stated. Working without pay is possible only for people who can afford it: those whose parents can support them, those who already live in the city where the internship takes place, or those who have savings to spend. Even a modest placement can entail substantial expenditure on accommodation, transport, and suitable clothing. A talented student from a poor family in a distant town may have to {{b:21}} an internship that would have opened doors, simply because she cannot pay rent in an expensive city for three months without earning anything. {{u:23|The opportunity is formally open to everyone, but in practice it is open to those who are already advantaged}}.",
    "This matters because, in many industries, internships have become the principal route into a career. Employers who hire graduates increasingly look for candidates who have already worked in the field, and unpaid positions are often the only way to acquire that experience. In fields such as journalism, publishing, fashion, and politics, which influence public life far beyond their size, the result is a workforce drawn disproportionately from comfortable backgrounds. Such professions then describe and govern a society whose circumstances many of their members have never experienced. {{u:24|The narrowing happens quietly, at the very first step}}, long before anyone is judged on the quality of their work.",
    "Defenders of unpaid internships make several arguments. Small organizations, they say, cannot afford to pay interns, and if they were required to do so, they would simply offer fewer positions. Interns, moreover, often demand more supervision than they repay in useful work, so that the organization is in effect providing a free education. Some also contend that interns enter the arrangement freely, and that prohibiting it would be paternalistic, depriving young people of a choice they are entitled to make. {{b:22}} these points have some force, they do not explain why large and profitable firms, which could easily afford a modest wage, so often choose not to pay one.",
    "Nor is it clear that the work is merely educational. Many interns perform tasks that would otherwise be done by paid employees: answering telephones, managing social media accounts, and gathering information for reports. When an organization depends on a steady supply of unpaid labor in order to function, the claim that it is offering training rather than employment begins to look {{u:25|like a convenient fiction}}. Several countries have laws that limit unpaid work of this kind, but enforcement is often weak, partly because interns are reluctant to complain about the organizations they hope will one day hire them.",
    "There are practical remedies. Organizations that genuinely cannot afford to pay could offer shorter placements, help with travel and housing, or flexible schedules that allow interns to keep a part-time job. Universities could fund placements for students who would otherwise be excluded. Governments could enforce existing laws more strictly and require firms above a certain size to pay at least the minimum wage. None of these measures would eliminate the advantages of wealth, but each would lower the price of entry for those without it.",
    "Some employers have already discovered that paying interns brings benefits of its own. A modest stipend widens the pool of applicants, allowing recruiters to select from candidates whose aptitude might otherwise have gone unnoticed, and it tends to attract interns who are more committed to the work. Paid positions also impose a healthy discipline on the employer: an organization that must budget for its interns is more likely to plan meaningful assignments and to provide genuine supervision, rather than treating them as a reservoir of free labor to be summoned whenever a tedious task arises.",
    "The deeper point is that opportunity is not merely a matter of what is permitted but of what is affordable. A door that anyone may walk through, but that only some can reach, is not really open. If we believe that careers should be determined by talent and effort rather than by family resources, we cannot be indifferent to the first rung of the ladder, where so many careers now begin and where so many others quietly end before they have started.",
]
q3 = [
    blank(["Because", "So that", "Whether or not", "Unless"], 3,
          "whether or not ~「〜であろうとなかろうと」。参加する人にとって公正かどうかは別として、参加できない人にとってはひどく不公正だ、と論点を移している。Because（〜なので）・So that（〜するように）・Unless（〜しない限り）では主節とつながらない。"),
    blank(["declare", "decline", "decorate", "dedicate"], 2,
          "decline an internship「インターンシップを辞退する」。高い都市で3か月無収入では家賃が払えないので、扉を開いてくれたはずの機会を断らざるを得ない。declare（宣言する）・decorate（飾る）・dedicate（捧げる）は意味が通らない。", category="vocab"),
    blank(["Although", "Because", "If only", "So that"], 1,
          "「これらの主張には一理ある『が』、大きくもうかっている企業が払わない理由は説明しない」という譲歩。Although。Because では因果になり、If only（〜でさえあれば）・So that は文が成り立たない。"),
    uline(23, [
        "Although anyone may apply, only those who can afford to work without pay can realistically take part.",
        "Internships are advertised only to students at the most famous universities.",
        "The law requires employers to give priority to applicants from wealthy families.",
        "Employers deliberately reject applicants who come from poor families.",
    ], 1, "形式上は誰にでも開かれているが、実際には無給で働く余裕のある、すでに恵まれた人にしか開かれていない、という意味。{c1} が一致。{c2}・{c3}・{c4} は本文にない（筆者は意図的な排除ではなく、費用の壁を問題にしている）。",
          "What does the author mean by underlined (23)?"),
    uline(24, [
        "the range of people entering certain professions becomes narrower at the stage of unpaid internships",
        "many people quietly leave their jobs at the end of their first year",
        "employers judge applicants mainly on the quality of their earliest work",
        "internships have gradually become shorter in recent years",
    ], 1, "the narrowing は、職業に入る人の幅が狭まること。仕事の質で評価されるずっと前の『最初の一歩』（無給インターン）の段階で、静かに起きている。{c1} が一致。{c2}・{c4} は本文にない。{c3} は long before anyone is judged on the quality of their work と矛盾。",
          "Underlined (24) suggests that ___."),
    uline(25, [
        "describing such positions as training may be a way of avoiding paying for real work",
        "interns often invent stories about the work they have done",
        "organizations should stop training interns altogether",
        "laws on internships are based on false information",
    ], 1, "電話番やSNSの管理など、本来は有給の社員がする仕事を無給の人に頼っているなら、『雇用ではなく研修だ』という主張は都合のよい作り話に見えてくる。実際の労働への支払いを避ける口実だ、ということなので {c1}。{c2}・{c3}・{c4} は本文にない。",
          "In underlined (25), the author suggests that ___."),
    detail("According to the author, why are unpaid internships unfair?", [
        "In practice they are available mainly to people who can afford to work without pay.",
        "Interns are usually given the most difficult and dangerous tasks.",
        "Interns rarely learn any useful skills during their placements.",
        "Employers prefer to hire interns rather than graduates.",
    ], 1, "{p:Working without pay is possible only for people}「無給で働けるのは、それができる余裕のある人だけ」と一致する {c1}。{c2}・{c3}・{c4} は本文にない。"),
    detail("How does the author respond to the argument that small organizations cannot afford to pay interns?", [
        "The author rejects the argument as completely false.",
        "The author partly accepts it but points out that large, profitable firms also choose not to pay.",
        "The author agrees that all internships should therefore remain unpaid.",
        "The author argues that small organizations should not be allowed to exist.",
    ], 2, "these points have some force と一部認めたうえで、「大きくもうかっている企業がなぜ払わないのかは説明しない」と述べる。{c2} が一致。{c1}・{c3}・{c4} は極端か本文にない。"),
    detail("Which one of the following is NOT suggested by the author as a possible remedy?", [
        "Helping interns with the cost of travel and housing.",
        "Universities paying for placements for students who would otherwise be excluded.",
        "Requiring large firms to pay interns at least the minimum wage.",
        "Banning internships of every kind.",
    ], 4, "{p:help with travel and housing}に、旅費・住居の支援、大学による費用の負担、一定規模以上の企業への最低賃金の義務づけが挙がっている。インターンシップの全面禁止は提案していないので {c4}。"),
    title([
        "How to Find the Perfect Internship",
        "Why Small Organizations Should Hire More Interns",
        "The Hidden Price of Unpaid Internships",
        "A Short History of Apprenticeships",
    ], 3, "無給インターンシップは、無給で働ける余裕のある人だけに職業への入り口を開き、職業の担い手を狭める、という主張と、その対策。{c3} が全体を表す。{c1}・{c2}・{c4} は本文の主張ではない。"),
]
sections.append(long_section("III", 20, 29, p3, ["placement （職場での）実習", "rung （はしごの）段"], q3))

# ───────────────────────── IV 文法・語法 ─────────────────────────
sections.append(grammar_section([
    grammar("Some people are very _____ to criticism and take every comment personally.", ["sensible", "sensitive", "sensual", "sensory"], 2,
            "be sensitive to ~「〜に敏感な・傷つきやすい」。sensible は「分別のある」で to criticism と合わない。sensual（官能的な）・sensory（感覚の）も意味が合わない。"),
    grammar("You may borrow my car _____ you return it with a full tank.", ["unless", "provided", "in case of", "as though"], 2,
            "provided (that) ~「〜という条件で」。満タンで返すという条件なら車を貸す。unless（〜しない限り）は条件が逆、in case of は名詞が続き、as though（まるで〜のように）は意味が通らない。"),
    grammar("_____ you study, the more confident you will feel on the day of the exam.", ["Harder", "The hardest", "The harder", "Hardest"], 3,
            "The + 比較級 ~, the + 比較級 ...「〜すればするほど…」。後半が the more confident なので、前半も The harder。"),
    grammar("I took a taxi; _____, I would have missed the last train.", ["therefore", "moreover", "nevertheless", "otherwise"], 4,
            "otherwise「さもなければ（そうしなかったら）」。タクシーに乗らなかったら終電に乗り遅れていただろう。後半が仮定法過去完了 would have missed。therefore・moreover・nevertheless は仮定の意味にならない。"),
    grammar("Prices have _____ sharply since the beginning of the year.", ["raised", "risen", "rose", "arisen"], 2,
            "rise（上がる）– rose – risen。have + 過去分詞なので risen。raised は他動詞 raise（上げる）で目的語が必要、rose は過去形、arise（生じる）は sharply と組み合わず意味が合わない。"),
    grammar("The two winners will each receive a prize in their _____ categories.", ["respectable", "respectful", "respective", "respecting"], 3,
            "respective「それぞれの」。2人の受賞者がそれぞれの部門で賞を受ける。respectable（立派な・まともな）・respectful（敬意を表す）・respecting（〜に関して）は意味が合わない。"),
    grammar("It goes without _____ that safety must always come first.", ["say", "saying", "said", "to say"], 2,
            "It goes without saying that ~「〜は言うまでもない」。前置詞 without の後なので動名詞 saying。"),
]))

# ───────────────────────── V 中文空所補充（古着の転売アプリ） ─────────────────────────
sections.append(cloze_section([
    "Buying second-hand clothes was once associated with necessity rather than choice. Today, resale apps have made it fashionable, and many young shoppers {{b:37}} the habit as a way to save money and to reduce waste. Supporters argue that every garment bought second-hand is one fewer that needs to be manufactured, with all the water, energy, and chemicals that its production {{b:38}}.",
    "The reality is more complicated. Some research suggests that resale can encourage people to buy more new clothes, since they expect to recover part of the price by selling them later. The ability to resell may thus {{b:39}} purchases that would otherwise never have been made, and the total number of garments produced may not fall at all.",
    "There is also the question of quality. Cheap garments made to be worn a few times rarely survive long enough to have a second owner, and the resale market is {{b:40}} by brands whose clothes are built to last. Those who buy the cheapest clothes, in other words, are the least likely to benefit from resale at either end.",
    "Resale platforms, for their part, earn a commission on each sale and therefore benefit from a high volume of transactions, whatever their environmental effect. That does not make them {{b:41}}, but it does mean that their marketing should be read with care. The most sustainable garment, as many environmental groups point out, is still the one that is already in the closet and is worn until it wears out. Resale is a useful {{b:42}} to buying new, but not a substitute for buying less.",
], [
    cloze(["embrace", "emerge", "resent", "escape"], 1,
          "embrace the habit「その習慣を喜んで取り入れる」。古着を買うことがおしゃれになり、節約とごみ削減の手段として受け入れている。emerge（現れる）は自動詞で目的語をとれず、resent（腹を立てる）・escape（逃れる）は「おしゃれになった」「節約の手段として」と合わない。"),
    cloze(["prevents", "requires", "rewards", "resembles"], 2,
          "require「必要とする」。服の生産に必要な水・エネルギー・化学物質。prevents（妨げる）は逆、rewards（報いる）・resembles（似ている）は意味が通らない。"),
    cloze(["prevent", "justify", "delay", "judge"], 2,
          "justify purchases「購入を正当化する」。後で売れるという見込みが、本来はしなかったはずの買い物の言い訳になる。prevent（妨げる）・delay（遅らせる）では「しなかったはずの買い物」が増えることにならず逆。judge（判断する）は意味が通らない。"),
    cloze(["donated", "dominated", "designated", "deprived"], 2,
          "be dominated by ~「〜に支配されている・〜が大半を占める」。転売市場の中心は長持ちする服のブランド。donated（寄付された）・designated（指定された）・deprived（奪われた）は by brands とつながらない。"),
    cloze(["popular", "efficient", "dishonest", "profitable"], 3,
          "That does not make them dishonest.「だからといって不誠実だというわけではない」。取引量が多いほどもうかるという利害を指摘しつつ、不誠実とまでは言わず「ただし宣伝は注意して読むべきだ」と続ける。but 以下の警告と対になるのは dishonest。popular（人気がある）・efficient（効率的な）・profitable（もうかる）は直前の内容とも but 以下とも対にならない。"),
    cloze(["attitude", "alternative", "altitude", "admission"], 2,
          "an alternative to ~「〜に代わる手段」。転売は新品を買うことの代わりとしては役立つが、買う量を減らすことの代わりにはならない。attitude（態度）・altitude（高度）・admission（入場・承認）は to buying new とつながらない。"),
]))

# ───────────────────────── VI 短文の内容推測 ─────────────────────────
sections.append(short_section([
    ("In a classic experiment, researchers gave coffee mugs to half of the students in a class at random. Those who received a mug were then asked how much money they would accept to sell it, while those without one were asked how much they would pay to buy one. Although the two groups had been chosen by chance and the mugs were identical, the owners typically demanded about twice as much as the buyers were willing to pay. Very few mugs changed hands as a result, even though economic theory predicted that roughly half of them would be traded between students who valued them differently.",
     ["Students who received mugs had more money than the other students.",
      "Simply owning an object can make people value it more highly.",
      "People are generally unwilling to buy goods that are offered by their classmates.",
      "The mugs given to the owners were of higher quality than those shown to the buyers."],
     2, "くじで選ばれた同じマグカップなのに、持ち主は買い手の約2倍の値をつけた。持っているというだけで価値を高く感じると推測できるので {c2}。{c1} は本文にない。{c3} は「同級生だから買わない」という理由は述べられていない。{c4} は「マグカップは同一」と矛盾。"),
    ("In 1916, a grocer in Memphis, Tennessee, opened a store that worked differently from any of its competitors. In an ordinary grocery of the time, customers handed a list to a clerk, who collected the goods from shelves behind the counter. In the new store, customers took a basket, walked through the aisles, chose items from open shelves, and paid at the exit. Each item on the shelves had its price clearly marked, so that customers could compare products for themselves before deciding what to buy. The owner argued that the system would reduce labor costs and allow lower prices, and it proved so popular that he patented the layout and soon had imitators across the country.",
     ["Customers in the new store had to wait for clerks to bring their goods.",
      "In ordinary grocery stores of the time, clerks usually collected goods for customers.",
      "The owner of the new store opposed the idea of lower prices.",
      "The new store failed because customers disliked choosing goods themselves."],
     2, "当時の普通の食料品店では、客がリストを渡し、店員がカウンターの奥の棚から品物を集めた。{c2} と一致。{c1} は新しい店のやり方と逆。{c3} は「人件費を減らし値下げできる」と矛盾。{c4} は「とても人気で模倣者が出た」と矛盾。"),
    ("Employers often complain that young workers change jobs too frequently, and they describe this behavior as a lack of loyalty. Yet loyalty is a relationship, not a personal virtue that one side owes the other. Many of the same employers have reduced training, replaced permanent positions with short contracts, and made it clear that jobs will be cut whenever profits fall. Workers who respond by keeping their options open are not being disloyal; they are reading the situation accurately. If companies want employees to stay, they will have to offer the kind of security and development that make staying worthwhile.",
     ["Young workers today lack the personal virtues of earlier generations.",
      "Employers have been entirely loyal to their workers.",
      "Frequent job changes are a reasonable response to the way many employers treat workers.",
      "Short contracts are the best way to keep workers loyal."],
     3, "忠誠は関係であり、訓練を減らし短期契約に切り替え、利益が落ちれば人員を削る雇い主に対して、選択肢を残しておくのは状況を正確に読んだ合理的な対応だ、という主張。{c3} に同意するはず。{c1} は筆者が退ける見方、{c2} は逆、{c4} は本文と逆。"),
    ("When cities propose closing central streets to cars, shopkeepers often protest that they will lose customers. The fear is understandable, since many owners believe that most of their customers arrive by car. Studies in several cities, however, have found that shop owners tend to overestimate how many of their customers drive, and that people who walk or cycle visit more often and spend as much or more over a month. Pedestrian streets do not suit every place, and they work best when public transport is good. But the evidence suggests that cities should not abandon such plans simply because shopkeepers fear the worst.",
     ["Cities should close all streets to cars immediately.",
      "Shopkeepers are always right about where their customers come from.",
      "Fears about lost business should not by themselves stop plans to limit cars in city centers.",
      "Pedestrian streets reduce the number of visits customers make to shops."],
     3, "店主は車で来る客の数を多く見積もりがちで、歩きや自転車の客のほうが頻繁に来て月に同じかそれ以上使う。だから店主の不安だけを理由に計画をやめるべきではない、というのが主な主張。{c3} が一致。{c1} は「どこにでも合うわけではない」と矛盾、{c2} は逆、{c4} は逆。"),
]))

# ───────────────────────── VII 記述：動詞の語形変化 ─────────────────────────
VII_FORMS = {
    "bind": ["bind", "binds", "bound", "binding"],
    "mislead": ["mislead", "misleads", "misled", "misleading"],
    "overcome": ["overcome", "overcomes", "overcame", "overcoming"],
    "shake": ["shake", "shakes", "shook", "shaken", "shaking"],
    "strive": ["strive", "strives", "strove", "striven", "strived", "striving"],
    "withstand": ["withstand", "withstands", "withstood", "withstanding"],
}
sections.append(verb_section([
    "Even before construction of the Brooklyn Bridge began in 1870, many people doubted that a suspension bridge of such length could {{w:a}} the winds and currents of the East River. Its designer, John Roebling, died in 1869 after an accident while surveying the site, and responsibility for the project passed to his son, Washington, who had {{w:b}} for years to master every detail of his father's plans. Washington was soon {{w:c}} by illness after working in the deep chambers dug beneath the riverbed, and for much of the project he directed the work from a window, while his wife, Emily, carried his instructions to the engineers.",
    "The main cables were made of thousands of steel wires {{w:d}} tightly together. A supplier delivered some faulty wire, but the engineers added extra strength to compensate. The bridge opened in 1883. Only a week later, a crowd of holiday visitors, {{w:e}} by a rumor that the bridge was about to collapse, rushed toward the exits, and twelve people died in the crush. Yet the structure itself was sound, and in the many years since then its reputation for strength has never been seriously {{w:f}}.",
], list(VII_FORMS), VII_FORMS, [
    write("a", ["withstand"], "could + 原形。withstand「（風や流れに）耐える」。"),
    write("b", ["striven", "strived"], "had + 過去分詞（過去完了）。strive to do「〜しようと努める」。strive – strove – striven（strived も可）。"),
    write("c", ["overcome"], "was + 過去分詞（受動態）。be overcome by illness「病に打ち負かされる・倒れる」。overcome – overcame – overcome（過去分詞は原形と同じ形）。"),
    write("d", ["bound"], "wires bound tightly together「固く束ねられた針金」。過去分詞の後置修飾。bind – bound – bound。"),
    write("e", ["misled"], "分詞構文（受け身）。misled by a rumor「うわさに惑わされて」。mislead – misled – misled。"),
    write("f", ["shaken"], "has never been + 過去分詞（現在完了の受動態）。強さの評判が揺らいだことはない。shake – shook – shaken。"),
]))

# ───────────────────────── VIII 記述：名詞形 ─────────────────────────
VIII_FORMS = {
    "admit": ["admission", "admissions"],
    "compare": ["comparison", "comparisons"],
    "destroy": ["destruction"],
    "intervene": ["intervention", "interventions"],
    "perceive": ["perception", "perceptions"],
}
sections.append(noun_section([
    "Our {{w:a}} of whether a price is fair depends heavily on what we compare it with. A coat reduced from three hundred dollars to one hundred and fifty feels like a bargain, even if one hundred and fifty dollars is more than the shopper meant to spend, and the {{w:b}} of two similar products side by side can make the cheaper one seem better value than it really is.",
    "Retailers understand these effects well. Some advertise \"original\" prices at which almost nothing was ever sold, so that the discount appears larger than it is. In many countries, this practice has led to {{w:c}} by regulators, who require that the original price must have been charged for a reasonable period. Firms caught breaking the rules seldom make any {{w:d}} of wrongdoing, preferring to pay a fine quietly. Yet the long-term cost may be the {{w:e}} of the very trust on which a discount depends: once customers suspect that every sale is a trick, no reduction will persuade them.",
], list(VIII_FORMS), VIII_FORMS, [
    write("a", ["perception"], "Our + 名詞 + of ~。perceive → perception「受け止め方・認識」。価格が公正かどうかの感じ方は、何と比べるかに左右される。", category="noun-form"),
    write("b", ["comparison"], "the + 名詞 + of two similar products side by side。compare → comparison「比較」。", category="noun-form"),
    write("c", ["intervention", "interventions"], "lead to + 名詞 + by regulators。intervene → intervention「介入」。規制当局が介入し、元の価格に条件をつけた。", category="noun-form"),
    write("d", ["admission", "admissions"], "make an admission of ~「〜を認める」。admit → admission「（罪などを）認めること」。規則違反を見つかっても、非を認めることはめったにない。", category="noun-form"),
    write("e", ["destruction"], "the + 名詞 + of the very trust。destroy → destruction「破壊」。値引きの前提となる信頼そのものが壊れる。", category="noun-form"),
], example="例： argue → argument"))

finalize(sections, "keio-shogaku-eigo-05", "第5回", seed=2037)
