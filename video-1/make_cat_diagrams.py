from pathlib import Path
import base64
R=Path('video-1'); D=R/'svg';D.mkdir(exist_ok=True)
def uri(file):
 p=R/'media'/file
 return 'data:image/'+('jpeg' if p.suffix=='.jpg' else 'png')+';base64,'+base64.b64encode(p.read_bytes()).decode()
base=uri('cat-source.jpg');start=uri('cat-clip1-start.png');middle=uri('cat-clip1-middle.png');end=uri('cat-clip1-end.png')
style='<style>text{font-family:Inter,Arial,sans-serif;fill:#17171c;font-weight:700}.small{font-size:21px}.head{font-size:25px}.line{stroke:#5445bd;stroke-width:6;fill:none;marker-end:url(#arrow)}</style><defs><marker id="arrow" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" refX="16" refY="9" orient="auto"><path d="M0 0L18 9L0 18z" fill="#5445bd"/></marker><clipPath id="round"><rect width="480" height="270" rx="18"/></clipPath></defs>'
def img(x,y,w,h,ref=base):return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="{ref}"/>'
def txt(x,y,t,cl='head'):return f'<text x="{x}" y="{y}" class="{cl}" text-anchor="middle">{t}</text>'
def file(name,body,height=390): (D/f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 {height}">{style}{body}</svg>',encoding='utf8')
file('cat-scene-parts',img(275,5,550,310)+f'<path class="line" d="M340 343 L500 228"/><path class="line" d="M760 343 L720 110"/>'+txt(300,380,'Герой')+txt(805,380,'Место'))
file('cat-scene-formula',img(25,45,360,202)+txt(205,286,'Исходный кадр')+txt(438,170,'+')+f'<rect x="475" y="65" width="255" height="160" rx="20" fill="#eeeafa"/>'+txt(602,125,'Описание')+txt(602,160,'движения','small')+txt(775,170,'→')+f'<rect x="820" y="65" width="255" height="160" rx="20" fill="#e0f9ed"/>'+txt(947,125,'Короткая')+txt(947,160,'сцена','small'))
file('cat-motion-camera',img(65,15,440,247)+img(605,15,440,247)+f'<path class="line" d="M200 297 C245 265 325 265 370 297"/><rect x="650" y="280" width="44" height="29" rx="5" fill="none" stroke="#5445bd" stroke-width="5"/><circle cx="672" cy="294" r="7" fill="none" stroke="#5445bd" stroke-width="4"/><path class="line" d="M710 294 L890 294"/>'+txt(285,350,'Кот поворачивает голову')+txt(825,350,'Камера приближается'))
# Pairs use the same source and a clear zoom crop; camera change is represented as a schematic.
file('cat-camera-compare',txt(270,30,'Камера стоит на месте')+txt(830,30,'Камера приближается: схема')+img(10,55,250,150,start)+img(275,55,250,150,end)+img(570,55,250,150,start)+f'<svg x="835" y="55" width="250" height="150" viewBox="120 72 560 336" preserveAspectRatio="xMidYMid slice">'+img(0,0,800,480,end)+'</svg>'+txt(135,245,'Начало','small')+txt(400,245,'Конец','small')+txt(695,245,'Начало','small')+txt(960,245,'Конец','small')+txt(550,325,'В какой паре вся сцена стала крупнее?','small'))
file('cat-scene-details',img(275,5,550,310)+f'<path class="line" d="M280 340 L525 90"/><path class="line" d="M820 340 L735 120"/>'+txt(235,380,'Синяя шляпа')+txt(870,380,'Дождь за окном'))
file('cat-check-result',img(15,55,310,174)+img(395,55,310,174,uri('cat-clip1-middle.png'))+f'<rect x="770" y="55" width="300" height="174" rx="20" fill="#e0f9ed"/>'+txt(170,270,'Попросили','small')+txt(550,270,'Увидели','small')+txt(920,270,'Проверили','small')+txt(920,145,'Синяя шляпа','small')+txt(355,155,'→')+txt(738,155,'→'))
file('cat-story-path',img(5,15,255,153,base)+img(347,25,120,72,start)+img(470,25,120,72,middle)+img(593,25,120,72,end)+img(840,15,255,153,end)+txt(133,202,'Кадр и описание','small')+txt(530,145,'Раскадровка','small')+txt(968,202,'Трейлер','small')+txt(300,94,'→')+txt(778,94,'→'),height=220)
print('cat SVG drafts generated')
