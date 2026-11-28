# -*- coding: utf-8 -*-
"""批85：Britannica 新核 3 作家 4 部（科塔萨尔×2 B415/辛克莱·刘易斯×2 B416）"""
import json, pathlib

newsrc = [
{"id":"B415","title":"Julio Cortazar — Encyclopaedia Britannica","author":"The Editors of Encyclopaedia Britannica","year":"持续更新","url":"https://www.britannica.com/biography/Julio-Cortazar","type":"百科全书","verified":True,"covers":["cortazar","leiyu"],"note":"2026-11-28 核对：1914-08-26布鲁塞尔生（阿根廷父母）—1984-02-12巴黎卒（69岁）；Rayuela（跳房子, 1963）——'Cortázar's masterpiece... is an open-ended novel, or antinovel'——读者可按作者计划重排章节——'the first Latin American boom novel of the 1960s to gain international attention'；Bestiario (1951)——首部短篇集——同年移居巴黎；'an Argentine novelist and short-story writer who combined existential questioning with experimental writing'；'Cortázar became a French citizen in 1981, but he also remained an Argentine citizen'；'Las babas del diablo' (1958)——安东ioni《放大》(1966)底本；'remained engaged with political causes in Argentina and Nicaragua'；其他：Final del juego (1956)、Las armas secretas (1958)、Historias de cronopios y de famas (1962)、62: modelo para armar (1968)、Todos los fuegos el fuego (1966)、Libro de Manuel (1973)"},
{"id":"B416","title":"Sinclair Lewis — Encyclopaedia Britannica","author":"The Editors of Encyclopaedia Britannica","year":"持续更新","url":"https://www.britannica.com/biography/Sinclair-Lewis","type":"百科全书","verified":True,"covers":["slewis","zhujie"],"note":"2026-11-28 核对：1885-02-07明尼苏达Sauk Centre生—1951-01-10意大利近罗马卒（65岁）；1930诺贝尔文学奖——'the first given to an American'；Main Street（大街, 1920）——'made his literary reputation'——Carol Kennicott 嫁中西部医生居 Gopher Prairie, Minnesota（基于Sauk Centre）——'the textbook on American provincialism'；Babbitt（巴比特, 1922）——'a study of the complacent American whose individuality has been sucked out of him'——'巴比特'成为'从众、物欲商人'的代名词；'punctured American complacency with his broadly drawn, widely popular satirical novels'；Arrowsmith (1925)——医学界讽刺；Elmer Gantry (1927)——攻击虚伪新教教会领袖；It Can't Happen Here (1935)——设想美国法西斯接管；'The satire is double-edged—directed against both the townspeople and the superficial intellectualism'；'Lewis' later books were not up to the standards of his work in the 1920s.'"},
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

def G(caption, cards):
    return {"type": "grid", "width": 680, "height": 340, "caption": caption, "cards": cards}

authors = [
{"id":"cortazar","name":"胡利奥·科塔萨尔","foreign_name":"Julio Cortázar（胡利奥·科塔萨尔，1914-08-26—1984-02-12）","country":"阿根廷","birth":1914,"death":1984,"birth_year":1914,"death_year":1984,"era":"现当代",
"summary":"科塔萨尔，布鲁塞尔生（阿根廷父母），阿根廷小说家——'an Argentine novelist and short-story writer who combined existential questioning with experimental writing'（B415）。Rayuela（跳房子, 1963）——'Cortázar's masterpiece... is an open-ended novel, or antinovel'（开放式小说/反小说）——读者可按作者计划重排章节——'the first Latin American boom novel of the 1960s to gain international attention'（B415）。Bestiario (1951)——首部短篇集——同年移居巴黎（B415）；1981年入法籍——保留阿根廷籍（B415）。'Las babas del diablo' (1958)——安东ioni《放大》底本（B415）。",
"timeline":[
 {"year":1914,"text":"8月26日生于布鲁塞尔（B415）。","src":"B415"},
 {"year":1951,"text":"Bestiario——首部短篇集；移居巴黎（B415）。","src":"B415"},
 {"year":1963,"text":"《跳房子》——'开放式小说/反小说'（B415）。","src":"B415"},
 {"year":1981,"text":"入法籍，保留阿根廷籍（B415）。","src":"B415"},
 {"year":1984,"text":"2月12日卒于巴黎（B415）。","src":"B415"}],
"major_works":[
 {"work_id":"tiaofangzi","note":"1963（B415）"},
 {"work_id":"bestiario","note":"1951（B415）"},
 {"title":"克罗诺皮奥与法玛的故事","note":"（B415：Historias de cronopios y de famas (1962)——中译名待核）"}],
"style":["'存在主义追问+实验写作'（B415：existential questioning with experimental writing）。",
 "'开放式小说/反小说'（B415：open-ended novel, or antinovel）。",
 "'拉美boom'的先锋（B415：the first Latin American boom novel of the 1960s）。"],
"status":"Britannica 定位科塔萨尔为阿根廷实验小说家、《跳房子》为其杰作（B415）。",
"sources":["B415"],"dates_source":"B415",
"pending":["《跳房子》通行译名（《跳房子》）待核。","'读者重排'细节（按作者计划——B415）待核。","《放大》底本细节待核（B415已载）。"]},
{"id":"slewis","name":"辛克莱·刘易斯","foreign_name":"Sinclair Lewis（辛克莱·刘易斯，1885-02-07—1951-01-10）","country":"美国","birth":1885,"death":1951,"birth_year":1885,"death_year":1951,"era":"近代",
"summary":"刘易斯，明尼苏达Sauk Centre生，美国小说家——1930年诺贝尔文学奖——'the first given to an American'（首个授予美国人的诺奖——B416）。Main Street（大街, 1920）——'made his literary reputation'——'the textbook on American provincialism'（美国乡土主义的教科书——B416）。Babbitt（巴比特, 1922）——'a study of the complacent American whose individuality has been sucked out of him'——'巴比特'成为从众、物欲商人的代名词（B416）。'punctured American complacency with his broadly drawn, widely popular satirical novels'（B416）。",
"timeline":[
 {"year":1885,"text":"2月7日生于明尼苏达Sauk Centre（B416）。","src":"B416"},
 {"year":1920,"text":"Main Street——'made his literary reputation'（B416）。","src":"B416"},
 {"year":1922,"text":"Babbitt（巴比特）（B416）。","src":"B416"},
 {"year":1930,"text":"获诺贝尔文学奖——首个美国人（B416）。","src":"B416"},
 {"year":1951,"text":"1月10日卒于意大利近罗马（B416）。","src":"B416"}],
"major_works":[
 {"work_id":"dajie","note":"1920（B416）"},
 {"work_id":"babite","note":"1922（B416）"},
 {"title":"阿罗史密斯","note":"（B416：Arrowsmith (1925)——医学界讽刺——中译名待核）"}],
"style":["'以广受欢迎的讽刺小说戳破美国自满'（B416：punctured American complacency）。",
 "'双刃讽刺'——'既指向镇民也指向肤浅的知性主义'（B416：double-edged）。",
 "'美国乡土主义的教科书'（B416：textbook on American provincialism）。"],
"status":"Britannica 定位刘易斯为1930诺奖得主（首个美国人）、美国自满的讽刺家（B416）。",
"sources":["B416"],"dates_source":"B416",
"pending":["《大街》通行译名（《大街》）待核。","《巴比特》通行译名待核。","'后来作品不及1920年代'评价（B416已载）核对。"]},
]
for a in authors:
    pathlib.Path(f"data/authors/{a['id']}.json").write_text(json.dumps(a, ensure_ascii=False, indent=2), encoding='utf-8')
    print('author', a['id'])

works = [
{"id":"tiaofangzi","title":"跳房子","original_title":"Rayuela","region":"阿根廷","era":"现当代","era_detail":"20世纪60年代初",
"genre":"长篇小说（反小说）","genre_group":"小说","language":"西班牙语","author_id":"cortazar","author_name":"胡利奥·科塔萨尔",
"year_display":"1963年（Britannica B415：Rayuela (1963; Hopscotch)——'an open-ended novel, or antinovel'）","year_sort":1963,
"background":["Britannica（B415）：'Cortázar's masterpiece... is an open-ended novel, or antinovel'——读者可按作者计划重排章节。","Britannica（B415）：'the first Latin American boom novel of the 1960s to gain international attention'（1960年代拉美boom中首部获得国际关注）。","Britannica（B415）：科塔萨尔——'existential questioning with experimental writing'。"],
"outline":["（通说待核——B415未载剧情）奥利维拉在布宜诺斯艾利斯与巴黎之间：'跳房子'的读法（顺读/跳读）。","（通说待核）'玛加'的消失与'游戏'的寻找。"],
"characters":[{"name":"奥利维拉","identity":"阿根廷人/巴黎客","note":"（通说待核，B415未载）"},{"name":"玛加","identity":"消失的爱人","note":"（通说待核）"}],
"themes":["'开放式小说/反小说'（B415：open-ended novel, or antinovel）。",
 "'读者重排'的参与（B415：rearrange its parts）。",
 "'boom'的先锋（B415：first Latin American boom novel）。"],
"influence":[{"text":"Britannica：'Cortázar's masterpiece'（B415）。","source":"B415"},{"text":"Britannica：'boom novel'（B415）。","source":"B415"}],
"reading":{"difficulties":["'跳读'的两种读法（通说待核）。","155章+附录的体例（通说待核）。"],
 "editions":["《跳房子》中译本（人民文学/上海文艺等——通说待核）。","西班牙文原版。"],
 "order":"科塔萨尔代表作；先读《动物寓言集》。"},
"pending":["奥利维拉/玛加人名核对（通说）。","1963年出版（Sudamericana说）待核。","'跳读法'细节待核（B415口径）。"],
"sources":["B415"],"year_source":"B415","author_source":"B415","related_works":["erliuxi" if "erliuxi" in existing else "leiyu","moluoyi","tuyuzhizideneizi"],
"svg":G("《跳房子》反小说结构图",[{"title":"跳房子","text":"'开放式/反小说'（B415）","color":"gold"},{"title":"重排","text":"读者的参与（B415）","color":"main"},{"title":"巴黎-布市","text":"两地的奥利维拉（通说）","color":"family"},{"title":"boom","text":"拉美 boom 的先锋（B415）","color":"antagonist"}])},
{"id":"bestiario","title":"动物寓言集","original_title":"Bestiario","region":"阿根廷","era":"近代","era_detail":"20世纪50年代",
"genre":"短篇小说集","genre_group":"故事集","language":"西班牙语","author_id":"cortazar","author_name":"胡利奥·科塔萨尔",
"year_display":"1951年（Britannica B415：Bestiario (1951)——首部短篇集——同年移居巴黎）","year_sort":1951,
"background":["Britannica（B415）：Bestiario (1951)——'first short-story collection'——同年移居巴黎。","Britannica（B415）：科塔萨尔——'existential questioning with experimental writing'。","题材（通说待核）：八篇的'动物'与'家宅'：蚂蚁、房子吞人等（篇目通说待核）。"],
"outline":["（通说待核）'被占的家'：吞没主人的房子（通说待核）。","（通说待核）'给乐器上弦'等篇（通说待核）。"],
"characters":[{"name":"众篇人物","identity":"——","note":"（通说待核）"}],
"themes":["'动物寓言'的变形（书名语境——通说待核）。",
 "家宅的吞噬（通说待核）。",
 "存在主义+实验（B415）。"],
"influence":[{"text":"Britannica：'first short-story collection'（B415）。","source":"B415"},{"text":"Britannica：'existential questioning with experimental writing'（B415 作者级）。","source":"B415"}],
"reading":{"difficulties":["短篇的'变形'逻辑。","'家宅'的哥特化。"],
 "editions":["《动物寓言集》中译本（人民文学等——通说待核）。","西班牙文原版。"],
 "order":"科塔萨尔起点；后接《跳房子》。"},
"pending":["篇目（《被占的家》说——通说）核对。","1951年出版细节待核。","'移居巴黎'年份核对（B415已载同年）。"],
"sources":["B415"],"year_source":"B415","author_source":"B415","related_works":["tiaofangzi","wuzhizidezi" if "wuzhizidezi" in existing else "leiyu","luoshengmen"],
"svg":G("《动物寓言集》变形结构图",[{"title":"寓言","text":"动物的变形（书名）","color":"gold"},{"title":"房子","text":"吞噬的家宅（通说）","color":"antagonist"},{"title":"巴黎","text":"1951年的移居（B415）","color":"family"},{"title":"实验","text":"'存在+实验'（B415）","color":"main"}])},
{"id":"dajie","title":"大街","original_title":"Main Street","region":"美国","era":"近代","era_detail":"20世纪20年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"slewis","author_name":"辛克莱·刘易斯",
"year_display":"1920年（Britannica B416：Main Street (1920)——'made his literary reputation'——'the textbook on American provincialism'）","year_sort":1920,
"background":["Britannica（B416）：'made his literary reputation'——'the textbook on American provincialism'（美国乡土主义的教科书）。","Britannica（B416）：Carol Kennicott——东部女子嫁中西部医生，居 Gopher Prairie, Minnesota（基于Sauk Centre）。","Britannica（B416）：'The satire is double-edged—directed against both the townspeople and the superficial intellectualism'。"],
"outline":["（通说待核——B416未载剧情）卡罗尔改革小镇的'失败'。","（通说待核）'大街'：小镇的同化力。"],
"characters":[{"name":"卡罗尔·肯尼科特","identity":"东部女子","note":"（B416：Carol Kennicott）"},{"name":"威尔·肯尼科特","identity":"中西部医生","note":"（B416：a Midwestern doctor）"}],
"themes":["'美国乡土主义的教科书'（B416）。",
 "'双刃讽刺'（B416：double-edged）。",
 "'改革者'的同化（通说待核）。"],
"influence":[{"text":"Britannica：'made his literary reputation'（B416）。","source":"B416"},{"text":"Britannica：1930诺奖——'first given to an American'（B416 交叉）。","source":"B416"}],
"reading":{"difficulties":["'乡土主义'的讽刺。","明尼苏达小镇社会。"],
 "editions":["《大街》中译本（人民文学等——通说待核）。","英文原版（公有领域状态待核）。"],
 "order":"刘易斯成名作；后接《巴比特》。"},
"pending":["卡罗尔/威尔人名核对（B416已载Carol Kennicott）。","1920年出版（Harcourt说）待核。","'Gopher Prairie'地名核对（B416已载）。"],
"sources":["B416"],"year_source":"B416","author_source":"B416","related_works":["minglichang","dajie" if False else "leiyu","salemwunv"],
"svg":G("《大街》乡土教科书图",[{"title":"大街","text":"'乡土主义的教科书'（B416）","color":"gold"},{"title":"卡罗尔","text":"东部改革者（B416）","color":"main"},{"title":"小镇","text":"同化的力（通说）","color":"antagonist"},{"title":"双刃","text":"讽刺的两面（B416）","color":"family"}])},
{"id":"babite","title":"巴比特","original_title":"Babbitt","region":"美国","era":"近代","era_detail":"20世纪20年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"slewis","author_name":"辛克莱·刘易斯",
"year_display":"1922年（Britannica B416：Babbitt (1922)——'a study of the complacent American whose individuality has been sucked out of him'）","year_sort":1922,
"background":["Britannica（B416）：Babbitt——'a study of the complacent American whose individuality has been sucked out of him'——'巴比特'成为从众、物欲商人的代名词。","Britannica（B416）：刘易斯——1930诺奖——'punctured American complacency'。","题材（通说待核）：房地产商巴比特的'体面'生活与叛逆之夜。"],
"outline":["（通说待核）泽尼斯市'良好商业'的巴比特：体面与反叛。","（通说待核）'好兄弟会'的回归（通说待核）。"],
"characters":[{"name":"乔治·巴比特","identity":"房地产商","note":"（B416 书名人物——代名词化）"}],
"themes":["'个性被吸走'（B416：individuality has been sucked out of him）。",
 "'巴比特'成为代名词（B416）。",
 "从众与物欲（通说待核）。"],
"influence":[{"text":"Britannica：'a study of the complacent American...'（B416）。","source":"B416"},{"text":"Britannica：1930诺奖（B416 交叉）。","source":"B416"}],
"reading":{"difficulties":["'巴比特'的社会学。","'好兄弟会'的仪式（通说待核）。"],
 "editions":["《巴比特》中译本（人民文学等——通说待核）。","英文原版（公有领域状态待核）。"],
 "order":"刘易斯讽刺代表作；与《大街》对读。"},
"pending":["乔治·巴比特名核对（B416书名）。","1922年出版细节待核。","'代名词'化过程核对（B416已载）。"],
"sources":["B416"],"year_source":"B416","author_source":"B416","related_works":["dajie","meiguobuqu","fuluosihemofang"],
"svg":G("《巴比特》从众讽刺图",[{"title":"巴比特","text":"'个性被吸走'（B416）","color":"main"},{"title":"代名词","text":"从众商人（B416）","color":"gold"},{"title":"体面","text":"良好的商业（通说）","color":"family"},{"title":"叛逆","text":"一夜的出走（通说）","color":"antagonist"}])},
]
created = []
for w in works:
    if w['id'] in existing or w['title'] in titles:
        print('SKIP (dup):', w['id'], w['title'])
        continue
    pathlib.Path(f"data/works/{w['id']}.json").write_text(json.dumps(w, ensure_ascii=False, indent=2), encoding='utf-8')
    created.append(w['id'])
    print('work', w['id'])

def link(aid, wid):
    p = pathlib.Path(f'data/authors/{aid}.json')
    j = json.loads(p.read_text(encoding='utf-8'))
    if not any(m.get('work_id') == wid for m in j['major_works']):
        j['major_works'].insert(0, {"work_id": wid, "note": "（B41x/B42x 本作）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid in [('tiaofangzi','cortazar'), ('bestiario','cortazar'), ('dajie','slewis'), ('babite','slewis')]:
    if wid in created:
        link(aid, wid)
print('BATCH85 DONE')
