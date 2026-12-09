from pathlib import Path
import re, json, html
import board
R=Path(__file__).resolve().parent;D=R/'dist';D.mkdir(exist_ok=True)
md=(R/'Сценарий урока.md').read_text(encoding='utf8');E=html.escape
sections=re.split(r'(?=^### Слайд \d+\.)',md,flags=re.M)[1:];slides=[]
for x in sections:
 x=re.split(r'^## ',x,flags=re.M)[0]; a=re.search(r'### Слайд (\d+)\. (.+)',x);tm=re.search(r'\*\*Время:\*\* (\d+:\d+)[–—-](\d+:\d+)',x)
 speech=x.split('**Текст для учителя:**',1)[1].split('**Действие:**',1)[0].strip();action=x.split('**Действие:**',1)[1].strip()
 slides.append(dict(num=int(a[1]),title=a[2],start=tm[1],end=tm[2],speech=speech,action=action))
assert len(slides)==31 and all(s['num']==i+1 for i,s in enumerate(slides)) and slides[0]['start']=='00:00' and slides[-1]['end']=='60:00' and all(a['end']==b['start'] for a,b in zip(slides,slides[1:]))
P='Рыжий кот в синей шляпе медленно поворачивает голову к окну. Камера неподвижна. Сохрани синюю шляпу кота и дождливый вид за окном.'
R1='Робот машет рукой.'
R2='Робот медленно машет рукой и улыбается.'
R3='Робот медленно машет рукой и улыбается. Камера плавно приближается. Вокруг падает снег.'
REV='Пусть кот поворачивает голову медленнее. Сохрани синюю шляпу и дождливый вид за окном.'
T='[Герой] [делает одно движение]. Камера [как себя ведёт]. Сохрани [примету героя] и [деталь фона].'
F='Измени [один пункт]. Сохрани [примету героя] и [деталь фона].'
D1='[Герой] [новое движение]. Камера [как себя ведёт]. Сохрани [примету героя] и [деталь фона].'
D2='Измени [одну деталь движения]. Сохрани [примету героя] и [деталь фона].'
def prompt(label,text):
 s=re.sub(r'\[[^\[\]]+\]',r'<span class="hl">\g<0></span>',E(text));return f'<div class="prompt-card"><span class="pc-tag">{E(label)}</span><p class="pc-text">{s}</p></div>'
def strip(text,cl=''):return f'<p class="strip {cl}">{E(text)}</p>'
def question(text):return f'<div class="lesson-question ek-note"><p>{E(text)}</p></div>'
def card(title,text):return f'<div class="info-card"><h3>{E(title)}</h3><p>{E(text)}</p></div>'
def cards(*items):return f'<div class="cards count-{len(items)}">'+''.join(items)+'</div>'
def ol(items):return '<ol class="steps">'+''.join(f'<li>{E(t)}</li>' for t in items)+'</ol>'
def scene():return '<img src="../media/cat-source.jpg" alt="Рыжий кот в синей шляпе у дождливого окна">'
def art(src,alt,label=''):
 cap=f'<figcaption>{E(label)}</figcaption>' if label else ''
 return f'<figure class="art"><div class="art-frame"><img src="{src}" alt="{E(alt)}"></div>{cap}</figure>'
def source(label=''):return art('../media/cat-source.jpg','Рыжий кот в синей шляпе у дождливого окна',label)
def graphic(name,alt):return f'<div class="skill-figure"><img src="../svg/{name}.svg" alt="{E(alt)}"></div>'
def vid(n):
 return (f'<figure class="art video-art"><div class="art-frame"><video controls playsinline preload="metadata" '
         f'aria-label="Клип {n}" poster="../media/cat-clip{n}-start.png" src="../media/cat-clip{n}.mp4"></video></div>'
         f'<figcaption><span>Клип {n}</span><span class="video-actions" hidden>'
         '<button type="button" class="video-play">Смотреть</button>'
         '<button type="button" class="video-replay">Повторить</button></span></figcaption></figure>')
def split(a,b):return '<div class="split">'+a+'<div class="stack">'+b+'</div></div>'
def compare():return '<div class="art-row">'+vid(1)+vid(2)+'</div>'
def agenda(rows):
 return '<div class="agenda">'+''.join(
  f'<div class="agenda-row"><span class="t">{time}</span><div class="tt">{E(topic)}</div></div>'
  for time,topic in rows)+'</div>'
