# -*- coding: utf-8 -*-
"""批88：零成本 6 部"""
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

works = []
def mk(id_, title, orig, region, era, ed, genre, gg, lang, aid, aname, yd, ys, bg, outline, chars, themes, inf, read, pend, rel, svg, srcs=None):
    s = srcs or [src_of(aid)]
    return {"id":id_,"title":title,"original_title":orig,"region":region,"era":era,"era_detail":ed,
"genre":genre,"genre_group":gg,"language":lang,"author_id":aid,"author_name":aname,"year_display":yd,"year_sort":ys,
"background":bg,"outline":outline,"characters":chars,"themes":themes,"influence":inf,"reading":read,"pending":pend,
"sources":s,"year_source":s[0],"author_source":s[0],"related_works":rel,"svg":svg}

works.append(mk("beishahide_shiren","被杀害的诗人","Le Poète assassiné","法国","近代","20世纪10年代",
"短篇集","故事集","法语","apollinaire","纪尧姆·阿波利奈尔",
"1916年（Britannica B403：Le Poète assassiné (1916)）",1916,
["Britannica（B403）：Le Poète assassiné——作品列表。","Britannica（B403）：阿波利奈尔——'helped to direct poetry into unexplored channels'。","题材（通说待核）：'诗人之死'的隐喻集。"],
["（通说待核——B403未载篇目）'诗人之死'的系列隐喻。","（通说待核）'克罗诺'式的时间与身份实验。"],
[{"name":"诗人/克罗诺","identity":"多篇主角","note":"（通说待核）"}],
["'诗人之死'的隐喻（书名语境——通说待核）。","'未探之诗路'（B403）。","先锋实验的散文（B403）。"],
[{"text":"Britannica：Le Poète assassiné (1916)（B403）。","source":"B403"},{"text":"Britannica：'helped to direct poetry into unexplored channels'（B403）。","source":"B403"}],
{"difficulties":["'隐喻'的层次。","先锋散文诗的边界。"],"editions":["《被杀害的诗人》中译名（《被谋杀的诗人》）待核。","法文原版（公有领域状态待核）。"],"order":"阿波利奈尔散文篇；与《醇酒集》《图像诗》对读。"},
["篇目核对（B403未载）。","1916年出版细节待核。","'被杀害的诗人'隐喻待核。"],
["chunjiuji","tuxiangshi","moluoyi"],
G("《被杀害的诗人》隐喻结构图",[{"title":"诗人之死","text":"'被杀害'的隐喻（书名）","color":"gold"},{"title":"克罗诺","text":"时间的实验（通说）","color":"main"},{"title":"先锋","text":"'未探之诗路'（B403）","color":"family"},{"title":"散文","text":"诗与小说的边界（通说）","color":"antagonist"}])))

works.append(mk("nongshishi","农事诗","Les Géorgiques","法国","现当代","20世纪80年代",
"长篇小说","小说","法语","csimon","克洛德·西蒙",
"1981年（Britannica B391：Les Géorgiques (1981; The Georgics)）",1981,
["Britannica（B391）：Les Géorgiques——与循环四部并列。","Britannica（B391）：'lacking all punctuation and heavy with 1,000-word sentences'。","题材（通说待核）：'农事诗'——维吉尔的农事诗与家族土地史。"],
["（通说待核）'农事诗'：家族土地与革命的编年。","（通说待核）'法国大革命'的遗产。"],
[{"name":"多代家族","identity":"土地的主人","note":"（通说待核）"}],
["'农事诗'：维吉尔的对应（书名语境——通说待核）。","家族土地与革命（通说待核）。","'千词长句'（B391）。"],
[{"text":"Britannica：Les Géorgiques (1981)（B391）。","source":"B391"},{"text":"Britannica：1985诺奖（B391 交叉）。","source":"B391"}],
{"difficulties":["维吉尔农事诗底本。","'无标点'的长句。"],"editions":["《农事诗》中译名（《土地》）待核。","法文原版。"],"order":"西蒙后期；与《弗兰德公路》对读。"},
["1981年出版细节待核。","维吉尔对应待核（通说）。","'家族'细节待核。"],
["fulandegonglu","lishisimon","nongmin"],
G("《农事诗》土地编年图",[{"title":"农事诗","text":"维吉尔的对应（书名）","color":"gold"},{"title":"土地","text":"家族的编年（通说）","color":"main"},{"title":"革命","text":"大革命的遗产（通说）","color":"antagonist"},{"title":"长句","text":"'千词'（B391）","color":"family"}])))

