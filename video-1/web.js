(()=>{'use strict';
const slides=[...document.querySelectorAll('.slide')],panel=document.querySelector('#notesPanel');
classroom.prepare(slides);
const hash=Number.parseInt(location.hash.slice(1),10);
let index=Number.isInteger(hash)&&hash>=1&&hash<=slides.length?hash-1:0,font=19,idle;
function fit(){document.querySelector('#stage').style.transform=`translate(-50%,-50%) scale(${Math.min(innerWidth/1280,innerHeight/720)})`}
function wake(){document.body.classList.add('show-controls');clearTimeout(idle);idle=setTimeout(()=>document.body.classList.remove('show-controls'),1800)}
function render(){
 slides.forEach((s,i)=>{s.hidden=i!==index;s.inert=i!==index;s.classList.toggle('active',i===index)});
 document.querySelectorAll('.speaker').forEach((s,i)=>s.hidden=i!==index);
 document.querySelectorAll('.jump').forEach((b,i)=>b.classList.toggle('current',i===index));
 const counter=document.querySelector('#counter');if(counter)counter.textContent=`${index+1} / ${slides.length}`;
 const prev=document.querySelector('#prev'),next=document.querySelector('#next');
 if(prev)prev.disabled=index===0;if(next)next.disabled=index===slides.length-1;

 if(panel){document.querySelector('#copyPrompt').hidden=!lessonData[index].prompt;document.querySelector('#showFallback').hidden=!lessonData[index].fallback}
 try{history.replaceState(null,'',`#${index+1}`)}catch{}
}
function go(n){
 slides[index].querySelectorAll('video').forEach(video=>{video.pause();video.currentTime=0});
 const next = Math.max(0, Math.min(slides.length - 1, n));
 if (next !== index) classroom.reset(slides[index]);
 index = next;render();freeze();
 if(panel){document.querySelector('#notesScroll').scrollTop=0;document.querySelector('#copyStatus').textContent=''}
}
function toggleNotes(force){if(!panel)return;const show=force??panel.hidden;panel.hidden=!show;document.querySelector('#notesBtn').setAttribute('aria-expanded',String(show));if(show)wake()}
async function full(){try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{}}
document.addEventListener('pointermove',wake,{passive:true});
/* После нажатия кнопки панели фокус снимается, чтобы клавиши-стрелки сразу работали. */
document.addEventListener('click',ev=>{const b=ev.target.closest('.deck-toolbar button,.deck-controls button,.speaker-panel button,dialog button');if(b)b.blur()});
document.querySelectorAll('dialog').forEach(d=>d.addEventListener('close',()=>{if(document.activeElement)document.activeElement.blur()}));
/* Схема не сжимается, когда под ней появляется пояснение: высота фиксируется при показе слайда. */
function freeze(){
 const s=slides[index],k=document.querySelector('#stage').getBoundingClientRect().width/1280;
 const visuals=[...s.querySelectorAll('.visual')],closed=[...s.querySelectorAll('.qz-fb:not(.show)')];
 visuals.forEach(v=>v.style.flex='');closed.forEach(f=>f.classList.add('show'));
 const heights=visuals.map(v=>v.getBoundingClientRect().height/k);
 closed.forEach(f=>f.classList.remove('show'));
 visuals.forEach((v,i)=>v.style.flex='0 0 '+heights[i]+'px');
}
document.addEventListener('keydown',ev=>{
 if(ev.target.closest('input,textarea,select'))return;
 const dialog=document.querySelector('dialog[open]');
 if(['ArrowRight','PageDown','ArrowLeft','PageUp'].includes(ev.key)){
  ev.preventDefault();
  if(dialog)dialog.close();
  go(index+(['ArrowRight','PageDown'].includes(ev.key)?1:-1));
  return;
 }
 if(dialog)return;
 const key=ev.key.toLowerCase();
 if(key==='escape'){toggleNotes(false);document.body.classList.remove('show-controls');return}
 if(key==='n'||key==='т'){ev.preventDefault();toggleNotes();return}
 if(key==='f'||key==='а'){ev.preventDefault();full();return}
 if(ev.target.closest('button,a,summary'))return;
 if(ev.key==='Home'){ev.preventDefault();go(0)}
 if(ev.key==='End'){ev.preventDefault();go(slides.length-1)}
});
window.addEventListener('hashchange',()=>{const n=Number.parseInt(location.hash.slice(1),10);if(Number.isInteger(n))go(n-1)});
window.addEventListener('resize',fit);
if(panel){
 document.querySelector('#notesBtn').onclick=()=>toggleNotes();document.querySelector('#closeNotes').onclick=()=>toggleNotes(false);
 document.querySelector('#prev').onclick=()=>go(index-1);document.querySelector('#next').onclick=()=>go(index+1);document.querySelector('#fullBtn').onclick=full;
 const contents=document.querySelector('#contents');document.querySelector('#contentsBtn').onclick=()=>contents.showModal();document.querySelector('#closeContents').onclick=()=>contents.close();document.querySelectorAll('.jump').forEach(b=>b.onclick=()=>{go(+b.dataset.to);contents.close()});
 document.querySelector('#fontUp').onclick=()=>{font=Math.min(28,font+1);document.documentElement.style.setProperty('--notes-size',font+'px')};document.querySelector('#fontDown').onclick=()=>{font=Math.max(16,font-1);document.documentElement.style.setProperty('--notes-size',font+'px')};
 document.querySelector('#copyPrompt').onclick=async()=>{try{await navigator.clipboard.writeText(lessonData[index].prompt);document.querySelector('#copyStatus').textContent='Скопировано. Вставьте в чат урока.'}catch{document.querySelector('#copyStatus').textContent='Скопируйте вручную: '+lessonData[index].prompt}};
 const fallback=document.querySelector('#fallback');
 document.querySelector('#showFallback').onclick=()=>{
  const [name,prompt]=lessonData[index].fallback;
  const path='../svg/'+name+'.svg';
  fallback.querySelector('.fallback-text').textContent=prompt;
  fallback.querySelector('.fallback-image').src=path;
  fallback.querySelector('.fallback-open').href=path;
  fallback.showModal();
 };
 document.querySelector('#closeFallback').onclick=()=>fallback.close();
}
document.querySelectorAll('.video-art').forEach(figure=>{
 const video=figure.querySelector('video');
 const actions=figure.querySelector('.video-actions');
 const play=actions.querySelector('.video-play');
 const replay=actions.querySelector('.video-replay');
 const label=video.getAttribute('aria-label').toLowerCase();
 const update=()=>{
  const paused=video.paused||video.ended;
  play.textContent=paused?'Смотреть':'Пауза';
  play.setAttribute('aria-label',paused?'Смотреть '+label:'Пауза, '+label);
 };
 const start=()=>{
  figure.closest('.slide').querySelectorAll('video').forEach(other=>{
   if(other!==video) other.pause();
  });
  video.play().catch(()=>{video.controls=true;actions.hidden=true});
 };
 play.addEventListener('click',()=>{if(video.paused||video.ended)start();else video.pause()});
 replay.addEventListener('click',()=>{video.currentTime=0;start()});
 ['play','pause','ended'].forEach(event=>video.addEventListener(event,update));
 video.controls=false;
 actions.hidden=false;
 replay.setAttribute('aria-label','Повторить '+label);
 update();
});
render();fit();freeze();document.fonts&&document.fonts.ready.then(freeze);
})();
