(()=>{'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.add('js');
/* intro */
const intro=$('.intro');const go=()=>document.body.classList.add('go');
if(intro){let seen=false;try{seen=sessionStorage.getItem('iop-intro')}catch(e){}
  if(RM||seen){intro.remove();go()}else{try{sessionStorage.setItem('iop-intro','1')}catch(e){}
    intro.hidden=false;let done=false;const end=()=>{if(done)return;done=true;intro.classList.add('out');go();setTimeout(()=>intro.remove(),600);removeEventListener('keydown',end)};
    intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2200)}}else go();
/* header, progress, mobile bar */
const hdr=$('.hdr'),mbar=$('.mbar');
const onScroll=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('solid',y>30);
  document.documentElement.style.setProperty('--sp',h>0?Math.min(1,y/h):0);mbar&&mbar.classList.toggle('show',y>innerHeight*.4)};
addEventListener('scroll',onScroll,{passive:true});onScroll();
/* mobile nav */
const bg=$('.burger'),mn=$('#mnav');
if(bg&&mn){const set=o=>{bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');mn.classList.toggle('open',o);mn.setAttribute('aria-hidden',!o);document.body.classList.toggle('menu-open',o);document.body.style.overflow=o?'hidden':'';if(o)$('a',mn).focus()};
  bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open')){set(false);bg.focus()}});
  $$('a',mn).forEach(a=>a.addEventListener('click',()=>set(false)))}
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r],.dial').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* counters */
const cio=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;const el=en.target;cio.unobserve(el);
  const v=parseFloat(el.dataset.v),dec=(el.dataset.v.split('.')[1]||'').length,from=parseFloat(el.dataset.from||0),suf=el.dataset.s||'',t0=performance.now(),D=1400;
  const tick=t=>{const p=Math.min(1,(t-t0)/D),e=1-Math.pow(1-p,3);el.textContent=(from+(v-from)*e).toFixed(dec)+suf;if(p<1)requestAnimationFrame(tick);else el.textContent=el.dataset.v+suf};requestAnimationFrame(tick)}),{threshold:.4});
$$('.num[data-v]').forEach(el=>{if(RM)el.textContent=el.dataset.v+(el.dataset.s||'');else{el.textContent=(parseFloat(el.dataset.from||0)).toFixed((el.dataset.v.split('.')[1]||'').length);cio.observe(el)}});
/* sea canvas: rising bubbles + wake streaks */
$$('canvas.sea').forEach(cv=>{const ctx=cv.getContext('2d');let W,H,P=[],raf=0,vis=true;
  const size=()=>{const d=Math.min(2,devicePixelRatio||1);W=cv.clientWidth;H=cv.clientHeight;cv.width=W*d;cv.height=H*d;ctx.setTransform(d,0,0,d,0,0)};size();addEventListener('resize',size);
  const mk=(y)=>Math.random()<.7?{t:0,x:Math.random()*W,y:y??Math.random()*H,r:Math.random()*3+1,v:Math.random()*.5+.2,w:Math.random()*Math.PI*2}:{t:1,x:Math.random()*W,y:y??Math.random()*H,l:Math.random()*90+40,v:Math.random()*.6+.25,a:Math.random()*.25+.08};
  const n=Math.min(70,Math.round(W*H/18000));for(let i=0;i<n;i++)P.push(mk());
  const draw=()=>{ctx.clearRect(0,0,W,H);for(const p of P){if(p.t===0){p.y-=p.v;p.w+=.03;p.x+=Math.sin(p.w)*.3;if(p.y<-10){Object.assign(p,mk(H+10))}
      ctx.beginPath();ctx.arc(p.x,p.y,p.r,0,7);ctx.strokeStyle='rgba(214,240,245,.45)';ctx.lineWidth=1.2;ctx.stroke()}
    else{p.x+=p.v;if(p.x>W+p.l){p.x=-p.l;p.y=Math.random()*H}const g=ctx.createLinearGradient(p.x-p.l,0,p.x,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,`rgba(255,255,255,${p.a})`);ctx.strokeStyle=g;ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(p.x-p.l,p.y);ctx.lineTo(p.x,p.y);ctx.stroke()}}};
  const loop=()=>{draw();if(vis)raf=requestAnimationFrame(loop);else raf=0};
  if(RM){draw();return}new IntersectionObserver(([e])=>{vis=e.isIntersecting;if(vis&&!raf)loop()}).observe(cv);loop()});