works.append(mk("dikinsonshixuan","狄金森诗选","Poems by Emily Dickinson","美国","近代","19世纪末",
"诗集","诗歌","英语","dickinson","艾米莉·狄金森",
"1890年首集（Britannica：'wrote nearly 1,800 poems'——身后出版）",1890,
["Britannica：狄金森——'wrote nearly 1,800 poems'（写了近1800首诗——身后出版）。","Britannica：狄金森——美国诗人。","题材（通说待核）：死亡、自然、爱情与永恒的短诗——破折号（dash）的诗法。"],
["（通说待核）'近1800首'的身后出版：1890年首集。","（通说待核）'破折号'的诗法与slant rhyme（通说待核）。"],
[{"name":"抒情'我'","identity":"隐居诗人","note":"（通说待核）"}],
["死亡、自然、爱情与永恒（通说待核）。","'破折号'的诗法（通说待核）。","'近1800首'（B注记）。"],
[{"text":"Britannica：'wrote nearly 1,800 poems'（作者页注记）。","source":src_of('dickinson')},{"text":"Britannica：狄金森为美国诗人。","source":src_of('dickinson')}],
{"difficulties":["'破折号'诗法。","身后出版的编选问题。"],"editions":["《狄金森诗选》中译本（人民文学等——通说待核）。","英文原版（公有领域）。"],"order":"狄金森首选；与惠特曼对读。"},
["首集1890年出版细节核对。","'近1800首'篇数核对（B注记）。","'破折号'细节待核（通说）。"],
["wuya","zhijiage","diyuzhiji"],
G("《狄金森诗选》破折号图",[{"title":"近1800首","text":"身后出版的诗（B注记）","color":"gold"},{"title":"破折号","text":"诗法的标志（通说）","color":"main"},{"title":"死亡","text":"永恒的追问（通说）","color":"family"},{"title":"隐居","text":"诗人的房间（通说）","color":"antagonist"}])))

works.append(mk("xuonangdingdeyun","许佩里翁的陨落","The Fall of Hyperion: A Dream","英国","近代","19世纪10年代末",
"史诗（未完成）","诗歌","英语","keats","约翰·济慈",
"1819年（Britannica B395：The Fall of Hyperion——Notable Works——未完成两稿之一）",1819,
["Britannica（B395）：'the two unfinished versions of an epic on Hyperion'——1819年——The Fall of Hyperion 列入 Notable Works。","Britannica（B395）：济慈——25岁死于肺结核。","题材（通说待核）：许佩里翁——泰坦的陨落与'梦'的叙事者。"],
["（通说待核）'梦'的叙事者进入许佩里翁的宫殿。","（通说待核）泰坦的'陨落'与Moneta的启示（通说待核）。"],
[{"name":"许佩里翁","identity":"泰坦太阳神","note":"（B395 书名人物——通说待核）"},{"name":"Moneta","identity":"女祭司","note":"（通说待核）"}],
["'泰坦的陨落'与'梦'（通说待核）。","'未完成'的史诗（B395）。","1819颂歌年（B395 交叉）。"],
[{"text":"Britannica：'two unfinished versions of an epic on Hyperion'（B395）。","source":"B395"},{"text":"Britannica：The Fall of Hyperion——Notable Works（B395）。","source":"B395"}],
{"difficulties":["'未完成'的两稿。","Milton式的史诗底本（通说待核）。"],"editions":["《许佩里翁的陨落》中译名（《许佩里翁的陷落》）待核。","英文原版（公有领域）。"],"order":"济慈史诗篇；与《1819年颂歌》对读。"},
["两稿结构核对（B395）。","'Moneta'细节待核（通说）。","1819年写作年份待核。"],
["songge1819","endimiweng","milaerdun"],
G("《许佩里翁的陨落》泰坦图",[{"title":"泰坦","text":"陨落的神（通说）","color":"antagonist"},{"title":"梦","text":"叙事的入口（通说）","color":"main"},{"title":"未完成","text":"'两稿'（B395）","color":"gold"},{"title":"Moneta","text":"启示的女祭司（通说）","color":"family"}])))

