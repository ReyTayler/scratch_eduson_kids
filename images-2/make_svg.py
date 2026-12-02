"""Собирает учебные рисунки урока 5 из общих деталей сцены."""

from pathlib import Path


ROOT = Path(__file__).parent / "svg"

PALETTE = """
<defs>
  <linearGradient id="sky" x2="0.25" y2="1">
    <stop stop-color="#090C18"/><stop offset=".72" stop-color="#121827"/>
    <stop offset="1" stop-color="#262C40"/>
  </linearGradient>
  <linearGradient id="surface" x2=".15" y2="1">
    <stop stop-color="#A8AABA"/><stop offset="1" stop-color="#666C82"/>
  </linearGradient>
  <linearGradient id="crater-rim" x2="0" y2="1">
    <stop stop-color="#D1D7E4"/><stop offset=".61" stop-color="#97A6C0"/>
    <stop offset="1" stop-color="#747F9D"/>
  </linearGradient>
  <linearGradient id="crater-floor" x2="0" y2="1">
    <stop stop-color="#454F6D"/><stop offset="1" stop-color="#73819F"/>
  </linearGradient>
  <linearGradient id="ground-shadow">
    <stop stop-color="#2A344E" stop-opacity="0"/>
    <stop offset="1" stop-color="#29334A" stop-opacity=".75"/>
  </linearGradient>
  <linearGradient id="smurf-blue" x2="1" y2="1">
    <stop stop-color="#87D7FF"/><stop offset=".5" stop-color="#4EAAEE"/>
    <stop offset="1" stop-color="#3284CF"/>
  </linearGradient>
  <linearGradient id="cream-suit" x2=".8" y2="1">
    <stop stop-color="#FFF5D9"/><stop offset=".62" stop-color="#F0E0BD"/>
    <stop offset="1" stop-color="#CBB796"/>
  </linearGradient>
  <linearGradient id="scarf" x2=".3" y2="1">
    <stop stop-color="#F0504C"/><stop offset=".48" stop-color="#DA303C"/>
    <stop offset="1" stop-color="#A71E35"/>
  </linearGradient>
  <linearGradient id="beam">
    <stop stop-color="#FFF3A8" stop-opacity=".62"/>
    <stop offset="1" stop-color="#FFF4B5" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="lamp" x2="0" y2="1">
    <stop stop-color="#FFF7CB"/><stop offset="1" stop-color="#F6C35D"/>
  </linearGradient>
  <g id="crater">
    <path d="M-55 5Q-51-7-27-13 1-20 25-14 52-10 59 5 49 20 4 22-35 23-55 5Z"
          fill="#586482" opacity=".64"/>
    <path d="M-56 2Q-49-10-27-16 3-22 29-15 53-10 57 3 45 16 6 17-36 17-56 2Z"
          fill="url(#crater-rim)" stroke="#737F9E" stroke-width="2"/>
    <path d="M-46 2Q-32-13 4-12 42-11 47 1 33 11 4 12-30 12-46 2Z"
          fill="url(#crater-floor)"/>
    <path d="M-43 3Q-17 13 11 10 31 9 44 3M-46-4Q-26-16 2-16"
          fill="none" stroke="#C8D5E8" stroke-width="2" stroke-linecap="round" opacity=".7"/>
  </g>
</defs>
"""

