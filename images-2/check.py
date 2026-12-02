"""Проверяет презентацию преподавателя в Microsoft Edge."""

from pathlib import Path
from html.parser import HTMLParser
from math import ceil
import re
from urllib.parse import unquote, urlsplit

from PIL import Image
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
QA = ROOT / "qa" / "image-generation"
SLIDES = 30
LAYOUT = r"""() => {
    const slide = document.querySelector('.slide.active');
    const boundary = slide.getBoundingClientRect();
    const issues = [];
    const visible = x => x.getBoundingClientRect().width && getComputedStyle(x).visibility === 'visible';
    for (const x of slide.querySelectorAll('h1,h2,h3,p,li,.fig,.visual,.qz-opt,.strip,.agenda-row,.tap,a,figure')) {
        if (!visible(x)) continue;
        const r = x.getBoundingClientRect();
        if (r.top < boundary.top - 1 || r.bottom > boundary.bottom + 1 ||
            r.left < boundary.left - 1 || r.right > boundary.right + 1)
            issues.push('граница: ' + x.textContent.trim().slice(0, 90));
        if (x.matches('.visual') && x.scrollHeight > x.clientHeight + 3)
            issues.push('переполнение: ' + x.textContent.trim().slice(0, 90));
    }
    for (const image of slide.querySelectorAll('img.illustration')) {
        if (!image.naturalWidth) issues.push('изображение не открылось: ' + image.alt);
        const prefix = 'data:image/svg+xml;base64,';
        if (!image.src.startsWith(prefix) || !visible(image)) continue;
        const bytes = Uint8Array.from(atob(image.src.slice(prefix.length)), c => c.charCodeAt(0));
        const svg = new DOMParser().parseFromString(new TextDecoder().decode(bytes), 'image/svg+xml');
        const viewBox = svg.documentElement.getAttribute('viewBox')?.split(/[,\s]+/).map(Number);
        if (!viewBox || viewBox.length !== 4) {
            issues.push('SVG без viewBox: ' + image.alt);
            continue;
        }
        const box = image.getBoundingClientRect();
        const scale = Math.min(box.width / viewBox[2], box.height / viewBox[3]);
        const checkText = (text, extraScale = 1) => {
            const fontSize = parseFloat(text.getAttribute('font-size')) * scale * extraScale;
            if (!(fontSize >= 16.98)) issues.push('шрифт ' + fontSize.toFixed(1) + ': ' + text.textContent);
        };
        for (const text of svg.querySelectorAll('text')) {
            if (!text.closest('defs')) checkText(text);
        }
        for (const instance of svg.querySelectorAll('use[href^="#"]')) {
            const original = svg.getElementById(instance.getAttribute('href').slice(1));
            const matrix = instance.transform.baseVal.consolidate()?.matrix;
            const extraScale = matrix ? Math.hypot(matrix.c, matrix.d) : 1;
            for (const text of original.querySelectorAll('text')) checkText(text, extraScale);
        }
    }
    for (const text of slide.querySelectorAll('svg text')) {
        if (!visible(text)) continue;
        const matrix = text.getScreenCTM();
        const fontSize = parseFloat(getComputedStyle(text).fontSize) * Math.hypot(matrix.c, matrix.d);
        if (fontSize < 16.98) issues.push('шрифт ' + fontSize.toFixed(1) + ': ' + text.textContent);
    }
    return issues;
}"""
ANCHORS = """() => [...document.querySelectorAll('.slide.active h2,.slide.active .fig,.slide.active figure,.slide.active .qz-q')]
  .map(x => { const r = x.getBoundingClientRect(); return [r.x,r.y,r.width,r.height]; })"""


def goto(page, slide):
    page.evaluate("(slide) => location.hash = String(slide)", slide)
    active = page.locator(f'.slide.active[data-page="{slide}"]')
    active.wait_for()
    return active


def stable(before, after, label):
    assert len(before) == len(after) and all(
        abs(a - b) < 1.1 for left, right in zip(before, after) for a, b in zip(left, right)
    ), (label, before, after)


def check_scenario():
    scenario = (ROOT / "Сценарий урока.md").read_text(encoding="utf-8")
    for key in ("На экране", "Текст для учителя", "Действие"):
        assert len(re.findall(rf"^\*\*{key}:\*\*", scenario, re.M)) == SLIDES, key
    times = [(int(a), int(b)) for a, b in re.findall(r"^\*\*Время:\*\* (\d+)–(\d+)", scenario, re.M)]
    assert len(times) == SLIDES and times[0][0] == 0 and times[-1][1] == 60
    assert all(a < b for a, b in times)
    assert all(left[1] == right[0] for left, right in zip(times, times[1:]))
    for document in (ROOT / "Сценарий урока.html", *DIST.glob("*.html")):
        parser = LocalLinks(document)
        parser.feed(document.read_text(encoding="utf-8"))
    titles = re.findall(r"^### Слайд \d+\. (.+)", scenario, re.M)
    assert len(titles) == SLIDES
    assert not (DIST / "poster.html").exists()
    return scenario, titles


class LocalLinks(HTMLParser):
    def __init__(self, document):
        super().__init__()
        self.document = document

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ("href", "src") or not value:
                continue
            target = urlsplit(value)
            if not target.scheme and target.path:
                assert (self.document.parent / unquote(target.path)).exists(), (self.document.name, target.path)