/* work-order slideshow */
$$('.wo[data-slides]').forEach(w=>{const imgs=$$('.wo-win img',w),dots=$$('.wo-dots i',w),S=JSON.parse(w.dataset.slides),f=$$('[data-f]',w);let i=0,tm=0,hover=false;
  const show=n=>{i=(n+imgs.length)%imgs.length;imgs.forEach((im,k)=>{if(k===i)im.loading='eager';im.classList.toggle('on',k===i)});dots.forEach((d,k)=>d.classList.toggle('on',k===i));f.forEach((el,k)=>el.textContent=S[i][k])};
  setTimeout(()=>imgs.forEach(im=>im.loading='eager'),1200);
  const auto=()=>{clearInterval(tm);if(!RM&&imgs.length>1)tm=setInterval(()=>{if(!hover&&!document.hidden)show(i+1)},4800)};
  $('[data-a=prev]',w)?.addEventListener('click',()=>{show(i-1);auto()});$('[data-a=next]',w)?.addEventListener('click',()=>{show(i+1);auto()});
  ['mouseenter','focusin'].forEach(e=>w.addEventListener(e,()=>hover=true));['mouseleave','focusout'].forEach(e=>w.addEventListener(e,()=>hover=false));auto()});
/* course line + buoys */
$$('.course').forEach(c=>{const p=$('path',c),lis=$$('li',c);if(p){c.style.setProperty('--len',p.getTotalLength())}
  const f=()=>{const r=c.getBoundingClientRect(),q=Math.max(0,Math.min(1,(innerHeight*.8-r.top)/(r.height*.9)));c.style.setProperty('--cp',q);lis.forEach((li,k)=>li.classList.toggle('on',q>=(k+.3)/lis.length))};
  if(RM){c.style.setProperty('--cp',1);lis.forEach(li=>li.classList.add('on'))}else{addEventListener('scroll',f,{passive:true});f()}});
/* ship's clock + open/closed (Mon-Fri 8-5 ET) */
const nyNow=()=>{const s=new Date().toLocaleString('en-US',{timeZone:'America/New_York'});return new Date(s)};
const isOpen=d=>{const day=d.getDay(),m=d.getHours()*60+d.getMinutes();return day>=1&&day<=5&&m>=480&&m<1020};
const tickClock=()=>{const d=nyNow(),o=isOpen(d);
  $$('.clock').forEach(c=>{const h=d.getHours()%12,m=d.getMinutes(),s=d.getSeconds();$('.hh',c).setAttribute('transform',`rotate(${h*30+m*.5} 100 100)`);$('.mm',c).setAttribute('transform',`rotate(${m*6+s*.1} 100 100)`);$('.ss',c).setAttribute('transform',`rotate(${s*6} 100 100)`)});
  $$('.st').forEach(el=>{el.classList.toggle('open',o);el.classList.toggle('closed',!o);$('span',el).textContent=o?'Open now':'Closed now'});
  $$('.hours tr[data-d]').forEach(tr=>tr.classList.toggle('today',+tr.dataset.d===d.getDay()))};
