/* Gary's Car Craft demo — RGWebD. No libraries. */
(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const root=document.documentElement;
/* ---- intro start lights (home, once per session) ---- */
const intro=$('.intro');
function ready(){document.body.classList.add('ready')}
if(intro){
  let seen=false;try{seen=sessionStorage.getItem('gccIntro')}catch(e){}
  if(seen||RM){intro.remove();ready()}
  else{
    try{sessionStorage.setItem('gccIntro','1')}catch(e){}
    document.body.style.overflow='hidden';
    const pods=$$('.pod',intro),T=[];let fin=false;
    const end=()=>{if(fin)return;fin=true;T.forEach(clearTimeout);intro.classList.add('done');document.body.style.overflow='';ready();setTimeout(()=>intro.remove(),700)};
    pods.forEach((p,i)=>T.push(setTimeout(()=>p.classList.add('on'),350+i*420)));
    T.push(setTimeout(()=>{pods.forEach(p=>p.classList.remove('on'));intro.classList.add('go');$('.cap',intro).textContent='Green flag — let’s roll'},350+5*420+500));
    T.push(setTimeout(end,350+5*420+1350));
    $('.skipi',intro).addEventListener('click',end);
    intro.addEventListener('click',e=>{if(e.target===intro)end()});
    addEventListener('keydown',e=>{if(e.key==='Escape')end()});
  }
}else ready();
/* ---- header / progress / mobile bar ---- */
const prog=$('.prog'),mbar=$('.mbar');
let ticking=false;
function onScroll(){
  const h=root.scrollHeight-innerHeight,y=scrollY;
  if(prog)prog.style.transform=`scaleX(${h>0?y/h:0})`;
  if(mbar)mbar.classList.toggle('show',y>innerHeight*.5);
  $$('[data-par]').forEach(el=>{const r=el.getBoundingClientRect();const p=Math.max(-1,Math.min(1,(r.top+r.height/2-innerHeight/2)/innerHeight));el.style.setProperty('--p',(-p).toFixed(3))});
  const tl=$('.tl');if(tl){const r=tl.getBoundingClientRect();const p=Math.max(0,Math.min(1,(innerHeight*.75-r.top)/r.height));tl.style.setProperty('--tp',p.toFixed(3));$$('.step',tl).forEach((s,i,a)=>{if(p>=(i+.3)/a.length)s.classList.add('lit')})}
  ticking=false;
}
addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});onScroll();
/* ---- burger ---- */
const bg=$('.burger'),mn=$('.mnav');
if(bg){bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')!=='true';bg.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);document.body.style.overflow=o?'hidden':''});
  $$('a',mn).forEach(a=>a.addEventListener('click',()=>{bg.setAttribute('aria-expanded','false');mn.classList.remove('open');document.body.style.overflow=''}));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open'))bg.click()})}
/* ---- reveals ---- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.dataset.go)window['gcc_'+e.target.dataset.go]?.(e.target)}}),{threshold:.14,rootMargin:'0px 0px -6% 0px'});
$$('[data-r],.shf,.carbox,[data-go]').forEach(el=>RM?(el.classList.add('in'),el.dataset.go&&window['gcc_'+el.dataset.go]?.(el)):io.observe(el));
/* ---- live open/closed (America/New_York) Mon–Fri 8:00–17:30 ---- */
const HRS={1:[480,1050],2:[480,1050],3:[480,1050],4:[480,1050],5:[480,1050]};
const DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function nyNow(){const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>f.find(p=>p.type===t).value;return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:(+g('hour')%24)*60+ +g('minute')}}
function fmt(m){const h=Math.floor(m/60),mm=m%60;return `${(h+11)%12+1}${mm?':'+String(mm).padStart(2,'0'):''} ${h<12?'AM':'PM'}`}
function status(){const n=nyNow(),t=HRS[n.d];let open=t&&n.m>=t[0]&&n.m<t[1],txt;
  if(open)txt=`Open now · until ${fmt(t[1])}`;
  else{let d=n.d,k=0;if(t&&n.m<t[0]){txt=`Closed · opens today at ${fmt(t[0])}`}else{do{d=(d+1)%7;k++}while(!HRS[d]);txt=`Closed · opens ${k===1?'tomorrow':DN[d]} at ${fmt(HRS[d][0])}`}}
  $$('.status').forEach(s=>{s.className='status '+(open?'open':'closed');s.querySelector('span').textContent=txt});
  $$('.hours tr').forEach(r=>r.classList.toggle('today',+r.dataset.d===n.d));}
