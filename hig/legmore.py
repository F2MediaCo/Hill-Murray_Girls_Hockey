# Legends, second layer: featured pro alumna, award winners, program builders, next up (live from roster)
import re,base64
MSH='data:image/png;base64,'+base64.b64encode(open('logos/events/msh.png','rb').read()).decode()
P='v2.html'; s=open(P).read()
i=s.index('<div class="hl-g lcg">')
m=re.compile(r'</button></div>(\s*)</div>').search(s,i)
ins=m.start()+len('</button></div>')
def ph(k): return 'data:image/webp;base64,'+base64.b64encode(open(f'photos/leg/{k}.webp','rb').read()).decode()
PROS=[
      ('MLU','Margo Lund','’11 · forward','PWHPA','50% 25%',
       ['Played with the <b>PWHPA</b>, the players’ association that paved the way for the PWHL',
        '<b>ECAC champion</b> and NCAA tournament with St. Lawrence (2012); finished at New Hampshire',
        'On Hill-Murray’s <b>first state tournament</b> team (2011)']),
      ('EH','Ellah Hause','’23 · defense','Team USA U18','50% 25%',
       ['Played for the U.S. at the <b>2023 U18 Women’s World Championship</b>',
        '<b>Ms. Hockey finalist</b> (2023)',
        'Three seasons at St. Thomas, then a senior year at <b>Ohio State</b> (2026–27)'])]
AW=[('EB','Emily Brookshaw','’04','Senior Goalie of the Year','2004','Bemidji State'),
    ('GZ','Grace Zhan','’24','Senior Goalie of the Year','2024','Dartmouth'),
    ('CB','Chloe Boreen','’24','Ms. Hockey semifinalist','2024','St. Thomas')]
BL=[
    ('CE','Caesare Engstrom','Assistant, co-head and head coach','Assistant on the 2014 and 2015 title teams; promoted to head coach in 2020.')]
import os
def mono(a,co=''):
    return f'<img class="h2-m ph" src="{ph(a)}" alt="">' if os.path.exists(f'photos/leg/{a}.webp') and a!='JP' else f'<span class="h2-m{co}">{a}</span>'
aw=''.join(f'<li>{mono(a)}<span class="h2-t"><b>{n} <small>{y}</small></b><span>{t} <em>{yr}</em></span><i>{c}</i></span>'+(f'<img class="h2-aw" src="{MSH}" alt="Ms. Hockey Award">' if 'Ms. Hockey' in t else '')+'</li>' for a,n,y,t,yr,c in AW)
bl=''.join(f'<li>{mono(a," co")}<span class="h2-t"><b>{n}</b><span>{r}</span><i>{d}</i></span></li>' for a,n,r,d in BL)
pros=''.join(f'''<article class="h2-pro"><img class="h2-pp" src="{ph(k)}" alt="{n}" loading="lazy" style="object-position:{pos}"><div class="h2-fb"><small>{kick}</small><h5>{n} <span>{y}</span></h5><ul>{"".join("<li>"+b+"</li>" for b in bl_)}</ul></div></article>''' for k,n,y,kick,pos,bl_ in PROS)
G_=[('Olympic Games',[('gold','2018','Hannah Brandt','USA'),('oly','2018','Marissa Brandt','Unified Korea · Olympian'),('silver','2022','Hannah Brandt','USA'),('silver','2002','Krissy Wendell-Pohl','USA · coach'),('bronze','2006','Krissy Wendell-Pohl','USA · coach')]),
 ('IIHF Women’s World Championship',[('gold','2015','Hannah Brandt','USA'),('gold','2017','Hannah Brandt','USA'),('gold','2019','Hannah Brandt','USA'),('silver','2012','Hannah Brandt','USA'),('silver','2022','Hannah Brandt','USA'),('gold','2005','Krissy Wendell-Pohl','USA · MVP · coach'),('gold','2017','Marissa Brandt','Korea · Division II A'),('gold','2023','Marissa Brandt','Korea · Division I B')]),
 ('IIHF U18 Women’s World Championship',[('gold','2011','Hannah Brandt','USA'),('bronze','2023','Ellah Hause','USA'),('gold','2026','Emily Pohl','USA · current'),('gold','2026','Addy McLay','USA · current'),('gold','2026','Taylee Manion','USA · current')]),
 ('Pro championships',[('cup','2019','Hannah Brandt','Isobel Cup · Minnesota Whitecaps'),('cup','2024','Abby Boreen','Walter Cup · PWHL Minnesota')]),
 ('NCAA national championships',[('cup','2013','Hannah Brandt','Minnesota'),('cup','2015','Hannah Brandt','Minnesota · Frozen Four MOP'),('cup','2016','Hannah Brandt','Minnesota'),('cup','2004','Krissy Wendell-Pohl','Minnesota · coach'),('cup','2005','Krissy Wendell-Pohl','Minnesota · Patty Kazmaier · coach')]),
 ('Halls of Fame',[('hof','2024','Krissy Wendell-Pohl','Hockey Hall of Fame · coach'),('hof','2019','Krissy Wendell-Pohl','U.S. Hockey Hall of Fame · coach'),('hof','2017','Krissy Wendell-Pohl','MSHSL Hall of Fame · coach')])]
