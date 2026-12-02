"""Собирает презентацию преподавателя и HTML-сценарий урока 5."""

import base64
import json
import re
from functools import cache
from html import escape as e
from pathlib import Path
from urllib.parse import urlsplit

import board


ROOT = Path(__file__).resolve().parent
R = ROOT
D = ROOT / 'dist'
D.mkdir(exist_ok=True)
N = 30
md = (ROOT / 'Сценарий урока.md').read_text(encoding='utf-8')
PROMPT_LINE = re.compile(
    r'^(Промт для чата урока|Пример промта|Фраза для промта|Шаблон промта|'
    r'Пример уточнения|Шаблон уточнения|Шаблон доработки): `([^`]+)`$', re.M
)


def parse_slides(markdown):
    slides = {}
    for section in re.split(r'(?=^### Слайд \d+\.)', markdown, flags=re.M)[1:]:
        section = re.split(r'^(?:---|## )', section, flags=re.M)[0]
        number, title = re.match(r'### Слайд (\d+)\. (.*)', section).groups()
        start, end = re.search(r'\*\*Время:\*\* (\d+)[–—-](\d+)', section).groups()
        speech, action = section.split('**Текст для учителя:**', 1)[1].split('**Действие:**', 1)
        prompts = [text for _, text in PROMPT_LINE.findall(action)]
        action = PROMPT_LINE.sub('', action)
        slides[int(number)] = dict(title=title.strip(), start=int(start), end=int(end),
                                   minutes=int(end) - int(start), speech=speech.strip(),
                                   action=action.strip(), prompts=prompts)
    assert sorted(slides) == list(range(1, N + 1)), sorted(slides)
    checkpoints = [0, *(s['end'] for s in slides.values())]
    assert checkpoints[-1] == 60
    assert [s['start'] for s in slides.values()] == checkpoints[:-1]
    assert all(s['minutes'] > 0 for s in slides.values())
    return slides


parsed = parse_slides(md)
PROMPT = parsed[10]['prompts'][0]
REVISION = parsed[23]['prompts'][0]
REFERENCE_FILE = 'media/smurf-reference.jpg'
REFERENCE_ALT = 'Смурфик в светлом скафандре и красном шарфе на Луне, справа маяк'
PAUSE_SVG = 's17-pause'
fallback = {
    18: ('draft-center', 'Вариант 1. Для сравнения откройте слайд 21.'),
    21: ('draft-crowded', 'Вариант 2. Сравните с вариантом 1.'),
    24: ('draft-fixed', 'Вариант 3. Сравните с вариантом 1.')
}


@cache
def image_url(name):
    data = base64.b64encode((ROOT / 'svg' / f'{name}.svg').read_bytes()).decode('ascii')
    return f'data:image/svg+xml;base64,{data}'


def illustration(name, alt=''):
    return f'<img class="illustration" src="{image_url(name)}" alt="{e(alt)}">'


def art(name, alt, label=''):
    caption = f'<figcaption>{e(label)}</figcaption>' if label else ''
    return f'<figure class="art"><div class="art-frame">{illustration(name, alt)}</div>{caption}</figure>'


def art_row(*items):
    return '<div class="art-row">' + ''.join(items) + '</div>'


def ol(items):
    return '<ol class="steps">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ol>'


def strip(text, class_name=''):
    return f'<p class="strip {class_name}">{e(text)}</p>'


def question(text):
    return f'<div class="lesson-question ek-note"><p>{e(text)}</p></div>'


def opt(label, ok):
    mark = ' data-ok="1"' if ok else ''
    return f'<button type="button" class="qz-opt"{mark}>{e(label)}</button>'


def quiz(text, choices, feedback):
    buttons = ''.join(opt(label, ok) for label, ok in choices)
    return (f'<div class="qz qz-line ek-note"><p class="qz-q">{e(text)}</p>'
            f'<div class="qz-opts">{buttons}</div><p class="qz-fb" aria-live="polite">{e(feedback)}</p></div>')


def prompt_card(label, text):
    content = re.sub(r'\[[^\[\]]+\]', r'<span class="hl">\g<0></span>', e(text))
    return f'<div class="prompt-card"><span class="pc-tag">{e(label)}</span><p class="pc-text">{content}</p></div>'


def card(title, text):
    return f'<div class="info-card"><h3>{e(title)}</h3><p>{e(text)}</p></div>'


def card_list(title, items):
    bullets = ''.join(f'<li>{e(item)}</li>' for item in items)
    return f'<div class="info-card"><h3>{e(title)}</h3><ul class="clean">{bullets}</ul></div>'


