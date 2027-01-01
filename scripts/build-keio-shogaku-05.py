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
        "the know-how of an industry is picked up almost naturally by those who work near one another",
        "the skills of a trade lose their value as soon as they become widely known",
        "the secrets of a trade escape when workers are hired away by distant rivals",
        "the methods of an industry are too vague to be put into words",
    ], 1, "直前の「知識は近所の者どうしのほうがより容易に広まる」の言い換え。業界の秘訣は、いわば空気の中にあり、近くにいれば自然に身につく。{c1} が一致。{c2} は価値が下がる話で、本文にない。{c3} は遠くの競争相手の話で、近さの利点という文脈と逆。{c4} は「空気の中」をつかみどころのなさと取り違えている。",
          "What does Marshall mean by underlined (5)?"),
    uline(6, [
        "natural advantages decide which region takes the lead, and size merely confirms it",
        "an early lead can grow until size matters more than the region's original advantages",
        "a region's early lead disappears once rivals with richer resources begin to grow",
        "a region needs unusual natural resources if its early lead is to last",
    ], 2, "たまたま先んじた地域にさらに企業や働き手が集まり、ついには優位が、もともとの条件よりも規模そのものから来るようになる。{c2} が一致。{c1}・{c4} は自然の条件を決め手としており逆。{c3} は「小さな偶然が大きく長続きする結果を生む」と矛盾。",
          "Underlined (6) suggests that ___."),
    uline(7, [
        "The growth that raises productivity also raises costs and leaves many people unable to benefit.",
        "Productive clusters guard their knowledge so that firms in other regions cannot benefit from it.",
        "Clusters remain productive only as long as the number of firms in them is limited.",
        "Governments that subsidize clusters tend to favor large firms over small ones.",
    ], 1, "集積が大きくなると、住宅が手の届かない値段になり、通勤が長くなり、地域間の格差が広がる。生産性を高める力が、同時に人を締め出す。{c1} が一致。{c2} は exclusive を「知識を独占する」と取り違えている。{c3} は逆で、集まるほど利点は強まる。{c4} は本文にない。",
          "Which one of the following best explains underlined (7)?"),
    detail("According to the passage, how has cheaper communication affected clusters?", [
        "It has removed the extra pay that workers in leading cities once received.",
        "It has spread out some routine work but may have made face-to-face contact more valuable.",
        "It has had a greater effect on the most innovative industries than on routine work.",
        "It has made inventors less likely to cite patents that originated nearby.",
    ], 2, "{p:the routine processing of information}に、定型的な情報処理は分散した一方、通信が安くなるにつれて、非公式で偶然のやり取りの価値はむしろ高まったかもしれないとある。{c2} が一致。{c1} は「上乗せの賃金は消えていない」と矛盾。{c3} は「最も革新的な産業は集まり続けている」と逆。{c4} は、特許の引用は近くに偏るという{p:One ingenious approach examines patent citations}の内容と合わない。"),
    detail("Which one of the following is NOT given in the passage as a benefit of locating in a cluster?", [
        "Employers can easily find workers with the skills they need.",
        "New firms can buy in services instead of providing them for themselves.",
        "Knowledge passes more easily from one firm to another.",
        "Firms can reduce what they spend on land and wages.",
    ], 4, "{p:land is expensive, wages are high}にあるとおり、地価と賃金の高さは集積の不利な点なので {c4}。{c1}・{c3} は{p:Marshall identified three advantages}、{c2} は{p:an entrepreneur can purchase services}にある。"),
    title([
        "The End of Distance: How Remote Work Is Emptying the Cities",
        "Planning for Growth: How Governments Build Successful Clusters",
        "Better Together: Why Firms Cluster, and What It Costs",
        "In the Air: How Patents Spread Knowledge around the World",
    ], 3, "企業が集まる理由（マーシャルの三つの利点、知識の局地性、自己強化）と、その代償（住宅・通勤・格差）を論じている。{c3} が全体を表す。{c1} は「最も革新的な産業は集まり続けている」と矛盾。{c2} は「計画的な集積の成績はまちまち」と矛盾。{c4} は、特許の引用は知識が近くにとどまる証拠なので逆。"),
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
        "fish frozen in the bitter air of Labrador still tasted nearly fresh",
        "fish caught in the winter months tasted better than fish caught in summer",
        "frozen food could be stored for longer than food in cans",
        "commercial freezing cost more than other ways of preserving food",
    ], 1, "速く凍らせると氷の結晶が小さく、食品の組織をあまり傷めない。これが、{p:When fish were pulled from holes in the ice}の「厳しい寒気でほとんど瞬時に凍った魚が、数か月後もとれたてに近い味だった」ことの理由になる。{c1} が一致。{c2} は季節による味の比較、{c3} は缶詰との比較、{c4} は費用の話で、いずれも本文にない。",
          "Underlined (14) explains why ___."),
    uline(15, [
        "Shoppers had to be persuaded by advertising before shops would agree to sell frozen food.",
        "Frozen food went on sale before most shops and homes had anywhere cold enough to keep it.",
        "The machines needed to freeze food quickly were not yet ready when sales began.",
        "Frozen food sold well in shops before families had learned how to cook it.",
    ], 2, "冷凍食品を入れられる冷蔵庫のある家は少なく、店の陳列ケースも高価だった。製品が、使うための設備より先に世に出てしまった。{c2} が一致。{c1} は広告と販売の順序の話で、本文にない。{c3} の急速に凍らせる機械は、すでにできていた。{c4} は「最初は売り上げの伸びが遅かった」と矛盾。",
          "What does the author mean by underlined (15)?"),
    uline(16, [
        "He discovered a natural process that nobody had put to use before.",
        "He made an old practice fast and cheap enough to affect everyday meals.",
        "He taught people in cold climates how to preserve their food more safely.",
        "He persuaded wealthy families that frozen food was as good as fresh food.",
    ], 2, "直前で「冷凍は寒い地方の人々が何世紀も行ってきた」と述べ、彼の貢献は、それを普通の家庭の食卓を変えるほど速く、安く行う方法だったと続く。{c2} が一致。{c1} は「何世紀も行われてきた」と矛盾。{c3} は逆で、彼が現地の人々から学んだ。{c4} は ordinary families（普通の家庭）と合わない。",
          "Which one of the following best explains underlined (16)?"),
    detail("According to the passage, how did the Second World War help frozen food?", [
        "Canned food became scarce, so many people tried frozen food for the first time.",
        "Metal that had been used for cans was used to make freezers for homes.",
        "The army bought large quantities of frozen food to send to soldiers.",
        "Frozen food was rationed, which made shoppers regard it as more valuable.",
    ], 1, "{p:Metal was needed for military purposes}に、金属が軍用に回って缶詰が手に入りにくくなり、それまで冷凍野菜を考えたこともなかった家庭が初めて試したとある。{c1} が一致。{c2} は、金属は軍用に必要だったと述べているだけ。{c3} は本文にない。{c4} は、配給の対象になったのは缶詰なので誤り。"),
    detail("Which one of the following is NOT mentioned in the passage as something that frozen food needed in order to succeed?", [
        "Vehicles that could keep food cold.",
        "Customers prepared to cook in new ways.",
        "A method of freezing food rapidly.",
        "Vegetables specially grown for freezing.",
    ], 4, "{p:refrigerated trucks and railway cars}に、速い冷凍、冷蔵のトラックや貨車、店と家庭の冷凍設備、料理のしかたを変える気のある客が挙がっている。{c4} は、冷凍に回される野菜は収穫後すぐに凍らせると{p:vegetables destined for the freezer}にあるだけで、専用に栽培したとは述べられていない。"),
    detail("Which one of the following is true according to the passage?", [
        "Profits from Birdseye's first company paid for his later experiments.",
        "Frozen food became a mass-market product as soon as it went on sale in Springfield.",
        "Frozen vegetables may keep more of some vitamins than fresh ones that have been stored for days.",
        "Birdseye gave up experimenting after he had sold his business.",
    ], 3, "{p:they may retain more of certain vitamins}に「輸送や保管に何日もかかった生の野菜より、特定のビタミンを多く保っていることがある」とあるので {c3}。{c1} は「最初の会社は失敗した」と矛盾。{c2} は、大衆市場ができたのは戦後なので誤り。{c4} は「亡くなるまで実験を続けた」と矛盾。"),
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
        "Internships are advertised openly, but employers have usually chosen someone in advance.",
        "No rule keeps anyone out, but only those with enough money can in fact take part.",
        "Students from poor families are free to apply, but they seldom have the grades to be chosen.",
        "Many people apply, but only those with experience in the field are accepted.",
    ], 2, "形の上では誰にでも開かれているが、実際には、無給で働く余裕のある人にしか開かれていない。{c2} が一致。{c1} は選考の不正の話、{c3} は成績の話で、どちらも本文にない（例に出てくるのは才能のある学生）。{c4} の経験は、正社員の採用で求められるもの。",
          "What does the author mean by underlined (23)?"),
    uline(24, [
        "certain professions begin to lose people from poorer families before their ability is ever tested",
        "employers quietly lower their standards when too few people apply for a position",
        "interns gradually discover that they have fewer careers to choose from than they had hoped",
        "young employees are judged too early, before they have had time to show what they can do",
    ], 1, "無給のインターンという最初の一歩で、余裕のない家庭の人が、仕事の質を評価されるよりずっと前に抜け落ちる。その結果、働き手の出身が偏る。{c1} が一致。{c2} は基準を下げる話、{c3} は本人の選択肢の話で、本文にない。{c4} は「評価されるよりずっと前に」を「早く評価されすぎる」と取り違えている。",
          "Underlined (24) suggests that ___."),
    uline(25, [
        "interns exaggerate the importance of their tasks in order to be hired later",
        "laws that limit unpaid work are ignored because few people understand them",
        "calling the work training lets organizations avoid admitting that they rely on unpaid labor",
        "organizations offer training only to interns who are likely to become employees",
    ], 3, "無給の働き手が絶えず来ないと回らない組織が「雇用ではなく研修だ」と言うのは、都合のよい作り話に見えてくる。{c3} が一致。{c1} はインターン側の作り話にすり替えている。{c2} は、法律が守られにくい理由はインターンが訴えたがらないことなので誤り。{c4} は本文にない。",
          "In underlined (25), the author suggests that ___."),
    detail("According to the author, why is the problem especially serious in fields such as journalism and politics?", [
        "They employ far more people than most other fields do.",
        "They shape public life, yet many entering them know little of how others live.",
        "They expect interns to spend more on clothing and travel than other fields do.",
        "They give interns tasks that should be done only by experienced staff.",
    ], 2, "{p:influence public life far beyond their size}に、これらの分野は規模をはるかに超えて社会に影響するのに、働き手が余裕のある家庭に偏り、多くが経験したことのない境遇の社会を描き、治めることになるとある。{c2} が一致。{c1} は「規模をはるかに超えて」と合わない。{c3} の費用はインターン全般の話。{c4} は本文にない。"),
    detail("How does the author respond to the argument that small organizations cannot afford to pay interns?", [
        "The author rejects it, because small organizations gain the most from unpaid work.",
        "The author accepts it and suggests that small organizations should offer fewer positions to students.",
        "The author grants it some force but says it does not excuse large firms.",
        "The author doubts it, because paid interns need less supervision than unpaid ones.",
    ], 3, "{p:these points have some force}に「これらの主張にも一理あるが、余裕のある大企業がなぜ払わないことを選ぶのかは説明できない」とある。{c3} が一致。{c1} は一理あると認めているので誤り。{c2} の募集を減らすという話は擁護派の言い分。{c4} は本文にない。"),
    detail("Which one of the following is NOT suggested by the author as a possible remedy?", [
        "Working hours that allow interns to earn money elsewhere.",
        "Stricter enforcement of laws that already exist.",
        "A rule that firms must later hire their interns.",
        "Financial support for students from their universities.",
    ], 3, "{p:There are practical remedies}に、アルバイトを続けられる柔軟な日程、大学による資金の援助、今ある法律の厳しい運用が挙がっている。インターン後の採用の義務づけは述べられていないので {c3}。"),
    title([
        "Learning by Doing: Why Every Student Needs an Internship",
        "A Fair Exchange: What Interns and Employers Gain from Each Other",
        "Open to All? The Hidden Price of Unpaid Internships",
        "Paying the Minimum: How Small Organizations Can Survive",
    ], 3, "無給のインターンは、形の上では開かれていても、余裕のある人しか参加できず、職業への入り口を狭めているという主張。{c3} が全体を表す。{c1} は勧める話で逆。{c2} の「公正な交換」は、筆者が反論している見方。{c4} は擁護派の言い分の一部にすぎない。"),
]
sections.append(long_section("III", 20, 29, p3, ["placement （職場での）実習", "rung （はしごの）段"], q3))

