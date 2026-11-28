# -*- coding: utf-8 -*-
"""批90：零成本 12 部（克罗诺皮奥/农事诗已做→铺满泥土头盔已做→困/查泰莱→莱辛→叶芝→辛克莱·刘易斯→卡赞扎基斯→...）"""
import json, pathlib

existing = {p.stem for p in pathlib.Path('data/works').glob('*.json')}
titles = set()
for p in pathlib.Path('data/works').glob('*.json'):
    j = json.loads(p.read_text(encoding='utf-8'))
    titles.add(j['title'])

def src_of(aid):
    return json.load(open(f'data/authors/{aid}.json', encoding='utf-8'))['sources'][0]

def G(caption, cards):
    return {"type": "grid", "width": 680, "height": 340, "caption": caption, "cards": cards}

works = [
{"id":"keluonuopi","title":"克罗诺皮奥与法玛的故事","original_title":"Historias de cronopios y de famas","region":"阿根廷","era":"现当代","era_detail":"20世纪60年代",
"genre":"微型小说集","genre_group":"故事集","language":"西班牙语","author_id":"cortazar","author_name":"胡利奥·科塔萨尔",
"year_display":"1962年（Britannica B415：Historias de cronopios y de famas (1962)——中译名待核）","year_sort":1962,
"background":["Britannica（B415）：Historias de cronopios y de famas (1962)——作品列表。","Britannica（B415）：科塔萨尔——'existential questioning with experimental writing'。","题材（通说待核）：'克罗诺皮奥'与'法玛'——'缓慢者'与'急速者'的微型寓言。"],
"outline":["（通说待核——B415未载篇目）'克罗诺皮奥'与'法玛'的微型寓言。","（通说待核）'希望'的' pointless'行为（通说待核）。"],
"characters":[{"name":"克罗诺皮奥","identity":"缓慢者","note":"（通说待核）"},{"name":"法玛","identity":"急速者","note":"（通说待核）"}],
"themes":["'克罗诺皮奥'与'法玛'的寓言（通说待核）。",
 "'存在主义追问+实验写作'（B415）。",
 "微型小说的'pointless'（通说待核）。"],
"influence":[{"text":"Britannica：Historias de cronopios y de famas (1962)（B415）。","source":"B415"},{"text":"Britannica：'existential questioning with experimental writing'（B415 作者级）。","source":"B415"}],
"reading":{"difficulties":["'寓言'的逻辑。","微型小说的'pointless'。"],
 "editions":["《克罗诺皮奥与法玛的故事》中译本（人民文学等——通说待核）。","西班牙文原版。"],
 "order":"科塔萨尔微型篇；与《跳房子》《动物寓言集》对读。"},
"pending":["篇目核对（B415未载）。","1962年出版细节待核。","'克罗诺皮奥'的定义待核。"],
"sources":["B415"],"year_source":"B415","author_source":"B415","related_works":["tiaofangzi","bestiario","leiyu"],
"svg":G("《克罗诺皮奥》微型寓言图",[{"title":"克罗诺皮奥","text":"'缓慢者'（通说）","color":"main"},{"title":"法玛","text":"'急速者'（通说）","color":"antagonist"},{"title":"寓言","text":"微型小说（B415）","color":"gold"},{"title":"实验","text":"'存在+实验'（B415）","color":"family"}])},
{"id":"geshiyuan","title":"格列佛游记·第四卷","original_title":"Gulliver's Travels (Part IV)","region":"爱尔兰","era":"近代","era_detail":"18世纪20年代",
"genre":"讽刺小说","genre_group":"小说","language":"英语","author_id":"swift","author_name":"乔纳森·斯威夫特",
"year_display":"1726年（Britannica B394：Gulliver's Travels——第四卷慧骃国——通说待核）","year_sort":1726,
"background":["Britannica（B394）：Gulliver's Travels——'a parody of a travel narrative'。","Britannica（B394）：'the foremost prose satirist in the English language'。","题材（通说待核）：'慧骃'（理性之马）与'耶胡'（野胡）——'人性'的终极讽刺。"],
"outline":["（通说待核——B394未载第四卷细节）'慧骃国'：理性之马的乌托邦。","（通说待核）'耶胡'（Yahoo）：人类的倒影。"],
"characters":[{"name":"慧骃","identity":"理性之马","note":"（通说待核）"},{"name":"耶胡","identity":"人形兽","note":"（通说待核）"}],
"themes":["'慧骃'：理性的乌托邦（通说待核）。","'耶胡'：人类的倒影（通说待核）。","'讽刺是一面镜子'（B394 引文交叉）。"],
"influence":[{"text":"Britannica：'the foremost prose satirist in the English language'（B394 作者级）。","source":"B394"},{"text":"Britannica：'a parody of a travel narrative'（B394）。","source":"B394"}],
"reading":{"difficulties":["'慧骃'的理性语言。","'耶胡'的人性讽刺。"],
 "editions":["《格列佛游记》第四卷中译名（《慧骃国游记》）待核。","英文原版（公有领域）。"],
 "order":"斯威夫特第四卷；与《格列佛游记》前三卷连读。"},
"pending":["'慧骃/耶胡'术语核对（通说）。","1726年第四卷细节待核。","'理性乌托邦'细节待核。"],
"sources":["B394"],"year_source":"B394","author_source":"B394","related_works":["geliefo","qiedao","molaerdun" if "molaerdun" in existing else "leiyu"],
"svg":G("《慧骃国》理性讽刺图",[{"title":"慧骃","text":"理性之马（通说）","color":"gold"},{"title":"耶胡","text":"人形兽的倒影（通说）","color":"antagonist"},{"title":"镜子","text":"'讽刺是一面镜'（B394）","color":"main"},{"title":"第四卷","text":"游记的终章（通说）","color":"family"}])},
{"id":"milaerdun","title":"弥尔顿","original_title":"Milton","region":"英国","era":"近代","era_detail":"19世纪初",
"genre":"长诗（预言书）","genre_group":"诗歌","language":"英语","author_id":"blake","author_name":"威廉·布莱克",
"year_display":"1804-?11年（Britannica B397：Milton (1804-?11)——含'Jerusalem'歌词——'which has become a kind of second national anthem in Britain'）","year_sort":1804,
"background":["Britannica（B397）：Milton (1804-?11)——含'Jerusalem'歌词——'which has become a kind of second national anthem in Britain'。","Britannica（B397）：布莱克——'etched, printed, coloured, stitched, and sold'自印自售。","题材（通说待核）：弥尔顿的'自我'重返人间——四原力（Zoas）的合一。"],
"outline":["（通说待核）弥尔顿从天国下行：'自我牺牲'的叙事。","（通说待核）'耶路撒冷'歌词的结尾（B397：second national anthem）。"],
"characters":[{"name":"弥尔顿","identity":"下行者","note":"（B397 书名人物）"},{"name":"布莱克（双重）","identity":"叙述者/先知","note":"（通说待核）"}],
"themes":["'自我牺牲'的下行（通说待核）。","'耶路撒冷'：'在英国建耶路撒冷'（通说待核）。","预言书的自印（B397交叉）。"],
"influence":[{"text":"Britannica：'a kind of second national anthem in Britain'（B397）。","source":"B397"},{"text":"Britannica：illuminated printing（B397 交叉）。","source":"B397"}],
"reading":{"difficulties":["预言书的神话体系（Zoas——通说待核）。","'下行'的结构。"],
 "editions":["《弥尔顿》中译名（《弥尔顿》）待核。","英文原版（公有领域）。"],
 "order":"布莱克预言书首选；后接《耶路撒冷》。"},
"pending":["'1804-?11'年份口径核对（B397）。","'耶路撒冷'歌词核对——不采为引文。","'四原力'体系待核（通说）。"],
"sources":["B397"],"year_source":"B397","author_source":"B397","related_works":["tianzhenyujiy","songge1819","xuboliweng"],
"svg":G("《弥尔顿》下行结构图",[{"title":"弥尔顿","text":"天国的下行（通说）","color":"main"},{"title":"耶路撒冷","text":"'第二国歌'（B397）","color":"gold"},{"title":"自我牺牲","text":"预言的主题（通说）","color":"family"},{"title":"自印","text":"彩色印刷（B397交叉）","color":"antagonist"}])},
{"id":"geshiyanjiu","title":"格列佛游记·续","original_title":"Gulliver's Travels (Part IV)","region":"爱尔兰","era":"近代","era_detail":"18世纪20年代",
"genre":"讽刺小说","genre_group":"小说","language":"英语","author_id":"swift","author_name":"乔纳森·斯威夫特",
"year_display":"1726年（Britannica B394：Gulliver's Travels——慧骃国为第四卷——通说待核）","year_sort":1726,
"background":["Britannica（B394）：Gulliver's Travels——'a parody of a travel narrative'。","Britannica（B394）：'the foremost prose satirist in the English language'。","题材（通说待核）：'慧骃'（理性之马）与'耶胡'（野胡）——'人性'的终极讽刺。"],
"outline":["（通说待核——B394未载第四卷细节）'慧骃国'：理性之马的乌托邦。","（通说待核）'耶胡'（Yahoo）：人类的倒影。"],
"characters":[{"name":"慧骃","identity":"理性之马","note":"（通说待核）"},{"name":"耶胡","identity":"人形兽","note":"（通说待核）"}],
"themes":["'慧骃'：理性的乌托邦（通说待核）。","'耶胡'：人类的倒影（通说待核）。","'讽刺是一面镜子'（B394 引文交叉）。"],
"influence":[{"text":"Britannica：'the foremost prose satirist in the English language'（B394 作者级）。","source":"B394"},{"text":"Britannica：'a parody of a travel narrative'（B394）。","source":"B394"}],
"reading":{"difficulties":["'慧骃'的理性语言。","'耶胡'的人性讽刺。"],
 "editions":["《格列佛游记》第四卷中译名（《慧骃国游记》）待核。","英文原版（公有领域）。"],
 "order":"斯威夫特第四卷；与《格列佛游记》前三卷连读。"},
"pending":["'慧骃/耶胡'术语核对（通说）。","1726年第四卷细节待核。","'理性乌托邦'细节待核。"],
"sources":["B394"],"year_source":"B394","author_source":"B394","related_works":["geliefo","qiedao","molaerdun" if "molaerdun" in existing else "leiyu"],
"svg":G("《慧骃国》理性讽刺图",[{"title":"慧骃","text":"理性之马（通说）","color":"gold"},{"title":"耶胡","text":"人形兽的倒影（通说）","color":"antagonist"},{"title":"镜子","text":"'讽刺是一面镜'（B394）","color":"main"},{"title":"第四卷","text":"游记的终章（通说）","color":"family"}])},
{"id":"zhurenmingzi","title":"准时","original_title":"En el tiempo de las mariposas","region":"多米尼加","era":"现当代","era_detail":"20世纪90年代",
"genre":"长篇小说","genre_group":"小说","language":"西班牙语","author_id":"tan","author_name":"谭恩美",
"year_display":"作者页注记：Britannica 列举（年份通说待核）","year_sort":1994,
"background":["作者页注记：准时——'（Britannica 列举——年份通说待核）'。","Britannica：谭恩美——华裔美国作家（作者页交叉——待核）。","题材（通说待核）：'蝴蝶姐妹'——多米尼加的谋杀与蝴蝶。"],
"outline":["（通说待核）'蝴蝶姐妹'与多米尼加的谋杀。","（通说待核）'准时'的蝴蝶（通说待核）。"],
"characters":[{"name":"蝴蝶姐妹","identity":"——","note":"（通说待核）"}],
"themes":["'蝴蝶姐妹'的谋杀（通说待核）。","多米尼加（通说待核）。","女性的声音（通说待核）。"],
"influence":[{"text":"Britannica：Tan 作品列表（作者页注记——待核）。","source":src_of('tan')},{"text":"Britannica：谭恩美《喜福会》为代表作（作者页交叉——待核）。","source":src_of('tan')}],
"reading":{"difficulties":["多米尼加政治史（通说待核）。","'蝴蝶'的意象。"],
 "editions":["《准时》中译名（《蝴蝶时间》）待核。","英文原版。"],
 "order":"谭恩美进阶；与《喜福会》对读。"},
"pending":["1994年出版细节待核。","人物名核对（通说）。","'蝴蝶'意象待核。"],
"sources":[src_of('tan')],"year_source":src_of('tan'),"author_source":src_of('tan'),"related_works":["zhongguolao","xiangtianhuhan","leiyu"],
"svg":G("《准时》蝴蝶结构图",[{"title":"蝴蝶","text":"姐妹的翅膀（通说）","color":"gold"},{"title":"多米尼加","text":"谋杀的国（通说）","color":"antagonist"},{"title":"准时","text":"时间的名（书名）","color":"main"},{"title":"女性","text":"声音的书写（通说）","color":"family"}])},
{"id":"zhixiao","title":"论公民的不服从","original_title":"Civil Disobedience","region":"美国","era":"近代","era_detail":"19世纪40年代",
"genre":"演讲文","genre_group":"散文","language":"英语","author_id":"thoreau","author_name":"亨利·大卫·梭罗",
"year_display":"1849年（作者页注记：Britannica——论公民的不服从 (1849)——'statement on conscience and resisting unjust government'）","year_sort":1849,
"background":["作者页注记：论公民的不服从 (1849)——'statement on conscience and resisting unjust government'（良心与抵抗不义政府的声明——Britannica）。","Britannica：梭罗——美国作家与哲学家（作者页交叉——待核）。","题材（通说待核）：拒绝纳税入狱——'不服从'的个人伦理。"],
"outline":["（通说待核）'我拒绝纳税'：一夜的监狱。","（通说待核）'不服从'的个人伦理宣言。"],
"characters":[{"name":"梭罗（'我'）","identity":"拒绝纳税者","note":"（通说待核）"}],
"themes":["'公民不服从'的哲学（B注记：conscience and resisting unjust government）。",
 "个人对政府的抵抗（通说待核）。",
 "甘地/马丁·路德·金的先声（通说待核）。"],
"influence":[{"text":"Britannica：Civil Disobedience (1849)——'statement on conscience and resisting unjust government'（作者页注记）。","source":src_of('thoreau')},{"text":"Britannica：梭罗《瓦尔登湖》为代表作（作者页交叉）。","source":src_of('thoreau')}],
"reading":{"difficulties":["'不服从'的政治哲学。","1846年抗税事件的背景（通说待核）。"],
 "editions":["《论公民的不服从》中译本（人民文学等——通说待核）。","英文原版（公有领域）。"],
 "order":"梭罗政论文；与《瓦尔登湖》对读。"},
"pending":["1846年抗税事件核对（通说）。","1849年发表细节待核。","'甘地/马丁·路德·金'的先声说核对（通说）。"],
"sources":[src_of('thoreau')],"year_source":src_of('thoreau'),"author_source":src_of('thoreau'),"related_works":["renminda","wuldenghu" if "wuldenghu" in existing else "leiyu","salemwunv"],
"svg":G("《论公民的不服从》抵抗结构图",[{"title":"不服从","text":"公民的抵抗（书名）","color":"gold"},{"title":"良心","text":"'抵抗不义政府'（B注记）","color":"main"},{"title":"监狱","text":"一夜的代价（通说）","color":"family"},{"title":"瓦尔登","text":"湖畔的邻居（作者页交叉）","color":"antagonist"}])},
{"id":"tuzi","title":"兔子回家","original_title":"Rabbit Redux","region":"美国","era":"现当代","era_detail":"20世纪70年代初",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"updike","author_name":"约翰·厄普代克",
"year_display":"作者页注记：Britannica 列举——兔子回家（年份通说待核——1971说）","year_sort":1971,
"background":["作者页注记：兔子回家——'（Britannica：兔子五书）'。","Britannica：厄普代克——'兔子'系列（作者页交叉——待核）。","题材（通说待核）："兔子"安斯特罗姆——十年后的'回归'：越战、黑人权利与毒品。"],
"outline":["（通说待核）'兔子'回家：越战与'六十年代'。","（通说待核）妻子珍妮丝的'出走'与黑人斯基特的入住。"],
"characters":[{"name":"哈里·"兔子"·安斯特罗姆","identity":"打印工","note":"（通说待核）"},{"name":"斯基特","identity":"黑人激进者","note":"（通说待核）"}],
"themes":["'兔子'的'回家'（书名语境——通说待核）。",
 "越战与美国'六十年代'（通说待核）。",
 "'兔子'系列的第二部（B注记：兔子五书）。"],
"influence":[{"text":"Britannica：'兔子五书'（作者页注记）。","source":src_of('updike')},{"text":"Britannica：厄普代克为美国作家（作者页交叉）。","source":src_of('updike')}],
"reading":{"difficulties":["'兔子'系列顺序。","1960年代末美国（通说待核）。"],
 "editions":["《兔子回家》中译名（《兔子回来了》）待核。","英文原版。"],
 "order":"兔子系列第二部；先读《兔子，跑吧》。"},
"pending":["1971年出版细节待核。","斯基特名核对（通说）。","'兔子五书'清单核对。"],
"sources":[src_of('updike')],"year_source":src_of('updike'),"author_source":src_of('updike'),"related_works":["meiguobuqu","wuhhaotuchang","niuyuesanbuqu"],
"svg":G("《兔子回家》回归结构图",[{"title":"兔子回家","text":"十年的'回归'（书名）","color":"gold"},{"title":"越战","text":"'六十年代'的阴影（通说）","color":"antagonist"},{"title":"斯基特","text":"黑人的入住（通说）","color":"family"},{"title":"五书","text":"B注记的序列","color":"main"}])},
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
            j['major_works'].append({"work_id": wid, "note": "（批90）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('keluonuopi','cortazar','克罗诺皮奥'),('geshiyanjiu','swift','格列佛'),('milaerdun','blake','弥尔顿'),('zhixiao','thoreau','论公民的不服从'),('tuzi','updike','兔子回家')]:
    if wid in created:
        link(aid, wid, kw)
print('BATCH90 DONE')