def cards(*items):
    return f'<div class="cards count-{len(items)}">' + ''.join(items) + '</div>'


def agenda(rows):
    return '<div class="agenda">' + ''.join(
        f'<div class="agenda-row"><span class="t">{time}</span><div class="tt">{e(text)}</div></div>'
        for time, text in rows) + '</div>'


def card_items(label):
    after_heading = md.split(f'Карточка **{label}:**', 1)[1].lstrip()
    return [line[2:].strip() for line in after_heading.split('\n\n', 1)[0].splitlines()]


ALT_CENTER = 'Смурфик в красном шарфе и белом колпаке в центре, маяк справа, спокойное небо сверху'
ALT_CROWDED = 'Смурфик в красном шарфе и белом колпаке слева, высокая ракета заходит в верхнюю полосу'
ALT_FIXED = 'Смурфик в красном шарфе и белом колпаке слева, маяк справа, спокойное небо сверху'
CENTER = art('draft-center', ALT_CENTER, 'Вариант 1')
CROWDED = art('draft-crowded', ALT_CROWDED, 'Вариант 2')
FIXED = art('draft-fixed', ALT_FIXED, 'Вариант 3')

CRITERIA = ('Широкий кадр 16:9', 'Узнаваемый герой на нужной стороне', 'Важный предмет на другой стороне',
            'Свободный верх и кадр без надписей')
CHECKLIST = ol(CRITERIA)
CRITERIA_TABLE = (
    '<table class="criteria-table"><thead><tr><th>Условие</th><th>Кадр 1</th><th>Кадр 2</th></tr></thead>'
    '<tbody>' + ''.join(f'<tr><th scope="row">{e(item)}</th><td>—</td><td>—</td></tr>' for item in CRITERIA)
    + '</tbody></table>'
)


def full_art(name, alt):
    return f'<div class="skill-figure">{illustration(name, alt)}</div>'