V={
2:dict(label='План занятия',body=split(
    agenda([('0–8','Начало и повторение'),('8–18','Описываем движение'),('18–28','Разбираем клип и отдыхаем'),
            ('28–54','Создаём и проверяем клип'),('54–60','Сохраняем работу и подводим итоги')]),
    card('Узнаете','Как описать движение героя и камеры.')+
    card('Сделаете','Напишете промпт, проверите клип и предложите правку.')),
    after=question('Что мы сделаем после просмотра клипа?')),
3:dict(label='От кадра к движению',body=split(source(),card('Одно движение','Что герой сделает в следующий момент? Например, повернёт голову к окну.'))),
4:dict(label='Новая тема',lead='Исходный кадр показывает героя и место действия.',body=graphic('cat-scene-parts','Герой и место на исходном кадре'),after=question('Кто здесь? Где он находится?')),
5:dict(label='Новая тема',lead='Исходный кадр и описание движения помогают задать сцену.',body=graphic('cat-scene-formula','Исходный кадр и описание движения'),after=question('Что добавим к кадру кота?')),
6:dict(label='Новая тема',body=cards(card('Поворачивает голову к окну','Что можно увидеть?'),card('Переживает интересное приключение','Что можно увидеть?')),after=question('Какой вариант легче проверить глазами?')),
7:dict(label='Новая тема',body=graphic('cat-motion-camera','Кот поворачивает голову; камера приближается'),after=question('Что движется: герой или камера?')),
8:dict(label='Новая тема',body=graphic('cat-camera-compare','Камера стоит на месте и приближается'),after=question('По чему заметим приближение?')),
9:dict(label='Новая тема',body=graphic('cat-scene-details','Примета героя и деталь фона'),after=question('Какие две детали попросим сохранить?')),
10:dict(label='Новая тема',lead='Назовите движение, камеру и то, что должно сохраниться.',body=prompt('Шаблон промпта',T)+ol(['Одно движение героя','Поведение камеры','Примета героя','Деталь фона'])),
11:dict(label='Новая тема',body=split(source(),prompt('Пример промпта',P)),after=question('Что мы проверим после просмотра?')),
12:dict(label='Демонстрация',lead='Сначала прочитайте запрос, затем посмотрите клип.',body=split(vid(1),prompt('Запрос',P)+'<div class="source-thumb">'+scene()+'<span>Исходный кадр</span></div>'),after=question('Что сделал кот? Что происходило с размером сцены?')),
13:dict(label='Общая проверка',body=split(vid(1),
    card('Движение героя','Кот должен повернуть голову к окну.')+card('Камера','Камера должна остаться на месте.')),
    after=question('Какие условия выполнились в клипе?')),
14:dict(label='Общая проверка',body=split(vid(1),
    card('Примета героя','Сохранить синюю шляпу.')+card('Место','Сохранить дождливый вид за окном.')),
    after=question('Какие детали сохранились? Покажите их в клипе.')),
15:dict(label='Новая тема',body=graphic('cat-check-result','Проверка условия и результата'),after=question('Какие условия совпали?')),
16:dict(label='Новая тема',lead='Уточните одно условие и назовите две сохраняемые детали.',body=prompt('Одна правка',REV),after=strip('Для нового запуска добавьте действие и исходный кадр.')),
18:dict(lead='Выберите свою иллюстрацию или кота.',body=split(source(),card('Две детали','Назовите примету героя и деталь фона.')),after=strip('Загружаем только вымышленных героев: без личных фото и данных.')),
19:dict(lead='Решите, что изменится между началом и концом.',body=cards(card('Одно действие героя','Какое движение вы хотите увидеть?'),card('Камера','Стоит на месте или приближается?'))),
20:dict(lead='Замените подсказки в квадратных скобках словами о своём кадре.',body=prompt('Ваш промпт',T),after=strip('Одно действие, камера и две детали для сохранения.')),
21:dict(body=ol(['Откройте Алису AI и режим «Оживить».','Прикрепите вымышленный рисунок и вставьте промпт.','Запустите один раз.'])),
22:dict(lead='Пока ждёте, подготовьтесь к проверке учебного клипа.',body=prompt('Общий запрос',P)+ol(['Движение и камера','Герой','Фон'])),
23:dict(lead='Посмотрите три клипа по очереди и сравните запросы.',body=split(
    '<div class="robot-switch">'+vid(1).replace('cat-clip1','robot-clip1').replace('Клип 1','Робот · клип 1')+'</div>',
    '<div class="robot-tabs" role="group" aria-label="Выберите клип робота">'+''.join(f'<button type="button" class="robot-tab" data-robot="{n}" aria-pressed="{str(n==1).lower()}">Клип {n}</button>' for n in (1,2,3))+'</div>'+
    '<div class="robot-prompt">'+prompt('Запрос 1',R1)+'</div><div class="source-thumb"><img src="../media/robot-source.png" alt="Исходный кадр робота"><span>Исходный кадр</span></div>'),
    after='<div class="lesson-question ek-note reveal-box"><p>В каком клипе снег и приближение камеры?</p><button type="button" class="tap" data-tap="robot" aria-expanded="false">Нажмите</button><span class="tap-answer" data-show="robot">В третьем клипе.</span></div>'),
24:dict(body=compare()+prompt('Общий запрос',P),after=strip('Что совпало с запросом в каждом клипе?')),
25:dict(lead='Проверьте свой клип по своему промпту или учебный по запросу.',body=ol(['Движение и камера','Герой','Фон'])+prompt('Учебный запрос',P)),
26:dict(lead='Выберите один пункт для уточнения и две сохраняемые детали.',body=prompt('Шаблон правки',F),after=strip('Для нового запуска добавьте правку к полному исходному запросу.')),
27:dict(body=compare()+prompt('Общий запрос',P),after=strip('Выбираю клип № …, потому что …')),
28:dict(label='Итоги',body=ol(['Исходный кадр','Промпт и правка','Клип или номер учебного клипа и причина выбора']),after=strip('Отправьте работу туда, куда скажет преподаватель.')),
29:dict(label='Итоги',lead='По какому запросу можно проверить движение и детали?',body=split(source(),
    '<div class="qz ek-note prompt-vote"><div class="qz-opts">'
    '<button type="button" class="qz-opt"><span class="prompt-card"><span class="pc-tag">Промпт 1</span><span class="pc-text">Сделай красиво.</span></span></button>'
    '<button type="button" class="qz-opt" data-ok="1"><span class="prompt-card"><span class="pc-tag">Промпт 2</span><span class="pc-text">'+E(P)+'</span></span></button></div>'
    '<p class="qz-fb" aria-live="polite">Указаны действие, камера и две детали.</p></div>')),
30:dict(label='Итоги',body=cards(card('Узнали','Как описать движение и камеру.'),card('Сделали','Промпт, проверку и правку.'))+graphic('cat-story-path','Кадр с описанием, раскадровка и трейлер')),
31:dict(label='Дома · 10–15 минут',lead='Придумайте другое движение для того же героя.',body=prompt('1. Новое движение',D1)+prompt('2. Одна доработка',D2),after=strip('Что изменится? Что сохранится? К уроку 7: кадр и описание сцены.'))}
sprite=(R/'designbook-sprite.svg').read_text(encoding='utf8')
chrome = '<div class="card-top"><span class="win-dots"><i></i><i></i><i></i></span><span class="win-close" aria-hidden="true"></span></div>'
def orbit(full=True):
    if not full:
        return '<div class="sl-orbit orbit-sparse" aria-hidden="true"><svg class="sl-ico" viewBox="0 0 100 100" style="left:-35px;top:450px;width:220px;height:220px"><use href="#ek-i-heart"/></svg><svg class="sl-ico" viewBox="0 0 100 100" style="left:1140px;top:28px;width:180px;height:180px"><use href="#ek-i-gem"/></svg></div>'
    return '''<div class="sl-orbit" aria-hidden="true"><i class="sl-ring"></i>
    <svg class="sl-ico" viewBox="0 0 100 100" style="left:75px;top:20px;width:150px;height:150px;transform:rotate(-10deg)"><use href="#ek-i-trophy"/></svg>
    <i class="sl-letter" style="left:466px;top:13px;width:78px;height:78px;--fs:36px">P</i>
    <svg class="sl-ico" viewBox="0 0 100 100" style="left:1040px;top:15px;width:130px;height:130px;transform:rotate(12deg)"><use href="#ek-i-heart"/></svg>
    <i class="sl-letter" style="left:68px;top:268px;width:100px;height:100px;--fs:46px">A</i>
    <i class="sl-letter" style="left:1137px;top:327px;width:95px;height:95px;--fs:44px">I</i>
    <svg class="sl-ico" viewBox="0 0 100 100" style="left:102px;top:532px;width:125px;height:125px;transform:rotate(-15deg)"><use href="#ek-i-star"/></svg>
    <i class="sl-letter" style="left:726px;top:613px;width:78px;height:78px;--fs:36px">T</i>
    <svg class="sl-ico" viewBox="0 0 100 100" style="left:1045px;top:540px;width:110px;height:110px;transform:rotate(8deg)"><use href="#ek-i-gem"/></svg></div>'''

