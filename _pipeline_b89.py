# -*- coding: utf-8 -*-
"""批89：Britannica 新核巴尔加斯·略萨 B419×2 + 零成本 11 部"""
import json, pathlib

newsrc = [
{"id":"B419","title":"Mario Vargas Llosa — Encyclopaedia Britannica","author":"The Editors of Encyclopaedia Britannica","year":"持续更新","url":"https://www.britannica.com/biography/Mario-Vargas-Llosa","type":"百科全书","verified":True,"covers":["vllosa","wuzhizidezi"],"note":"2026-11-28 核对：1936-03-28秘鲁阿雷基帕生—2025-04-13利马卒（89岁）；2010诺贝尔文学奖——'for his cartography of structures of power and his trenchant images of the individual's resistance, revolt, and defeat'；La ciudad y los perros（城市与狗, 1963）——首部长篇——Leoncio Prado军事学校——军方烧毁数百册；Conversation in the Cathedral（酒吧内长谈/大教堂中的谈话, 1969）——Odría政权(1948-56)；Aunt Julia and the Scriptwriter（胡莉娅姨妈和写稿人, 1977）——半自传——1955年与Julia Urquidi Illanes结婚（1964离异）——1990年电影Tune in Tomorrow；The War of the End of the World（世界末日之战, 1981）——'19世纪巴西政治冲突'——西语世界畅销；La fiesta del chivo（山羊的节日, 2000）；1990年秘鲁总统选举败于藤森——'I learned from my political experiences that I am a writer, not a politician.'——1993西班牙籍——1994塞万提斯奖——与马尔克斯/富恩特斯/科塔萨尔并称拉美boom——受陀思妥耶夫斯基/巴尔扎克/福克纳影响"},
]
raw_path = pathlib.Path("_sources_raw.jsonl")
with raw_path.open("a", encoding="utf-8") as f:
    for s in newsrc:
        f.write(json.dumps(s, ensure_ascii=False) + "\n")
srcs = json.load(open('sources.json', encoding='utf-8'))
have = {s['id'] for s in srcs}
srcs.extend(s for s in newsrc if s['id'] not in have)
pathlib.Path('sources.json').write_text(json.dumps(srcs, ensure_ascii=False, indent=1), encoding='utf-8')
print('sources:', len(srcs))

existing = {p.stem for p in pathlib.Path('data/works').glob('*.json')}
titles = set()
for p in pathlib.Path('data/works').glob('*.json'):
    j = json.loads(p.read_text(encoding='utf-8'))
    titles.add(j['title'])

def src_of(aid):
    return json.load(open(f'data/authors/{aid}.json', encoding='utf-8'))['sources'][0]

def G(caption, cards):
    return {"type": "grid", "width": 680, "height": 340, "caption": caption, "cards": cards}

authors = [
{"id":"vllosa","name":"马里奥·巴尔加斯·略萨","foreign_name":"Mario Vargas Llosa（马里奥·巴尔加斯·略萨，1936-03-28—2025-04-13）","country":"秘鲁","birth":1936,"death":2025,"birth_year":1936,"death_year":2025,"era":"现当代",
"summary":"巴尔加斯·略萨，秘鲁阿雷基帕生——2010年诺贝尔文学奖——'for his cartography of structures of power and his trenchant images of the individual's resistance, revolt, and defeat'（权力结构的地图+个人抵抗/反叛/失败的锐利图景——B419）。La ciudad y los perros（城市与狗, 1963）——首部长篇——军方烧毁数百册（B419）。Conversation in the Cathedral（酒吧内长谈, 1969）——Odría政权(1948-56)（B419）。Aunt Julia and the Scriptwriter（胡莉娅姨妈和写稿人, 1977）——半自传（B419）。The War of the End of the World（世界末日之战, 1981）——西语世界畅销（B419）。1990年竞选秘鲁总统败于藤森——'I am a writer, not a politician.'（B419）。与马尔克斯/富恩特斯/科塔萨尔并称拉美boom（B419）。",
"timeline":[
 {"year":1936,"text":"3月28日生于秘鲁阿雷基帕（B419）。","src":"B419"},
 {"year":1963,"text":"《城市与狗》——首部长篇——军方烧毁数百册（B419）。","src":"B419"},
 {"year":2010,"text":"获诺贝尔文学奖（B419）。","src":"B419"},
 {"year":2025,"text":"4月13日卒于利马（B419）。","src":"B419"}],
"major_works":[
 {"work_id":"chengshiyugou","note":"1963（B419）"},
 {"title":"世界末日之战","note":"（B419：The War of the End of the World (1981)——中译名待核）"},
 {"title":"胡莉娅姨妈和写稿人","note":"（B419：Aunt Julia and the Scriptwriter (1977)——中译名待核）"}],
"style":["'权力结构的地图'（B419：cartography of structures of power）。",
 "'个人的抵抗、反叛与失败'（B419：resistance, revolt, and defeat）。",
 "受陀思妥耶夫斯基/巴尔扎克/福克纳影响（B419）。"],
"status":"Britannica 定位巴尔加斯·略萨为2010诺奖得主、拉美boom四巨匠之一（B419）。",
"sources":["B419"],"dates_source":"B419",
"pending":["《城市与狗》通行译名（《城市与狗》）待核。","1990年总统竞选细节核对（B419已载败于藤森）。","'拉美boom'四巨匠提法核对（B419语境）。"]},
]
for a in authors:
    pathlib.Path(f"data/authors/{a['id']}.json").write_text(json.dumps(a, ensure_ascii=False, indent=2), encoding='utf-8')
    print('author', a['id'])