S = {
    2: dict(label='План занятия', body=agenda([
        ('0–5', 'План и цель'), ('5–10', 'От образа героя к кадру'),
        ('10–28', 'Композиция, сравнение и пауза'), ('28–54', 'Генерация и уточнение в Алисе'),
        ('54–60', 'Самопроверка, итоги и домашнее задание'),
    ])),
    3: dict(label='Цель · что будет в конце', body=
        strip(re.search(r'Формулировка цели: \*(.+?)\*', md)[1]) + cards(
            card_list('Узнаете', card_items('Узнаете')),
            card_list('Сделаете', card_items('Сделаете')),
        )),
    4: dict(label='Повторение', lead='Просили зелёную черепаху с красным рюкзаком у реки.',
        body=full_art('review-styles', 'Черепаха в двух стилях'),
        after=question('Что изменилось, кроме стиля?')),
    5: dict(label='Повторение', body=cards(
        card('Урок 4 · образ героя', 'Предмет, фон и стиль. Применим к новому примеру: смурфик на Луне.'),
        card('Урок 5 · кадр для афиши', 'Форма кадра, положение героя и свободное место сверху.'),
    ), after=question('Как объяснить, где должен стоять смурфик?')),
    6: dict(label='Новая тема', lead='Композиция показывает, как расположены части картинки.',
        body='<div class="split">' + art('draft-guide', ALT_FIXED) + '<div class="stack">'
        + ol(['Герой слева', 'Маяк справа', 'Спокойное небо сверху']) + '</div></div>'),
    7: dict(label='Новая тема', lead='Первое число относится к ширине, второе — к высоте.',
        body=full_art('frame-formats', 'Рамки 16 к 9, 1 к 1, 9 к 16'),
        after=quiz('Какой формат подходит для широкой афиши?', [('1:1', False), ('16:9', True), ('9:16', False)],
                   '16:9. Такая рамка заметно шире, чем выше.')),
    8: dict(label='Новая тема',
        body=art_row(art('draft-fixed', ALT_FIXED, 'Первый кадр'),
                    art('hero-small', 'Тот же кадр, смурфик меньше', 'Второй кадр')),
        after=question('Где легче узнать героя? Какую деталь вы разглядели?')),
    9: dict(label='Новая тема', lead='Сверху оставляем место для будущего названия.',
        body=art_row(art('beacon-tall', 'Смурфик слева, фонарь высокого маяка справа занимает верхнюю полосу', 'Первый кадр'),
                    art('draft-fixed', ALT_FIXED, 'Второй кадр')),
        after=quiz('Где верхняя полоса свободна от крупных объектов?', [('В первом', False), ('Во втором', True)],
                   'Во втором. В первом верхнюю полосу занимает верхушка маяка.')),
    10: dict(label='Новая тема', lead='Назовите задачу, опишите сцену, задайте расположение и формат.',
        body=prompt_card('Пример промта', PROMPT) + CHECKLIST),
    11: dict(label='Новая тема', lead='Два результата одной задачи могут различаться.',
        body=art_row(CENTER, CROWDED), after=question('Что совпало с промтом на каждом рисунке?')),
    12: dict(label='Новая тема', body='<div class="split score-demo">'
        + art_row(CENTER, CROWDED) + CHECKLIST + '</div>',
        after=quiz('Какой вариант совпал по большему числу условий?', [('Вариант 1', True), ('Вариант 2', False)],
                   '1: три совпадения. Смурфик в центре. 2: два совпадения. Нет маяка, верх занят.')),
    13: dict(label='Новая тема', lead='Выбран вариант 1. Герой оказался в центре.',
        body='<div class="split prompt-choice-quiz">' + CENTER
        + quiz('Как попросить целевую правку?', [('Сделай картинку лучше.', False),
            ('Передвинь смурфика целиком влево. Сохрани красный шарф и маяк справа.', True)],
            'Теперь можно проверить место героя, красный шарф и маяк.') + '</div>'),
    15: dict(lead='Выберите своего героя или возьмите «Смурфик на Луне».', body=cards(
        card('Герой', 'Запишите два признака, по которым его узнают.'),
        card('Место героя', 'Выберите левую или правую сторону кадра.'),
        card('Предмет игры', 'Поместите его с другой стороны. Верх оставьте свободным.'),
    )),
    16: dict(body=ol([
        'Откройте Алису AI.',
        'Создайте новый чат.',
        'Выберите «Нарисовать картинку» или начните со слова «Нарисуй».',
    ]) + strip('В запросах используйте вымышленных героев. Личные данные и фото людей не отправляйте.')),
    17: dict(lead='Замените подсказки в квадратных скобках словами о своей игре.',
        body=prompt_card('Шаблон промта', parsed[17]['prompts'][0])),
    18: dict(lead='Отправьте полный промт. Попросите несколько вариантов.', body=
        prompt_card('Добавьте к промту', parsed[18]['prompts'][0]) + cards(
        card('Пришло несколько', 'Выберите любые две картинки для проверки.'),
        card('Пришла одна', 'Возьмите её для сравнения с уточнённой версией.'),
    ), after=strip('Пока рисуется, переходите к проверке.')),
    19: dict(lead='Запишите свои четыре условия до просмотра результата.', body=CRITERIA_TABLE,
        after=strip('В каждой колонке будете отмечать, что совпало.')),
    20: dict(lead='Для каждого кадра отметьте «да» или «нет» по четырём условиям.',
        body=cards(card('Кадр 1', 'Сколько условий выполнено? Что не совпало?'),
                   card('Кадр 2', 'Проверьте по тому же списку.')),
        after=strip('Беру этот кадр, потому что… Скачайте его, чтобы сравнить с результатом правки.')),
    21: dict(lead='Какой кадр лучше подходит для афиши «Смурфик на Луне»?',
        body=art_row(CENTER, CROWDED),
        after=strip('Своя картинка уже есть? Закончите её проверку и отметьте нужную правку.')),
    22: dict(lead='Выберите один промах, который сильнее всего мешает вашему замыслу.',
        body=prompt_card('Шаблон уточнения', parsed[22]['prompts'][0]),
        after=strip('Всё совпало? Попробуйте сделать героя крупнее, не закрывая важные части.')),
    23: dict(lead='В том же чате укажите, какую картинку взять за основу.',
        body=prompt_card('Пример уточнения', REVISION),
        after=strip('Отправьте просьбу. Пока ждёте, откройте первую выбранную версию.')),
    24: dict(lead='Сравните свои кадры. Если ждёте ответ, посмотрите на эти два.',
        body=art_row(CENTER, FIXED),
        after=strip('Что изменилось? Что сохранилось? Проверьте четыре условия ещё раз.')),
    25: dict(body=ol([
        'Откройте выбранную картинку в Алисе и скачайте её.',
        'Проверьте файл в загрузках. Сохраните первую версию рядом.',
        'Приложите исходный промт, уточнение и одну причину выбора.',
    ]), after=strip('Работали с кадрами на слайдах? Пришлите их номера, запросы и причину выбора.')),
    26: dict(lead='Покажите две версии и видимую разницу.',
        body=cards(card('До', 'Что вы решили исправить?'),
                   card('После', 'Где видно результат и какой кадр вы оставили?'))),
    27: dict(label='Итоги',
        body=quiz('Герой в центре. Как попросить поставить его справа?',
            [('Поставь героя справа', True), ('Улучши кадр', False)],
            'Правая сторона — признак, который можно проверить на картинке.')
        + quiz('Герой справа, но пропал нужный предмет. Кадр готов?',
            [('Да', False), ('Нет', True)], 'Проверьте и изменение, и то, что должно было сохраниться.')),
    28: dict(label='Итоги · что получилось', body=strip(re.search(r'Формулировка: \*(.+?)\*', md)[1], 'strip-green') + cards(
        card_list('Узнали', card_items('Узнали')), card_list('Сделали', card_items('Сделали')),
    ), after=question('Какой признак вы смогли проверить на картинке?')),
    29: dict(label='Дома · 15–20 минут',
        lead='Придумайте и сгенерируйте новую сцену. Сохраните первый кадр, затем дополните его в том же чате.',
        body=prompt_card('1. Шаблон промта', parsed[29]['prompts'][0])
        + prompt_card('2. Шаблон доработки', parsed[29]['prompts'][1]),
        after=strip('Пришлите оба кадра и два промта. Напишите, что изменилось и что сохранилось.')),
    30: dict(label='Следующий урок', body='<div class="split">' + art('draft-fixed', ALT_FIXED)
        + '<div class="stack">' + card('К уроку 6', 'Сохраните выбранный кадр и промт.')
        + card('Следующая задача', 'Представьте, куда герой двинется в первые секунды.') + '</div></div>'),
}

