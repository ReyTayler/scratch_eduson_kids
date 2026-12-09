from playwright.sync_api import sync_playwright
from pathlib import Path
url=Path('video-1/dist/source.html').resolve().as_uri()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',headless=True)
 for w,h in ((1280,720),(1920,1080)):
  pg=b.new_page(viewport={'width':w,'height':h});errors=[];external=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.route('http**/*',lambda route:(external.append(route.request.url),route.abort()));pg.goto(url)
  for n in range(1,32):
   pg.evaluate('(n)=>location.hash=n',n);pg.wait_for_timeout(80);s=pg.locator('.slide.active');assert s.get_attribute('data-page')==str(n)
   for img in s.locator('img').all():assert img.evaluate('(e)=>e.complete && e.naturalWidth>0'),(n,img.get_attribute('src'))
   body=s.locator('.sl-body')
   if body.count():assert body.evaluate('(e)=>e.scrollHeight<=e.clientHeight+1'),f'overflow {n}'
  pg.evaluate('location.hash=23');pg.wait_for_timeout(180);s=pg.locator('.slide.active');
  for n in (1,2,3):
   s.locator(f'.robot-tab[data-robot="{n}"]').click();v=s.locator('video');assert v.get_attribute('src').endswith(f'robot-clip{n}.mp4');s.locator('.video-play').click();pg.wait_for_timeout(450);assert v.evaluate('(v)=>!v.paused&&v.currentTime>0');s.locator('.video-replay').click();pg.wait_for_timeout(300);assert v.evaluate('(v)=>!v.paused&&v.currentTime>0')
  s.locator('.tap').click();assert s.locator('.tap-answer').evaluate('(e)=>getComputedStyle(e).visibility')=='visible';s.locator('.tap').click();assert s.locator('.tap-answer').evaluate('(e)=>getComputedStyle(e).visibility')=='visible';pg.evaluate('location.hash=24');pg.wait_for_timeout(100);pg.evaluate('location.hash=23');pg.wait_for_timeout(120);assert s.locator('.tap-answer').evaluate('(e)=>getComputedStyle(e).visibility')=='hidden';assert s.locator('video').get_attribute('src').endswith('robot-clip1.mp4')
  pg.evaluate('location.hash=29');pg.wait_for_timeout(130);s=pg.locator('.slide.active');opts=s.locator('.qz-opt');opts.nth(0).click();opts.nth(1).click();assert 'is-ok' in opts.nth(1).get_attribute('class');opts.nth(0).evaluate('(e)=>e.click()');assert 'is-ok' in opts.nth(1).get_attribute('class');pg.evaluate('location.hash=28');pg.wait_for_timeout(100);pg.evaluate('location.hash=29');pg.wait_for_timeout(100);assert 'is-ok' not in opts.nth(1).get_attribute('class')
  pg.evaluate('location.hash=24');pg.wait_for_timeout(150);s=pg.locator('.slide.active')
  for i in range(2):
   s.locator('.video-play').nth(i).click();pg.wait_for_timeout(450);v=s.locator('video').nth(i);assert v.evaluate('(v)=>!v.paused&&v.currentTime>0');s.locator('.video-replay').nth(i).click();pg.wait_for_timeout(300);assert v.evaluate('(v)=>!v.paused&&v.currentTime>0')
  pg.keyboard.press('ArrowRight');assert pg.locator('.slide.active').get_attribute('data-page')=='25';pg.keyboard.press('n');assert pg.locator('#notesPanel').is_visible();pg.keyboard.press('ArrowLeft');assert pg.locator('.slide.active').get_attribute('data-page')=='24';pg.keyboard.press('n')
  pg.evaluate('location.hash=20');pg.wait_for_timeout(150);pg.locator('#notesBtn').click();pg.locator('#copyPrompt').click();pg.wait_for_timeout(600);assert 'Скопировано' in pg.locator('#copyStatus').inner_text();pg.locator('#closeNotes').click();pg.keyboard.press('d');pg.keyboard.press('d');assert not errors and not external,(errors,external)
  print(w,h,'OK, 31 slides, tabs, reveal, quiz, replay, offline, notes, arrows, copy, bounds');pg.close()
 b.close()
