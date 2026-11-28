# -*- coding: utf-8 -*-
"""批87：Britannica 新核 2 作家 3 部（格拉斯 B417/托马斯·曼 B418×3）+ 零成本 11 部"""
import json, pathlib

newsrc = [
{"id":"B417","title":"Gunter Grass — Encyclopaedia Britannica","author":"The Editors of Encyclopaedia Britannica","year":"持续更新","url":"https://www.britannica.com/biography/Gunter-Grass","type":"百科全书","verified":True,"covers":["grass","tiepigu"],"note":"2026-11-28 核对：1927-10-16但泽（今格但斯克）生—2015-04-13吕贝克卒（87岁）；1999诺贝尔文学奖；The Tin Drum（铁皮鼓, 1959）——首部长篇——'the literary spokesman for the German generation that grew up in the Nazi era and survived World War II'——'a dwarf who narrates from an asylum'——1956年巴黎起写——1979年电影获戛纳金棕榈+奥斯卡最佳外语片；'Danzig trilogy'——Die Blechtrommel (1959)/Katz und Maus (1961; Cat and Mouse)/Hundejahre (1963; Dog Years)；Der Butt (1977; The Flounder)——'a ribald fable of the war between the sexes from the Stone Age to the present'；'conscience of his generation'；'the creeping Nazification of average families'；Waffen-SS 17岁服役（2006年自曝）；1945年受伤被俘；Peeling the Onion (2006)回忆录"},
{"id":"B418","title":"Thomas Mann — Encyclopaedia Britannica","author":"The Editors of Encyclopaedia Britannica","year":"持续更新","url":"https://www.britannica.com/biography/Thomas-Mann","type":"百科全书","verified":True,"covers":["tmann","budengbuluoke"],"note":"2026-11-28 核对：1875-06-06吕贝克生—1955-08-12瑞士近苏黎世卒（80岁）；1929诺贝尔文学奖——'earned him the Nobel Prize for Literature in 1929'；Buddenbrooks（布登勃洛克一家, 1900）——四代家族与商号——'an artistic streak undermines later members' fitness for business and their vitality'；Death in Venice（魂断威尼斯, 1912）——'succumbs to an infatuation and the wish for death'；The Magic Mountain（魔山, 1924）——'Castorp decides for life and service to his people'；Doctor Faustus（浮士德博士, 1943起）——德国作曲家与传统人文主义崩塌；'a tender elegy for the old bourgeois virtues'（布登勃洛克一家评语）；'the fragility of humaneness, tolerance, and reason in the face of political crisis'；1933离德——1938定居美国（普林斯顿→南加州1941-52）——1936被剥夺德籍——1944美国籍——1952返瑞士；妻 Katja Pringsheim——六子女；Joseph and His Brothers——四部曲——'a myth for modern times'"},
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
{"id":"grass","name":"君特·格拉斯","foreign_name":"Günter Grass（君特·格拉斯，1927-10-16—2015-04-13）","country":"德国","birth":1927,"death":2015,"birth_year":1927,"death_year":2015,"era":"现当代",
"summary":"格拉斯，但泽生（今格但斯克），德国作家——1999年诺贝尔文学奖（B417）。The Tin Drum（铁皮鼓, 1959）——首部长篇——'the literary spokesman for the German generation that grew up in the Nazi era and survived World War II'（B417）——'a dwarf who narrates from an asylum'——1956年巴黎起写——1979年电影获戛纳金棕榈+奥斯卡最佳外语片（B417）。但泽三部曲（铁皮鼓/猫与鼠/狗年月）（B417）。'conscience of his generation'（一代人的良知——B417）。Peeling the Onion (2006)——自曝17岁 Waffen-SS 服役（B417）。",
"timeline":[
 {"year":1927,"text":"10月16日生于但泽（B417）。","src":"B417"},
 {"year":1959,"text":"《铁皮鼓》——'德国一代人的文学代言人'（B417）。","src":"B417"},
 {"year":2006,"text":"Peeling the Onion——自曝 Waffen-SS 服役（B417）。","src":"B417"},
 {"year":2015,"text":"4月13日卒于吕贝克（B417）。","src":"B417"}],
"major_works":[
 {"work_id":"tiepigu","note":"1959（B417）"},
 {"title":"猫与鼠","note":"（B417：Katz und Maus (1961)——但泽三部曲之二——中译名待核）"},
 {"title":"狗年月","note":"（B417：Hundejahre (1963)——但泽三部曲之三——中译名待核）"}],
"style":["'一代人的良知'（B417：conscience of his generation）。",
 "'普通家庭的纳粹化'——但泽三部曲主题（B417：creeping Nazification）。",
 "'性别战争的粗野寓言'（B417：The Flounder——ribald fable）。"],
"status":"Britannica 定位格拉斯为1999诺奖得主、'一代人的良知'、但泽三部曲作者（B417）。",
"sources":["B417"],"dates_source":"B417",
"pending":["Waffen-SS 自曝（2006——B417）的舆论反响待核。","《铁皮鼓》通行译名待核。","但泽三部曲卷次核对（B417已载）。"]},
{"id":"tmann","name":"托马斯·曼","foreign_name":"Thomas Mann（托马斯·曼，1875-06-06—1955-08-12）","country":"德国","birth":1875,"death":1955,"birth_year":1875,"death_year":1955,"era":"近代",
"summary":"曼，吕贝克生，德国小说家——1929年诺贝尔文学奖（B418）。Buddenbrooks（布登勃洛克一家, 1900）——四代家族与商号——'a tender elegy for the old bourgeois virtues'（旧资产阶级美德的挽歌——B418）。The Magic Mountain（魔山, 1924）——Hans Castorp 在达沃斯疗养院——'Castorp decides for life and service to his people'（B418）。Death in Venice（魂断威尼斯, 1912）——'succumbs to an infatuation and the wish for death'（B418）。Doctor Faustus (1943起)——德国作曲家与传统人文主义崩塌（B418）。1933年离德——1938年定居美国——1952年返瑞士（B418）。",
"timeline":[
 {"year":1875,"text":"6月6日生于吕贝克（B418）。","src":"B418"},
 {"year":1900,"text":"《布登勃洛克一家》（B418）。","src":"B418"},
 {"year":1924,"text":"《魔山》（B418）。","src":"B418"},
 {"year":1929,"text":"获诺贝尔文学奖（B418）。","src":"B418"},
 {"year":1955,"text":"8月12日卒于瑞士近苏黎世（B418）。","src":"B418"}],
"major_works":[
 {"work_id":"budengbuluoke","note":"1900（B418）"},
 {"title":"魔山","note":"（B418：The Magic Mountain (1924)）"},
 {"title":"魂断威尼斯","note":"（B418：Death in Venice (1912)）"}],
"style":["'旧资产阶级美德的挽歌'（B418：a tender elegy）。",
 "'政治危机中人性、宽容与理性的脆弱'（B418：the fragility of humaneness）。",
 "家族衰亡与'艺术气质'（B418：an artistic streak）。"],
"status":"Britannica 定位曼为1929诺奖得主、《布登勃洛克一家》为其成名作（B418）。",
"sources":["B418"],"dates_source":"B418",
"pending":["《布登勃洛克一家》通行译名（《布登勃洛克一家》）待核。","'美国定居'细节（1938普林斯顿→南加州1941-52——B418）待核。","与 brother Heinrich Mann 的关系待核。"]},
]
for a in authors:
    pathlib.Path(f"data/authors/{a['id']}.json").write_text(json.dumps(a, ensure_ascii=False, indent=2), encoding='utf-8')
    print('author', a['id'])