# ───────────────────────── IV 文法・語法 ─────────────────────────
sections.append(grammar_section([
    grammar("Many schools have _____ printed newsletters and now send everything by email.", ["come up with", "done away with", "caught up with", "got along with"], 2,
            "do away with ~「〜を廃止する」。今はすべてメールで送る、という続きと合う。come up with ~「〜を思いつく」、catch up with ~「〜に追いつく」、get along with ~「〜と仲よくやる」では文意が通らない。"),
    grammar("The new law _____ the company of its right to sell the product overseas.", ["deprived", "removed", "forbade", "took"], 1,
            "deprive O of ~「Oから〜を奪う」。remove・take は奪う物のほうを目的語にとり、remove the right from the company のように言う。forbid は forbid O to do の形で使い、of ~ は続かない。"),
    grammar("The police have not _____ the possibility that the fire was started deliberately.", ["carried out", "worked out", "ruled out", "turned out"], 3,
            "rule out ~「（可能性）を排除する」。carry out ~「〜を実行する」、work out ~「〜を解く・考え出す」は possibility を「排除していない」という意味にならない。turn out は「〜だと判明する」で、ここでは目的語をとれない。"),
    grammar("The two winners will each receive a prize in their _____ categories.", ["respectable", "respectful", "respecting", "respective"], 4,
            "respective「それぞれの」。二人の受賞者が、それぞれの部門で賞を受け取る。respectable「立派な」、respectful「敬意を示す」、respecting「〜に関して（前置詞）」は形が似ているだけで意味が合わない。"),
    grammar("_____ any problems arise during the trip, please call this number at once.", ["Were", "Had", "Would", "Should"], 4,
            "Should + S + 原形「万一〜したら」。If any problems should arise の if を省略して倒置した形。Were なら to arise、Had なら arisen が必要。Would は倒置して条件を表せない。"),
    grammar("Attractive _____ the offer was, she decided to turn it down.", ["so", "as", "how", "such"], 2,
            "形容詞 + as + S + V「〜だけれども」。「その申し出は魅力的だったが、断ることにした」。so・how・such はこの語順で譲歩を表せない。"),
    grammar("_____ how little time they had, the students did a remarkable job.", ["Provided", "Giving", "Given", "To give"], 3,
            "given ~「〜を考慮すると」。過去分詞から来た前置詞で、名詞や名詞節が続く。provided は「〜という条件で」で、後ろに文が来る。Giving・To give は「与える」という意味のままで、文意が通らない。"),
]))