cnt={k:sum(1 for _,L in G_ for m in L if m[0]==k) for k in ('gold','silver','bronze')}
cnt['cup']=len(G_[3][1]);cnt['ncaa']=len(G_[4][1])
def lg(f):
    from PIL import Image
    import io
    im=Image.open(f).convert('RGBA');im.thumbnail((160,160));b=io.BytesIO();im.save(b,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
LG={'Olympic Games':('oly',lg('logos/events/oly.png')),'IIHF Women’s World Championship':('iihf',lg('logos/events/wc.png')),
    'IIHF U18 Women’s World Championship':('iihf',lg('logos/events/wc.png')),'Pro championships':('pwhl',lg('logos/stamp/pwhl.png')),'NCAA national championships':('ncaa',lg('logos/stamp/ncaa.png')),'Halls of Fame':('hof','')}
medrows=''.join(f'<section class="mw-g"><h5>{(f'<img class="mw-lg {LG[t][0]}" src="{LG[t][1]}" alt="">' if LG[t][1] else '<i class="mw-d hof mw-hi"></i>')}<span>{t}</span></h5><ul>'+''.join(f'<li><i class="mw-d {m}" aria-label="{m}"></i><span><b>{n}</b><small>{y} · {c}</small></span></li>' for m,y,n,c in L)+'</ul></section>' for t,L in G_)
medal=f'''<div class="mw" aria-labelledby="mwh"><div class="mw-hd"><h4 class="hl2-h" id="mwh">Medals beyond Minnesota</h4>
  <div class="mw-tally"><span><i class="mw-d gold"></i><b>{cnt['gold']}</b> gold</span><span><i class="mw-d silver"></i><b>{cnt['silver']}</b> silver</span><span><i class="mw-d bronze"></i><b>{cnt['bronze']}</b> bronze</span><span><i class="mw-d cup"></i><b>{cnt['cup']}</b> pro titles</span><span><i class="mw-d cup"></i><b>{cnt['ncaa']}</b> NCAA titles</span></div></div>
  <div class="mw-grid">{medrows}</div></div>'''
html=f'''<div class="hl2" aria-labelledby="hl2h">
  {medal}
  <h4 class="hl2-h" id="hl2h">More Pioneer greats</h4>
  <h5>Pioneers in the pros and on Team USA</h5>
  <div class="h2-pros">{pros}</div>
  <div class="h2-cols">
    <section class="h2-col"><h5>State award winners</h5><ul class="h2-l">{aw}</ul></section>
    <section class="h2-col"><h5>Program builders</h5><ul class="h2-l">{bl}</ul></section>
  </div>
  <section class="h2-next"><h5>Next up <small>Current Pioneers already on the national radar · tap to open</small></h5><div class="h2-nx" id="h2nx"></div></section>
</div>'''
s=s[:ins]+html+s[ins:]
css='''
  /* legends: second layer */
  .mw{margin-bottom:30px}
  .mw-hd{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:10px 24px;margin-bottom:14px}
  .mw-hd .hl2-h{margin:0}
  .mw-tally{display:flex;gap:18px;flex-wrap:wrap;font:600 14px "Source Sans 3",sans-serif;color:#a9cdb9}
  .mw-tally span{display:inline-flex;align-items:center;gap:7px}.mw-tally b{font:700 24px Oswald,sans-serif;color:#fff}
  .mw-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
  .mw-g{border-radius:16px;background:rgba(6,20,13,.8);border:1px solid rgba(255,255,255,.1);padding:14px 16px}
  .mw-g h5{display:flex;align-items:center;gap:10px;min-height:44px}
  .mw-lg{flex:none;height:40px;width:auto;max-width:72px;object-fit:contain}.mw-lg.oly{height:34px;padding:4px 6px;border-radius:8px;background:#fff;box-sizing:border-box}.mw-lg.pwhl{height:34px;padding:4px 8px;border-radius:8px;background:#fff;box-sizing:border-box}
  .mw-g ul{margin:0;padding:0;list-style:none}
  .mw-g li{display:flex;align-items:center;gap:12px;padding:8px 0;border-top:1px solid rgba(255,255,255,.07)}.mw-g li:first-child{border-top:0}
  .mw-g li span{display:flex;flex-direction:column;min-width:0}.mw-g li b{font:700 15px "Source Sans 3",sans-serif;color:#fff}.mw-g li small{font:600 12.5px "Source Sans 3",sans-serif;color:#a9cdb9}
  .mw-d{flex:none;position:relative;display:inline-block;width:26px;height:26px;border-radius:50%;box-shadow:inset 0 -2px 0 rgba(0,0,0,.25),0 2px 6px rgba(0,0,0,.4)}
  .mw-tally .mw-d{width:18px;height:18px}
  .mw-d.gold{background:radial-gradient(circle at 35% 30%,#fff3c4,#e2b33a 55%,#a77a14)}
  .mw-d.silver{background:radial-gradient(circle at 35% 30%,#fff,#c3ccd1 55%,#7f8a90)}
  .mw-d.bronze{background:radial-gradient(circle at 35% 30%,#ffd9b4,#c07a3e 55%,#7d4519)}
  .mw-d.cup{border-radius:6px 6px 12px 12px;background:linear-gradient(180deg,#f3dd9b,#b98f2c)}
  .mw-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
  .mw-lg.ncaa{height:34px;filter:invert(1)}
  .mw-d.oly{background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 30 16'%3E%3Cg fill='none' stroke-width='1.6'%3E%3Ccircle cx='6' cy='6' r='4' stroke='%230085c7'/%3E%3Ccircle cx='15' cy='6' r='4' stroke='%23000'/%3E%3Ccircle cx='24' cy='6' r='4' stroke='%23df0024'/%3E%3Ccircle cx='10.5' cy='10' r='4' stroke='%23f4c300'/%3E%3Ccircle cx='19.5' cy='10' r='4' stroke='%23009f3d'/%3E%3C/g%3E%3C/svg%3E") center/80% no-repeat}
  .mw-d.hof{background:radial-gradient(circle at 35% 30%,#2a7a50,#0b3a24);border:2px solid #f3dd9b}.mw-d.hof:after{content:'★';position:absolute;inset:0;display:grid;place-items:center;color:#f3dd9b;font-size:13px}
  .mw-hi{width:34px;height:34px}
  @media (max-width:1000px){.mw-grid{grid-template-columns:1fr 1fr}}
  @media (max-width:560px){.mw-grid{grid-template-columns:1fr}}
  .hl2{margin-top:34px;padding-top:26px;border-top:1px solid rgba(212,178,90,.3)}
  .hl2-h{margin:0 0 16px;font:700 28px Oswald,sans-serif;text-transform:uppercase;color:#fff;letter-spacing:.01em}
  .hl2 h5{margin:0 0 12px;font:700 13px "Source Sans 3",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#d4b25a}
  .hl2 h5 small{margin-left:8px;font-weight:600;letter-spacing:0;text-transform:none;color:#a9cdb9;font-size:13px}
  .h2-pros{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:24px}
  .h2-pro{display:flex;border-radius:18px;overflow:hidden;border:2px solid #d4b25a;background:linear-gradient(110deg,#1d6b43,#0b2a1c 70%);box-shadow:0 14px 30px rgba(0,0,0,.35)}
  .h2-pp{flex:none;width:170px;object-fit:cover;background:#0b2a1c}
  .h2-pro .h2-fb{padding:16px 18px}.h2-pro .h2-fb h5{font-size:28px}.h2-pro .h2-fb ul{grid-template-columns:1fr}
  .h2-m.ph{object-fit:cover;object-position:50% 20%;padding:0;border-color:#d4b25a;width:52px;height:52px}
  .h2-feat{display:flex;gap:22px;align-items:center;padding:20px 24px;border-radius:18px;border:2px solid #d4b25a;background:linear-gradient(110deg,#1d6b43,#0b2a1c 65%);box-shadow:0 14px 30px rgba(0,0,0,.35);margin-bottom:22px}
  .h2-fm{flex:none;width:110px;height:110px;border-radius:50%;display:grid;place-items:center;font:700 52px Oswald,sans-serif;color:#0c3a24;background:linear-gradient(180deg,#f3dd9b,#d4b25a)}
  .h2-fb small{font:700 12px "Source Sans 3",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#f3dd9b}
  .h2-fb h5{margin:4px 0 8px;font:italic 700 34px/1 Oswald,sans-serif;letter-spacing:0;text-transform:uppercase;color:#fff}
  .h2-fb h5 span{font:600 15px "Source Sans 3",sans-serif;font-style:normal;text-transform:none;color:#cfe3d7;margin-left:6px}
  .h2-fb ul{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:6px 22px}
  .h2-fb li{position:relative;padding-left:16px;font:500 15px/1.35 "Source Sans 3",sans-serif;color:#dfeee6}
  .h2-fb li:before{content:"";position:absolute;left:0;top:.5em;width:7px;height:7px;border-radius:50%;background:#d4b25a}
  .h2-fb b{color:#fff}
  .h2-cols{display:grid;grid-template-columns:1.2fr 1fr;gap:22px;margin-bottom:22px}
  .h2-l{margin:0;padding:0;list-style:none;display:grid;gap:10px}
  .h2-l li{display:flex;gap:14px;align-items:flex-start;padding:12px 14px;border-radius:14px;background:rgba(11,42,28,.75);border:1px solid rgba(255,255,255,.1)}
  .h2-aw{flex:none;margin-left:auto;align-self:center;height:52px;width:auto;filter:drop-shadow(0 3px 6px rgba(0,0,0,.45))}
  .h2-m{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font:700 17px Oswald,sans-serif;color:#f3dd9b;border:2px solid rgba(212,178,90,.6)}
  .h2-m.co{color:#cfeedd;border-color:#9fd5b6}
  .h2-t{display:flex;flex-direction:column;gap:2px;min-width:0}
  .h2-t b{font:700 16px "Source Sans 3",sans-serif;color:#fff}.h2-t b small{color:#a9cdb9;font-weight:600}
  .h2-t span{font:600 14px "Source Sans 3",sans-serif;color:#dfeee6}.h2-t em{font-style:normal;color:#f3dd9b}
  .h2-t i{font:500 13.5px/1.35 "Source Sans 3",sans-serif;font-style:normal;color:#a9cdb9}
  .h2-nx{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
  .h2-p{display:flex;align-items:center;gap:12px;padding:10px 14px 10px 10px;border-radius:14px;border:1px solid rgba(255,255,255,.12);background:rgba(11,42,28,.75);color:#fff;text-align:left;cursor:pointer;font:inherit;transition:border-color .2s,transform .2s}
  @media (hover:hover){.h2-p:hover{border-color:#d4b25a;transform:translateY(-2px)}}
  .h2-p:focus-visible{outline:3px solid #f3dd9b;outline-offset:2px}
  .h2-p img{flex:none;width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:50% 12%;background:#13462c;border:2px solid #d4b25a}
  .h2-p span{display:flex;flex-direction:column;min-width:0}
  .h2-p b{font:700 16px "Source Sans 3",sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .h2-p small{font:600 13px "Source Sans 3",sans-serif;color:#a9cdb9}
  .h2-p em{font-style:normal;font:700 12px "Source Sans 3",sans-serif;color:#f3dd9b;letter-spacing:.04em}
  @media (max-width:900px){.h2-cols,.h2-pros{grid-template-columns:1fr}.h2-fb ul{grid-template-columns:1fr}}
  @media (max-width:560px){.h2-pp{width:110px}.h2-pro .h2-fb h5{font-size:24px}.h2-feat{flex-direction:column;align-items:flex-start;padding:18px}.h2-fm{width:72px;height:72px;font-size:34px}.h2-fb h5{font-size:28px}.h2-nx{grid-template-columns:1fr}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* legends: next up (from live roster) */
(function(){const box=document.getElementById("h2nx");if(!box)return;
 const u18=n=>{const c=(EPD.bio[n]||{}).car||[];return c.some(r=>/USA U18/.test(r[1]))};
 const ppl=PEOPLE().filter(o=>COMMITS[o.n]&&/D-I/.test(COMMITS[o.n][4])||u18(o.n));
 ppl.sort((a,b)=>(u18(b.n)-u18(a.n))||a.n-b.n);
 box.innerHTML=ppl.map(o=>{const c=COMMITS[o.n],tags=[u18(o.n)?"USA U18":"",c?c[0]+" commit":""].filter(Boolean).join(" · ");
  return `<button type="button" class="h2-p" data-pn="${o.n}"><img src="${(PHOTOS.head||{})[o.n]||""}" alt=""><span><b>${esc(o.name)}</b><small>#${o.n} · ${{F:"Forward",D:"Defense",G:"Goalie"}[o.pos]}</small><em>${tags}</em></span></button>`}).join("");
 box.addEventListener("click",e=>{const b=e.target.closest("[data-pn]");if(b)openPlayer(+b.dataset.pn)});
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
