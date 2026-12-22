(()=>{
const nav=document.getElementById('nav');
// the menu follows what is behind it (dark sections) and marks the section being read
const dark=[...document.querySelectorAll('.dark,footer')],links=[...nav.querySelectorAll('a[href^="#"]')],pitch=document.getElementById('pitch');
const at=(el,y)=>{const r=el.getBoundingClientRect();return r.top<=y&&r.bottom>y};
const upd=()=>{nav.classList.toggle('ondark',dark.some(d=>at(d,36)));
 const mid=innerHeight*.45,id=['prototype','about','journey'].find(i=>at(document.getElementById(i),mid))||(at(pitch,mid)?'bridge':'');
 links.forEach(a=>a.hash==='#'+id?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'))};
let q=0;const ask=()=>{if(!q)q=requestAnimationFrame(()=>{q=0;upd()})};
addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);upd();
// load journey photos before they slide in, so no empty card is ever seen
const j=document.getElementById('journey');
const io=new IntersectionObserver(es=>{if(!es.some(e=>e.isIntersecting))return;io.disconnect();j.querySelectorAll('img[loading]').forEach(i=>i.loading='eager')},{rootMargin:'2000px 0px'});io.observe(j);
// copy WeChat ID
document.querySelectorAll('[data-copy]').forEach(b=>{const m=b.querySelector('em');let t;b.addEventListener('click',async()=>{
 try{await navigator.clipboard.writeText(b.dataset.copy);m.textContent='Copied'}catch{m.textContent='Press and hold to copy'}
 clearTimeout(t);t=setTimeout(()=>m.textContent='',1800)})});
})();