status();setInterval(status,60000);
/* ---- magnetic buttons + tilt cards (pointer: fine only) ---- */
if(!RM&&matchMedia('(pointer:fine)').matches){
  $$('.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
  $$('.tilt').forEach(c=>{c.addEventListener('pointermove',e=>{const r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;c.style.transform=`perspective(900px) rotateX(${(.5-y)*7}deg) rotateY(${(x-.5)*9}deg)`;c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%')});c.addEventListener('pointerleave',()=>c.style.transform='')});
}
/* ---- hero shield slideshow ---- */
const sl=$$('.shf .clip img'),cap=$('.shf .cap');
if(sl.length>1){let i=0;const show=()=>{sl.forEach((s,k)=>s.classList.toggle('on',k===i));if(cap)cap.textContent=sl[i].dataset.cap||''};show();if(!RM)setInterval(()=>{i=(i+1)%sl.length;show()},4800)}
/* ---- waving checkered flag canvas ---- */
$$('canvas.flagc').forEach(cv=>{
  const ctx=cv.getContext('2d');let W,H,run=false,t=0,raf;
  const C=16,R=10;
  function size(){const r=cv.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);W=cv.width=Math.max(1,r.width*d);H=cv.height=Math.max(1,r.height*d)}
  function draw(){ctx.clearRect(0,0,W,H);const cw=W/C,ch=H/R,A=ch*.55;
    const P=(i,j)=>{const x=i*cw,ph=i*.55-t*2.2+j*.12;return[x+Math.cos(ph)*cw*.08,j*ch+Math.sin(ph)*A]};
    for(let i=0;i<C;i++)for(let j=0;j<R;j++){const a=P(i,j),b=P(i+1,j),c=P(i+1,j+1),d=P(i,j+1);
      const sh=Math.cos(i*.55-t*2.2+.8)*.5+.5;const w=(i+j)%2===0;
      const v=w?Math.round(150+105*sh):Math.round(10+40*sh);ctx.fillStyle=`rgb(${v},${v},${v})`;
      ctx.beginPath();ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);ctx.lineTo(c[0],c[1]);ctx.lineTo(d[0],d[1]);ctx.closePath();ctx.fill()}}
  function loop(){t+=.016;draw();if(run)raf=requestAnimationFrame(loop)}
  size();draw();addEventListener('resize',()=>{size();draw()});
  if(!RM)new IntersectionObserver(es=>{run=es[0].isIntersecting;cancelAnimationFrame(raf);if(run)loop()}).observe(cv);
});
/* ---- gauges ---- */
window.gcc_gauge=el=>{const v=+el.dataset.v,max=+el.dataset.max,dec=+(el.dataset.dec||0);const n=$('.needle',el),val=$('.val',el),out=$('.num',el);
  const f=Math.min(1,v/max);if(n)n.style.transform=`rotate(${-120+240*f}deg)`;if(val)val.style.strokeDashoffset=String(1-f);
  if(!out)return;if(RM){out.textContent=v.toFixed(dec);return}
  const t0=performance.now(),D=2000;const step=t=>{const p=Math.min(1,(t-t0)/D),e=1-Math.pow(1-p,3);out.textContent=(v*e).toFixed(dec);if(p<1)requestAnimationFrame(step);else out.textContent=v.toFixed(dec)};requestAnimationFrame(step)};
window.gcc_odo=el=>{$$('.col',el).forEach(c=>{const d=+c.dataset.d;c.style.transform=`translateY(-${d*1.25}em)`})};
/* ---- services car map ---- */
const svp=$('.svpanel');
if(svp){const data=JSON.parse($('#svdata').textContent);const btns=$$('[data-sv]');
  function pick(k,focus){const d=data[k];btns.forEach(b=>b.setAttribute('aria-selected',b.dataset.sv===k));
    svp.innerHTML=`<div class="k">${d.code} · TAP A PIN</div><h3>${d.t}</h3><p>${d.d}</p><a class="btn ghost sm" href="#${k}">See ${d.short} details ↓</a>`}
  btns.forEach(b=>{b.addEventListener('click',()=>pick(b.dataset.sv));b.addEventListener('mouseenter',()=>matchMedia('(pointer:fine)').matches&&pick(b.dataset.sv))});
  pick(btns[0].dataset.sv)}
/* ---- make finder ---- */
const fi=$('#mkq');
if(fi){const tiles=$$('.mk'),ver=$('.verdict'),cnt=$('.mcount');let reg='all';
  const ALIAS={'vw':'volkswagen','chevy':'chevrolet','merc':'mercedes-benz','mercedes':'mercedes-benz','benz':'mercedes-benz','range rover':'land rover','amc':'american motors','mini cooper':'mini','dodge ram':'ram','caddy':'cadillac'};
  function run(){let q=fi.value.trim().toLowerCase();const qa=ALIAS[q]||q;let n=0,exact=null;
    tiles.forEach(t=>{const nm=t.dataset.n,ok=(reg==='all'||t.dataset.g===reg)&&(!q||nm.toLowerCase().includes(qa)||nm.toLowerCase().includes(q));t.hidden=!ok;const b=$('b',t);
      if(ok&&q){const s=nm.toLowerCase().indexOf(nm.toLowerCase().includes(qa)?qa:q),L=(nm.toLowerCase().includes(qa)?qa:q).length;b.innerHTML=nm.slice(0,s)+'<mark>'+nm.slice(s,s+L)+'</mark>'+nm.slice(s+L)}else b.textContent=nm;
      t.classList.toggle('hit',ok&&!!q);if(ok)n++;if(nm.toLowerCase()===qa)exact=t});
    cnt.textContent=`${n} of ${tiles.length} makes`;
    if(!q){ver.className='verdict';ver.innerHTML='Type your make — <b>'+tiles.length+' makes</b> are on the list Gary’s Car Craft publishes.'}
    else if(n){const t=exact||tiles.find(t=>!t.hidden);ver.className='verdict';ver.innerHTML=`<b>Yes —</b> ${t.dataset.n} is on Gary’s list of makes they service${n>1?` (${n} matches)`:''}. Call <a class="lnk" href="tel:+19043751456">(904) 375-1456</a> to book.`}
    else{ver.className='verdict no';ver.innerHTML=`<b>Not on their published list.</b> That doesn’t always mean no — call <a class="lnk" href="tel:+19043751456">(904) 375-1456</a> and ask about “${fi.value.replace(/[<>&"]/g,'')}”.`}}
  fi.addEventListener('input',run);$$('.ftabs button').forEach(b=>b.addEventListener('click',()=>{reg=b.dataset.g;$$('.ftabs button').forEach(x=>x.setAttribute('aria-pressed',x===b));run()}));run()}
/* ---- coupon calculator ---- */
const ca=$('#amt');
if(ca){const rg=$('#amtr'),big=$('.calc .big'),msg=$('.calc .msg'),cps=$$('.cp');
  function c(v){v=Math.max(0,+v||0);let off=0,k=-1;if(v>500){off=50;k=2}else if(v>400){off=40;k=1}else if(v>300){off=30;k=0}
    cps.forEach((x,i)=>x.classList.toggle('best',i===k));
    big.textContent=off?`−$${off}`:'$0';msg.innerHTML=off?`On a $${v.toLocaleString()} repair the <b>$${off}-off</b> coupon applies (if eligible), so you’d pay about <b>$${(v-off).toLocaleString()}</b> before tax.`:`Coupons start on repairs over $300. Add $${Math.max(0,301-v).toLocaleString()} more to reach the first one.`}
  ca.addEventListener('input',()=>{rg.value=ca.value;c(ca.value)});rg.addEventListener('input',()=>{ca.value=rg.value;c(rg.value)});c(ca.value)}
/* ---- gallery filter + lightbox ---- */
const gf=$$('.gfil button');
gf.forEach(b=>b.addEventListener('click',()=>{gf.forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.gi').forEach(g=>g.hidden=!(b.dataset.f==='all'||g.dataset.c===b.dataset.f))}));
const lb=$('.tlb');
if(lb){const im=$('img',lb),tx=$('p',lb);let list=[],i=0,last;
  const show=()=>{const g=list[i];im.src=g.dataset.full;im.alt=$('img',g).alt;tx.textContent=$('img',g).alt+`  (${i+1}/${list.length})`};
  const open=g=>{last=g;list=$$('.gi',g.closest('.ggrid')).filter(x=>!x.hidden);i=list.indexOf(g);show();lb.hidden=false;document.body.style.overflow='hidden';$('.x',lb).focus()};
  const close=()=>{lb.hidden=true;document.body.style.overflow='';last&&last.focus()};
  $$('.gi').forEach(g=>g.addEventListener('click',()=>open(g)));
  $('.x',lb).onclick=close;$('.pv',lb).onclick=()=>{i=(i-1+list.length)%list.length;show()};$('.nx',lb).onclick=()=>{i=(i+1)%list.length;show()};
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')$('.nx',lb).click();if(e.key==='ArrowLeft')$('.pv',lb).click();
    if(e.key==='Tab'){const f=$$('button',lb);const a=document.activeElement,k=f.indexOf(a);e.preventDefault();f[(k+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx==null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)(d<0?$('.nx',lb):$('.pv',lb)).click();sx=null})}
/* ---- reviews carousel ---- */
const c3=$('.car3');
if(c3){const trk=$('.trk',c3),sls=$$('.sl',c3),dots=$('.cdots');let i=0,per=1,timer;
  const calc=()=>{per=innerWidth>900?3:1;const pages=Math.ceil(sls.length/per);dots.innerHTML='';for(let k=0;k<pages;k++)dots.appendChild(document.createElement('i'));go(Math.min(i,pages-1))};
  const go=k=>{const pages=Math.ceil(sls.length/per);i=(k+pages)%pages;trk.style.transform=`translateX(-${i*100}%)`;$$('i',dots).forEach((d,n)=>d.classList.toggle('on',n===i));sls.forEach((s,n)=>s.setAttribute('aria-hidden',Math.floor(n/per)!==i))};
  $('.cprev').onclick=()=>go(i-1);$('.cnext').onclick=()=>go(i+1);
  const play=()=>{if(!RM){clearInterval(timer);timer=setInterval(()=>go(i+1),6500)}};
  c3.addEventListener('mouseenter',()=>clearInterval(timer));c3.addEventListener('mouseleave',play);c3.addEventListener('focusin',()=>clearInterval(timer));c3.addEventListener('focusout',play);
  addEventListener('resize',calc);calc();play()}
/* ---- demo pill ---- */
const dm=$('.demo');if(dm){try{if(sessionStorage.getItem('gccDemo'))dm.remove()}catch(e){}$('button',dm)?.addEventListener('click',()=>{dm.remove();try{sessionStorage.setItem('gccDemo','1')}catch(e){}})}
})();
