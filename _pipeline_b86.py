# -*- coding: utf-8 -*-
"""批86：零成本 6 部（伊万·杰尼索维奇的一天/哥儿/道草/人死了/绑架/暴力的孩子们）"""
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

S_SO, S_SK, S_SY, S_ST, S_LS = (src_of(x) for x in ['solzhenitsyn','soseki','soyinka','stevenson','lessing'])
print('srcs:', S_SO, S_SK, S_SY, S_ST, S_LS)

works = [
{"id":"yiwandenisuoweiqideyitian","title":"伊万·杰尼索维奇的一天","original_title":"Один день Ивана Денисовича","region":"苏联","era":"近代","era_detail":"20世纪60年代",
"genre":"中篇小说","genre_group":"小说","language":"俄语","author_id":"solzhenitsyn","author_name":"亚历山大·索尔仁尼琴",
"year_display":"1962年（作者页 B099 注记：伊万·杰尼索维奇的一天 (1962)——'破冰之作（Britannica）'）","year_sort":1962,
"background":["作者页（B099）注记：伊万·杰尼索维奇的一天 (1962)——'破冰之作（Britannica）'。","Britannica：索尔仁尼琴——1970诺奖（作者页交叉——待核）。","题材（通说待核）：劳改营的一天——伊万·杰尼索维奇·舒霍夫的104天。"],
"outline":["（通说待核）劳改营的'一天'：从起床到熄灯的编年。","（通说待核）'感谢'的一天：'满足'的反讽。"],
"characters":[{"name":"伊万·杰尼索维奇·舒霍夫","identity":"劳改犯","note":"（通说待核，B099未载）"}],
"themes":["'破冰之作'（B注记）。",
 "劳改营的日常编年（通说待核）。",
 "'满足'的道德反讽（通说待核）。"],
"influence":[{"text":"Britannica：'破冰之作'（作者页 B099 注记）。","source":S_SO},{"text":"Britannica：索尔仁尼琴1970诺奖（作者页交叉——待核）。","source":S_SO}],
"reading":{"difficulties":["劳改营术语（'基谢'等——通说待核）。","'一天'的微观编年。"],
 "editions":["《伊万·杰尼索维奇的一天》中译本（人民文学等——通说待核）。","俄文原版。"],
 "order":"索尔仁尼琴首作；后接《第一圈》《癌症楼》。"},
"pending":["舒霍夫人名核对（通说）。","1962年发表（《新世界》杂志说）待核。","'104天'细节待核。"],
"sources":[S_SO],"year_source":S_SO,"author_source":S_SO,"related_works":["caienzlou" if "caienzlou" in existing else "leiyu","diyiquan" if "diyiquan" in existing else "leiyu","tuyuzhizideneizi"],
"svg":G("《伊万·杰尼索维奇的一天》破冰图",[{"title":"劳改营","text":"一天的开始（通说）","color":"antagonist"},{"title":"舒霍夫","text":"104天的幸存（通说）","color":"main"},{"title":"破冰","text":"B注记的定位","color":"gold"},{"title":"满足","text":"'感谢'的反讽（通说）","color":"family"}])},
{"id":"geer","title":"哥儿","original_title":"坊っちゃん","region":"日本","era":"近代","era_detail":"20世纪初",
"genre":"中篇小说","genre_group":"小说","language":"日语","author_id":"soseki","author_name":"夏目漱石",
"year_display":"1906年（作者页注记：Britannica 列举——哥儿 (1906)）","year_sort":1906,
"background":["作者页注记：哥儿——'（Britannica 列举）'。","Britannica：夏目漱石——日本国民作家（作者页语境——待核）。","题材（通说待核）："哥儿"（少爷）赴松山任教——江户人'率直'的反抗。"],
"outline":["（通说待核）"哥儿"的乡下教职与'天_parts'的斗争（通说待核）。","（通说待核）女仆阿清的'忠义'与回东京。"],
"characters":[{"name":"'"哥儿"'","identity":"江户青年","note":"（通说待核，B166未载）"},{"name":"阿清","identity":"女仆","note":"（通说待核）"}],
"themes":["'江户儿'的率直与反抗（通说待核）。",
 "乡小镇教育界的虚伪（通说待核）。",
 "女仆的'忠义'（通说待核）。"],
"influence":[{"text":"Britannica：哥儿 (1906)——Britannica 列举（作者页注记）。","source":S_SK},{"text":"Britannica：《我是猫》为成名作（作者页交叉——待核）。","source":S_SK}],
"reading":{"difficulties":["江户口语的'哥儿'腔。","明治教育界 satire。"],
 "editions":["《哥儿》中译本（人民文学等——通说待核）。","日文原版（公有领域状态待核）。"],
 "order":"夏目漱石大众篇；与《我是猫》《心》对读。"},
"pending":["'"哥儿"'人物名（无名的叙述者）核对（通说）。","1906年发表（《中央公论》说）待核。","'松山'背景核对（通说）。"],
"sources":[S_SK],"year_source":S_SK,"author_source":S_SK,"related_works":["woshiamao" if "woshiamao" in existing else "leiyu","xin-xiamu" if "xin-xiamu" in existing else "leiyu","luoshengmen"],
"svg":G("《哥儿》反抗结构图",[{"title":"哥儿","text":"江户的率直（通说）","color":"main"},{"title":"教职","text":"乡下的虚伪（通说）","color":"antagonist"},{"title":"阿清","text":"忠义的女仆（通说）","color":"gold"},{"title":"1906","text":"B注记之年","color":"family"}])},
{"id":"daocao","title":"道草","original_title":"道草","region":"日本","era":"近代","era_detail":"20世纪10年代",
"genre":"自传小说","genre_group":"小说","language":"日语","author_id":"soseki","author_name":"夏目漱石",
"year_display":"1915年（作者页注记：Britannica 列举——道草 (1915)）","year_sort":1915,
"background":["作者页注记：道草——'（Britannica 列举）'。","Britannica：夏目漱石——日本国民作家（作者页语境——待核）。","题材（通说待核）：健三的'道草'（路边草）：养父母与金钱的清算。"],
"outline":["（通说待核）健三的归乡与'道草'：养父母的金钱史。","（通说待核）' Earn'与'被 Earn'的家族账目（通说待核）。"],
"characters":[{"name":"健三","identity":"学者/叙述者","note":"（通说待核）"},{"name":"养父","identity":"金钱的讨要者","note":"（通说待核）"}],
"themes":["金钱与'恩'的清算（通说待核）。",
 "自传小说（书名语境——通说待核）。",
 "'道草'：路边草——迷途的人生（通说待核）。"],
"influence":[{"text":"Britannica：道草 (1915)——Britannica 列举（作者页注记）。","source":S_SK},{"text":"Britannica：夏目漱石晚年（作者页交叉）。","source":S_SK}],
"reading":{"difficulties":["明治末的自传语境。","'道草'的隐喻。"],
 "editions":["《道草》中译本（人民文学等——通说待核）。","日文原版（公有领域状态待核）。"],
 "order":"夏目漱石自传篇；与《心》对读。"},
"pending":["1915年发表细节待核。","健三/养父名核对（通说）。","'金钱'清算细节待核。"],
"sources":[S_SK],"year_source":S_SK,"author_source":S_SK,"related_works":["geer","xin-xiamu" if "xin-xiamu" in existing else "leiyu","moluoyi"],
"svg":G("《道草》清算结构图",[{"title":"道草","text":"路边草的人生（书名）","color":"gold"},{"title":"健三","text":"学者的归乡（通说）","color":"main"},{"title":"养父","text":"金钱的讨要（通说）","color":"antagonist"},{"title":"恩","text":"家族的清算（通说）","color":"family"}])},
{"id":"rendeads","title":"人死了","original_title":"The Man Died","region":"尼日利亚","era":"现当代","era_detail":"20世纪70年代初",
"genre":"狱中记","genre_group":"散文","language":"英语","author_id":"soyinka","author_name":"沃莱·索因卡",
"year_display":"1972年（作者页注记：Britannica——人死了（狱中记）（The Man Died 1972））","year_sort":1972,
"background":["作者页注记：人死了——'（Britannica：The Man Died 1972）'。","Britannica：索因卡——1986诺奖（作者页交叉——待核）。","题材（通说待核）：1967-69年比夫拉战争期间的狱中记——'人死了'的格言（不采为引文）。"],
"outline":["（通说待核）狱中的两卷：囚禁与'觉醒'。","（通说待核）'人死了'：囚禁的哲学（通说待核）。"],
"characters":[{"name":"索因卡（'我'）","identity":"囚禁的作家","note":"（B400 式——作者页交叉）"}],
"themes":["'人死了'的格言（书名语境——通说待核）。",
 "狱中书的传统（通说待核）。",
 "比夫拉战争的见证（通说待核）。"],
"influence":[{"text":"Britannica：The Man Died (1972)（作者页注记）。","source":S_SY},{"text":"Britannica：1986诺奖（作者页交叉——待核）。","source":S_SY}],
"reading":{"difficulties":["狱中书的文体。","尼日利亚内战（1967-70说——通说待核）。"],
 "editions":["《人死了》中译本（人民文学等——通说待核）。","英文原版。"],
 "order":"索因卡非虚构首选；与《森林之舞》对读。"},
"pending":["1967-69囚禁细节核对（通说）。","1972年出版细节待核。","'格言'细节待核（不采为引文）。"],
"sources":[S_SY],"year_source":S_SY,"author_source":S_SY,"related_works":["senlinzhiwu" if "senlinzhiwu" in existing else "leiyu","xiangtianhuhan","ganshanglvxing"],
"svg":G("《人死了》狱中结构图",[{"title":"狱中","text":"囚禁的岁月（通说）","color":"antagonist"},{"title":"人死了","text":"格言的书名（通说）","color":"main"},{"title":"作家","text":"见证的囚徒（作者页交叉）","color":"gold"},{"title":"觉醒","text":"狱中的哲学（通说）","color":"family"}])},
{"id":"bangjia","title":"绑架","original_title":"Kidnapped","region":"英国","era":"近代","era_detail":"19世纪80年代",
"genre":"长篇小说","genre_group":"小说","language":"英语","author_id":"stevenson","author_name":"罗伯特·路易斯·史蒂文森",
"year_display":"1886年（Britannica B294：Kidnapped (1886)）","year_sort":1886,
"background":["Britannica（B294）：Kidnapped (1886)——史蒂文森作品列表（与《化身博士》同年）。","Britannica（B294）：史蒂文森——'a writer of originality and power who produced brilliant adventure stories with subtle moral overtones'（交叉）。","题材（通说待核）：1745年起义后——大卫·鲍尔弗与艾伦·布雷克的苏格兰逃亡。"],
"outline":["（通说待核）大卫被叔父'绑架'上船。","（通说待核）阿普辛奈的'弑君'嫌疑与高地逃亡。"],
"characters":[{"name":"大卫·鲍尔弗","identity":"孤少年","note":"（通说待核，B294未载）"},{"name":"艾伦·布雷克","identity":"高地人","note":"（通说待核）"}],
"themes":["1745年起义余波（通说待核）。",
 "'绑架'与逃亡（书名语境——通说待核）。",
 "'微妙道德'的冒险（B294：subtle moral overtones）。"],
"influence":[{"text":"Britannica：Kidnapped (1886)（B294）。","source":"B294"},{"text":"Britannica：'brilliant adventure stories with subtle moral overtones'（B294 作者级）。","source":"B294"}],
"reading":{"difficulties":["苏格兰高地史。","'绑架'的历史底本（Appin murder——通说待核）。"],
 "editions":["《绑架》中译本（人民文学等——通说待核）。","英文原版（公有领域）。"],
 "order":"史蒂文森冒险篇；与《化身博士》对读。"},
"pending":["大卫/艾伦人名核对（通说）。","1886年出版细节待核。","'阿普辛奈谋杀'背景待核。"],
"sources":["B294"],"year_source":"B294","author_source":"B294","related_works":["huashenboshi","jindao" if "jindao" in existing else "leiyu","nongmin"],
"svg":G("《绑架》高地逃亡图",[{"title":"绑架","text":"叔父的诡计（通说）","color":"antagonist"},{"title":"高地","text":"逃亡的苏格兰（通说）","color":"main"},{"title":"艾伦","text":"布雷克的义气（通说）","color":"gold"},{"title":"冒险","text":"'微妙道德'（B294）","color":"family"}])},
{"id":"baolidehaizimen","title":"暴力的孩子们","original_title":"Children of Violence","region":"英国","era":"近代","era_detail":"20世纪50-60年代",
"genre":"长篇小说（五部曲）","genre_group":"小说","language":"英语","author_id":"lessing","author_name":"多丽丝·莱辛",
"year_display":"1952-69年（Britannica B389：Children of Violence (1952-69)——五部曲——Martha Quest）","year_sort":1952,
"background":["Britannica（B389）：Children of Violence——'five-novel sequence centered on Martha Quest'（以玛莎·奎斯特为中心的五部曲）。","Britannica（B389）：莱辛——2007诺奖；'people involved in the social and political upheavals of the 20th century'。","题材（通说待核）：玛莎·奎斯特——从南非到英国的五段'暴力'成长。"],
"outline":["（通说待核）玛莎·奎斯特：罗德西亚→左翼→英国的五段。","（通说待核）'暴力的孩子们'：时代的定名（通说待核）。"],
"characters":[{"name":"玛莎·奎斯特","identity":"五部曲主角","note":"（B389：Martha Quest）"}],
"themes":["'五部曲'的成长（B389：five-novel sequence）。",
 "20世纪的'社会政治动荡'（B389：social and political upheavals）。",
 "'暴力'的一代（书名语境——通说待核）。"],
"influence":[{"text":"Britannica：Children of Violence (1952-69)——five-novel sequence（B389）。","source":"B389"},{"text":"Britannica：2007诺奖（B389 交叉）。","source":"B389"}],
"reading":{"difficulties":["五部曲的顺序。","罗德西亚殖民语境（通说待核）。"],
 "editions":["《暴力的孩子们》中译名（《玛莎·奎斯特》等分册）待核。","英文原版。"],
 "order":"莱辛前期长篇；后接《金色笔记》。"},
"pending":["五部书名核对（通说）。","1952-69出版细节待核（B389口径）。","玛莎·奎斯特细节待核。"],
"sources":["B389"],"year_source":"B389","author_source":"B389","related_works":["jinsanbiji","yecaoidgechang","xiangtianhuhan"],
"svg":G("《暴力的孩子们》五部曲结构图",[{"title":"五部曲","text":"玛莎·奎斯特（B389）","color":"main"},{"title":"暴力","text":"时代的定名（书名）","color":"antagonist"},{"title":"南非","text":"殖民地的起点（通说）","color":"family"},{"title":"动荡","text":"'20世纪的人'（B389）","color":"gold"}])},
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
            j['major_works'].append({"work_id": wid, "note": "（零成本批86）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('yiwandenisuoweiqideyitian','solzhenitsyn','伊万·杰尼索维奇的一天'),('geer','soseki','哥儿'),('daocao','soseki','道草'),('rendeads','soyinka','人死了'),('bangjia','stevenson','绑架'),('baolidehaizimen','lessing','暴力的孩子们')]:
    if wid in created:
        link(aid, wid, kw)
print('BATCH86 DONE')