SLIDE_SVG = {
    4: ['review-styles'], 6: ['draft-guide'], 7: ['frame-formats'], 8: ['draft-fixed', 'hero-small'],
    9: ['beacon-tall', 'draft-fixed'], 11: ['draft-center', 'draft-crowded'],
    12: ['draft-center', 'draft-crowded'], 13: ['draft-center'], 14: [PAUSE_SVG],
    21: ['draft-center', 'draft-crowded'],
    24: ['draft-center', 'draft-fixed'], 30: ['draft-fixed'],
}

sprite = (R/'designbook-sprite.svg').read_text(encoding='utf-8')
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



def render_slide(number, slide):
    title = e(slide['title'])
    css_class = 'slide--content'
    kind = 'content'
    if number == 1:
        css_class, kind = 'slide--violet', 'cover'
        reference = base64.b64encode((R / REFERENCE_FILE).read_bytes()).decode('ascii')
        body = (orbit() + '<div class="cover-center"><div class="cover-card">'
                + '<span class="badge">Урок 5</span>' + chrome + f'<h1>{title}</h1>'
                + '<p class="cover-sub">Как сгенерировать кадр для афиши своей игры?</p>'
                + '<figure class="cover-reference">'
                + f'<img class="illustration" src="data:image/jpeg;base64,{reference}" alt="{e(REFERENCE_ALT)}">'
                + '</figure></div></div>')
    elif number == 14:
        css_class, kind = 'slide--green', 'break'
        pause_art = (R / 'svg' / f'{PAUSE_SVG}.svg').read_text(encoding='utf-8')
        body = (orbit() + '<div class="cover-center"><div class="bubble">'
                + f'<h1>{title}</h1><div class="fig">{pause_art}</div>'
                + ol(['Посмотрите вдаль.', 'Поднимите и опустите плечи.', 'Потянитесь.'])
                + '</div></div>')
    else:
        screen = S[number]
        practice = 15 <= number <= 26
        label = 'Практика' if practice else screen['label']
        tag = (f'<span class="badge badge--sm badge--violet">{e(label)}</span>' if practice
               else f'<div class="q-label">{e(label)}</div>')
        lead_text = screen.get('lead')
        lead = f'<p class="lead">{e(lead_text)}</p>' if lead_text else ''
        content = (f'{tag}<h2>{title}</h2>{lead}<div class="visual">{screen["body"]}</div>'
                   + screen.get('after', ''))
        if practice:
            css_class, kind = 'slide--violet slide--window', 'practice'
            body = (orbit(False) + f'<div class="lesson-window">{chrome}<div class="sl-body">{content}</div></div>'
                    + f'<span class="sl-pagenum">{number}</span>')
        else:
            body = ('<div class="corner-decor" aria-hidden="true"><svg viewBox="0 0 100 100">'
                    + '<use href="#ek-i-star"/></svg></div>' + f'<div class="sl-body">{content}</div>')
    slide['kind'] = kind
    return (f'<section class="slide {css_class} kind-{kind} sl-{number}" data-index="{number - 1}" '
            f'data-page="{number}" aria-label="Слайд {number}: {title}" hidden>{body}</section>')


