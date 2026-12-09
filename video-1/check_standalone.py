from playwright.sync_api import sync_playwright
from pathlib import Path
import tempfile,shutil
src=Path('video-1/dist/index.html').resolve()
with tempfile.TemporaryDirectory(prefix='eduson-single-') as tmp:
 isolated=Path(tmp)/'lesson.html';shutil.copyfile(src,isolated)
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',headless=True)
  for w,h in ((1280,720),(1920,1080)):
   page=b.new_page(viewport={'width':w,'height':h});errors=[];remote=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   page.route('http**/*',lambda r:(remote.append(r.request.url),r.abort()))
   page.goto(isolated.as_uri());assert page.locator('.slide').count()==31
   for n in range(1,32):
    page.evaluate('(n)=>location.hash=n',n);page.wait_for_timeout(60);s=page.locator('.slide.active');assert s.get_attribute('data-page')==str(n)
    for im in s.locator('img').all():assert im.evaluate('(e)=>e.complete && e.naturalWidth>0'),(n,im.get_attribute('alt'))
   page.evaluate('location.hash=23');page.wait_for_timeout(120);s=page.locator('.slide.active')
   for n in (1,2,3):
    s.locator(f'.robot-tab[data-robot="{n}"]').click();v=s.locator('video');s.locator('.video-play').click();page.wait_for_timeout(300);assert v.evaluate('(v)=>!v.paused&&v.currentTime>0');s.locator('.video-replay').click();page.wait_for_timeout(200);assert v.evaluate('(v)=>!v.paused&&v.currentTime>0')
   s.locator('.tap').click();assert s.locator('.tap-answer').evaluate('(e)=>getComputedStyle(e).visibility')=='visible'
   page.evaluate('location.hash=24');page.wait_for_timeout(120);s=page.locator('.slide.active')
   for i in range(2):
    s.locator('.video-play').nth(i).click();page.wait_for_timeout(300);assert s.locator('video').nth(i).evaluate('(v)=>!v.paused&&v.currentTime>0');s.locator('.video-replay').nth(i).click()
   page.evaluate('location.hash=29');page.wait_for_timeout(100);s=page.locator('.slide.active');s.locator('.qz-opt').nth(1).click();assert 'is-ok' in s.locator('.qz-opt').nth(1).get_attribute('class')
   page.keyboard.press('n');assert page.locator('#notesPanel').is_visible()
   with page.expect_popup() as info:page.locator('#notesPanel a[data-bundle-link="../scenario.html"]').click()
   popup=info.value;popup.wait_for_load_state();assert popup.locator('h1').count()==1;assert 'Урок 6' in popup.locator('h1').inner_text();popup.close()
   page.locator('#notesPanel details').last.locator('summary').click()
   with page.expect_popup() as info:page.locator('#notesPanel a[data-bundle-link="../media/cat-clip1-start.png"]').click()
   popup=info.value;popup.wait_for_load_state();assert popup.locator('img').count()==1;popup.close()
   assert not errors and not remote,(errors,remote)
   print(w,h,'PASS images, 5 clips, replay, quiz, scenario, fallback, offline',flush=True);page.close()
  b.close()
