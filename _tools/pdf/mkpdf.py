import sys
from playwright.sync_api import sync_playwright
scale=float(sys.argv[1]); q=float(sys.argv[2]); out=sys.argv[3]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
  pg.route('**/*',lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
  pg.goto('http://localhost:8774'); pg.wait_for_timeout(500)
  pg.evaluate("document.querySelectorAll('link[href*=\"fonts.css\"]').forEach(l=>l.href='/pfont/print.css')"); pg.wait_for_timeout(2500)
  pg.evaluate("document.querySelectorAll('img[loading]').forEach(i=>i.loading='eager')")
  pg.evaluate("document.querySelectorAll('h1').forEach(h=>{if(getComputedStyle(h).filter!='none'){h.style.filter='none';h.style.textShadow='0 4px 18px rgba(255,255,255,.8)'}})"); pg.evaluate("document.querySelectorAll('#pfc-ui,#pfc-call,#pfc-hint,#pfc-layer').forEach(e=>e.remove())")
  for y in range(0,20000,700): pg.mouse.wheel(0,700); pg.wait_for_timeout(100)
  pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(1500)
  n=pg.evaluate("""async ([s,q])=>{let n=0; for (const im of [...document.images]) { if(!im.naturalWidth) continue; const alpha=/\\.(png|webp)(\\?|$)/i.test(im.currentSrc);
    const r=im.getBoundingClientRect(); const fit=getComputedStyle(im).objectFit;
    let w=Math.ceil(r.width*s), h=Math.ceil(r.height*s); if(!w||!h) continue;
    // keep aspect for object-fit cover/contain: scale natural size so it covers the box
    const k=Math.max(w/im.naturalWidth, h/im.naturalHeight); if (k>=1) continue;
    const cw=Math.round(im.naturalWidth*k), ch=Math.round(im.naturalHeight*k);
    const c=document.createElement('canvas'); c.width=cw; c.height=ch; const x=c.getContext('2d'); x.imageSmoothingQuality='high';
    const png=/\\.(png|webp)/.test(im.currentSrc)&&false; x.drawImage(im,0,0,cw,ch);
    const url=alpha?c.toDataURL('image/png'):c.toDataURL('image/jpeg',q); await new Promise(res=>{im.onload=res; im.onerror=res; im.srcset=''; im.src=url;}); n++; } return n;}""",[scale,q])
  pg.emulate_media(media='screen'); h=pg.evaluate("document.documentElement.scrollHeight")
  pg.pdf(path=out, width='1440px', height=f'{h+2}px', print_background=True, page_ranges='1'); print('resized',n)