sections = [render_slide(number, parsed[number]) for number in range(1, N + 1)]

NB = re.compile(r'(?<![\w-])(в|и|с|к|о|у|а|на|не|по|за|из|для|от|до|что)\s(?=[\w«\[])', re.I)
def typo(html):
    return re.sub(r'>([^<]+)<', lambda m: '>' + NB.sub(lambda x: x[1] + chr(160), m[1]) + '<', html)
sections = [typo(x) for x in sections]
css = '\n'.join((R/f).read_text(encoding='utf-8') for f in ['designbook-fonts.css', 'designbook-base.css', 'web-60.css', 'designbook-slides.css', 'lesson.css'])
js = (R/'web.js').read_text(encoding='utf-8')
TITLE = 'Генерация изображений. Часть 2'
head = lambda t: f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><style>{css}</style></head>'

def inline(x, relative_prefix=''):
    x = e(x, quote=False)
    x = re.sub(r'`([^`]+)`', r'<code>\1</code>', x)
    x = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', x)
    x = re.sub(r'(?<!\*)\*(?!\*)(.+?)\*', r'<em>\1</em>', x)

    def link(match):
        label, href = match.groups()
        target = urlsplit(href)
        if not target.scheme and target.path and not href.startswith('/'):
            href = relative_prefix + href
        href = href.replace('"', '&quot;')
        return f'<a href="{href}">{label}</a>'

    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, x)

def formatted(t):
    return ''.join(f'<p>{inline(x, relative_prefix="../")}</p>' for x in t.split('\n\n'))
notes = ''.join(f'<article class="speaker" data-index="{n-1}" hidden><h2>{e(parsed[n]["title"])}</h2><div class="note-meta">{parsed[n]["start"]:02}–{parsed[n]["end"]:02} мин · {parsed[n]["minutes"]} мин на слайд</div>{formatted(parsed[n]["speech"])}<details open><summary>Действие детей</summary>{formatted(parsed[n]["action"])}</details></article>' for n in range(1, N+1))
nav = ''.join(f'<button class="jump" data-to="{n-1}"><span>{n:02}</span><span>{e(parsed[n]["title"])}</span><small>{parsed[n]["start"]:02}–{parsed[n]["end"]:02}</small></button>' for n in range(1, N+1))
data = [dict(title=parsed[n]['title'], kind=parsed[n]['kind'],
             prompt=PROMPT if n == 18 else '\n\n'.join(parsed[n]['prompts']), fallback=fallback.get(n))
        for n in range(1, N+1)]
data_json = json.dumps(data, ensure_ascii=False).replace('</', '<' + chr(92) + '/')
html = f'''{head(TITLE + " · Eduson Kids")}<body class="audience lesson-deck"><main class="stage" id="stage">{"".join(sections)}</main><div class="deck-toolbar"><button id="notesBtn" aria-expanded="false" aria-controls="notesPanel">Преподавателю</button><button id="fullBtn" aria-label="Весь экран">⛶</button></div><nav class="deck-controls" aria-label="Управление слайдами"><button id="prev" aria-label="Предыдущий слайд">←</button><span id="counter" aria-live="polite"></span><button id="next" aria-label="Следующий слайд">→</button></nav><aside id="notesPanel" class="speaker-panel" aria-label="Заметки преподавателя" hidden><header class="speaker-toolbar"><span>Преподавателю</span><div><a href="../Сценарий%20урока.html" target="_blank" rel="noopener">Сценарий</a><button id="contentsBtn">Слайды</button><button id="fontDown" aria-label="Уменьшить шрифт заметок">А−</button><button id="fontUp" aria-label="Увеличить шрифт заметок">А+</button><button id="closeNotes" aria-label="Закрыть заметки">Закрыть ×</button></div></header><div id="notesScroll">{notes}</div><footer class="speaker-actions"><button id="copyPrompt" hidden>Скопировать для чата урока</button><button id="showFallback" hidden>Пример для сравнения</button><span id="copyStatus" role="status"></span></footer></aside><dialog id="contents"><div class="dialog-top"><h2>План урока · 60 минут</h2><button id="closeContents">Закрыть</button></div><nav>{nav}</nav></dialog><dialog id="fallback"><div class="dialog-top"><h2>Пример для сравнения</h2><button id="closeFallback">Закрыть</button></div><p class="fallback-text"></p><img class="fallback-image" alt="Кадр со смурфиком"><a class="fallback-open" target="_blank" rel="noopener">Открыть картинку отдельно</a></dialog>{sprite}<script>const lessonData={data_json};</script><script>{js}</script></body></html>'''
(D/'index.html').write_text(board.inject(html, '#stage'), encoding='utf-8')