SKY = """
<rect width="800" height="450" fill="url(#sky)"/>
<g fill="#A8B8D8" opacity=".38">
  <circle cx="59" cy="53" r="1.4"/><circle cx="167" cy="81" r="1.2"/>
  <circle cx="267" cy="48" r="1.4"/><circle cx="379" cy="83" r="1.2"/>
  <circle cx="472" cy="34" r="1.1"/><circle cx="557" cy="89" r="1.5"/>
  <circle cx="657" cy="57" r="1.3"/><circle cx="756" cy="75" r="1.4"/>
</g>
<g fill="#BBCCE8">
  <circle cx="46" cy="147" r="2"/><circle cx="83" cy="210" r="2"/>
  <circle cx="145" cy="183" r="1.4"/><circle cx="130" cy="134" r="2.3"/>
  <circle cx="199" cy="157" r="1.7"/><circle cx="341" cy="133" r="2"/>
  <circle cx="393" cy="173" r="2.6"/><circle cx="445" cy="141" r="1.5"/>
  <circle cx="487" cy="224" r="2"/><circle cx="518" cy="149" r="1.7"/>
  <circle cx="731" cy="145" r="2"/><circle cx="759" cy="236" r="2"/>
</g>
<path d="M106 153v14m-7-7h14m336 53v16m-8-8h16m288-39v12m-6-6h12"
      fill="none" stroke="#DEE4FF" stroke-linecap="round" stroke-width="2"/>
<path d="M0 351Q73 303 142 320L220 298 293 326 377 297 463 322 540 300
         630 305 726 275 800 286V450H0Z" fill="#575D8B"/>
<path d="m295 330 82-33 86 25-41-5-38-12-48 19zm333-24 98-31 74 11v8
         l-73-10-38 24zM0 351l61-26 81-5-41 12-53 5Z" fill="#7882A6"/>
<path d="m142 320 78-22 73 28-37-9-35-11-44 18m284-2 79-22 90 5-91 5-41 18"
      fill="none" stroke="#838EAE" stroke-width="2.4" opacity=".7"/>
<path d="M0 351q62-16 137-7 143-22 215 7 88 17 170-3 138-36 278-25V450H0Z"
      fill="url(#surface)" stroke="#4B527C" stroke-width="3"/>
<g fill="none" stroke="#C7CDDB" stroke-width="2" stroke-linecap="round" opacity=".56">
  <path d="M19 365q55-12 92-9m246 11q60 15 115 0m208-25q60-10 99-7"/>
  <path d="m319 421 26 3m132-1 27 3m-462-24 20-3m645-30 49-4"/>
  <path d="M6 431q12-4 30-4m109 9q18 3 33 1m365-21q26-5 42-3m-13-35 22-4m-150 16 15-2m-337-21 20 1"/>
</g>
<use href="#crater" transform="translate(90 401) rotate(5) scale(.95 .78)"/>
<use href="#crater" transform="translate(409 404) rotate(-2) scale(1.12 .87)"/>
<use href="#crater" transform="translate(742 410) rotate(-2) scale(.93 .76)"/>
<use href="#crater" transform="translate(503 362) scale(.37 .29)" opacity=".65"/>
<use href="#crater" transform="translate(123 360) scale(.28 .22)" opacity=".6"/>
<g fill="#7080A4" stroke="#A3AFCB" stroke-width="2">
  <path d="m157 409 8-10 15 3 6 8-16 4Zm158-50 8-7 14 4 4 8-15 3Z"/>
  <path d="m492 387 7-10 11 1 8 9-8 5Zm174 36 8-11 16 1 8 10-13 6Z"/>
  <path d="m749 358 6-5 10 2 4 7-11 3ZM93 357l5-6 8 2 5 5-9 3Z"/>
</g>
<path d="M562 351q22-2 67 0l49 9q-7 15-109 14-48-1-81-11 22-8 74-12Z"
      fill="url(#ground-shadow)"/>
"""

BEACON_TOP = """
<path d="M629 193 800 164v88l-171-36Z" fill="url(#beam)"/>
<path d="m653 201 128-24m-130 31 130 22" fill="none" stroke="#F9E698"
      stroke-width="1.5" opacity=".35" stroke-linecap="round"/>
<g stroke="#301E35" stroke-width="4" stroke-linejoin="round">
  <path d="M570 219h102v13H570Z" fill="#716079"/>
  <path d="M577 219v-18m87 18v-18m-87 8h87" fill="none" stroke="#9F91AA" stroke-width="3"/>
  <rect x="586" y="184" width="70" height="38" rx="4" fill="url(#lamp)"/>
  <path d="m580 185 35-29a9 9 0 0 1 11 0l36 29Z" fill="#DF7843"/>
  <path d="M621 154v-11" stroke="#A891A4" stroke-linecap="round"/>
</g>
<circle cx="621" cy="142" r="5" fill="#FFDA83"/>
<path d="m596 180 19-17m12 3 20 17M574 224h94"
      fill="none" stroke="#FFD0A4" stroke-width="2.2" stroke-linecap="round"/>
<path d="M601 188v30m39-30v30" stroke="#A57260" stroke-width="3"/>
<path d="M608 210q13-24 26 0Z" fill="#FFF7D5"/>
<path d="M613 207h16m-17 5h18" stroke="#C18A51" stroke-width="1.8" stroke-linecap="round"/>
"""


