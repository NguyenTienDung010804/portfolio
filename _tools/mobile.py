"""Add the phone layout to index.html. Usage: python3 mobile.py SITE_DIR

The design file is laid out for desktop with many inline styles, so the phone rules below
use !important and attribute selectors. They only apply below 760px wide; desktop is unchanged.
Safe to run more than once: the old block is replaced.
"""
import re, sys, os

CSS = r"""
@media (max-width:760px){
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
main{font-size:16px!important;line-height:1.6!important}
main p,main li{overflow-wrap:break-word}
.wrap{padding-left:16px!important;padding-right:16px!important}

/* Grids: one column on phones */
main .g2:not([style*="repeat(2, 1fr)"]),main .g2w,main .g3,main .g4,main .g5,
main [style*="grid-template-columns"]:not([style*="repeat("]):not([style*="70px 1fr"]):not([style*="90px 1fr"]):not(figure *){grid-template-columns:1fr!important;gap:14px!important}
main [style*="grid-template-columns"]:not([style*="repeat(10"]) > *{grid-column:auto!important;min-width:0}
/* Small fact boxes (Role / Team / Period), drawings and pairs of small photos stay side by side */
main div:not([class])[style*="grid-template-columns: repeat(3, 1fr)"]{grid-template-columns:repeat(3,1fr)!important;gap:8px!important}
main [style*="grid-template-columns: repeat(2, 1fr)"],main figure [style*="grid-template-columns: 1fr 1fr"]{grid-template-columns:1fr 1fr!important;gap:8px!important}
main div:not([class])[style*="repeat(3, 1fr)"] > div,main div:not([class])[style*="repeat(2, 1fr)"] > div{padding:10px 12px!important}
main div:not([class])[style*="repeat(3, 1fr)"] > div > div:last-child,main div:not([class])[style*="repeat(2, 1fr)"] > div > div:last-child{font-size:14.5px!important;line-height:1.35}
/* Photo mosaic: two columns */
main [style*="grid-auto-rows"]{grid-template-columns:repeat(2,1fr)!important;grid-auto-rows:150px!important;gap:8px!important}
main [style*="grid-auto-rows"] > [style*="grid-column: span 2"]{grid-column:span 2!important}
main [style*="grid-auto-rows"] > [style*="grid-row: span 2"]{grid-row:span 2!important}

/* Hero */
main > header{height:auto!important;min-height:0;padding-bottom:190px}
main > header > .wrap{padding-top:28px!important}
main > header h1{font-size:27vw!important;margin:-10px 0 -12px!important;padding:6px 10px!important;line-height:1.35!important}
main > header h1 + div{display:flex!important;flex-wrap:wrap;justify-content:center;gap:4px 12px!important;font-size:36px!important;line-height:1.1}
main > header h1 + div span{font-size:28px!important}
main > header h1 + div + div{font-size:12.5px!important;letter-spacing:3px!important;margin-top:14px!important}

/* Section banners: photo on top, title under it */
.scene-in{height:auto!important;display:flex;flex-direction:column;margin-top:12px!important}
.scene-in > img{position:relative!important;width:100%!important;height:230px!important;
 -webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 14%,#000 62%,transparent 100%)!important;
 mask-image:linear-gradient(180deg,transparent 0%,#000 14%,#000 62%,transparent 100%)!important}
.scene-in > .wrap{position:relative!important;top:auto!important;transform:none!important;margin-top:-36px;padding-bottom:26px}
.scene-in [style*="font-size: 84px"]{font-size:46px!important;letter-spacing:-1px!important;line-height:1!important}
.scene-in [style*="font-size: 72px"]{font-size:40px!important;letter-spacing:-.5px!important}
.scene-in [style*="font-size: 13px"]{font-size:11.5px!important;letter-spacing:2px!important;margin-top:14px!important;line-height:1.6}
.scene{height:360px!important}

/* Cards and padded boxes */
main .card{padding:22px 18px!important;border-radius:22px!important}
main [style*="padding: 48px"],main [style*="padding: 40px 48px"],main [style*="padding: 44px"],main [style*="padding: 56px"]{padding:24px 18px!important}
main [style*="padding: 36px 32px"],main [style*="padding: 32px"]{padding:24px 18px!important}
main [style*="padding: 28px"]{padding:18px!important}
main [style*="padding: 24px 26px"],main [style*="padding: 24px"]{padding:18px 16px!important}
main section[style*="padding: 110px 0"],main section[style*="padding: 120px 0"]{padding:56px 0 64px!important}
main section[style*="padding-bottom: 120px"]{padding-bottom:48px!important}
main [style*="margin-top: 72px"],main [style*="margin-top: 64px"]{margin-top:40px!important}
main [style*="margin-top: 56px"],main [style*="margin-top: 48px"],main [style*="margin-top: 44px"]{margin-top:28px!important}

/* Type scale */
main .h2{font-size:32px!important;line-height:1.12!important}
main .lead{font-size:16.5px!important}
main .kick{font-size:13px!important;letter-spacing:2px!important}
main .meaning{font-size:20px!important;margin-top:32px!important}
.sec-no{font-size:72px!important}
main [style*="font-size: 128px"]{font-size:84px!important;letter-spacing:-2px!important}
main [style*="font-size: 96px"],main [style*="font-size: 92px"]{font-size:56px!important;letter-spacing:-1px!important}
main [style*="font-size: 84px"]{font-size:46px!important;letter-spacing:-1px!important}
main [style*="font-size: 72px"]{font-size:52px!important}
main [style*="font-size: 66px"],main [style*="font-size: 64px"]{font-size:40px!important}
main [style*="font-size: 52px"],main [style*="font-size: 50px"]{font-size:34px!important}
main [style*="font-size: 46px"],main [style*="font-size: 44px"],main [style*="font-size: 42px"]{font-size:32px!important}
main [style*="font-size: 40px"],main [style*="font-size: 38px"],main [style*="font-size: 36px"]{font-size:28px!important}
main [style*="font-size: 34px"],main [style*="font-size: 32px"]{font-size:26px!important}
main [style*="font-size: 30px"],main [style*="font-size: 28px"]{font-size:23px!important}
main [style*="font-size: 26px"]{font-size:20px!important}
main [style*="font-size: 24px"]{font-size:19px!important}
main [style*="font-size: 22px"]{font-size:18.5px!important}
main [style*="font-size: 21px"],main [style*="font-size: 20px"]{font-size:17.5px!important}
main p[style*="border-left: 3px"]{padding-left:14px!important}

/* Photos: shorter fixed heights so one photo fits the screen */
main img[style*="height: 760px"],main img[style*="height: 700px"],main img[style*="height: 680px"],
main img[style*="height: 620px"],main img[style*="height: 600px"],main img[style*="height: 560px"],
main img[style*="height: 520px"],main img[style*="height: 460px"],main img[style*="height: 440px"]{height:340px!important}
main img[style*="height: 420px"],main img[style*="height: 400px"],main img[style*="height: 380px"],
main img[style*="height: 360px"],main img[style*="height: 340px"]{height:280px!important}
main img[style*="min-height: 3"]{min-height:240px!important}
main > section:first-of-type .g2 > div[style*="position: relative"] img{height:320px!important}
main > section:first-of-type .g2 > div[style*="padding: 48px"]{padding:24px 20px 0!important}
}
"""

p = os.path.join(sys.argv[1], 'index.html'); s = open(p).read()
s = re.sub(r'<style id="pf-mobile">.*?</style>\n?', '', s, flags=re.S)
# Keep the 80% zoom for desktop only; on phones it made the text too small.
s = s.replace('<style id="pf-scale">body > :not([id^="pfc-"]):not(.pfc-pop){zoom:.8}</style>',
              '<style id="pf-scale">@media (min-width:761px){body > :not([id^="pfc-"]):not(.pfc-pop){zoom:.8}}</style>')
s = s.replace('</head>', '<style id="pf-mobile">' + CSS.strip() + '</style>\n</head>', 1)
open(p, 'w').write(s)
