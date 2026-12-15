{
const root=document.documentElement;
const tb=document.getElementById('theme');
if(tb)tb.addEventListener('click',()=>{const next=(root.dataset.theme==='light')?'dark':'light';root.dataset.theme=next;try{localStorage.setItem('theme',next)}catch(e){}});
const bar=document.getElementById('prog');
const onScroll=()=>{const h=document.documentElement.scrollHeight-innerHeight;if(bar)bar.style.width=(h>0?Math.min(100,scrollY/h*100):0)+'%'};
addEventListener('scroll',onScroll,{passive:true});onScroll();
const links=[...document.querySelectorAll('.rail__link')];
const secs=[...document.querySelectorAll('[data-sec]')].filter(s=>s.tagName==='SECTION');
if(secs.length>1&&'IntersectionObserver' in window){
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('is-active',a.dataset.sec===e.target.dataset.sec))}})},{rootMargin:'-45% 0px -50% 0px'});
  secs.forEach(s=>io.observe(s));
}else if(!links.some(a=>a.classList.contains('is-active'))){links.forEach(a=>a.classList.toggle('is-active',a.dataset.sec==='work'))}
const rev=[...document.querySelectorAll('[data-reveal]')];
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const ro=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('is-in');ro.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.05});
  rev.forEach(el=>ro.observe(el));
  setTimeout(()=>rev.forEach(el=>el.classList.add('is-in')),2500);
}else{rev.forEach(el=>el.classList.add('is-in'))}
}