if($('.clock,.st,.hours')){tickClock();setInterval(tickClock,1000)}
/* repower builder */
const rb=$('#rb');
if(rb){const hp=$('#hp',rb),hv=$('#hpv'),viz=$('.rb-viz svg'),cow=$$('.cow');
  const val=n=>{const el=$(`input[name=${n}]:checked`,rb);return el?el.value:''};
  const upd=()=>{const h=+hp.value;hv.textContent=h+' HP';const sc=.72+Math.min(1,h/450)*.34;viz.style.transform=`scale(${sc})`;
    const b=val('brand');cow.forEach(c=>c.setAttribute('fill',b==='Mercury'?'#151515':b==='Yamaha'?'#2a2f36':'#2f4a60'));
    $('#s-b').textContent=b||'Not sure yet';$('#s-h').textContent=h+' hp';$('#s-s').textContent=val('shaft')||'Not sure';$('#s-c').textContent=val('ctrl')||'Not sure';
    const boat=$('#boat').value.trim(),nm=$('#nm').value.trim(),ph=$('#ph').value.trim(),msg=$('#msg').value.trim();
    const body=['Hi Isle of Palms Marine,','',"I'd like a repower quote.",'','Brand: '+(b||'not sure yet'),'Horsepower: about '+h+' hp','Shaft length: '+(val('shaft')||'not sure'),'Controls: '+(val('ctrl')||'not sure'),'Boat: '+(boat||''),'',msg,'','Name: '+nm,'Phone: '+ph].filter((l,k,a)=>!(l===''&&a[k-1]==='')).join('\n');
    $('#send').href='mailto:'+rb.dataset.email+'?subject='+encodeURIComponent('Repower quote: '+(b?b+' ':'')+h+' hp')+'&body='+encodeURIComponent(body)};
  rb.addEventListener('input',upd);rb.addEventListener('change',upd);rb.addEventListener('submit',e=>{e.preventDefault();location.href=$('#send').href});upd()}
/* gallery + lightbox */
const gal=$('.gal');
if(gal){const fb=$$('.filters button'),items=$$('figure',gal);
  fb.forEach(b=>b.addEventListener('click',()=>{fb.forEach(x=>x.setAttribute('aria-pressed',x===b));const c=b.dataset.c;items.forEach(f=>f.hidden=!(c==='all'||f.dataset.c===c))}));
  const lb=$('.tlb'),li=$('img',lb),lc=$('figcaption',lb);let list=[],k=0,last;
  const set=()=>{const f=list[k],im=$('img',f);li.src=im.dataset.full;li.alt=im.alt;lc.textContent=$('figcaption',f).textContent};
  const open=(arr,i)=>{list=arr;k=i;last=document.activeElement;lb.hidden=false;document.body.style.overflow='hidden';set();$('.x',lb).focus()};
  const close=()=>{lb.hidden=true;document.body.style.overflow='';li.removeAttribute('src');last&&last.focus()};
  items.forEach(f=>$('button',f).addEventListener('click',()=>{const vis=items.filter(x=>!x.hidden);open(vis,vis.indexOf(f))}));
  $('.x',lb).addEventListener('click',close);$('.pv',lb).addEventListener('click',()=>{k=(k-1+list.length)%list.length;set()});$('.nx',lb).addEventListener('click',()=>{k=(k+1)%list.length;set()});
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight'){k=(k+1)%list.length;set()}if(e.key==='ArrowLeft'){k=(k-1+list.length)%list.length;set()}
    if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50){k=(k+(dx<0?1:-1)+list.length)%list.length;set()}sx=null})}
/* preview tab */
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('iop-demo'))dm.remove()}catch(e){}$('button',dm)?.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('iop-demo',1)}catch(e){}})}
/* easter egg: the horn */
const hn=$('.horn');if(hn){let n=0;hn.addEventListener('click',()=>{n++;hn.classList.remove('blow');void hn.offsetWidth;hn.classList.add('blow');if(n>=3){n=0;const t=document.createElement('div');t.className='toot';t.textContent='Toot toot! See you on the water.';const r=hn.getBoundingClientRect();t.style.left=Math.max(10,Math.min(innerWidth-330,r.left-60))+'px';t.style.top=(r.top-64)+'px';document.body.appendChild(t);setTimeout(()=>t.remove(),2600)}})}
})();