def render(s):
 n=s['num']; title=E(s['title']);css='slide--content';kind='content'
 if n==1:
  css,kind='slide--violet','cover'
  body=(orbit()+'<div class="cover-center"><div class="cover-card"><span class="badge">Урок 6</span>'+chrome+f'<h1>{title}</h1><p class="cover-sub">Как описать движение героя и проверить клип?</p><figure class="cover-reference">{scene()}</figure></div></div>')
 elif n==17:
  css,kind='slide--green','break';pause=(R/'svg/s17-pause.svg').read_text(encoding='utf8')
  body=(orbit()+'<div class="cover-center"><div class="bubble">'+f'<h1>{title}</h1><div class="fig">{pause}</div>'+ol(['Посмотрите вдаль.','Поднимите и опустите плечи.','Потянитесь.'])+'</div></div>')
 else:
  v=V[n];practice=18<=n<=28;lead=f'<p class="lead">{E(v["lead"])}</p>' if v.get('lead') else ''
  tag='<span class="badge badge--sm badge--violet">Практика</span>' if practice else '<div class="q-label">'+E(v.get('label','Новая тема'))+'</div>'
  content=tag+f'<h2>{title}</h2>'+lead+'<div class="visual">'+v['body']+'</div>'+v.get('after','')
  if practice:
   css,kind='slide--violet slide--window','practice';body=orbit(False)+f'<div class="lesson-window">{chrome}<div class="sl-body">{content}</div></div>'+f'<span class="sl-pagenum">{n}</span>'
  else:body='<div class="corner-decor" aria-hidden="true"><svg viewBox="0 0 100 100"><use href="#ek-i-star"/></svg></div>'+f'<div class="sl-body">{content}</div>'
 s['kind']=kind
 return f'<section class="slide {css} kind-{kind} lesson-six-{n}" data-index="{n-1}" data-page="{n}" aria-label="Слайд {n}: {title}" hidden>{body}</section>'