# ───────────────────────── V 中文空所補充（古着の転売アプリ） ─────────────────────────
sections.append(cloze_section([
    "Buying second-hand clothes was once associated with necessity rather than choice. Today, resale apps have made it fashionable, and many young shoppers {{b:37}} the habit as a way to save money and to reduce waste. Supporters argue that every garment bought second-hand is one fewer that needs to be manufactured, with all the water, energy, and chemicals that its production {{b:38}}.",
    "The reality is more complicated. Some research suggests that resale can encourage people to buy more new clothes, since they expect to recover part of the price by selling them later. The ability to resell may thus {{b:39}} purchases that would otherwise never have been made, and the total number of garments produced may not fall at all.",
    "There is also the question of quality. Cheap garments made to be worn a few times rarely survive long enough to have a second owner, and the resale market is {{b:40}} by brands whose clothes are built to last. Those who buy the cheapest clothes, in other words, are the least likely to benefit from resale at either end.",
    "Resale platforms, for their part, earn a commission on each sale and therefore benefit from a high volume of transactions, whatever their environmental effect. That does not make them {{b:41}}, but it does mean that their marketing should be read with care. The most sustainable garment, as many environmental groups point out, is still the one that is already in the closet and is worn until it wears out. Resale is a useful {{b:42}} to buying new, but not a substitute for buying less.",
], [
    cloze(["resent", "embrace", "conceal", "abandon"], 2,
          "embrace the habit「その習慣を喜んで取り入れる」。転売アプリのおかげでおしゃれになった、という前文と合う。resent（腹立たしく思う）・conceal（隠す）・abandon（やめる）は、節約とごみを減らす方法として、という続きと逆になる。"),
    cloze(["conserves", "resembles", "requires", "prevents"], 3,
          "all the water, energy, and chemicals that its production requires「その生産に必要な水・エネルギー・化学物質のすべて」。conserves（節約する）・prevents（防ぐ）では、作らないほうがよい理由にならない。resembles（似ている）は意味が通らない。"),
    cloze(["prevent", "postpone", "justify", "replace"], 3,
          "justify purchases「買い物を正当化する」。後で売れると思うことが、そうでなければしなかった買い物の言い訳になり、生産される服の総数は減らないかもしれない。prevent（防ぐ）・postpone（延期する）では生産が減ることになって逆。replace（取って代わる）は「しなかったはずの買い物」を目的語にして意味をなさない。"),
    cloze(["undermined", "abandoned", "dominated", "deprived"], 3,
          "be dominated by ~「〜に占められている」。安い服は二人目の持ち主までもたないので、転売市場は長持ちする服のブランドが中心になる。undermined（弱体化された）・abandoned（見捨てられた）では、長持ちする服を買った人ほど転売で得をするという続きと合わない。deprive は deprive O of ~ の形で使う。"),
    cloze(["dishonest", "transparent", "obsolete", "unpopular"], 1,
          "「だからといって『不誠実』だということにはならないが、宣伝は注意して読むべきだ」。手数料で稼ぐ立場を述べたあとの譲歩。transparent（透明性のある）では but 以下とのつながりが逆になる。obsolete（時代遅れの）・unpopular（人気のない）は、手数料を得ることと関係がない。"),
    cloze(["objection", "alternative", "obstacle", "contribution"], 2,
          "an alternative to ~「〜に代わる手段」。新品を買うことの代わりにはなるが、買う量を減らすことの代用（substitute）にはならない、という対比。objection（反対）・obstacle（障害）は useful や後半の対比と合わず、contribution（貢献）は「新品を買うことへの貢献」となって逆。"),
]))