works = [
{"id":"tiepigu","title":"铁皮鼓","original_title":"Die Blechtrommel","region":"德国","era":"现当代","era_detail":"20世纪50年代末",
"genre":"长篇小说","genre_group":"小说","language":"德语","author_id":"grass","author_name":"君特·格拉斯",
"year_display":"1959年（Britannica B417：Die Blechtrommel (1959)——首部长篇——'the literary spokesman for the German generation'）","year_sort":1959,
"background":["Britannica（B417）：首部长篇——'the literary spokesman for the German generation that grew up in the Nazi era and survived World War II'——'a dwarf who narrates from an asylum'。","Britannica（B417）：1956年巴黎起写——'imaginatively distorts and exaggerates his personal experiences'——1979年电影获戛纳金棕榈+奥斯卡最佳外语片。","Britannica（B417）：但泽三部曲之首（铁皮鼓/猫与鼠/狗年月）。"],
"outline":["（通说待核——B417未载剧情）奥斯卡的'铁皮鼓'：拒绝长大的三尺侏儒。","（通说待核）'但泽'的纳粹化与战后的但泽三区。"],
"characters":[{"name":"奥斯卡·马策拉特","identity":"叙述者/侏儒","note":"（通说待核，B417未载）"},{"name":"但泽（格但斯克）","identity":"背景城市","note":"（B417：Danzig——作者故乡）"}],
"themes":["'一代人的文学代言人'（B417）。",
 "'普通家庭的纳粹化'（B417：creeping Nazification）。",
 "'拒绝长大'的隐喻（通说待核）。"],
"influence":[{"text":"Britannica：1999诺奖（B417）。","source":"B417"},{"text":"Britannica：1979年电影获金棕榈+奥斯卡最佳外语片（B417）。","source":"B417"}],
"reading":{"difficulties":["'侏儒'的叙述可靠性。","但泽德-波历史。"],
 "editions":["《铁皮鼓》中译本（人民文学/译林等——通说待核）。","德文原版。"],
 "order":"格拉斯首选；但泽三部曲连读。"},
"pending":["奥斯卡·马策拉特人名核对（通说）。","1959年出版细节待核。","1979年电影（施隆多夫说）待核。"],
"sources":["B417"],"year_source":"B417","author_source":"B417","related_works":["meiguobuqu","dajie","wuhhaotuchang"],
"svg":G("《铁皮鼓》拒绝长大图",[{"title":"奥斯卡","text":"铁皮鼓的侏儒（通说）","color":"main"},{"title":"拒绝长大","text":"文明的拒绝（通说）","color":"gold"},{"title":"纳粹化","text":"'普通家庭的'（B417）","color":"antagonist"},{"title":"金棕榈","text":"1979年电影（B417）","color":"family"}])},
{"id":"budengbuluoke","title":"布登勃洛克一家","original_title":"Buddenbrooks","region":"德国","era":"近代","era_detail":"20世纪初",
"genre":"长篇小说","genre_group":"小说","language":"德语","author_id":"tmann","author_name":"托马斯·曼",
"year_display":"1900年（Britannica B418：Buddenbrooks (1900)——1929诺奖之作）","year_sort":1900,
"background":["Britannica（B418）：四代家族与商号——'an artistic streak undermines later members' fitness for business and their vitality'。","Britannica（B418）：'a tender elegy for the old bourgeois virtues'（旧资产阶级美德的挽歌）。","Britannica（B418）：1929诺贝尔文学奖（B418）。"],
"outline":["（通说待核——B418未载剧情）布登勃洛克家四代的兴衰。","（通说待核）'艺术气质'对商人家族的侵蚀。"],
"characters":[{"name":"托马斯·布登勃洛克","identity":"第三代参议员","note":"（通说待核，B418未载）"},{"name":"汉诺","identity":"音乐少年","note":"（通说待核）"}],
"themes":["'旧资产阶级美德的挽歌'（B418）。",
 "'艺术气质'的侵蚀（B418：an artistic streak）。",
 "吕贝克商人社会的编年（通说待核）。"],
"influence":[{"text":"Britannica：1929诺奖（B418）。","source":"B418"},{"text":"Britannica：'a tender elegy'（B418）。","source":"B418"}],
"reading":{"difficulties":["四代编年的体量。","吕贝克商人社会。"],
 "editions":["《布登勃洛克一家》中译本（人民文学/译林等——通说待核）。","德文原版（公有领域状态待核）。"],
 "order":"曼成名作；后接《魔山》。"},
"pending":["托马斯/汉诺人名核对（通说）。","1900年出版细节待核。","副题（'一个家族的衰落'说）待核。"],
"sources":["B418"],"year_source":"B418","author_source":"B418","related_works":["mohou","fuluosihemofang","midengmamaqi"],
"svg":G("《布登勃洛克一家》家族衰亡图",[{"title":"四代","text":"家族的兴衰（通说）","color":"family"},{"title":"挽歌","text":"'旧资产阶级美德'（B418）","color":"gold"},{"title":"艺术气质","text":"侵蚀的种子（B418）","color":"antagonist"},{"title":"吕贝克","text":"商号的城（通说）","color":"main"}])},
{"id":"mohou","title":"魔山","original_title":"Der Zauberberg","region":"德国","era":"近代","era_detail":"20世纪20年代",
"genre":"长篇小说","genre_group":"小说","language":"德语","author_id":"tmann","author_name":"托马斯·曼",
"year_display":"1924年（Britannica B418：The Magic Mountain (1924)——'Castorp decides for life and service to his people'）","year_sort":1924,
"background":["Britannica（B418）：The Magic Mountain——'Castorp decides for life and service to his people'——达沃斯疗养院。","Britannica（B418）：曼——1929诺奖；1933离德。","题材（通说待核）：Hans Castorp 访表兄于疗养院——' abandon practical life'。"],
"outline":["（通说待核——B418未载剧情）达沃斯疗养院的'时间'与'疾病'。","（通说待核）纳夫塔与塞特姆布里尼的哲学对决（通说待核）。"],
"characters":[{"name":"汉斯·卡斯托尔普","identity":"年轻工程师","note":"（B418：Hans Castorp）"},{"name":"纳夫塔/塞特姆布里尼","identity":"思想的对手","note":"（通说待核）"}],
"themes":["'弃绝实际生活'（B418：abandons practical life）。",
 "'为他的人民与生活而决'（B418：decides for life and service to his people）。",
 "疗养院作为时代缩影（通说待核）。"],
"influence":[{"text":"Britannica：'Castorp decides for life...'（B418）。","source":"B418"},{"text":"Britannica：曼1929诺奖（B418 交叉）。","source":"B418"}],
"reading":{"difficulties":["'魔山'的哲学辩论。","一战前的欧洲思想史。"],
 "editions":["《魔山》中译本（人民文学等——通说待核）。","德文原版。"],
 "order":"曼巅峰之作；先读《布登勃洛克一家》。"},
"pending":["卡斯托尔普人名核对（B418已载）。","1924年出版细节待核。","'七年'疗养院时间待核。"],
"sources":["B418"],"year_source":"B418","author_source":"B418","related_works":["budengbuluoke","meiyougexingderen","moluoyi"],
"svg":G("《魔山》疗养院时代图",[{"title":"疗养院","text":"时代的缩影（通说）","color":"family"},{"title":"卡斯托尔普","text":"'决定为生活'（B418）","color":"main"},{"title":"哲学对决","text":"纳夫塔vs塞特姆布里尼（通说）","color":"antagonist"},{"title":"魔山","text":"时间的'魔法'（书名）","color":"gold"}])},
{"id":"huandiaowweini","title":"魂断威尼斯","original_title":"Der Tod in Venedig","region":"德国","era":"近代","era_detail":"20世纪10年代",
"genre":"中篇小说","genre_group":"小说","language":"德语","author_id":"tmann","author_name":"托马斯·曼",
"year_display":"1912年（Britannica B418：Death in Venice (1912)——'succumbs to an infatuation and the wish for death'）","year_sort":1912,
"background":["Britannica（B418）：Death in Venice——'succumbs to an infatuation and the wish for death' as disease spreads over Venice。","Britannica（B418）：曼——1929诺奖。","题材（通说待核）：作家阿申巴赫的威尼斯之旅——对少年塔齐奥的迷恋与霍乱。"],
"outline":["（通说待核——B418未载剧情）作家阿申巴赫的威尼斯之行。","（通说待核）霍乱的蔓延与'死亡之愿'。"],
"characters":[{"name":"阿申巴赫","identity":"作家","note":"（通说待核，B418未载）"},{"name":"塔齐奥","identity":"少年","note":"（通说待核）"}],
"themes":["'迷恋与死亡之愿'（B418：an infatuation and the wish for death）。",
 "美与毁灭（通说待核）。",
 "霍乱作为'时代的病'（通说待核）。"],
"influence":[{"text":"Britannica：'succumbs to an infatuation and the wish for death'（B418）。","source":"B418"},{"text":"Britannica：曼1929诺奖（B418 交叉）。","source":"B418"}],
"reading":{"difficulties":["'美'的哲学化。","威尼斯霍乱史（通说待核）。"],
 "editions":["《魂断威尼斯》中译名（《死于威尼斯》）待核。","德文原版。"],
 "order":"曼中篇首选；与《魔山》对读。"},
"pending":["阿申巴赫/塔齐奥人名核对（通说）。","1912年出版细节待核。","1971年电影（维斯康蒂说）待核。"],
"sources":["B418"],"year_source":"B418","author_source":"B418","related_works":["budengbuluoke","mohou","aimaa"],
"svg":G("《魂断威尼斯》死亡意愿图",[{"title":"威尼斯","text":"瘟疫的美（通说）","color":"family"},{"title":"迷恋","text":"'死亡之愿'（B418）","color":"main"},{"title":"塔齐奥","text":"美的化身（通说）","color":"gold"},{"title":"霍乱","text":"时代的病（通说）","color":"antagonist"}])},
# 零成本
{"id":"renshu","title":"人树","original_title":"The Tree of Man","region":"澳大利亚","era":"现当代","era_detail":"20世纪50年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"white","author_name":"帕特里克·怀特",
"year_display":"1955年（Britannica B359：The Tree of Man (1955)——'conception of Australia'之作）","year_sort":1955,
"background":["Britannica（B359）：The Tree of Man——与 Voss/Riders in the Chariot 并列——反映怀特的'conception of Australia'。","Britannica（B359）：'His style is dense with myth, symbol, and allegory.'","题材（通说待核）：斯坦与艾米的'人树'——澳洲乡村夫妇的一生。"],
"outline":["（通说待核——B359未载剧情）斯坦与艾米：从垦荒到'树'的成长。","（通说待核）乡村的日常与'神'的注视。"],
"characters":[{"name":"斯坦·帕克","identity":"垦荒者","note":"（通说待核，B359未载）"},{"name":"艾米","identity":"妻子","note":"（通说待核）"}],
"themes":["'澳大利亚的自我定义'（B359：growth and self-definition）。",
 "'人树'：生命与土地（书名语境——通说待核）。",
 "'神话、象征与寓言'（B359）。"],
"influence":[{"text":"Britannica：'conception of Australia'之作（B359）。","source":"B359"},{"text":"Britannica：1973诺奖（B359 交叉）。","source":"B359"}],
"reading":{"difficulties":["'密织'的文体（B359：dense with myth）。","澳洲垦荒史。"],
 "editions":["《人树》中译本（人民文学等——通说待核）。","英文原版。"],
 "order":"怀特代表作；与《沃斯》对读。"},
"pending":["斯坦/艾米人名核对（通说）。","1955年出版细节待核。","'人树'意象待核。"],
"sources":["B359"],"year_source":"B359","author_source":"B359","related_works":["vosi","dulidemen","renshu" if False else "nongmin"],
"svg":G("《人树》垦荒成长图",[{"title":"人树","text":"生命与土地（书名）","color":"gold"},{"title":"斯坦","text":"垦荒的一生（通说）","color":"main"},{"title":"艾米","text":"妻子的树（通说）","color":"family"},{"title":"神话","text":"'密织'的文体（B359）","color":"antagonist"}])},
{"id":"zhancheshangdechengke","title":"战车上的乘客","original_title":"Riders in the Chariot","region":"澳大利亚","era":"现当代","era_detail":"20世纪60年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"white","author_name":"帕特里克·怀特",
"year_display":"1961年（Britannica B359：Riders in the Chariot (1961)——'conception of Australia'之作）","year_sort":1961,
"background":["Britannica（B359）：Riders in the Chariot——怀特'conception of Australia'之作之一。","Britannica（B359）：'His deepest concern is for man's sense of isolation and his search for meaning.'","题材（通说待核）：四位'异类'共享'战车'的幻觉——犹太人/土著/清洗工/女画家。"],
"outline":["（通说待核）四位边缘人的'战车'幻象。","（通说待核）'以赛亚'战车的神秘解读（通说待核）。"],
"characters":[{"name":"四位'乘客'","identity":"异类","note":"（通说待核，B359未载）"}],
"themes":["'战车'的神秘共享（通说待核）。",
 "'孤离感与意义追寻'（B359）。",
 "多元的澳洲边缘（通说待核）。"],
"influence":[{"text":"Britannica：'conception of Australia'之作（B359）。","source":"B359"},{"text":"Britannica：'dense with myth, symbol, and allegory'（B359）。","source":"B359"}],
"reading":{"difficulties":["'战车'的神秘主义。","多视角的嵌套。"],
 "editions":["《战车上的乘客》中译名（《战车乘者》）待核。","英文原版。"],
 "order":"怀特进阶；与《人树》对读。"},
"pending":["四位乘客人名核对（通说）。","1961年出版细节待核。","'以赛亚'战车细节待核。"],
"sources":["B359"],"year_source":"B359","author_source":"B359","related_works":["vosi","renshu","xilarenzuoba"],
"svg":G("《战车上的乘客》神秘共享图",[{"title":"战车","text":"'乘客'的共享（B359）","color":"gold"},{"title":"四位","text":"边缘的异类（通说）","color":"main"},{"title":"孤离","text":"'意义追寻'（B359）","color":"family"},{"title":"神话","text":"密织的象征（B359）","color":"antagonist"}])},
{"id":"boluo","title":"波罗的海","original_title":"Östersjöar","region":"瑞典","era":"近代","era_detail":"20世纪70年代",
"genre":"组诗","genre_group":"诗歌","language":"瑞典语","author_id":"transtromer","author_name":"托马斯·特朗斯特罗默",
"year_display":"1974年（Britannica B377：Östersjöar (1974; Baltics)——'the Baltic coast...captured Tranströmer's imagination as a boy'）","year_sort":1974,
"background":["Britannica（B377）：Östersjöar——波罗的海海岸——'captured Tranströmer's imagination as a boy'——组诗。","Britannica（B377）：特朗斯特罗默——2011诺奖。","题材（通说待核）：波罗的海的历史与家族——外祖父的领航员。"],
"outline":["（通说待核）波罗的海的'散文诗'系列：家族与海岸。","（通说待核）'外祖父'的领航员岁月（通说待核）。"],
"characters":[{"name":"抒情'我'","identity":"海岸的孩子","note":"（B377 语系）"}],
"themes":["波罗的海的地理与历史（B377：Baltics）。",
 "家族史的海岸化（通说待核）。",
 "'简洁而共鸣'的语言（B377 交叉）。"],
"influence":[{"text":"Britannica：Östersjöar (1974)（B377）。","source":"B377"},{"text":"Britannica：2011诺奖（B377 交叉）。","source":"B377"}],
"reading":{"difficulties":["散文诗与组诗的混合。","波罗的海地理。"],
 "editions":["《波罗的海》中译名（《波罗的海》）待核。","瑞典文原版。"],
 "order":"特朗斯特罗默中期；与《十七首诗》对读。"},
"pending":["篇目结构核对（B377未载）。","1974年出版细节待核。","'外祖父'细节待核。"],
"sources":["B377"],"year_source":"B377","author_source":"B377","related_works":["shiqishoushi","wuguigu","huangliang"],
"svg":G("《波罗的海》海岸家族图",[{"title":"波罗的海","text":"海岸的记忆（B377）","color":"gold"},{"title":"组诗","text":"散文诗的混合（通说）","color":"main"},{"title":"外祖父","text":"领航员的岁月（通说）","color":"family"},{"title":"2011","text":"诺奖的回望（B377交叉）","color":"antagonist"}])},
{"id":"beiguondula","title":"悲伤的贡多拉","original_title":"Sorgegondolen","region":"瑞典","era":"现当代","era_detail":"20世纪90年代",
"genre":"诗集","genre_group":"诗歌","language":"瑞典语","author_id":"transtromer","author_name":"托马斯·特朗斯特罗默",
"year_display":"1996年（Britannica B377：Sorgegondolen (1996; Sorrow Gondola)——受李斯特 La lugubre gondola 启发）","year_sort":1996,
"background":["Britannica（B377）：Sorgegondolen——'inspired by Liszt's La lugubre gondola'——1990年中风后出版的诗集。","Britannica（B377）：1990年中风——'robbed him almost entirely of the ability to speak'——仍持续出版。","题材（通说待核）：中风后的'贡多拉'——语言的缩减与-death 预感。"],
"outline":["（通说待核）'悲伤贡多拉'：李斯特的同名曲启引。","（通说待核）中风后的'缩减'诗歌（B377 语境）。"],
"characters":[{"name":"抒情'我'","identity":"半失语的诗人","note":"（B377：stroke 语境）"}],
"themes":["'悲伤贡多拉'（书名——受李斯特启发——B377）。",
 "'缩减'的语言（B377：spare language 交叉）。",
 "死亡与记忆（通说待核）。"],
"influence":[{"text":"Britannica：Sorgegondolen (1996)——受李斯特启发（B377）。","source":"B377"},{"text":"Britannica：2011诺奖（B377 交叉）。","source":"B377"}],
"reading":{"difficulties":["中风后的语言缩减。","李斯特曲目的互文。"],
 "editions":["《悲伤的贡多拉》中译名待核。","瑞典文原版。"],
 "order":"特朗斯特罗默晚期；与《波罗的海》对读。"},
"pending":["1990中风细节核对（B377已载）。","1996年出版细节待核。","'贡多拉'与李斯特互文待核。"],
"sources":["B377"],"year_source":"B377","author_source":"B377","related_works":["shiqishoushi","boluodehai","ezhihua"],
"svg":G("《悲伤的贡多拉》贡多拉结构图",[{"title":"贡多拉","text":"悲伤的船（书名）","color":"gold"},{"title":"中风","text":"语言的缩减（B377）","color":"antagonist"},{"title":"李斯特","text":"音乐的启引（B377）","color":"family"},{"title":"诗","text":"'简约'的晚期（B377语系）","color":"main"}])},
{"id":"tailSite","title":"泰斯特先生","original_title":"Monsieur Teste","region":"法国","era":"近代","era_detail":"19世纪90年代",
"genre":"中篇小说","genre_group":"小说","language":"法语","author_id":"valery","author_name":"保尔·瓦雷里",
"year_display":"1896年（Britannica B405：La Soirée avec Monsieur Teste (1896)——Monsieur Teste——'an almost disembodied intellect'）","year_sort":1896,
"background":["Britannica（B405）：Monsieur Teste——'an almost disembodied intellect who knows but two values, the possible and the impossible'（几乎脱离肉体的智性——只知可能与不可能两值）。","Britannica（B405）：瓦雷里——'纯诗'理论家——La Jeune Parque 为其最伟大之诗（交叉）。","题材（通说待核）：泰斯特先生的'智性'肖像——'无肉体'的思想者。"],
"outline":["（通说待核）'与泰斯特先生夜谈'：纯粹智性的肖像。","（通说待核）泰斯特的两值：可能与不可能（B405）。"],
"characters":[{"name":"泰斯特先生","identity":"'无肉体'的智性","note":"（B405：almost disembodied intellect）"}],
"themes":["'脱离肉体的智性'（B405：almost disembodied intellect）。",
 "'可能与不可能'的两值（B405）。",
 "'纯智性'的虚构（通说待核）。"],
"influence":[{"text":"Britannica：'an almost disembodied intellect...'（B405）。","source":"B405"},{"text":"Britannica：'纯诗'理论（B405 交叉）。","source":"B405"}],
"reading":{"difficulties":["'智性'的肖像化。","'纯诗'与'纯智'的交叉。"],
 "editions":["《泰斯特先生》中译名（《与泰斯特先生夜谈》）待核。","法文原版（公有领域状态待核）。"],
 "order":"瓦雷里散文篇；与《海滨墓园》对读。"},
"pending":["1896年初版细节待核。","'泰斯特'原型说（波德莱尔/爱伦·坡——通说待核）。","'两值'细节待核。"],
"sources":["B405"],"year_source":"B405","author_source":"B405","related_works":["haibinmuyuan","mingyunvshen","leiyu"],
"svg":G("《泰斯特先生》智性结构图",[{"title":"泰斯特","text":"'无肉体的智性'（B405）","color":"main"},{"title":"两值","text":"'可能与不可能'（B405）","color":"gold"},{"title":"夜谈","text":"对话的形式（B405）","color":"family"},{"title":"纯诗","text":"理论的散文（B405交叉）","color":"antagonist"}])},
{"id":"muxingdeshi2","title":"铺满泥土的头盔","original_title":"Přílba hlíny","region":"捷克","era":"近代","era_detail":"20世纪40年代",
"genre":"诗集","genre_group":"诗歌","language":"捷克语","author_id":"seifert","author_name":"雅罗斯拉夫·塞弗尔特",
"year_display":"1945年（Britannica B386：Přílba hlíny (1945; A Helmetful of Earth)——诗集列表）","year_sort":1945,
"background":["Britannica（B386）：Přílba hlíny (1945; A Helmetful of Earth)——诗集列表。","Britannica（B386）：塞弗尔特——1984诺奖——'the first Czech'。","题材（通说待核）：二战刚结束的捷克——'泥土头盔'的战争记忆。"],
"outline":["（通说待核——B386未载篇目）战争刚结束的'泥土'哀歌。","（通说待核）布拉格的解放与失落。"],
"characters":[{"name":"抒情'我'","identity":"战争诗人","note":"（B386 语系）"}],
"themes":["'泥土头盔'的战争记忆（书名语境——通说待核）。",
 "1945年的捷克（B386 语境）。",
 "'纯诗'与战争的对位（B386 交叉）。"],
"influence":[{"text":"Britannica：Přílba hlíny (1945)（B386）。","source":"B386"},{"text":"Britannica：1984诺奖（B386 交叉）。","source":"B386"}],
"reading":{"difficulties":["二战捷克语境。","'泥土头盔'的隐喻。"],
 "editions":["《铺满泥土的头盔》中译名（《泥土头盔》）待核。","捷克文原版（公有领域状态待核）。"],
 "order":"塞弗尔特战争篇；与《披光》对读。"},
"pending":["1945年出版细节待核。","篇目核对（B386未载）。","'泥土头盔'隐喻待核。"],
"sources":["B386"],"year_source":"B386","author_source":"B386","related_works":["pishangguang","leishuizhongdechengshi","anhusiqu"],
"svg":G("《铺满泥土的头盔》战争哀歌图",[{"title":"头盔","text":"泥土的战争（书名）","color":"antagonist"},{"title":"1945","text":"解放与失落（通说）","color":"main"},{"title":"布拉格","text":"战后的抒情（通说）","color":"gold"},{"title":"1984","text":"诺奖的回望（B386交叉）","color":"family"}])},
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
            j['major_works'].append({"work_id": wid, "note": "（批87）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('tiepigu','grass','铁皮鼓'),('budengbuluoke','tmann','布登勃洛克一家'),('mohou','tmann','魔山'),('huandiaowweini','tmann','魂断威尼斯'),('renshu','white','人树'),('zhancheshangdechengke','white','战车上的乘客'),('boluo','transtromer','波罗的海'),('beiguondula','transtromer','悲伤的贡多拉'),('tailSite','valery','泰斯特先生'),('muxingdeshi2','seifert','铺满泥土的头盔')]:
    if wid in created:
        link(aid, wid, kw)

# 零成本女仆链接（genet B400）
link('genet', 'nvpu')
print('BATCH87 DONE')
