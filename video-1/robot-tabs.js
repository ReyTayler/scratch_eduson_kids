(()=>{
 const s=document.querySelector('.lesson-six-23');if(!s)return;
 const player=s.querySelector('video'),tabs=[...s.querySelectorAll('.robot-tab')],box=s.querySelector('.robot-prompt');
 const texts=['Робот машет рукой.','Робот медленно машет рукой и улыбается.','Робот медленно машет рукой и улыбается. Камера плавно приближается. Вокруг падает снег.'];
 function select(n){
  player.pause(); player.src='../media/robot-clip'+n+'.mp4';player.poster='../media/robot-clip'+n+'-start.png';player.setAttribute('aria-label','Клип робота '+n);player.load();
  s.querySelector('.robot-switch figcaption > span').textContent='Робот · клип '+n;
  tabs.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===n-1)));
  box.querySelector('.pc-tag').textContent='Запрос '+n;box.querySelector('.pc-text').textContent=texts[n-1];
 }
 tabs.forEach(b=>b.addEventListener('click',()=>select(+b.dataset.robot)));
 s.querySelector('.tap').addEventListener('click',e=>{if(e.currentTarget.getAttribute('aria-expanded')==='true')e.currentTarget.textContent='Ответ открыт'});
 document.addEventListener('click',e=>{const b=e.target.closest('.lesson-six-23 .tap');if(b && b.getAttribute('aria-expanded')==='true'){e.stopImmediatePropagation();e.preventDefault()}},true);
 window.addEventListener('hashchange',()=>{if(location.hash!=='#23')select(1)});
})();