def beacon(extra_height):
    # Удлиняем башню, сохраняя крышу, фонарь, круглое окно и основание.
    top = 223 - extra_height
    window = 272 - extra_height / 2
    return f"""
<g stroke="#301E35" stroke-width="4" stroke-linejoin="round">
  <path d="M577 349 593 {top}h56l18 {349 - top}Z" fill="#F3D7A7"/>
  <path d="M632 {top + 2}l17-2 18 {349 - top}h-22Z" fill="#C5937A" stroke="none"/>
  <path d="M593 {top}h56l4 20h-63Z" fill="#CF6B41" stroke="none"/>
  <path d="M581 313h81l6 38h-92Z" fill="#C4613A"/>
  <path d="m647 313 15 1 6 37h-13Z" fill="#994534" stroke="none"/>
  <path d="M577 349h90l9 13H567Z" fill="#AC8895"/>
  <path d="M609 348v-19a12 12 0 0 1 24 0v19Z" fill="#67516C"/>
  <circle cx="618" cy="{window}" r="14" fill="#526781"/>
  <circle cx="618" cy="{window}" r="9" fill="#75AEDA" stroke-width="2"/>
</g>
<path d="M614 {window - 2}l4-4M596 {top + 29}l-2 15M584 330l-1 8M575 354h26"
      fill="none" stroke="#FFF4D6" stroke-width="2" stroke-linecap="round"/>
<path d="M583 314h15m42 0h20" stroke="#EF9E76" stroke-width="2" stroke-linecap="round"/>
<circle cx="625" cy="335" r="1.7" fill="#FFDA83"/>
<g transform="translate(0 {-extra_height})">{BEACON_TOP}</g>
"""


ROCKET = """
<g stroke="#301E35" stroke-width="4" stroke-linejoin="round">
  <path d="m603 266-27 45-14 50h16l30-34zm37 0 27 45 14 50h-16l-30-34Z" fill="#C66372"/>
  <path d="m599 336-7 15h59l-7-15Z" fill="#716079"/>
  <path d="M600 335q-17-55-17-119 0-72 38-132 38 60 38 132 0 64-17 119Z" fill="#F3D7A7"/>
  <path d="M621 85q38 59 38 131 0 64-17 119h-13q14-56 13-119-2-78-21-131Z"
        fill="#C5937A" stroke="none"/>
  <path d="M591 153q8-38 30-69 22 31 30 69-29-9-60 0Z" fill="#C66372"/>
  <path d="M621 258q9 29 9 71l-3 32h-12l-3-32q0-42 9-71Z" fill="#C66372"/>
  <circle cx="621" cy="207" r="21" fill="#A58C9D"/>
  <circle cx="621" cy="207" r="14" fill="#6084B8" stroke-width="2.5"/>
</g>
<path d="M611 207a10 10 0 0 1 10-10m-18-55 10-27m30 148 3-17m-61 71 7-15"
      fill="none" stroke="#F7C9AC" stroke-width="2.5" stroke-linecap="round"/>
<path d="M587 234q34 11 69 0m-61 61 14 4m25 0 12-4"
      fill="none" stroke="#AE7482" stroke-width="2.2"/>
<path d="M612 346h-17m53 0h-17" stroke="#BCA2B0" stroke-width="2" stroke-linecap="round"/>
"""


