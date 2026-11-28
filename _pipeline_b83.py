# -*- coding: utf-8 -*-
"""批83：Britannica 新核萨拉马戈 B414×2（失明症漫记/修道院纪事）+ 零成本 富恩特斯《最明净的地区》(B287)"""
import json, pathlib

newsrc = [
{"id":"B414","title":"Jose Saramago — Encyclopaedia Britannica","author":"The Editors of Encyclopaedia Britannica","year":"持续更新","url":"https://www.britannica.com/biography/Jose-Saramago","type":"百科全书","verified":True,"covers":["saramago","shimingzhengmanji"],"note":"2026-11-21 核对：1922-11-16葡萄牙Azinhaga生—2010-06-18西班牙加那利群岛兰萨罗特卒（87岁）；1998诺贝尔文学奖——'the first Portuguese-language writer to win the Nobel Prize'（首位葡语诺奖得主）——'The son of rural labourers, Saramago grew up in great poverty in Lisbon.'——'in his 50s he began writing the novels that would eventually establish his international reputation.'（50多岁才开始写奠定国际声誉的小说）；Ensaio sobre a cegueira（失明症漫记, 1995；英译 Blindness；电影2008）——姊妹篇 Ensaio sobre a lucidez（2004; Seeing）；Memorial do convento（修道院纪事, 1982; Baltasar and Blimunda）——'one of his most important novels'——18世纪葡萄牙宗教裁判所——'by using a flying machine powered by human will'——马夫拉修道院建造；风格'setting whimsical parables against realistic historical backgrounds in order to comment ironically on human foibles'；The Gospel According to Jesus Christ (1991)——'posits Christ as an innocent caught in the machinations of God and Satan'——1992年教会阻止其获奖参选——'went into self-imposed exile on the Canary Islands for the remainder of his life'；1969年加入葡萄牙共产党；其他：The Year of the Death of Ricardo Reis (1984)、The Stone Raft (1986, 电影2002)、All the Names (1997)、The Double (2002)、Death with Interruptions (2005)、Skylight (2012死后)"},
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
{"id":"saramago","name":"若泽·萨拉马戈","foreign_name":"José Saramago（若泽·萨拉马戈，1922-11-16—2010-06-18）","country":"葡萄牙","birth":1922,"death":2010,"birth_year":1922,"death_year":2010,"era":"现当代",
"summary":"萨拉马戈，葡萄牙Azinhaga生——1998年诺贝尔文学奖——'the first Portuguese-language writer to win the Nobel Prize'（首位葡语诺奖得主——B414）；'The son of rural labourers, Saramago grew up in great poverty in Lisbon.'（B414）；'in his 50s he began writing the novels that would eventually establish his international reputation.'（50多岁才开始写——B414）。Ensaio sobre a cegueira（失明症漫记, 1995；英译 Blindness；电影2008）（B414）；Memorial do convento（修道院纪事, 1982; Baltasar and Blimunda）——'one of his most important novels'（B414）。风格'setting whimsical parables against realistic historical backgrounds in order to comment ironically on human foibles'（B414）。1992年教会阻止《福音》参选——'went into self-imposed exile on the Canary Islands for the remainder of his life'（B414）。",
"timeline":[
 {"year":1922,"text":"11月16日生于葡萄牙Azinhaga（B414）。","src":"B414"},
 {"year":1982,"text":"《修道院纪事》——'one of his most important novels'（B414）。","src":"B414"},
 {"year":1995,"text":"《失明症漫记》（B414）。","src":"B414"},
 {"year":1998,"text":"获诺贝尔文学奖——首位葡语得主（B414）。","src":"B414"},
 {"year":2010,"text":"6月18日卒于兰萨罗特（B414）。","src":"B414"}],
"major_works":[
 {"work_id":"shimingzhengmanji","note":"1995（B414）"},
 {"work_id":"xiudaoyuanjishi","note":"1982（B414）"},
 {"title":"耶稣基督福音","note":"（B414：The Gospel According to Jesus Christ (1991)——中译名待核）"}],
"style":["'异想天开的寓言+写实历史背景'的讽刺（B414：whimsical parables...human foibles）。",
 "'人类意志驱动的飞行机器'（B414：flying machine powered by human will）。",
 "无标点长段的'口述'文体（通说待核）。"],
"status":"Britannica 定位萨拉马戈为1998诺奖得主、首位葡语诺奖作家（B414）。",
"sources":["B414"],"dates_source":"B414",
"pending":["《失明症漫记》通行译名（《 blindness》）待核。","'无标点'文体说法待核（通说——B414未载）。","1992年'教会阻止参选'细节核对（B414口径）。"]},
]
for a in authors:
    pathlib.Path(f"data/authors/{a['id']}.json").write_text(json.dumps(a, ensure_ascii=False, indent=2), encoding='utf-8')
    print('author', a['id'])