def md_html(src):
    out, lines, i, cur = [], src.split('\n'), 0, None
    while i < len(lines):
        L = lines[i]
        if L.startswith('### Слайд'):
            cur = int(re.match(r'### Слайд (\d+)', L)[1]); out.append(f'<h3>{inline(L[4:])}</h3>')
        elif L.startswith('#'):
            lvl = len(L) - len(L.lstrip('#')); out.append(f'<h{lvl}>{inline(L[lvl+1:])}</h{lvl}>'); cur = None
        elif L.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip('|').split('|')]); i += 1
            out.append('<table><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[2:]) + '</table>'); continue
        elif re.match(r'^(- |\d+\. )', L):
            tag = 'ul' if L.startswith('- ') else 'ol'; items = []
            while i < len(lines) and re.match(r'^(- |\d+\. )', lines[i]):
                items.append(re.sub(r'^(- |\d+\. )', '', lines[i])); i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>'); continue
        elif L.strip() == '---' or not L.strip():
            pass
        elif (prompt := PROMPT_LINE.fullmatch(L)) and not urlsplit(prompt[2]).scheme:
            out.append(prompt_card(*prompt.groups()))
        else:
            out.append(f'<p>{inline(L)}</p>')
            if L.startswith('**На экране:**'):
                if cur == 1:
                    out.append(f'<figure><img src="{REFERENCE_FILE}" alt="{e(REFERENCE_ALT)}"></figure>')
                out += [f'<figure><img src="svg/{s}.svg" alt="Рисунок со слайда" loading="lazy"></figure>'
                        for s in SLIDE_SVG.get(cur, [])]
        i += 1
    return ''.join(out)
style = ''':root{--ink:#17171C;--v:#6F61E8;--vb:#F0EEFE;--line:#E3E3EA}html{color-scheme:light}*{box-sizing:border-box}h1,h2,h3{text-wrap:balance}figure{overflow-x:auto}body{margin:0;background:#fff;color:var(--ink);font:17px/1.55 Inter,'Segoe UI',Arial,sans-serif}main{max-width:900px;margin:0 auto;padding:32px 20px 80px}h1{font-size:36px;line-height:1.15;margin:0 0 12px}h2{font-size:25px;margin:44px 0 12px;color:var(--v)}h3{font-size:21px;margin:30px 0 8px;padding-top:18px;border-top:2px solid var(--line)}figure{margin:14px 0;padding:12px;border:1px solid var(--line);border-radius:14px}figure img{display:block;width:100%;height:auto}table{border-collapse:collapse;width:100%;margin:12px 0}th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}th{background:var(--vb)}code{font:14px/1.5 Consolas,monospace;background:#EFEFF2;padding:2px 5px;border-radius:5px;word-break:break-word}a{color:var(--v)}li{margin:3px 0}p{margin:9px 0}'''
style += 'figure svg [id^="hide-"]{visibility:hidden}'
style += '''
.prompt-card{position:relative;margin:28px 0 16px;padding:22px 18px 14px;border-radius:18px;background:#f0eef9}
.prompt-card .pc-tag{position:absolute;top:-14px;left:15px;padding:6px 12px;border-radius:8px;
  background:#8c7ff6;color:#fff;font:800 14px/1.2 Inter,'Segoe UI',Arial,sans-serif;transform:rotate(-2deg)}
.prompt-card .pc-text{margin:0;font:500 16px/1.45 Consolas,monospace;color:#2e2a52;overflow-wrap:anywhere}
.prompt-card .hl{color:#49349c}
'''
(R/'Сценарий урока.html').write_text(f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Генерация изображений. Часть 2 · Сценарий урока</title><style>{style}</style></head><body><main>{md_html(md)}</main></body></html>', encoding='utf-8')
print(f'Собрано: {N} слайдов, минут:', sum(parsed[n]['minutes'] for n in parsed))