SMURF = """
<path d="M193 386q31-4 82 3l38 11q-11 19-117 20-56-1-89-11 30-12 86-23Z"
      fill="url(#ground-shadow)"/>
<ellipse cx="238" cy="403" rx="74" ry="9" fill="#2D374F" opacity=".56"/>
<g stroke="#302635" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">
  <!-- Дальний ботинок и дальняя нога. -->
  <path d="M246 343q14-10 31-2 11 14 9 35l-37 6q-10-19-3-39Z" fill="#D5C3A1"/>
  <path d="M253 373q9 1 23-3 18-1 29 10 11 13-3 17-29 6-56 0-8-5-4-13Z" fill="#EBDDBF"/>
  <path d="M243 393q30 7 64-2l-2 5q-32 12-61 3Z" fill="#9C5737" stroke-width="2.5"/>
  <path d="M251 354q12 5 28 1m-28 8q14 5 30 1" fill="none" stroke="#A8987D" stroke-width="2.3"/>
  <!-- Светлый скафандр с округлым корпусом. -->
  <path d="M275 290q16-6 30 5 10 13 4 33-6 13-17 15l-15-12Z" fill="#D4C2A2"/>
  <path d="M195 279q19-6 58-4 26 5 41 20 11 20-1 46-13 18-39 23-39 8-61-12-20-19-13-49Z" fill="url(#cream-suit)"/>
  <path d="M181 326q22 21 60 25 30 1 53-13l-1 4q-13 17-39 22-39 8-61-12-10-10-12-26Z" fill="#D1BC99" stroke="none"/>
  <path d="M252 295q14 22 10 42-2 15-12 26m-65-39q27 17 64 17 21-1 40-9" fill="none" stroke="#A8987D" stroke-width="2"/>
  <path d="M205 307q16 6 33 8m-42 13q15 7 33 8m64-26 9-1m-10 8 9-1"
        fill="none" stroke="#FFF5DC" stroke-width="2.5" opacity=".76"/>
  <!-- Ближняя нога, ботинок и рука согнуты. -->
  <path d="M196 346q14-7 29 0 15 7 21 27-4 11-19 11l-33-3q-11-18 2-35Z" fill="#EFDFBD"/>
  <path d="M194 359q14 10 34 3m-36 7q17 8 37 2" fill="none" stroke="#A8987D" stroke-width="2.5"/>
  <path d="M195 374q20-6 40 1 16 5 19 19-5 12-39 14-38 1-45-13-2-12 25-21Z" fill="url(#cream-suit)"/>
  <path d="M182 387q10-9 28-9" fill="none" stroke="#FFF4DC" stroke-width="3"/>
  <path d="M170 395q9 13 44 12 33-1 40-13l-1 7q-12 13-41 13-33 0-42-14Z" fill="#AB5B35" stroke-width="2.5"/>
  <path d="M181 404q12 5 28 5m14-1 10-2" fill="none" stroke="#DE9A66" stroke-width="2.3"/>
  <path d="M193 292q-15 2-24 22-10 17 3 29 10 5 20-10 9-10 13-19 6-15-12-22Z" fill="#F5E7C9"/>
  <path d="M172 310q7 8 18 9m-22-2q8 10 18 11" fill="none" stroke="#A8987D" stroke-width="2.5"/>
  <path d="M169 328q7 5 17 4l5 7q-4 12-16 10-13-2-14-10 1-7 8-11Z" fill="#F8EBCD"/>
  <!-- Красный шарф уходит влево двумя концами. -->
  <path d="M197 268q-26 8-48-10-21-18-48-12l2 22q14 11 34 12 11-1 22-1 17 4 39 4Z" fill="url(#scarf)"/>
  <path d="M196 276q-23 4-41 21-14 11-37 5-14 5-22 20 30 12 59 0 12-4 21-16 8-10 27-16Z" fill="#C12738"/>
  <path d="M111 251q16-1 31 10 25 19 47 14m-80-15q14 0 26 8m-27 52q27 8 49-8m-42-3q15 5 31-3"
        fill="none" stroke="#F15A5A" stroke-width="2"/>
  <path d="m103 248-9-5m8 11-10-1m11 7-12 2m13 3-11 5m9 49-10 5m15-2-9 9m13-7-6 12m11-10-4 11"
        fill="none" stroke="#D82B39" stroke-width="3"/>
  <path d="M185 267q31 15 72 12 24-2 38-12 9 6 7 18-2 15-28 22-27 7-58-3-25-8-36-24-3-6 5-13Z" fill="url(#scarf)"/>
  <path d="M190 277q33 23 79 17 15-2 23-8" fill="none" stroke="#F15756" stroke-width="2.2"/>
  <path d="M205 286l2 6m10-2 2 6m11-2 1 6m12-5 1 6m12-6v5m12-6v5m11-7-1 5"
        fill="none" stroke="#FF8170" stroke-width="1.9" opacity=".64"/>
  <!-- Колпак, обод и забрало. -->
  <path d="M177 250q-15-22-8-52 3-29 28-48 25-19 57-17 34 1 51 20 8 11 4 18-7 13-36 9 25 6 34 22 12 15 5 33l-27 22-74 5Z" fill="url(#cream-suit)"/>
  <path d="M175 197q6-24 26-42 22-18 48-17" fill="none" stroke="#FFF5DD" stroke-width="3"/>
  <path d="M203 164q25 18 61 16m-68 17q28-13 62-15" fill="none" stroke="#AD9B7D" stroke-width="2.3"/>
  <path d="M181 202q16-19 39-24m66-20q11 6 13 13"
        fill="none" stroke="#E6D3AF" stroke-width="2.1"/>
  <path d="M180 242q18-34 47-45 30-13 57-3 30 11 37 37 6 28-13 49-18 21-67 13-30-4-47-19-15-13-14-32Z" fill="#AA9C85"/>
  <path d="M190 242q15-28 43-39 31-13 58 0 19 9 23 31 4 25-13 42-14 13-48 11-39-1-58-23-8-9-5-22Z" fill="#15283A" stroke-width="2.3"/>
  <!-- Лицо в три четверти, крупный нос направлен к маяку. -->
  <path d="M193 244q9-31 39-39 26-8 48 2 19 8 19 25 26-5 27 16 1 16-19 21-15 22-50 19-39-2-58-20-8-7-6-24Z" fill="url(#smurf-blue)"/>
  <path d="M201 258q13-3 22 4m47 8q8 8 19 1" fill="none" stroke="#245782" stroke-width="2.2"/>
  <path d="M236 225q3-7 11-10m8 5q7-5 13 1" fill="none" stroke="#1B2B43" stroke-width="3.3"/>
  <ellipse cx="250" cy="239" rx="12" ry="15" transform="rotate(-26 250 239)" fill="#FFF7DE" stroke-width="2"/>
  <ellipse cx="271" cy="231" rx="9.5" ry="12.5" transform="rotate(-24 271 231)" fill="#FFF7DE" stroke-width="2"/>
  <ellipse cx="256" cy="241" rx="4.8" ry="6.5" fill="#1B2B43" stroke="none"/>
  <ellipse cx="276" cy="233" rx="4" ry="5.6" fill="#1B2B43" stroke="none"/>
  <path d="M277 250q5-16 20-21 22-8 29 7 8 16-13 27-13 6-25 1" fill="#58A9DD" stroke="#254C70" stroke-width="2.5"/>
  <path d="M294 240q9-7 18-5" fill="none" stroke="#9FDBF4" stroke-width="2.4" opacity=".86"/>
  <path d="M186 241q-2 20 24 36 16 10 44 14 36 4 54-10 22-18 20-45-1-19-18-35" fill="none" stroke="#E9DAB7" stroke-width="4"/>
  <path d="M198 234q8-15 22-23m-21 14q5-7 11-11m109 12q4 8 4 14"
        fill="none" stroke="#E5F3EF" stroke-width="3" opacity=".88"/>
  <ellipse cx="183" cy="252" rx="13" ry="18" transform="rotate(-16 183 252)" fill="#E2D0A7" stroke-width="3"/>
  <ellipse cx="181" cy="252" rx="7" ry="12" transform="rotate(-16 181 252)" fill="none" stroke="#ABA086" stroke-width="1.8"/>
</g>
"""