S_SW, S_SA, S_VE, S_TS, S_VN, S_WE, S_WM, S_YE, S_XQ, S_TH, S_TA, S_UP = (src_of(x) for x in ['swift','sappho','verlaine','tsvetaeva','vonnegut','welty','whitman','yeats','xinqiji','thoreau','tan','updike'])

works = [
{"id":"chengshiyugou","title":"城市与狗","original_title":"La ciudad y los perros","region":"秘鲁","era":"现当代","era_detail":"20世纪60年代初",
"genre":"长篇小说","genre_group":"小说","language":"西班牙语","author_id":"vllosa","author_name":"马里奥·巴尔加斯·略萨",
"year_display":"1963年（Britannica B419：La ciudad y los perros (1963; The Time of the Hero)——首部长篇）","year_sort":1963,
"background":["Britannica（B419）：首部长篇——Leoncio Prado军事学校——军方烧毁数百册。","Britannica（B419）：2010诺奖——'cartography of structures of power'。","题材（通说待核）：军事学校的'狗'们——暴力、等级与青春。"],
"outline":["（通说待核——B419未载剧情）军事学校的等级暴力与'奴隶'之死。","（通说待核）'美洲豹'与阿尔贝托的密友与背叛。"],
"characters":[{"name":"'美洲豹'","identity":"暴力学生","note":"（通说待核，B419未载）"},{"name":"阿尔贝托","identity":"诗人学生","note":"（通说待核）"}],
"themes":["'权力结构的地图'（B419：cartography of structures of power）。",
 "军事学校的暴力等级（通说待核）。",
 "'拉美boom'的先锋（B419 交叉）。"],
"influence":[{"text":"Britannica：首部长篇——军方烧毁数百册（B419）。","source":"B419"},{"text":"Britannica：2010诺奖（B419 交叉）。","source":"B419"}],
"reading":{"difficulties":["军事学校的俚语。","多视角的叙事切换（通说待核）。"],
 "editions":["《城市与狗》中译本（人民文学/上海译文等——通说待核）。","西班牙文原版。"],
 "order":"略萨首作；后接《酒吧内长谈》。"},
"pending":["'美洲豹'/阿尔贝托人名核对（通说）。","1963年出版细节待核。","'军方烧毁'细节核对（B419已载）。"],
"sources":["B419"],"year_source":"B419","author_source":"B419","related_works":["wuzhizidezi","tuyuzhizideneizi","niuyuesanbuqu"],
"svg":G("《城市与狗》权力结构图",[{"title":"军事学校","text":"权力的'地图'（B419）","color":"antagonist"},{"title":"城市与狗","text":"暴力与青春（书名）","color":"main"},{"title":"美洲豹","text":"等级的顶端（通说）","color":"gold"},{"title":"boom","text":"拉美先锋（B419交叉）","color":"family"}])},
{"id":"yizhongwende","title":"一只桶的故事","original_title":"A Tale of a Tub","region":"爱尔兰","era":"近代","era_detail":"18世纪初",
"genre":"讽刺散文","genre_group":"散文","language":"英语","author_id":"swift","author_name":"乔纳森·斯威夫特",
"year_display":"1704年（Britannica B394：A Tale of a Tub (1704)——匿名散文讽刺）","year_sort":1704,
"background":["Britannica（B394）：A Tale of a Tub——匿名出版的散文讽刺。","Britannica（B394）：斯威夫特——'the foremost prose satirist in the English language'。","题材（通说待核）：三兄弟与父亲的'外套'——天主教/英国国教/清教的讽喻。"],
"outline":["（通说待核——B394未载细节）三兄弟与父亲的'外套'——宗教改革讽喻。","（通说待核）'疯狂'的'点'（A Tale of a Tub—— Tale 的疯狂风格）。"],
"characters":[{"name":"三兄弟","identity":" Peter/Martin/Jack","note":"（通说待核）"}],
"themes":["宗教改革讽喻（通说待核）。",
 "'疯狂'的文体实验（通说待核）。",
 "'讽刺是一面镜子'（B394 引文交叉）。"],
"influence":[{"text":"Britannica：A Tale of a Tub (1704)——匿名散文讽刺（B394）。","source":"B394"},{"text":"Britannica：'the foremost prose satirist'（B394 作者级）。","source":"B394"}],
"reading":{"difficulties":["讽喻的宗教层次。","'疯狂'的文体。"],
 "editions":["《一只桶的故事》中译本（《桶的故事》）待核。","英文原版（公有领域）。"],
 "order":"斯威夫特早期；与《格列佛游记》对读。"},
"pending":["三兄弟名核对（Peter/Martin/Jack——通说）。","1704年出版细节待核。","'外套'讽喻细节待核。"],
"sources":["B394"],"year_source":"B394","author_source":"B394","related_works":["geliefo","qiedao","sangeshouqiangshou"],
"svg":G("《一只桶的故事》讽喻结构图",[{"title":"外套","text":"宗教的讽喻（通说）","color":"gold"},{"title":"三兄弟","text":"教会的分立（通说）","color":"main"},{"title":"疯狂","text":"文体的实验（通说）","color":"antagonist"},{"title":"讽刺","text":"斯威夫特的起点（B394）","color":"family"}])},
{"id":"huolunSitan","title":"华伦斯坦","original_title":"Wallenstein","region":"德国","era":"近代","era_detail":"19世纪初",
"genre":"戏剧三部曲","genre_group":"戏剧","language":"德语","author_id":"schiller","author_name":"弗里德里希·席勒",
"year_display":"1800-01年（Britannica B366：Wallenstein 三部曲 (1800-01)）","year_sort":1800,
"background":["Britannica（B366）：Wallenstein 三部曲——席勒代表作列举。","Britannica（B366）：席勒——1791-93年《三十年战争史》为《华伦斯坦》提供素材。","题材（通说待核）：三十年战争中的华伦斯坦——权力与背叛的悲剧。"],
"outline":["（通说待核）华伦斯坦的'野心'与皇帝的猜忌。","（通说待核）皮柯罗米尼父子的抉择。"],
"characters":[{"name":"华伦斯坦","identity":"帝国统帅","note":"（B366 书名人物——通说待核）"},{"name":"皮柯罗米尼","identity":"父与子","note":"（通说待核）"}],
"themes":["三十年战争的悲剧（B366 语境）。",
 "权力与忠诚（通说待核）。",
 "'历史剧'的巅峰（B366 交叉：Geschichte des dreissigjährigen Krieges）。"],
"influence":[{"text":"Britannica：Wallenstein 三部曲（B366）。","source":"B366"},{"text":"Britannica：《三十年战争史》(1791-93)——素材来源（B366）。","source":"B366"}],
"reading":{"difficulties":["三十年战争史。","三部曲的结构（皮柯罗米尼/华伦斯坦之死/华伦斯坦的营帐——通说待核）。"],
 "editions":["《华伦斯坦》中译本（人民文学等——通说待核）。","德文原版（公有领域）。"],
 "order":"席勒历史剧；与《威廉·退尔》对读。"},
"pending":["三部曲卷名核对（通说：Lager/Die Piccolomini/Wallensteins Tod）。","1800-01年首演（Weimar说）待核。","华伦斯坦人物史实核对。"],
"sources":["B366"],"year_source":"B366","author_source":"B366","related_works":["weimateer","tangkaluosi","fulandegonglu"],
"svg":G("《华伦斯坦》三部曲结构图",[{"title":"华伦斯坦","text":"统帅的野心（通说）","color":"main"},{"title":"三部曲","text":"B366：1800-01","color":"gold"},{"title":"三十年战争","text":"历史的舞台（B366）","color":"antagonist"},{"title":"背叛","text":"皇帝的猜忌（通说）","color":"family"}])},
{"id":"afeluodisong","title":"阿佛洛狄忒颂","original_title":"Ode to Aphrodite","region":"希腊","era":"古代","era_detail":"公元前7-6世纪",
"genre":"颂歌（唯一完整诗）","genre_group":"诗歌","language":"希腊语（爱奥利亚方言）","author_id":"sappho","author_name":"萨福",
"year_display":"约前7-6世纪（Britannica B364：'Only the ode to Aphrodite, 28 lines long, is complete'）","year_sort":-600,
"background":["Britannica（B364）：'Only the ode to Aphrodite, 28 lines long, is complete'（唯一完整的28行诗）。","Britannica（B364）：'In the ode to Aphrodite, the poet invokes the goddess...to be her ally in persuading a girl she desires to love her.'","Britannica（B364）：萨福——'greatly admired in all ages for the beauty of her writing style'。"],
"outline":["（B364）'我'呼求阿佛洛狄忒降临——'如从前一样'做'我'的说服同盟。","（通说待核）女神的'金色马车'从天而降（通说待核）。"],
"characters":[{"name":"阿佛洛狄忒","identity":"爱与美之神","note":"（B364：tutelary divinity）"},{"name":"抒情'我'","identity":"呼唤者","note":"（B364）"}],
"themes":["'求爱'的呼求（B364：persuading a girl she desires to love her）。",
 "女神作为'同盟'（B364：ally）。",
 "'唯一的完整诗'（B364：28 lines complete）。"],
"influence":[{"text":"Britannica：'Only the ode to Aphrodite, 28 lines long, is complete'（B364）。","source":"B364"},{"text":"Britannica：萨福为希腊抒情诗巅峰（B364 作者级）。","source":"B364"}],
"reading":{"difficulties":["爱奥利亚方言（读译本）。","'萨福体'诗节。"],
 "editions":["《阿佛洛狄忒颂》中译名（《致阿佛洛狄忒》）待核。","希腊语原版（公有领域）。"],
 "order":"萨福唯一完整诗；与《萨福诗残篇》对读。"},
"pending":["'金色马车'细节核对（通说）。","28行完整性核对（B364口径）。","'萨福体'诗节格式待核（通说）。"],
"sources":["B364"],"year_source":"B364","author_source":"B364","related_works":["safucanpian","jiefangpu","xilarenzuoba"],
"svg":G("《阿佛洛狄忒颂》女神呼求图",[{"title":"阿佛洛狄忒","text":"唯一的28行（B364）","color":"gold"},{"title":"呼求","text":"'同盟'的祈祷（B364）","color":"main"},{"title":"金色马车","text":"天而降的女神（通说）","color":"family"},{"title":"萨福","text":"抒情诗的巅峰（B364）","color":"antagonist"}])},
{"id":"xiluodiya","title":"希罗底亚德","original_title":"Hérodiade","region":"法国","era":"近代","era_detail":"19世纪60年代",
"genre":"戏剧诗（未完成）","genre_group":"诗歌","language":"法语","author_id":"mallarme","author_name":"斯特凡·马拉美",
"year_display":"1864年起写（Britannica B412：Hérodiade——begun 1864——中译名待核）","year_sort":1864,
"background":["Britannica（B412）：Hérodiade——1864年起写（未完成——与《牧神午后》同为'两首戏剧诗'）。","Britannica（B412）：马拉美——'虚无中的完美形式'——'l'absente de tous bouquets'。","题材（通说待核）：圣经希罗底——'绝对的纯洁'与死亡的美学。"],
"outline":["（通说待核）希罗底亚德的'独白'：镜子与死亡。","（通说待核）'绝对的纯洁'——对'美'的极端追求（通说待核）。"],
"characters":[{"name":"希罗底亚德","identity":"王后/美学的化身","note":"（B412 书名人物——通说待核）"},{"name":"奶妈","identity":"对话者","note":"（通说待核）"}],
"themes":["'绝对的纯洁'（通说待核）。",
 "'死亡的美学'（通说待核）。",
 "'虚无中的完美形式'（B412 交叉）。"],
"influence":[{"text":"Britannica：Hérodiade——1864年起写（B412）。","source":"B412"},{"text":"Britannica：'l'absente de tous bouquets'（B412 交叉）。","source":"B412"}],
"reading":{"difficulties":["'独白'的象征密度。","圣经希罗底的原型（通说待核）。"],
 "editions":["《希罗底亚德》中译名（《海洛狄亚德》）待核。","法文原版（公有领域状态待核）。"],
 "order":"马拉美起点之一；与《牧神午后》对读。"},
"pending":["'绝对纯洁'论述细节核对（通说）。","1864年起写与最终版年份待核。","'未完成'细节核对（通说）。"],
"sources":["B412"],"year_source":"B412","author_source":"B412","related_works":["touziyizhi","mushenwuhou","xuboliweng"],
"svg":G("《希罗底亚德》纯洁美学图",[{"title":"希罗底亚德","text":"'绝对的纯洁'（通说）","color":"main"},{"title":"镜子","text":"自我的注视（通说）","color":"gold"},{"title":"虚无","text":"'完美形式'（B412）","color":"antagonist"},{"title":"未完成","text":"1864起（B412）","color":"family"}])},
{"id":"youlùshipian","title":"忧郁诗篇","original_title":"Poèmes saturniens","region":"法国","era":"近代","era_detail":"19世纪60年代",
"genre":"诗集","genre_group":"诗歌","language":"法语","author_id":"verlaine","author_name":"保尔·魏尔伦",
"year_display":"1866年（Britannica B413：Poèmes saturniens (1866)——'virtuoso imitations of Baudelaire and Leconte de Lisle'）","year_sort":1866,
"background":["Britannica（B413）：Poèmes saturniens——首卷——'virtuoso imitations of Baudelaire and Leconte de Lisle'+表妹 Élisa 资助出版。","Britannica（B413）：魏尔伦——'a leader of the Symbolists'。","题材（通说待核）：'萨图恩的诗篇'——忧郁与爱情的青春集。"],
"outline":["（通说待核——B413未载篇目）忧郁与爱情的青春短诗。","（通说待核）'波德莱尔与勒孔特·德·李尔'的模仿（B413：virtuoso imitations）。"],
"characters":[{"name":"抒情'我'","identity":"忧郁的青年","note":"（B413 语境）"}],
"themes":["'忧郁'（Saturniens——土星的——通说待核）。",
 "'精湛模仿'波德莱尔与勒孔特·德·李尔（B413）。",
 "表妹 Élisa 的爱情（B413：love/melancholy poems centered on his cousin Élisa）。"],
"influence":[{"text":"Britannica：'virtuoso imitations of Baudelaire and Leconte de Lisle'（B413）。","source":"B413"},{"text":"Britannica：'a leader of the Symbolists'（B413 作者级）。","source":"B413"}],
"reading":{"difficulties":["'忧郁'的语体。","'帕尔纳斯派'的底本。"],
 "editions":["《忧郁诗篇》中译名（《土星之下》）待核。","法文原版（公有领域）。"],
 "order":"魏尔伦首卷；后接《无词的浪漫曲》。"},
"pending":["篇目核对（B413未载）。","1866年出版细节待核。","'表妹Élisa'细节核对（B413口径）。"],
"sources":["B413"],"year_source":"B413","author_source":"B413","related_works":["wucidelangmanqu","diyuzhiji","chunjiuji"],
"svg":G("《忧郁诗篇》青春结构图",[{"title":"忧郁","text":"土星的诗（书名）","color":"gold"},{"title":"精湛模仿","text":"'波德莱尔与李尔'（B413）","color":"main"},{"title":"Élisa","text":"表妹的爱情（B413）","color":"family"},{"title":"象征派","text":"领袖的起点（B413）","color":"antagonist"}])},
{"id":"zhihuiji","title":"智慧集","original_title":"Sagesse","region":"法国","era":"近代","era_detail":"19世纪80年代",
"genre":"诗集","genre_group":"诗歌","language":"法语","author_id":"verlaine","author_name":"保尔·魏尔伦",
"year_display":"1880年10月（Britannica B413：Sagesse (1880年10月)——诗多作于1873-78——狱中信仰回归期）","year_sort":1880,
"background":["Britannica（B413）：Sagesse——1880年10月——诗多作于1873-78（狱中期）。","Britannica（B413）：1874夏'sincere return to Roman Catholicism'。","题材（通说待核）：'智慧'——狱中的宗教忏悔与婚姻悔恨。"],
"outline":["（通说待核）'智慧'的宗教忏悔（B413：return to Roman Catholicism 交叉）。","（通说待核）'婚姻悔恨'的忏悔（通说待核）。"],
"characters":[{"name":"忏悔者'我'","identity":"狱中的诗人","note":"（B413 语境）"}],
"themes":["'智慧'：宗教的回归（B413 交叉：return to Roman Catholicism）。",
 "狱中与婚姻的悔恨（B413 语系）。",
 "'诗艺'（Art poétique）的宣言同源（B413 交叉：adopted by young Symbolists 1882）。"],
"influence":[{"text":"Britannica：Sagesse——1880年10月（B413）。","source":"B413"},{"text":"Britannica：'Art poétique'——青年象征派的宣言（B413 交叉）。","source":"B413"}],
"reading":{"difficulties":["宗教忏悔诗。","'智慧'（Sagesse）的悖论。"],
 "editions":["《智慧集》中译名（《智慧》）待核。","法文原版（公有领域）。"],
 "order":"魏尔伦中期；与《无词的浪漫曲》对读。"},
"pending":["1880年10月出版核对（B413已载）。","诗多作于1873-78（B413口径）核对。","'忏悔'篇目待核（通说）。"],
"sources":["B413"],"year_source":"B413","author_source":"B413","related_works":["wucidelangmanqu","youlùshipian","adonisi"],
"svg":G("《智慧集》忏悔结构图",[{"title":"智慧","text":"狱中的忏悔（B413）","color":"gold"},{"title":"天主教","text":"'真诚的回归'（B413）","color":"main"},{"title":"悔恨","text":"婚姻的罪（通说）","color":"antagonist"},{"title":"诗艺","text":"象征派的宣言（B413交叉）","color":"family"}])},
{"id":"tianezhendi","title":"天鹅营地","original_title":"Лебединый стан","region":"俄国","era":"近代","era_detail":"20世纪10-50年代",
"genre":"诗集","genre_group":"诗歌","language":"俄语","author_id":"tsvetaeva","author_name":"玛丽娜·茨维塔耶娃",
"year_display":"1917-21写/1957慕尼黑出版（作者页注记：Britannica B311——天鹅营地——通说待核）","year_sort":1917,
"background":["作者页注记：天鹅营地——'（B311：Lebediny stan，1917—21写/1957慕尼黑出版——通说待核）'。","Britannica：茨维塔耶娃——俄国诗人（作者页交叉——待核）。","题材（通说待核）：白军'天鹅营地'——内战中的诗人立场。"],
"outline":["（通说待核）白军'天鹅营地'的诗化。","（通说待核）内战中的'诗人之妻'（通说待核）。"],
"characters":[{"name":"抒情'我'","identity":"白军诗人","note":"（通说待核）"}],
"themes":["白军'天鹅营地'（通说待核）。",
 "内战中的立场（通说待核）。",
 "'诗人与革命'的张力（作者页语境）。"],
"influence":[{"text":"Britannica：Lebediny stan（作者页注记——通说待核）。","source":src_of('tsvetaeva')},{"text":"Britannica：茨维塔耶娃诗歌地位（作者页交叉）。","source":src_of('tsvetaeva')}],
"reading":{"difficulties":["俄国内战史。","'白军'诗歌的政治风险。"],
 "editions":["《天鹅营地》中译名（《天鹅队》）待核。","俄文原版。"],
 "order":"茨维塔耶娃政治篇；与《我的普希金》对读。"},
"pending":["1917-21写作年份核对（通说）。","1957年慕尼黑出版待核。","'白军'立场细节待核。"],
"sources":[src_of('tsvetaeva')],"year_source":src_of('tsvetaeva'),"author_source":src_of('tsvetaeva'),"related_works":["anhusiqu","nianzhu","ezhihua"],
"svg":G("《天鹅营地》白军结构图",[{"title":"天鹅营地","text":"白军的诗（通说）","color":"gold"},{"title":"内战","text":"1917-21（通说）","color":"antagonist"},{"title":"诗人","text":"立场的代价（通说）","color":"main"},{"title":"流亡","text":"慕尼黑的出版（通说）","color":"family"}])},
{"id":"wodepushijin","title":"我的普希金","original_title":"Мой Пушкин","region":"俄国","era":"近代","era_detail":"20世纪30年代",
"genre":"散文","genre_group":"散文","language":"俄语","author_id":"tsvetaeva","author_name":"玛丽娜·茨维塔耶娃",
"year_display":"1937年（作者页注记：Britannica B311——我的普希金——散文）","year_sort":1937,
"background":["作者页注记：我的普希金——'（B311：Moy Pushkin (1937)——散文）'。","Britannica：茨维塔耶娃——俄国诗人（作者页交叉）。","题材（通说待核）：童年的普希金——'第一次'读普希金的记忆。"],
"outline":["（通说待核）童年的'第一次'读普希金。","（通说待核）'普希金的黑'（通说待核）。"],
"characters":[{"name":"茨维塔耶娃（童年）","identity":"读者","note":"（通说待核）"}],
"themes":["'第一次读普希金'（通说待核）。",
 "童年记忆的散文（B注记：散文）。",
 "诗人对诗人的回望（通说待核）。"],
"influence":[{"text":"Britannica：Moy Pushkin (1937)——散文（作者页注记）。","source":src_of('tsvetaeva')},{"text":"Britannica：茨维塔耶娃诗歌地位（作者页交叉）。","source":src_of('tsvetaeva')}],
"reading":{"difficulties":["'童年'记忆的散文。","'普希金'的童年形象。"],
 "editions":["《我的普希金》中译本（人民文学等——通说待核）。","俄文原版。"],
 "order":"茨维塔耶娃散文首选；与《天鹅营地》对读。"},
"pending":["1937年出版细节待核。","'第一次'细节待核（通说）。","'普希金'童年形象待核。"],
"sources":[src_of('tsvetaeva')],"year_source":src_of('tsvetaeva'),"author_source":src_of('tsvetaeva'),"related_works":["tianezhendi","nianzhu","pushkin-shige" if "pushkin-shige" in existing else "leiyu"],
"svg":G("《我的普希金》童年回望图",[{"title":"普希金","text":"童年的'第一次'（通说）","color":"gold"},{"title":"茨维塔耶娃","text":"诗人的回望（B注记）","color":"main"},{"title":"童年","text":"阅读的记忆（通说）","color":"family"},{"title":"散文","text":"诗人的文体（B注记）","color":"antagonist"}])},
{"id":"zidonggangqin","title":"自动钢琴","original_title":"Player Piano","region":"美国","era":"现当代","era_detail":"20世纪50年代初",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"vonnegut","author_name":"库尔特·冯内古特",
"year_display":"1952年（Britannica B390：Player Piano (1952)——首作）","year_sort":1952,
"background":["Britannica（B390）：Player Piano (1952)——首作。","Britannica（B390）：冯内古特——'black humor and postmodern techniques'（交叉）。","题材（通说待核）：自动化后的美国——工程师与'无用'的多数。"],
"outline":["（通说待核——B390未载剧情）'自动化'的世界：工程师与'无用人'的分裂。","（通说待核）'革命'的失败与'回归'。"],
"characters":[{"name":"保罗·普罗透斯","identity":"工程师","note":"（通说待核，B390未载）"}],
"themes":["'自动化'的乌托邦反讽（通说待核）。",
 "'有用'与'无用'的分裂（通说待核）。",
 "'黑色幽默'的起点（B390 交叉）。"],
"influence":[{"text":"Britannica：Player Piano (1952)——首作（B390）。","source":"B390"},{"text":"Britannica：'black humor and postmodern techniques'（B390 作者级）。","source":"B390"}],
"reading":{"difficulties":["'反乌托邦'的类型。","'自动化'的时代预言。"],
 "editions":["《自动钢琴》中译名（《自动钢琴》）待核。","英文原版（公有领域状态待核）。"],
 "order":"冯内古特首作；后接《猫的摇篮》。"},
"pending":["保罗·普罗透斯人名核对（通说）。","1952年出版细节待核。","'反乌托邦'类型核对（通说）。"],
"sources":["B390"],"year_source":"B390","author_source":"B390","related_works":["maodeyaolan","wuhhaotuchang","meiguobuqu"],
"svg":G("《自动钢琴》反乌托邦图",[{"title":"自动钢琴","text":"自动化的反讽（书名）","color":"gold"},{"title":"工程师","text":"'有用者'的孤独（通说）","color":"main"},{"title":"革命","text":"失败的反抗（通说）","color":"antagonist"},{"title":"黑色幽默","text":"冯内古特的起点（B390交叉）","color":"family"}])},
{"id":"lümu","title":"绿幕","original_title":"A Curtain of Green","region":"美国","era":"近代","era_detail":"20世纪40年代",
"genre":"短篇小说集","genre_group":"故事集","language":"英语","author_id":"welty","author_name":"尤多拉·韦尔蒂",
"year_display":"1941年（Britannica B406：A Curtain of Green (1941; enlarged 1979)）","year_sort":1941,
"background":["Britannica（B406）：A Curtain of Green (1941; enlarged 1979)——短篇集——含'Why I Live at the P.O.'——'两篇被选集最多'之一（页面问答口径）。","Britannica（B406）：韦尔蒂——密西西比州杰克逊——'American short-story writer'。","题材（通说待核）：密西西比小镇的日常——'绿幕'的南方哥特。"],
"outline":["（通说待核——B406未载篇目）密西西比小镇的日常：孤独与怪诞。","（通说待核）'绿幕'：南方的热与遮蔽（通说待核）。"],
"characters":[{"name":"众篇人物","identity":"南方小镇","note":"（通说待核）"}],
"themes":["密西西比的日常（B406：Jackson 语境）。",
 "'南方哥特'的短篇（通说待核）。",
 "'摄影'的目光（B406：photography 交叉）。"],
"influence":[{"text":"Britannica：A Curtain of Green (1941)（B406）。","source":"B406"},{"text":"Britannica：1972普利策奖（B406 交叉）。","source":"B406"}],
"reading":{"difficulties":["南方的'怪诞'。","密西西比种族语境。"],
 "editions":["《绿幕》中译名（《绿帷幕》）待核。","英文原版。"],
 "order":"韦尔蒂首集；后接《乐观者的女儿》。"},
"pending":["篇目核对（B406未载）。","1941年出版细节待核。","'南方哥特'定位待核。"],
"sources":["B406"],"year_source":"B406","author_source":"B406","related_works":["leguanzhe","xinshigudeLieshou","xiangtianhuhan"],
"svg":G("《绿幕》南方日常图",[{"title":"绿幕","text":"南方的遮蔽（书名）","color":"gold"},{"title":"小镇","text":"密西西比的日常（通说）","color":"main"},{"title":"怪诞","text":"哥特的独白（通说）","color":"antagonist"},{"title":"摄影","text":"韦尔蒂的目光（B406交叉）","color":"family"}])},
{"id":"deertaxhunli","title":"德尔塔婚礼","original_title":"Delta Wedding","region":"美国","era":"近代","era_detail":"20世纪40年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"welty","author_name":"尤多拉·韦尔蒂",
"year_display":"1946年（Britannica B406：Delta Wedding (1946)——'first full-length novel'）","year_sort":1946,
"background":["Britannica（B406）：Delta Wedding——'first full-length novel'（首部长篇）。","Britannica（B406）：韦尔蒂——密西西比州杰克逊。","题材（通说待核）：德尔塔棉花种植园的费尔柴尔德家族——婚礼前后的南方。"],
"outline":["（通说待核）费尔柴尔德家的婚礼：南方的'大家族'。","（通说待核）'德尔塔'：密西西比河三角洲的土地。"],
"characters":[{"name":"费尔柴尔德家族","identity":"种植园主","note":"（通说待核）"}],
"themes":["'德尔塔'的婚礼（书名语境——通说待核）。",
 "南方种植园社会（通说待核）。",
 "'首部长篇'（B406：first full-length novel）。"],
"influence":[{"text":"Britannica：'first full-length novel'（B406）。","source":"B406"},{"text":"Britannica：韦尔蒂——密西西比（B406 作者级）。","source":"B406"}],
"reading":{"difficulties":["南方种植园社会。","大家族的群像。"],
 "editions":["《德尔塔婚礼》中译名（《三角洲婚礼》）待核。","英文原版。"],
 "order":"韦尔蒂长篇首选；与《乐观者的女儿》对读。"},
"pending":["费尔柴尔德家族名核对（通说）。","1946年出版细节待核。","'德尔塔'地名核对（通说）。"],
"sources":["B406"],"year_source":"B406","author_source":"B406","related_works":["leguanzhe","lümu","salemwunv"],
"svg":G("《德尔塔婚礼》南方家族图",[{"title":"婚礼","text":"南方的仪式（书名）","color":"gold"},{"title":"德尔塔","text":"种植园的土地（通说）","color":"main"},{"title":"费尔柴尔德","text":"大家族（通说）","color":"antagonist"},{"title":"密西西比","text":"河的三角洲（通说）","color":"family"}])},
]
created = []
for w in works:
    if w['id'] in existing or w['title'] in titles:
        print('SKIP (dup):', w['id'], w['title'])
        continue
    pathlib.Path(f"data/works/{w['id']}.json").write_text(json.dumps(w, ensure_ascii=False, indent=2), encoding='utf-8')
    created.append(w['id'])
    print('work', w['id'])

def link(aid, wid, kw=None):
    p = pathlib.Path(f'data/authors/{aid}.json')
    j = json.loads(p.read_text(encoding='utf-8'))
    if not any(m.get('work_id') == wid for m in j['major_works']):
        done = False
        if kw:
            for i, m in enumerate(j['major_works']):
                if m.get('title') and kw in m['title']:
                    j['major_works'][i] = {"work_id": wid, "note": m['note']}
                    done = True; break
        if not done:
            j['major_works'].append({"work_id": wid, "note": "（批89）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('chengshiyugou','vllosa','城市与狗'),('yizhongwende','swift','一只桶的故事'),('huolunSitan','schiller','华伦斯坦'),('afeluodisong','sappho','阿佛洛狄忒颂'),('xiluodiya','mallarme','希罗底亚德'),('youlùshipian','verlaine','忧郁诗篇'),('zhihuiji','verlaine','智慧集'),('tianezhendi','tsvetaeva','天鹅营地'),('wodepushijin','tsvetaeva','我的普希金'),('zidonggangqin','vonnegut','自动钢琴'),('lümu','welty','绿幕'),('deertaxhunli','welty','德尔塔婚礼')]:
    if wid in created:
        link(aid, wid, kw)
print('BATCH89 DONE')