parts=[render(s) for s in slides]
css='\n'.join((R/f).read_text(encoding='utf8') for f in ['designbook-fonts.css','designbook-base.css','web-60.css','designbook-slides.css','lesson.css','video.css'])
js=(R/'web.js').read_text(encoding='utf8')+'\n'+(R/'robot-tabs.js').read_text(encoding='utf8')
css += '\n' + (R.parent / 'assets' / 'classroom.css').read_text(encoding='utf-8')
js = (R.parent / 'assets' / 'classroom.js').read_text(encoding='utf-8') + '\n' + js
def fmt(x):return re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',E(x)).replace('\n','<br>')
prompts={10:T,11:P,12:P,13:P,14:P,16:REV,20:T,22:P,23:R1+'\n\n'+R2+'\n\n'+R3,24:P,25:P,26:F,27:P,29:P,31:D1+'\n\n'+D2}
notes=''.join(f'<article class="speaker" data-index="{s["num"]-1}" hidden><h2>{E(s["title"])}</h2><div class="note-meta">{s["start"]}–{s["end"]}</div><p>{fmt(s["speech"])}</p><details open><summary>Действие детей</summary><p>{fmt(s["action"])}</p></details>'+ (f'<p><code>{E(prompts[s["num"]])}</code></p>' if s['num'] in prompts else '')+'</article>' for s in slides)
nav=''.join(f'<button class="jump" data-to="{s["num"]-1}"><span>{s["num"]:02}</span><span>{E(s["title"])}</span><small>{s["start"]}–{s["end"]}</small></button>' for s in slides)
data_json=json.dumps([dict(title=s['title'],kind=s['kind'],prompt=prompts.get(s['num'],''),fallback=None) for s in slides],ensure_ascii=False).replace('</','<\\/')
frame_links=''.join(f'<h4>{kind_label} · клип {n}</h4>'+''.join(f'<a href="../media/{kind}-clip{n}-{i}.png" target="_blank">{label}</a> ' for i,label in [('start','Начало'),('middle','Середина'),('end','Конец')]) for kind,kind_label,count in [('cat','Кот',2),('robot','Робот',3)] for n in range(1,count+1))
page=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Оживляем кадр · Eduson Kids</title><style>{css}</style></head><body class="audience lesson-deck"><main class="stage" id="stage">{''.join(parts)}</main><div class="deck-toolbar"><button id="notesBtn" aria-expanded="false" aria-controls="notesPanel">Преподавателю</button><button id="fullBtn" aria-label="Весь экран">⛶</button></div><nav class="deck-controls" aria-label="Управление слайдами"><button id="prev" aria-label="Предыдущий слайд">←</button><span id="counter" aria-live="polite"></span><button id="next" aria-label="Следующий слайд">→</button></nav><aside id="notesPanel" class="speaker-panel" aria-label="Заметки преподавателя" hidden><header class="speaker-toolbar"><span>Преподавателю</span><div><a href="../scenario.html" target="_blank" rel="noopener">Сценарий</a><button id="contentsBtn">Слайды</button><button id="fontDown" aria-label="Уменьшить шрифт заметок">А−</button><button id="fontUp" aria-label="Увеличить шрифт заметок">А+</button><button id="closeNotes">Закрыть ×</button></div></header><div id="notesScroll">{notes}<details><summary>Если видео не воспроизводится</summary><p>Покажите начало, середину и конец клипа.</p>{frame_links}</details><p><a href="../media/cat-source.jpg" target="_blank">Исходный кадр кота</a> · <a href="../media/robot-source.png" target="_blank">Исходный кадр робота</a></p></div><footer class="speaker-actions"><button id="copyPrompt" hidden>Скопировать для чата урока</button><button id="showFallback" hidden>Пример для сравнения</button><span id="copyStatus" role="status"></span></footer></aside><dialog id="contents"><div class="dialog-top"><h2>План урока · 60 минут</h2><button id="closeContents">Закрыть</button></div><nav>{nav}</nav></dialog><dialog id="fallback"><div class="dialog-top"><h2>Пример для сравнения</h2><button id="closeFallback">Закрыть</button></div><p class="fallback-text"></p><img class="fallback-image" alt="Кадр"><a class="fallback-open" target="_blank" rel="noopener">Открыть отдельно</a></dialog>{sprite}<script>const lessonData={data_json};</script><script>{js}</script></body></html>'''
(D/'source.html').write_text(board.inject(page,'#stage'),encoding='utf8')
# Markdown-to-HTML, with tables, lists, links and emphasis.
def inline(x):
 x=E(x);x=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',x);x=re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',x);x=re.sub(r'`([^`]+)`',r'<code>\1</code>',x);return x
lines=md.splitlines();out=[];i=0
while i<len(lines):
 line=lines[i]
 if line.startswith('|'):
  table=[]
  while i<len(lines) and lines[i].startswith('|'):table.append([x.strip() for x in lines[i].strip('|').split('|')]);i+=1
  out.append('<table>'+''.join('<tr>'+''.join(f'<{"th" if j==0 else "td"}>{inline(c)}</{"th" if j==0 else "td"}>' for c in row)+'</tr>' for j,row in enumerate([table[0]]+table[2:]))+'</table>');continue
 if line.startswith('#'):
  n=len(line)-len(line.lstrip('#'));out.append(f'<h{n}>{inline(line[n:].strip())}</h{n}>')
 elif line.strip():out.append('<p>'+inline(line)+'</p>')
 i+=1
(R/'Сценарий урока.html').write_text('<!doctype html><html lang="ru"><meta charset="utf-8"><title>Сценарий · Оживляем кадр</title><style>body{font:17px/1.55 Arial,sans-serif;max-width:920px;margin:auto;padding:30px;color:#222}h2{color:#6f5cc4;margin-top:40px}h3{border-top:2px solid #ddd;padding-top:20px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ddd;padding:8px;vertical-align:top;text-align:left}th{background:#efecfb}a{color:#604bb4}</style><main>'+''.join(out)+'</main></html>',encoding='utf8')
(R/'scenario.html').write_bytes((R/'Сценарий урока.html').read_bytes())
import runpy
runpy.run_path(str(R/'make_standalone.py'), run_name='__main__')
print('Собрано 31 слайд, 60 минут')