def check_slide(page, slide, folder, number, problems):
    page.evaluate("() => Promise.all([...document.querySelectorAll('.slide.active img')].map(image => image.decode().catch(() => {})))")
    problems.extend((folder.name, number, "до ответа", issue) for issue in page.evaluate(LAYOUT))
    page.screenshot(path=folder / f"{number:02}.png")
    for quiz in slide.locator(".qz").all():
        correct = quiz.locator(".qz-opt[data-ok]")
        wrong = quiz.locator(".qz-opt:not([data-ok])").first
        feedback = quiz.locator(".qz-fb")
        assert correct.count() == 1 and feedback.is_hidden(), number
        feedback_y = correct.bounding_box()["y"]
        anchors = page.evaluate(ANCHORS)
        assert correct.evaluate("x => getComputedStyle(x).backgroundColor") == wrong.evaluate(
            "x => getComputedStyle(x).backgroundColor"
        ), number
        wrong.click()
        assert "is-no" in wrong.get_attribute("class") and feedback.is_hidden(), number
        correct.click()
        assert "is-ok" in correct.get_attribute("class") and feedback.is_visible(), number
        wrong.click()
        assert "is-ok" in correct.get_attribute("class") and "is-no" not in wrong.get_attribute("class"), number
        stable(
            [x for x in anchors if x[1] <= feedback_y],
            [x for x in page.evaluate(ANCHORS) if x[1] <= feedback_y],
            f"слайд {number}, схема и вопрос",
        )
    for tap in slide.locator(".tap").all():
        name = tap.get_attribute("data-tap")
        content = slide.locator(f'[data-show="{name}"]')
        assert content.count() and all(x.is_hidden() for x in content.all()), (number, name)
        assert "Нажмите" in tap.text_content(), (number, name)
        box = tap.bounding_box()
        page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        assert "opened" in tap.get_attribute("class"), (number, name)
        page.mouse.click(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        assert all(x.is_visible() for x in content.all()), (number, name)
    problems.extend((folder.name, number, "после ответа", issue) for issue in page.evaluate(LAYOUT))
    if slide.locator(".qz, .tap").count():
        page.screenshot(path=folder / f"{number:02}-open.png")
        page.keyboard.press("ArrowLeft")
        page.keyboard.press("ArrowRight")
        assert slide.locator(".is-ok,.is-no,.opened").count() == 0, number


def check_teacher(page, scenario):
    assert page.locator("#notesPanel").is_hidden()
    data = page.evaluate("lessonData")
    prompts = [i for i, slide in enumerate(data, 1) if slide["prompt"]]
    reserves = [i for i, slide in enumerate(data, 1) if slide.get("fallback")]
    assert prompts and reserves
    for n in prompts:
        prompt = data[n - 1]["prompt"]
        assert all(text in scenario for text in prompt.split('\n\n')), (n, prompt)
    n = prompts[0]
    goto(page, n)
    page.keyboard.press("n")
    assert page.locator("#notesPanel").is_visible()
    page.locator("#copyPrompt").click()
    page.wait_for_function("document.querySelector('#copyStatus').textContent.length > 0")
    goto(page, reserves[0])
    page.locator("#showFallback").click()
    page.locator("#fallback").wait_for()
    page.wait_for_function("document.querySelector('.fallback-image').naturalWidth > 0")
    page.locator("#closeFallback").click()
    page.locator("#closeNotes").click()
    page.keyboard.press("ArrowRight")
    assert page.locator(f'.slide.active[data-page="{reserves[0] + 1}"]').count() == 1


def check_board(page):
    goto(page, 5)
    page.keyboard.press("d")
    assert page.locator("#kb-toggle").get_attribute("aria-pressed") == "true"
    page.mouse.move(510, 370)
    page.mouse.down()
    page.mouse.move(630, 405, steps=6)
    page.mouse.up()
    assert page.locator(".kb-svg path").count() > 0
    page.locator('[data-act="undo"]').click()
    assert page.locator(".kb-svg path").count() == 0
    page.locator('[data-act="close"]').click()
    page.keyboard.press("ArrowRight")
    assert page.locator('.slide.active[data-page="6"]').count() == 1


def contact_sheet(folder):
    columns = 5
    rows = ceil(SLIDES / columns)
    sheet = Image.new("RGB", (10 + columns * 330, 10 + rows * 190), "#e3e2e9")
    for n in range(1, SLIDES + 1):
        with Image.open(folder / f"{n:02}.png") as screenshot:
            sheet.paste(screenshot.resize((320, 180)), (10 + (n - 1) % columns * 330, 10 + (n - 1) // columns * 190))
    sheet.save(folder / "contact-sheet.jpg", quality=91)


def main():
    scenario, titles = check_scenario()
    errors, problems = [], []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="msedge", headless=True)
        for width, height in ((1280, 720), (1920, 1080)):
            folder = QA / f"{width}x{height}"
            folder.mkdir(parents=True, exist_ok=True)
            context = browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce")
            teacher = context.new_page()
            teacher.on("pageerror", lambda error: errors.append(str(error)))
            teacher.goto((DIST / "index.html").as_uri())
            check_teacher(teacher, scenario)
            teacher.evaluate("document.fonts.ready")
            assert teacher.locator(".slide").count() == SLIDES
            for n in range(1, SLIDES + 1):
                slide = goto(teacher, n)
                assert slide.locator("h1, h2").first.inner_text().split() == titles[n - 1].split(), n
                check_slide(teacher, slide, folder, n, problems)
            check_board(teacher)
            context.close()
            contact_sheet(folder)
    assert not errors, errors
    assert not problems, "\n".join(map(str, problems))
    print(f"Edge: слайдов {SLIDES}, размеры 1280 × 720 и 1920 × 1080. Проверены интерактивы, заметки, доска и учебные SVG.")


if __name__ == "__main__":
    main()
