# -*- coding: utf-8 -*-
"""批91：零成本 12 部（猫与鼠/狗年月/一个温和的建议/阿罗史密斯/生命的悲剧意识/圣曼努埃尔/接骨师之女/巴里·林登/势利者集/稼轩长短句/塔/桴鼓集）"""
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
{"id":"maoyushu","title":"猫与鼠","original_title":"Katz und Maus","region":"德国","era":"现当代","era_detail":"20世纪60年代",
"genre":"中篇小说","genre_group":"小说","language":"德语","author_id":"grass","author_name":"君特·格拉斯",
"year_display":"1961年（Britannica B417：Katz und Maus (1961)——但泽三部曲之二）","year_sort":1961,
"background":["Britannica（B417）：但泽三部曲之二（铁皮鼓/猫与鼠/狗年月）。","Britannica（B417）：'the literary spokesman for the German generation that grew up in the Nazi era'。","题材（通说待核）：约阿希姆与'猫与鼠'的游戏——战争中的少年英雄梦。"],
"outline":["（通说待核——B417未载剧情）约阿希姆的'喉结'崇拜与海军梦。","（通说待核）'猫与鼠'：追逐与被追逐的少年游戏。"],
"characters":[{"name":"约阿希姆·马尔斯查特","identity":"少年/海军梦","note":"（通说待核，B417未载）"},{"name":"皮尔科·马尔斯查特","identity":"叙述者","note":"（通说待核）"}],
"themes":["'猫与鼠'的少年游戏（书名语境——通说待核）。",
 "'普通家庭的纳粹化'（B417交叉）。",
 "英雄崇拜的幻灭（通说待核）。"],
"influence":[{"text":"Britannica：但泽三部曲之二（B417）。","source":"B417"},{"text":"Britannica：'conscience of his generation'（B417交叉）。","source":"B417"}],
"reading":{"difficulties":["但泽三部曲顺序。","'喉结'的象征。"],
 "editions":["《猫与鼠》中译本（人民文学等——通说待核）。","德文原版。"],
 "order":"但泽三部曲之二；先读《铁皮鼓》。"},
"pending":["约阿希姆/皮尔科人名核对（通说）。","1961年出版细节待核。","'喉结'象征待核。"],
"sources":["B417"],"year_source":"B417","author_source":"B417","related_works":["tiepigu","meiguobuqu","dajie"],
"svg":G("《猫与鼠》少年游戏图",[{"title":"猫与鼠","text":"追逐的少年（书名）","color":"gold"},{"title":"约阿希姆","text":"海军的英雄梦（通说）","color":"main"},{"title":"纳粹化","text":"'普通家庭'（B417）","color":"antagonist"},{"title":"三部曲","text":"但泽之二（B417）","color":"family"}])},
{"id":"gounianyue","title":"狗年月","original_title":"Hundejahre","region":"德国","era":"现当代","era_detail":"20世纪60年代",
"genre":"长篇小说","genre_group":"小说","language":"德语","author_id":"grass","author_name":"君特·格拉斯",
"year_display":"1963年（Britannica B417：Hundejahre (1963)——但泽三部曲之三）","year_sort":1963,
"background":["Britannica（B417）：但泽三部曲之三。","Britannica（B417）：'the creeping Nazification of average families'。","题材（通说待核）：三视角——布劳克塞尔/埃德/瓦尔特——纳粹岁月的狗年月。"],
"outline":["（通说待核——B417未载剧情）三视角的纳粹岁月编年。","（通说待核）'狗'与'人'的类比（通说待核）。"],
"characters":[{"name":"布劳克塞尔","identity":"交卷厂老板","note":"（通说待核）"},{"name":"埃德","identity":"黑人鼓手","note":"（通说待核）"}],
"themes":["'狗年月'：纳粹岁月（通说待核）。",
 "'普通家庭的纳粹化'（B417）。",
 "三视角的编年结构（通说待核）。"],
"influence":[{"text":"Britannica：但泽三部曲之三（B417）。","source":"B417"},{"text":"Britannica：1999诺奖（B417交叉）。","source":"B417"}],
"reading":{"difficulties":["三视角结构。","但泽三部曲的完整叙事。"],
 "editions":["《狗年月》中译本（人民文学等——通说待核）。","德文原版。"],
 "order":"但泽三部曲之三；连读《铁皮鼓》《猫与鼠》。"},
"pending":["布劳克塞尔/埃德人名核对（通说）。","1963年出版细节待核。","'狗'意象待核。"],
"sources":["B417"],"year_source":"B417","author_source":"B417","related_works":["tiepigu","maoyushu","dajie"],
"svg":G("《狗年月》纳粹岁月图",[{"title":"狗年月","text":"纳粹的岁月（书名）","color":"antagonist"},{"title":"三视角","text":"布劳克塞尔/埃德/瓦尔特（通说）","color":"main"},{"title":"但泽","text":"三部曲的终点（B417）","color":"gold"},{"title":"良知","text":"'一代人的良知'（B417交叉）","color":"family"}])},
{"id":"yiwenhedejianyi","title":"一个温和的建议","original_title":"A Modest Proposal","region":"爱尔兰","era":"近代","era_detail":"18世纪20年代末",
"genre":"讽刺短论","genre_group":"散文","language":"英语","author_id":"swift","author_name":"乔纳森·斯威夫特",
"year_display":"1729年（Britannica B394：'A Modest Proposal' (1729)——讽刺短论）","year_sort":1729,
"background":["Britannica（B394）：'suggests living conditions in Ireland could be improved by butchering the children of poor Irish citizens and selling them as food'——极端讽刺。","Britannica（B394）：'the foremost prose satirist in the English language'。","题材（通说待核）：1729年爱尔兰饥荒——'温和'的'食婴'建议。"],
"outline":["（通说待核——B394未载细节）'温和的建议'：极端讽刺批判英格兰剥削。","（通说待核）数字化的'理性'论证反衬非人道。"],
"characters":[{"name":"Proposer（'我'）","identity":"假想的'理性'建议者","note":"（通说待核）"}],
"themes":["'温和'的极端反讽（B394）。",
 "英格兰对爱尔兰的剥削（B394：exploitation）。",
 "'理性'论证的非人道（通说待核）。"],
"influence":[{"text":"Britannica：'suggests...butchering the children...'（B394）。","source":"B394"},{"text":"Britannica：'foremost prose satirist'（B394 作者级）。","source":"B394"}],
"reading":{"difficulties":["极端讽刺的'严肃'语气。","1729年爱尔兰饥荒。"],
 "editions":["《一个温和的建议》中译本（《温和的建议》）待核。","英文原版（公有领域）。"],
 "order":"斯威夫特散文巅峰；与《格列佛游记》对读。"},
"pending":["1729年发表细节待核。","'食婴建议'细节核对（B394已载）。","'数字统计'的反讽细节待核。"],
"sources":["B394"],"year_source":"B394","author_source":"B394","related_works":["geliefo","yizhongwende","qiedao"],
"svg":G("《一个温和的建议》讽刺结构图",[{"title":"温和","text":"极端的反讽（B394）","color":"gold"},{"title":"食婴","text":"'理性'的荒谬（通说）","color":"antagonist"},{"title":"爱尔兰","text":"饥荒的土地（通说）","color":"main"},{"title":"讽刺","text":"最伟大的散文讽刺家（B394）","color":"family"}])},
{"id":"aluosimisi","title":"阿罗史密斯","original_title":"Arrowsmith","region":"美国","era":"近代","era_detail":"20世纪20年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"slewis","author_name":"辛克莱·刘易斯",
"year_display":"1925年（Britannica B416：Arrowsmith (1925)——'satire of the medical profession'）","year_sort":1925,
"background":["Britannica（B416）：Arrowsmith——'satire of the medical profession'（医学界的讽刺）。","Britannica（B416）：刘易斯——1930诺奖——'punctured American complacency'。","题材（通说待核）：马丁·阿罗史密斯的科学理想与商业妥协。"],
"outline":["（通说待核——B416未载剧情）医学理想主义与商业社会的冲突。","（通说待核）'纯粹科学'的追求与'出售'的诱惑。"],
"characters":[{"name":"马丁·阿罗史密斯","identity":"医生/科学家","note":"（通说待核，B416未载）"}],
"themes":["医学界的讽刺（B416：satire of the medical profession）。",
 "科学理想vs商业现实（通说待核）。",
 "'纯科学'的追求（通说待核）。"],
"influence":[{"text":"Britannica：'satire of the medical profession'（B416）。","source":"B416"},{"text":"Britannica：1930诺奖（B416 交叉）。","source":"B416"}],
"reading":{"difficulties":["1920年代美国医学界。","科学伦理的讽刺。"],
 "editions":["《阿罗史密斯》中译名（《阿罗史密斯》）待核。","英文原版（公有领域状态待核）。"],
 "order":"刘易斯科学篇；与《大街》《巴比特》对读。"},
"pending":["马丁·阿罗史密斯人名核对（通说）。","1925年出版（Harcourt说）待核。","普利策奖拒绝说待核（通说）。"],
"sources":["B416"],"year_source":"B416","author_source":"B416","related_works":["dajie","babite","meiguobuqu"],
"svg":G("《阿罗史密斯》医学讽刺图",[{"title":"医学","text":"'科学'的讽刺（B416）","color":"gold"},{"title":"阿罗史密斯","text":"理想的追求（通说）","color":"main"},{"title":"商业","text":"妥协的诱惑（通说）","color":"antagonist"},{"title":"1930诺奖","text":"B416 交叉","color":"family"}])},
{"id":"shengmingdebeiju","title":"生命的悲剧意识","original_title":"Del sentimiento trágico de la vida","region":"西班牙","era":"近代","era_detail":"20世纪10年代",
"genre":"哲学论著","genre_group":"散文","language":"西班牙语","author_id":"unamuno","author_name":"米格尔·德·乌纳穆诺",
"year_display":"1913年（Britannica B358：Del sentimiento trágico de la vida (1913)——'stressed the vital role spiritual anxiety plays in driving man to live the fullest possible life'）","year_sort":1913,
"background":["Britannica（B358）：Del sentimiento trágico de la vida——'stressed the vital role spiritual anxiety plays in driving man to live the fullest possible life'（精神焦虑驱动人活到极致——B358）。","Britannica（B358）：'an early existentialist who concerned himself largely with the tension between intellect and emotion, faith and reason'。","题材（通说待核）：《生命的悲剧意识》——不朽的渴望与理性的否定。"],
"outline":["（通说待核——B358未载细节）'不朽的渴望被理性否定，只能靠信仰满足——张力导致无尽的痛苦'（B358）。","（通说待核）'堂吉诃德'作为西班牙的灵魂。"],
"characters":[{"name":"（哲学论著无人物）","identity":"——","note":"哲学散文"}],
"themes":["'精神焦虑驱动人活到极致'（B358）。",
 "'理性与信仰的张力'（B358：intellect and emotion, faith and reason）。",
 "'早期存在主义'（B358：an early existentialist）。"],
"influence":[{"text":"Britannica：'stressed the vital role spiritual anxiety...'（B358）。","source":"B358"},{"text":"Britannica：'an early existentialist'（B358 作者级）。","source":"B358"}],
"reading":{"difficulties":["'悲剧意识'的哲学概念。","天主教与理性主义的张力。"],
 "editions":["《生命的悲剧意识》中译本（人民文学等——通说待核）。","西班牙文原版（公有领域状态待核）。"],
 "order":"乌纳穆诺哲学首选；与《阿贝尔·桑切斯》对读。"},
"pending":["1913年出版细节待核。","'不朽渴望'论细节核对（B358已载）。","'早期存在主义'评价核对。"],
"sources":["B358"],"year_source":"B358","author_source":"B358","related_works":["abeiersangchensi","ganshanglvxing","moluoyi"],
"svg":G("《生命的悲剧意识》张力结构图",[{"title":"不朽的渴望","text":"信仰的满足（B358）","color":"gold"},{"title":"理性","text":"'否定的力量'（B358）","color":"antagonist"},{"title":"张力","text":"无尽的痛苦（B358）","color":"main"},{"title":"悲剧","text":"生命的意识（书名）","color":"family"}])},
{"id":"shengmanunuer","title":"圣曼努埃尔·布埃诺，殉道者","original_title":"San Manuel Bueno, mártir","region":"西班牙","era":"近代","era_detail":"20世纪30年代",
"genre":"中篇小说","genre_group":"小说","language":"西班牙语","author_id":"unamuno","author_name":"米格尔·德·乌纳穆诺",
"year_display":"1933年（Britannica B358：San Manuel Bueno, mártir (1933)——'the story of an unbelieving priest'）","year_sort":1933,
"background":["Britannica（B358）：'the story of an unbelieving priest'（一个不信神的教士的故事——B358）。","Britannica（B358）：乌纳穆诺——'the tension between intellect and emotion, faith and reason'。","题材（通说待核）：不信神却做神父——'信仰'的表演与村民的幸福。"],
"outline":["（通说待核——B358未载剧情）圣曼努埃尔：不信神但行善的教士。","（通说待核）'殉道者'：为村民的幸福而活的谎言。"],
"characters":[{"name":"曼努埃尔","identity":"教士","note":"（B358：unbelieving priest——通说待核）"}],
"themes":["'不信神的教士'（B358：unbelieving priest）。",
 "'信仰'的表演与'善'的实践（通说待核）。",
 "殉道者的悖论（书名语境——通说待核）。"],
"influence":[{"text":"Britannica：'the story of an unbelieving priest'（B358）。","source":"B358"},{"text":"Britannica：'early existentialist'（B358 作者级）。","source":"B358"}],
"reading":{"difficulties":["'信仰'与'真诚'的悖论。","西班牙乡村天主教。"],
 "editions":["《圣曼努埃尔·布埃诺》中译名（《圣曼努埃尔·布埃诺，殉道者》）待核。","西班牙文原版。"],
 "order":"乌纳穆诺晚期杰作。"},
"pending":["曼努埃尔名核对（B358已载）。","1933年出版细节待核。","'殉道者'细节待核。"],
"sources":["B358"],"year_source":"B358","author_source":"B358","related_works":["abeiersangchensi","shengmingdebeiju","ganshanglvxing"],
"svg":G("《圣曼努埃尔》悖论结构图",[{"title":"曼努埃尔","text":"不信神的教士（B358）","color":"main"},{"title":"信仰","text":"表演的'善'（通说）","color":"gold"},{"title":"悖论","text":"殉道者的代价（通说）","color":"antagonist"},{"title":"村庄","text":"幸福与真相（通说）","color":"family"}])},
{"id":"jieguushizhin","title":"接骨师之女","original_title":"The Bonesetter's Daughter","region":"美国","era":"现当代","era_detail":"21世纪初",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"tan","author_name":"谭恩美",
"year_display":"2001年（作者页注记：Britannica 列举——接骨师之女 (2001)）","year_sort":2001,
"background":["作者页注记：接骨师之女——'（Britannica 列举）'。","Britannica：谭恩美——华裔美国作家（作者页交叉——待核）。","题材（通说待核）：露琳与中国家族三代女性的记忆。"],
"outline":["（通说待核）露琳与母亲：记忆的传承与阿尔茨海默（通说待核）。","（通说待核）'接骨师'家族的中国往事（通说待核）。"],
"characters":[{"name":"露琳","identity":"华裔美国人","note":"（通说待核）"},{"name":" Precious Auntie","identity":"保姆/家族记忆","note":"（通说待核）"}],
"themes":["三代女性的记忆（通说待核）。",
 "华裔美国身份（作者页交叉）。",
 "'接骨师'的手艺传承（通说待核）。"],
"influence":[{"text":"Britannica：The Bonesetter's Daughter (2001)（作者页注记）。","source":src_of('tan')},{"text":"Britannica：《喜福会》为成名作（作者页交叉）。","source":src_of('tan')}],
"reading":{"difficulties":["三代叙事的切换。","中国家族术语。"],
 "editions":["《接骨师之女》中译本（人民文学等——通说待核）。","英文原版。"],
 "order":"谭恩美第二作；先读《喜福会》。"},
"pending":["露琳/Precious Auntie人名核对（通说）。","2001年出版细节待核。","'接骨师'背景待核。"],
"sources":[src_of('tan')],"year_source":src_of('tan'),"author_source":src_of('tan'),"related_works":["zhongguolao","nvyongshi" if "nvyongshi" in existing else "leiyu","leiyu"],
"svg":G("《接骨师之女》三代记忆图",[{"title":"三代","text":"记忆的传承（通说）","color":"family"},{"title":"露琳","text":"华裔的女儿（通说）","color":"main"},{"title":"接骨师","text":"手艺的祖先（通说）","color":"gold"},{"title":"记忆","text":"阿尔茨海默的边缘（通说）","color":"antagonist"}])},
{"id":"balilind","title":"巴里·林登的命运","original_title":"The Luck of Barry Lyndon","region":"英国","era":"近代","era_detail":"19世纪40年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"thackeray","author_name":"威廉·梅克比斯·萨克雷",
"year_display":"1844年（Britannica B393：The Luck of Barry Lyndon (1844)——首部全长作品）","year_sort":1844,
"background":["Britannica（B393）：The Luck of Barry Lyndon——'his first full-length work'（首部全长作品）。","Britannica（B393）：萨克雷——'a rival to Dickens'。","题材（通说待核）：巴里·林登的'运气'——从爱尔兰穷人到贵族的起落。"],
"outline":["（通说待核——B393未载剧情）巴里·林登的'运气'：从底层到贵族到监狱。","（通说待核）18世纪欧洲的社会 climbing。"],
"characters":[{"name":"巴里·林登","identity":"冒险者","note":"（B393 书名人物）"}],
"themes":["'运气'的社会 climbing（通说待核）。",
 "'冒险者'的第一人称不可靠叙述（通说待核）。",
 "18世纪欧洲贵族（通说待核）。"],
"influence":[{"text":"Britannica：'first full-length work'（B393）。","source":"B393"},{"text":"Britannica：'a rival to Dickens'（B393 交叉）。","source":"B393"}],
"reading":{"difficulties":["第一人称的不可靠。","18世纪欧洲史。"],
 "editions":["《巴里·林登的命运》中译名（《巴里·林登》）待核。","英文原版（公有领域）。"],
 "order":"萨克雷早期；与《名利场》对读。"},
"pending":["巴里·林登人名核对（B393书名）。","1844年出版细节待核。","1975年库布里克电影说待核（通说）。"],
"sources":["B393"],"year_source":"B393","author_source":"B393","related_works":["minglichang","kasiteqiaoshizhang","leiyu"],
"svg":G("《巴里·林登》起落结构图",[{"title":"运气","text":"起落的 climb（书名）","color":"gold"},{"title":"巴里","text":"冒险的一生（通说）","color":"main"},{"title":"贵族","text":"虚假的头衔（通说）","color":"antagonist"},{"title":"监狱","text":"最终的坠落（通说）","color":"family"}])},
{"id":"shilizheji","title":"势利者集","original_title":"The Book of Snobs","region":"英国","era":"近代","era_detail":"19世纪40年代",
"genre":"讽刺文集","genre_group":"散文","language":"英语","author_id":"thackeray","author_name":"威廉·梅克比斯·萨克雷",
"year_display":"1848年（Britannica B393：The Book of Snobs (1848)——Punch articles 1846-47）","year_sort":1848,
"background":["Britannica（B393）：The Book of Snobs (1848)——Punch 杂志文章 1846-47 集成。","Britannica（B393）：萨克雷——'narrative skill, subtle characterization, descriptive power'。","题材（通说待核）：'势利者'的社会类型学——各阶层的 snobbery。"],
"outline":["（通说待核——B393未载篇目）'势利者'的分类：皇家/城市/文学/乡村等。","（通说待核）'snob'一词的社会学化（通说待核）。"],
"characters":[{"name":"势利者群像","identity":"社会类型","note":"（通说待核）"}],
"themes":["'势利'的社会类型学（书名语境——通说待核）。",
 "维多利亚社会的讽刺（B393 语境）。",
 "'snob'一词的普及（通说待核）。"],
"influence":[{"text":"Britannica：The Book of Snobs (1848)（B393）。","source":"B393"},{"text":"Britannica：'narrative skill, subtle characterization'（B393 作者级）。","source":"B393"}],
"reading":{"difficulties":["'势利'的分类系统。","Punch 杂志的讽刺语境。"],
 "editions":["《势利者集》中译名（《势利者》）待核。","英文原版（公有领域）。"],
 "order":"萨克雷讽刺篇；与《名利场》对读。"},
"pending":["篇目核对（B393未载）。","1848年出版细节待核。","'snob'词源待核。"],
"sources":["B393"],"year_source":"B393","author_source":"B393","related_works":["minglichang","balilind","leiyu"],
"svg":G("《势利者集》讽刺类型图",[{"title":"势利者","text":"社会的类型（书名）","color":"gold"},{"title":"snob","text":"词的普及（通说）","color":"main"},{"title":"讽刺","text":"维多利亚的社会（B393）","color":"family"},{"title":"分类","text":"各阶层的类型（通说）","color":"antagonist"}])},
{"id":"jiaxuanchangduanju","title":"稼轩长短句","original_title":"稼轩长短句","region":"中国","era":"古代","era_detail":"南宋",
"genre":"词集","genre_group":"诗歌","language":"汉语（文言）","author_id":"xinqiji","author_name":"辛弃疾",
"year_display":"作者页注记：Britannica——稼轩长短句——623首（Britannica：He wrote 623 ci）","year_sort":1200,
"background":["作者页注记：稼轩长短句——'623首（Britannica：He wrote 623 ci）'。","Britannica：辛弃疾——南宋词人（作者页交叉——待核）。","题材（通说待核）：623首词——豪放与婉约并存。"],
"outline":["（通说待核）'稼轩'词的两大面向：豪放与婉约。","（通说待核）'栏杆拍遍'的爱国词（不采为引文）。"],
"characters":[{"name":"稼轩","identity":"词人自号","note":"（B注记：稼轩长短句）"}],
"themes":["豪放与婉约（通说待核）。",
 "爱国词与田园词（通说待核）。",
 "623首（B注记：He wrote 623 ci）。"],
"influence":[{"text":"Britannica：'He wrote 623 ci'（作者页注记）。","source":src_of('xinqiji')},{"text":"Britannica：辛弃疾为南宋词人（作者页交叉）。","source":src_of('xinqiji')}],
"reading":{"difficulties":["宋词格律。","南宋爱国词的历史语境。"],
 "editions":["《稼轩长短句》（人民文学/上海古籍等——通说待核）。","宋刻本（公有领域）。"],
 "order":"辛弃疾词首选；与苏轼词对读。"},
"pending":["623首篇数核对（B注记）。","宋刻本年代待核。","'豪放派'归属核对（通说）。"],
"sources":[src_of('xinqiji')],"year_source":src_of('xinqiji'),"author_source":src_of('xinqiji'),"related_works":["jixiaoduzhe","leiyu","ezhihua"],
"svg":G("《稼轩长短句》豪放婉约图",[{"title":"623首","text":"Britannica 口径（B注记）","color":"gold"},{"title":"豪放","text":"爱国词的主流（通说）","color":"main"},{"title":"婉约","text":"田园的侧面（通说）","color":"family"},{"title":"南宋","text":"时代的背景（通说）","color":"antagonist"}])},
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
            j['major_works'].append({"work_id": wid, "note": "（批91）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('maoyushu','grass','猫与鼠'),('gounianyue','grass','狗年月'),('yiwenhedejianyi','swift','一个温和的建议'),('aluosimisi','slewis','阿罗史密斯'),('shengmingdebeiju','unamuno','生命的悲剧意识'),('shengmanunuer','unamuno','圣曼努埃尔'),('jieguushizhin','tan','接骨师之女'),('balilind','thackeray','巴里·林登'),('shilizheji','thackeray','势利者集'),('jiaxuanchangduanju','xinqiji','稼轩长短句')]:
    if wid in created:
        link(aid, wid, kw)
print('BATCH91 DONE')