def write(name, width, height, artwork):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n{artwork.strip()}\n</svg>\n'
    )
    (ROOT / f"{name}.svg").write_text(svg, encoding="utf-8")



def scene(hero_transform="", landmark_height=0, rocket=False, guide=False):
    landmark = ROCKET if rocket else beacon(landmark_height)
    overlay = ""
    if guide:
        overlay = '''
<path d="M400 135V450" stroke="#FAF6FF" stroke-width="3" stroke-dasharray="9 9" opacity=".8"/>
<rect x="12" y="12" width="776" height="117" rx="12" fill="#234F70" fill-opacity=".52"
      stroke="#A2E5EC" stroke-width="4" stroke-dasharray="12 8"/>
'''
    return (
        PALETTE + SKY + f'<g>{landmark}</g>'
        + f'<g transform="{hero_transform}">{SMURF}</g>' + overlay
    )


def main():
    ROOT.mkdir(exist_ok=True)
    final = scene()
    write("draft-center", 800, 450, scene("translate(157 0)"))
    write("draft-crowded", 800, 450, scene(rocket=True))
    write("draft-fixed", 800, 450, final)
    write("draft-guide", 800, 450, scene(guide=True))
    write("beacon-tall", 800, 450, scene(landmark_height=76))
    write("hero-small", 800, 450, scene("translate(102.9 173.04) scale(.58)"))
    formats = '''
<g fill="#F0EBFF" stroke="#644BB0" stroke-width="5">
  <rect x="49" y="79" width="288" height="162" rx="16"/>
  <rect x="397" y="52" width="216" height="216" rx="16"/>
  <rect x="691" y="16" width="162" height="288" rx="16"/>
</g>
<g fill="none" stroke="#9B83DC" stroke-width="5.5" stroke-linecap="round">
  <path d="M70 117V99h20m226 18V99h-20M70 203v18h20m226-18v18h-20"/>
  <path d="M418 90V72h20m154 18V72h-20M418 230v18h20m154-18v18h-20"/>
  <path d="M712 54V36h20m100 18V36h-20M712 266v18h20m100-18v18h-20"/>
</g>
<g fill="#30205A" font-family="Arial, sans-serif" font-weight="700" text-anchor="middle">
  <text x="193" y="176" font-size="44">16:9</text>
  <text x="505" y="176" font-size="44">1:1</text>
  <text x="772" y="176" font-size="44">9:16</text>
</g>
'''
    write("frame-formats", 902, 320, formats)


if __name__ == "__main__":
    main()