S_FU = src_of('fuentes')
works = [
{"id":"shimingzhengmanji","title":"失明症漫记","original_title":"Ensaio sobre a cegueira","region":"葡萄牙","era":"现当代","era_detail":"20世纪90年代",
"genre":"长篇小说","genre_group":"小说","language":"葡萄牙语","author_id":"saramago","author_name":"若泽·萨拉马戈",
"year_display":"1995年（Britannica B414：Ensaio sobre a cegueira (1995; 英译 Blindness；电影2008)）","year_sort":1995,
"background":["Britannica（B414）：Ensaio sobre a cegueira——1995年出版——英译 Blindness——2008年电影改编。","Britannica（B414）：萨拉马戈——1998诺奖——'the first Portuguese-language writer to win the Nobel Prize'；风格'setting whimsical parables against realistic historical backgrounds'。","题材（通说待核）：'白色失明'的传染病蔓延——唯一的明眼者是医生的妻子。"],
"outline":["（通说待核——B414未载剧情）'白色失明'瘟疫：隔离与崩坏的秩序。","（通说待核）'看见'的妻子：唯一的见证者。"],
"characters":[{"name":"医生的妻子","identity":"唯一明眼者","note":"（通说待核，B414未载）"},{"name":"第一盲人","identity":"失明的起点","note":"（通说待核）"}],
"themes":["'看见'的伦理（通说待核）。",
 "'异想天开的寓言'+现实背景（B414：whimsical parables）。",
 "秩序崩坏与人性（通说待核）。"],
"influence":[{"text":"Britannica：1998诺奖——'the first Portuguese-language writer'（B414）。","source":"B414"},{"text":"Britannica：2008年电影改编（B414）。","source":"B414"}],
"reading":{"difficulties":["'无标点'长段的口述文体（通说待核）。","'白色失明'的寓言层次。"],
 "editions":["《失明症漫记》中译本（人民文学/南海等——通说待核）。","葡萄牙文原版。"],
 "order":"萨拉马戈首选；后接《修道院纪事》。"},
"pending":["'医生的妻子'等人物名核对（通说）。","1995年出版细节待核。","'无标点'文体说法核对（通说）。"],
"sources":["B414"],"year_source":"B414","author_source":"B414","related_works":["wumingyundesheng","lu","gududemigong"],
"svg":G("《失明症漫记》白色瘟疫图",[{"title":"白色失明","text":"蔓延的瘟疫（通说）","color":"antagonist"},{"title":"医生的妻子","text":"唯一的明眼（通说）","color":"main"},{"title":"寓言","text":"'异想天开'的讽刺（B414）","color":"gold"},{"title":"秩序","text":"崩坏的城市（通说）","color":"family"}])},
{"id":"xiudaoyuanjishi","title":"修道院纪事","original_title":"Memorial do convento","region":"葡萄牙","era":"现当代","era_detail":"20世纪80年代",
"genre":"长篇小说","genre_group":"小说","language":"葡萄牙语","author_id":"saramago","author_name":"若泽·萨拉马戈",
"year_display":"1982年（Britannica B414：Memorial do convento (1982; Baltasar and Blimunda)——'one of his most important novels'）","year_sort":1982,
"background":["Britannica（B414）：'one of his most important novels'——18世纪葡萄牙宗教裁判所背景——'a handicapped war veteran and his lover who try to escape by using a flying machine powered by human will'（残障老兵与爱人以'人类意志'驱动的飞行机器逃离）。","Britannica（B414）：马夫拉修道院建造的现实场景与幻想交替。","题材（通说待核）：巴尔塔萨与布里蒙达——'意志'的收集。"],
"outline":["（通说待核）老兵巴尔塔萨与布里蒙达：'飞行机器'的建造。","（通说待核）马夫拉修道院的建造史与宗教裁判（B414：the Mafra Convent's construction）。"],
"characters":[{"name":"巴尔塔萨","identity":"残障老兵","note":"（B414：a handicapped war veteran）"},{"name":"布里蒙达","identity":"能看见'意志'的爱人","note":"（通说待核，B414未载细节）"}],
"themes":["'人类意志驱动的飞行机器'（B414：powered by human will）。",
 "宗教裁判所的18世纪（B414）。",
 "幻想与写实的交替（B414：alternating fantasy with realistic scenes）。"],
"influence":[{"text":"Britannica：'one of his most important novels'（B414）。","source":"B414"},{"text":"Britannica：1998诺奖（B414 交叉）。","source":"B414"}],
"reading":{"difficulties":["'意志'的形而上设定。","马夫拉修道院史（通说待核）。"],
 "editions":["《修道院纪事》中译本（人民文学等——通说待核）。","葡萄牙文原版。"],
 "order":"萨拉马戈中期代表作。"},
"pending":["巴尔塔萨/布里蒙达名核对（B414 英译 Baltasar and Blimunda）。","1982年出版细节待核。","'飞行机器'细节待核（B414口径）。"],
"sources":["B414"],"year_source":"B414","author_source":"B414","related_works":["shimingzhengmanji","zhegeshijiedewanguo","leiyu"],
"svg":G("《修道院纪事》飞行意志图",[{"title":"飞行机器","text":"'人类意志'驱动（B414）","color":"gold"},{"title":"巴尔塔萨","text":"残障的老兵（B414）","color":"main"},{"title":"修道院","text":"巨石的现实（B414）","color":"antagonist"},{"title":"布里蒙达","text":"看见意志者（通说）","color":"family"}])},
{"id":"zuijingjingdequ","title":"最明净的地区","original_title":"La región más transparente","region":"墨西哥","era":"近代","era_detail":"20世纪50年代",
"genre":"长篇小说","genre_group":"小说","language":"西班牙语","author_id":"fuentes","author_name":"卡洛斯·富恩特斯",
"year_display":"1958年（作者页 B287 注记：Where the Air Is Clear——出版年通说待核）","year_sort":1958,
"background":["作者页（B287）注记：最明净的地区——'（Britannica：Where the Air Is Clear）'。","Britannica（B287）：富恩特斯——墨西哥小说家（作者页语境——待核）。","题材（通说待核）：墨西哥城的社会全景——革命后的资产阶级与无产阶级。"],
"outline":["（通说待核——B287未载剧情）墨西哥城的'声音'群像。","（通说待核）革命后代与新兴资产阶级的交叉。"],
"characters":[{"name":"群像","identity":"墨西哥城各阶层","note":"（通说待核）"}],
"themes":["墨西哥城的'全景'（通说待核）。",
 "革命后的阶级变迁（通说待核）。",
 "'最明净的地区'的反讽（书名语境——通说待核）。"],
"influence":[{"text":"Britannica：Where the Air Is Clear（作者页 B287 注记）。","source":S_FU},{"text":"Britannica：富恩特斯为拉美'boom'作家（作者页语境——待核）。","source":S_FU}],
"reading":{"difficulties":["多声群像。","墨西哥革命后史（通说待核）。"],
 "editions":["《最明净的地区》中译本（人民文学等——通说待核）。","西班牙文原版。"],
 "order":"富恩特斯处女作；与《阿尔特米奥·克罗斯之死》对读。"},
"pending":["1958年出版细节待核。","人物群像名核对（通说）。","'处女作'定位核对（B287口径）。"],
"sources":[S_FU],"year_source":S_FU,"author_source":S_FU,"related_works":["peideluobalamo","meiguobuqu","mexicoren" if "mexicoren" in existing else "leiyu"],
"svg":G("《最明净的地区》全景结构图",[{"title":"墨西哥城","text":"'最明净'的反讽（书名）","color":"gold"},{"title":"群像","text":"革命后的各阶层（通说）","color":"main"},{"title":"资产阶级","text":"新兴的权力（通说）","color":"antagonist"},{"title":"处女作","text":"B287 注记","color":"family"}])},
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
            j['major_works'].append({"work_id": wid, "note": "（批83）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('shimingzhengmanji','saramago','失明症漫记'),('xiudaoyuanjishi','saramago','修道院纪事'),('zuijingjingdequ','fuentes','最明净的地区')]:
    if wid in created:
        link(aid, wid, kw)
print('BATCH83 DONE')