# ───────────────────────── VI 短文の内容推測 ─────────────────────────
sections.append(short_section([
    ("In a classic experiment, researchers gave coffee mugs to half of the students in a class at random. Those who received a mug were then asked how much money they would accept to sell it, while those without one were asked how much they would pay to buy one. Although the two groups had been chosen by chance and the mugs were identical, the owners typically demanded about twice as much as the buyers were willing to pay. Very few mugs changed hands as a result, even though economic theory predicted that roughly half of them would be traded between students who valued them differently.",
     ["Simply being given an object, it seems, was enough to make people value it more.",
      "The owners, it seems, had wanted the mugs more than the other students from the beginning.",
      "The buyers, it seems, had noticed faults that the owners had failed to mention.",
      "The price of an object, it seems, depends mainly on how many people wish to buy it."],
     1, "二つの組は偶然で分けられ、マグカップも同じなのに、持ち主は買い手の約2倍の値段を求めた。違いは「持っているかどうか」だけなので、結びの文は {c1}。{c2} は「偶然で選ばれた」、{c3} は「同じマグカップだった」と矛盾。{c4} は買いたい人の数の話で、実験の結果から言えることではない。",
     "Which one of the following sentences would be the most suitable ending for this passage?"),
    ("In 1916, a grocer in Memphis, Tennessee, opened a store that worked differently from any of its competitors. In an ordinary grocery of the time, customers handed a list to a clerk, who collected the goods from shelves behind the counter. In the new store, customers took a basket, walked through the aisles, chose items from open shelves, and paid at the exit. Each item on the shelves had its price clearly marked, so that customers could compare products for themselves before deciding what to buy. The owner argued that the system would reduce labor costs and allow lower prices, and it proved so popular that he patented the layout and soon had imitators across the country.",
     ["Customers in the new store handed a list to a clerk at the exit.",
      "In ordinary grocery stores of the time, clerks usually collected goods for customers.",
      "The owner expected to need more clerks under the new system.",
      "The patent kept other stores from adopting a similar layout."],
     2, "当時の普通の食料品店では、客が店員に一覧を渡し、店員が棚から品物を集めた。{c2} が一致。{c1} は、新しい店では客が自分で品物を選んで出口で払ったので誤り。{c3} は「人件費を減らせる」という主張と逆。{c4} は「まもなく全国にまねをする店が現れた」と矛盾。"),
    ("Employers often complain that young workers change jobs too frequently, and they describe this behavior as a lack of loyalty. Yet loyalty is a relationship, not a personal virtue that one side owes the other. Many of the same employers have reduced training, replaced permanent positions with short contracts, and made it clear that jobs will be cut whenever profits fall. Workers who respond by keeping their options open are not being disloyal; they are reading the situation accurately. If companies want employees to stay, they will have to offer the kind of security and development that make staying worthwhile.",
     ["Loyalty is a personal quality that young workers have yet to learn.",
      "Workers who change jobs often are less skilled than those who stay.",
      "Short contracts give workers a good reason to stay with one company.",
      "Frequent job changes are a reasonable response to the way many employers treat workers."],
     4, "多くの雇い主が研修を減らし、正社員を短期契約に替え、利益が落ちれば人を切ると示してきた。選択肢を残しておく働き手は「状況を正確に読んでいる」だけ、という主張なので {c4}。{c1} は「忠誠は関係であって、個人の美徳ではない」と矛盾。{c2} は本文にない。{c3} は逆で、短期契約は忠誠を失わせる側の例。"),
    ("When cities propose closing central streets to cars, shopkeepers often protest that they will lose customers. The fear is understandable, since many owners believe that most of their customers arrive by car. Studies in several cities, however, have found that shop owners tend to overestimate how many of their customers drive, and that people who walk or cycle visit more often and spend as much or more over a month. Pedestrian streets do not suit every place, and they work best when public transport is good. But the evidence suggests that cities should not abandon such plans simply because shopkeepers fear the worst.",
     ["Shopkeepers should have the final say on whether central streets are closed to cars.",
      "Fears about lost business should not by themselves stop plans to limit cars in city centers.",
      "Closing streets to cars brings more customers to shops in every kind of city.",
      "Better public transport would make it unnecessary to close streets to cars."],
     2, "店主は車で来る客を多く見積もりがちで、歩きや自転車の客のほうがよく来る。店主の心配だけを理由に計画をやめるべきではない、という結論なので {c2}。{c1} は逆。{c3} は「どの場所にも合うわけではない」と矛盾。{c4} は、公共交通が良いときに最もうまくいくという説明を取り違えている。"),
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
    "Even before construction of the Brooklyn Bridge began in 1870, many people doubted that a suspension bridge of such length could {{w:a}} the winds and currents of the East River. Its designer, John Roebling, died in 1869 after an accident while surveying the site, and responsibility for the project passed to his son, Washington, who had already spent years {{w:b}} to master every detail of his father's plans. Washington was soon {{w:c}} by illness after working in the deep chambers dug beneath the riverbed, and for much of the project he directed the work from a window, while his wife, Emily, carried his instructions to the engineers.",
    "The main cables were made of thousands of steel wires {{w:d}} tightly together. A supplier delivered some faulty wire, but the engineers added extra strength to compensate. The bridge opened in 1883. Only a week later, a false rumor that the bridge was about to collapse {{w:e}} a crowd of holiday visitors, who rushed toward the exits, and twelve people died in the crush. Yet the structure itself was sound, and no later event has done anything to {{w:f}} its reputation for strength.",
], list(VII_FORMS), VII_FORMS, [
    write("a", ["withstand"], "could + 原形。withstand「（風や流れに）耐える」。"),
    write("b", ["striving"], "spend + 期間 + -ing「〜して（期間）を過ごす」。strive to do「〜しようと努める」。"),
    write("c", ["overcome"], "was + 過去分詞（受動態）。be overcome by illness「病に打ち負かされる・倒れる」。overcome – overcame – overcome（過去分詞は原形と同じ形）。"),
    write("d", ["bound"], "wires bound tightly together「固く束ねられた針金」。過去分詞の後置修飾。bind – bound – bound。"),
    write("e", ["misled"], "a false rumor が主語、a crowd が目的語の過去形。「誤ったうわさが群衆を惑わせた」。mislead – misled – misled。つづりに注意（mislead のままにしない）。"),
    write("f", ["shake"], "do something to + 原形の to do。shake its reputation「評判を揺るがす」。その後、強さの評判を揺るがす出来事は起きていない。語形は変えない。"),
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
