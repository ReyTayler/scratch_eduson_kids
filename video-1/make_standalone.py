from pathlib import Path
import base64, html, json, mimetypes, re
R=Path(__file__).resolve().parent
src=(R/'dist/source.html').read_text(encoding='utf8')
assets={}
def register(key):
 path=(R/'dist'/key).resolve()
 if not path.is_file(): raise FileNotFoundError(str(path))
 mime=mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
 if path.suffix=='.svg': mime='image/svg+xml'
 if path.suffix=='.html': mime='text/html;charset=utf-8'
 assets[key]=f'data:{mime};base64,'+base64.b64encode(path.read_bytes()).decode('ascii')
 return key
for n in (1,2,3):
 for name in (f'../media/robot-clip{n}.mp4',f'../media/robot-clip{n}-start.png'):register(name)
def replace(m):
 attr,key=m.group(1),m.group(2);register(key)
 if attr=='href':return f'href="#" data-bundle-link="{html.escape(key,quote=True)}"'
 return f'data-bundle-{attr}="{html.escape(key,quote=True)}"'
src=re.sub(r'\b(src|poster|href)="(\.\./(?:media|svg)/[^"#]+|\.\./scenario\.html)"',replace,src)
old="player.src='../media/robot-clip'+n+'.mp4';player.poster='../media/robot-clip'+n+'-start.png';"
new="player.src=window.__bundleAssets['../media/robot-clip'+n+'.mp4'];player.poster=window.__bundleAssets['../media/robot-clip'+n+'-start.png'];"
assert old in src;src=src.replace(old,new)
assert 'href="../scenario.html"' not in src
loader='''<script>window.__bundleAssets=JSON.parse(document.getElementById('bundle-assets').textContent);document.querySelectorAll('[data-bundle-src],[data-bundle-poster]').forEach(e=>{for(const a of ['src','poster']){const k=e.getAttribute('data-bundle-'+a);if(k)e.setAttribute(a,window.__bundleAssets[k])}});document.querySelectorAll('[data-bundle-link]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const data=window.__bundleAssets[a.dataset.bundleLink],parts=data.split(','),mime=parts[0].slice(5).split(';')[0],bin=atob(parts[1]),bytes=Uint8Array.from(bin,c=>c.charCodeAt(0)),blob=new Blob([bytes],{type:mime}),url=URL.createObjectURL(blob);window.open(url,'_blank','noopener');setTimeout(()=>URL.revokeObjectURL(url),300000)}));</script>'''
jsondata=json.dumps(assets,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
marker='<script>const lessonData='
assert marker in src
src=src.replace(marker,'<script id="bundle-assets" type="application/json">'+jsondata+'</script>'+loader+marker,1)
out=R/'dist/index.html';out.write_text(src,encoding='utf8')
(R/'standalone.html').write_bytes(out.read_bytes())
print('Файл:',out,'ресурсов:',len(assets),'байт:',out.stat().st_size)