works.append(mk("chuzishou","刽子手","Bödeln","瑞典","近代","20世纪30年代",
"中篇小说","小说","瑞典语","lagerkvist","帕尔·拉格克维斯特",
"1933年（Britannica B387：Bödeln (1933; The Hangman)——'a protest against brutality'）",1933,
["Britannica（B387）：Bödeln——'a protest against brutality'（对残暴的抗议——1933年纳粹上台年）。","Britannica（B387）：拉格克维斯特——1951诺奖。","题材（通说待核）：中世纪的刽子手穿越到现代——'暴力的永恒'。"],
["（通说待核）中世纪刽子手'穿越'到现代德国。","（通说待核）'残暴'的跨时代寓言（B387）。"],
[{"name":"刽子手","identity":"穿越者","note":"（B387 书名人物——通说待核）"}],
["'残暴的抗议'（B387）。","跨时代的寓言（通说待核）。","1933年纳粹上台（B387 语境）。"],
[{"text":"Britannica：'a protest against brutality'（B387）。","source":"B387"},{"text":"Britannica：1951诺奖（B387 交叉）。","source":"B387"}],
{"difficulties":["'穿越'的寓言结构。","1933年纳粹上台。"],"editions":["《刽子手》中译名（《刽子手》）待核。","瑞典文原版。"],"order":"拉格克维斯特政治篇；与《巴拉巴斯》对读。"},
["1933年出版细节待核。","'穿越'结构核对（通说）。","'抗议'细节待核（B387已载）。"],
["balabasi","zhuru","salemwunv"],
G("《刽子手》跨时代寓言图",[{"title":"刽子手","text":"穿越的暴力（书名）","color":"antagonist"},{"title":"抗议","text":"'对残暴的抗议'（B387）","color":"main"},{"title":"现代","text":"1933年的纳粹（B387）","color":"gold"},{"title":"寓言","text":"中世纪的镜（通说）","color":"family"}])))

works.append(mk("heizhaizi","黑孩子","Black Boy","美国","近代","20世纪40年代",
"自传","散文","英语","wright","理查德·赖特",
"1945年（Britannica B335：Black Boy (1945)——自传）",1945,
["Britannica（B335）：Black Boy (1945)——自传。","Britannica（B335）：'the first African American writer to gain a large white readership'。","题材（通说待核）：南方童年的饥饿、暴力与识字——北迁的觉醒。"],
["（通说待核）密西西比童年：饥饿、暴力与阅读的觉醒。","（通说待核）北迁芝加哥与'写作'的开始。"],
[{"name":"理查德（'我'）","identity":"童年/少年","note":"（B335 自传）"}],
["'饥饿'与'阅读'（通说待核）。","南方种族主义的童年（B335 语境）。","'第一非裔美国作家获得大量白人读者'（B335）。"],
[{"text":"Britannica：Black Boy (1945)——自传（B335）。","source":"B335"},{"text":"Britannica：'the first African American writer...'（B335 作者级）。","source":"B335"}],
{"difficulties":["南方吉姆·克劳法语境。","自传的叙事结构。"],"editions":["《黑孩子》中译本（人民文学等——通说待核）。","英文原版。"],"order":"赖特自传篇；与《土生子》对读。"},
["1945年出版细节待核。","'饥饿'与'阅读'章节核对（通说）。","'北迁'时间待核。"],
["tuyuzhizideneizi","kanbujian3","xiangtianhuhan"],
G("《黑孩子》童年觉醒图",[{"title":"黑孩子","text":"饥饿的童年（通说）","color":"main"},{"title":"阅读","text":"觉醒的种子（通说）","color":"gold"},{"title":"南方","text":"吉姆·克劳的世界（B335语境）","color":"antagonist"},{"title":"自传","text":"B335：autobiography","color":"family"}])))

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
            j['major_works'].append({"work_id": wid, "note": "（零成本批88）"})
    p.write_text(json.dumps(j, ensure_ascii=False, indent=2), encoding='utf-8')
    print('linked', aid, '->', wid)

for wid, aid, kw in [('beishahide_shiren','apollinaire','被杀害的诗人'),('nongshishi','csimon','农事诗'),('dikinsonshixuan','dickinson','近1800首诗'),('xuonangdingdeyun','keats','许佩里翁的陨落'),('chuzishou','lagerkvist','刽子手'),('heizhaizi','wright','黑孩子')]:
    if wid in created:
        link(aid, wid, kw)
print('BATCH88 DONE')
