# Legends as flip trading cards with event badges (original, unofficial) + short event history
P='v2.html'; s=open(P).read()
import base64,io
from PIL import Image
def uri(f,maxw):
    im=Image.open(f).convert('RGBA'); im.thumbnail((maxw,maxw)); b=io.BytesIO(); im.save(b,'WEBP',quality=92,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
OLYU=uri('logos/events/oly.png',220); WCU=uri('logos/events/wc.png',160)
i=s.index('<div class="hl" id="hxL">'); j=s.index('</div></div>\n',s.index('<div class="hl-g">',i))
# find end of hl block: hl-g closes then hl closes
end=s.index('</article></div></div>',i)+len('</article></div></div>')
MSHU=uri('logos/events/msh.png',120)
OLY=f'<img class="ev-lg oly" src="{OLYU}" alt="Olympic Games">'
WC=f'<img class="ev-lg wc" src="{WCU}" alt="IIHF Women’s World Championship">'
EV={'oly':('Olympic Games',OLY,'Women’s ice hockey has been part of the Winter Olympics since Nagano 1998. Only medalists from the world’s best national teams reach the podium.'),
    'wc':('IIHF Women’s World Championship',WC,'The top international women’s tournament outside the Olympics, held since 1990 and run by the International Ice Hockey Federation.')}
C={'g':'#e8c25a','s':'#d5dbd8','b':'#c98b55','o':'#7fb6ff','k':'#9fd5b6'}
L=[('HB','Hannah Brandt','Hill-Murray ’12 · forward','alum','59 G · 31 A as a senior','NCAA champion at Minnesota 2013 · 2015 · 2016',
    [('g','Olympic gold','2018','oly'),('s','Olympic silver','2022','oly'),('g','World champion','2015 · 2017 · 2019','wc'),('s','World silver','2012 · 2022','wc'),('k','Ms. Hockey','2012','')],['oly','wc'],
    'Five-year Pioneer who later returned as an assistant coach.'),
   ('MB','Marissa Brandt','Hill-Murray alumna · defense','alum','2011 first state tournament','Gustavus Adolphus ’15',
    [('o','Olympian · unified Korea','2018','oly'),('k','Gustavus Adolphus','’15','')],['oly'],
    'Played for the unified Korean team in PyeongChang, the country of her birth, while sister Hannah played for the U.S.'),
   ('AB','Abby Boreen','Hill-Murray ’18 · forward','alum','Walter Cup champion 2024','Gophers captain · PWHL Las Vegas',
    [('g','Walter Cup champion','2024',''),('k','All-WCHA Third Team','2023',''),('k','Minnesota captain','2022–23',''),('k','East Metro Player of the Year','2017','')],[],
    'Five-year Pioneer who graduated as the program’s all-time assists leader, then won the PWHL’s first Walter Cup with Minnesota.'),
   ('MK','Mariah Keopple','Hill-Murray ’18 · defense','alum','PWHL defender since 2023','Princeton · four seasons',
    [('k','PWHL Montréal','2023–25',''),('k','PWHL Seattle','2025–26',''),('k','PWHL San Jose','2026–27',''),('g','State champion','2015',''),('k','USA U18 alternate','','')],[],
    'Four state tournaments as a Pioneer and captain as a senior, then four years at Princeton before turning pro.'),
   ('BS','Bill Schafhauser','Head coach · 13 seasons','coach','2014 · 2015 state titles','Built the program into a state power',
    [('g','State champion coach','2014 · 2015',''),('k','Hill-Murray grad','’80',''),('k','Northern Michigan Hall of Fame','',''),('k','Pro career in the Flyers system and Europe','','')],[],
    'Coached Hannah Brandt, Abby Boreen and Mariah Keopple, and led Hill-Murray to its first two state titles.'),
   ('KW','Krissy Wendell-Pohl','Co-head coach','coach','2025 · 2026 state titles','Played at Park Center and Minnesota',
    [('g','Hockey Hall of Fame','2024',''),('s','Olympic silver','2002','oly'),('b','Olympic bronze','2006','oly'),('k','World Championship MVP','2005','wc'),('k','Patty Kazmaier','2005','')],['oly','wc'],
    'Her playing honors came at Park Center and the University of Minnesota, not Hill-Murray.'),
   ('JP','John Pohl','Co-head coach · activities director','coach','2025 · 2026 state titles','2024 state runner-up',
    [('k','Red Wing state champion','1997',''),('k','Former NHL forward','','')],[],
    'Former Gopher and NHL forward who has led the Pioneers since 2023–24.')]
def card(a,n,r,k,s1,s2,H,evs,note):
    badges=''.join(f'<span class="lc-ev" title="{EV[e][0]}">{EV[e][1]}</span>' for e in evs)
    hon=''.join(f'<li><i style="background:{C[c]}"></i><span>{t}{" <b>"+y+"</b>" if y else ""}</span>{("<img class=\"msh\" src=\""+MSHU+"\" alt=\"Ms. Hockey Award\">") if t=="Ms. Hockey" else ""}</li>' for c,t,y,e in H)
    hist=''.join(f'<div class="lc-h">{EV[e][1]}<div><b>{EV[e][0]}</b><p>{EV[e][2]}</p></div></div>' for e in evs)
    return f'''<button type="button" class="lc {k}" aria-pressed="false" aria-label="{n}: tap for details"><span class="lc-in">
      <span class="lc-f"><span class="lc-top"><span class="lc-mono">{a}</span><span class="lc-tag">{"Alumna" if k=="alum" else "Coach"}</span></span>
        <span class="lc-nm"><b>{n}</b><small>{r}</small></span>
        <span class="lc-st"><b>{s1}</b><span>{s2}</span></span>
        <ul class="lc-hon">{hon}</ul>{('<span class="lc-strip"><small>Competed in</small>'+"".join(EV[e][1] for e in evs)+'</span>') if evs else ""}<span class="lc-flip">Tap to flip ↻</span></span>
      <span class="lc-b"><b>{n}</b><p>{note}</p>{hist if hist else ('<p class="lc-none">A Hill-Murray leader behind the bench.</p>' if k=="coach" else '<p class="lc-none">A Pioneer in the pros.</p>')}<span class="lc-flip">Tap to flip back ↻</span></span>
    </span></button>'''
cards=''.join(card(*x) for x in L)
new=f'''<div class="hl" id="hxL"><div class="hl-hd"><h3>Legends of the program</h3><p>Pioneers who reached the top of the sport, and the Hall of Famers behind the bench. Tap a card to flip it.</p></div><div class="hl-g lcg">{cards}</div>
          </div>'''
s=s[:i]+new+s[end:]
css='''
  /* legends trading cards */
  .lcg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;align-items:stretch}
  .lc{display:flex}.lc-in{flex:1}.lc-f .lc-hon{flex:1}
  .lc{padding:0;border:0;background:none;perspective:1200px;cursor:pointer;text-align:left;color:#fff;font:inherit;opacity:0;transform:translateY(20px);transition:opacity .6s,transform .6s}
  .hl.go .lc{opacity:1;transform:none}.hl.go .lc:nth-child(2){transition-delay:.1s}.hl.go .lc:nth-child(3){transition-delay:.2s}.hl.go .lc:nth-child(4){transition-delay:.3s}.hl.go .lc:nth-child(n+5){transition-delay:.4s}
  .lc-in{position:relative;display:grid;transform-style:preserve-3d;transition:transform .7s cubic-bezier(.4,0,.2,1)}
  .lc[aria-pressed=true] .lc-in{transform:rotateY(180deg)}
  @media (hover:hover){.lc:hover .lc-f{box-shadow:0 18px 34px rgba(0,0,0,.45)}}
  .lc:focus-visible{outline:3px solid #f3dd9b;outline-offset:4px;border-radius:20px}
  .lc-f,.lc-b{grid-area:1/1;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:18px;overflow:hidden;border:3px solid #d4b25a;background:linear-gradient(160deg,#1d6b43,#0b2a1c 60%);box-shadow:0 14px 30px rgba(0,0,0,.35);display:flex;flex-direction:column;transition:box-shadow .3s}
  .lc.coach .lc-f,.lc.coach .lc-b{border-color:#9fd5b6}
  .lc-b{transform:rotateY(180deg);padding:18px;gap:12px;background:linear-gradient(160deg,#0f3a26,#06150d)}
  .lc-top{position:relative;height:170px;display:grid;place-items:center;background:radial-gradient(circle at 50% 42%,rgba(243,221,155,.35),transparent 60%),repeating-linear-gradient(135deg,rgba(255,255,255,.045) 0 12px,transparent 12px 24px)}
  .lc-mono{font:700 86px/1 Oswald,sans-serif;color:#f3dd9b;text-shadow:0 6px 20px rgba(0,0,0,.4)}.lc.coach .lc-mono{color:#cfeedd}
  .lc-tag{position:absolute;top:12px;right:12px;font:700 11px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;background:#d4b25a;color:#0c3a24;padding:4px 9px;border-radius:999px}.lc.coach .lc-tag{background:#9fd5b6}
  .lc-evs{position:absolute;left:12px;top:10px;display:flex;gap:6px}
  .lc-f .lc-hon{flex:none!important}
  .lc-f>.lc-flip{margin-top:auto}.lc-strip+.lc-flip{margin-top:0!important}
  .lc-strip{display:flex;align-items:center;gap:12px;margin:auto 14px 0;padding:10px 0 0;border-top:1px solid rgba(255,255,255,.12)}
  .lc-strip small{white-space:nowrap;font:700 10.5px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#a9d3bd;margin-right:auto}
  .lc-strip .ev-lg{display:block;height:20px;width:auto;filter:grayscale(1) brightness(1.8) contrast(.85);opacity:.9}
  .lc-strip .ev-lg.wc{height:26px}
  .lc-ev{display:grid;place-items:center;height:34px;padding:4px 7px;border-radius:9px;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.35)}
  .lc-ev .ev-lg{display:block;height:24px;width:auto}
  .lc-hon img.msh{flex:none;height:34px;width:auto;margin:-8px 0 -8px auto;filter:drop-shadow(0 2px 4px rgba(0,0,0,.4))}
  .lc-hon .ev-lg{flex:none;height:18px;width:auto;padding:2px 4px;border-radius:5px;background:#fff}
  .lc-h>.ev-lg{flex:none;height:26px;width:auto;filter:grayscale(1) brightness(1.8) contrast(.85);opacity:.9}
  .lc-nm{display:block;background:#d4b25a;color:#0c3a24;padding:10px 14px}.lc.coach .lc-nm{background:#9fd5b6}
  .lc-nm b{display:block;font:700 19px/1.1 Oswald,sans-serif;text-transform:uppercase}.lc-nm small{font-weight:600;font-size:12.5px}
  .lc-st{display:block;padding:12px 14px 2px;font-size:14px}.lc-st b{display:block}.lc-st span{color:#a9d3bd;font-size:13px}
  .lc-hon{list-style:none;margin:0;padding:8px 14px 6px;display:flex;flex-direction:column;gap:6px;flex:1}
  .lc-hon li{display:flex;align-items:center;gap:8px;font:600 13px "Source Sans 3",sans-serif}
  .lc-hon i{flex:none;width:9px;height:9px;border-radius:50%}.lc-hon span{flex:1}.lc-hon b{color:#f3dd9b;font-weight:700}
  .lc-flip{display:block;padding:8px 14px 12px;font:600 12px "Source Sans 3",sans-serif;color:#a9d3bd;opacity:.8}
  .lc-b>b{font:700 20px Oswald,sans-serif;text-transform:uppercase}.lc-b p{margin:0;font-size:13.5px;line-height:1.45;color:#dfe7e2}
  .lc-h{display:flex;gap:10px;align-items:flex-start;padding-top:10px;border-top:1px solid rgba(255,255,255,.12)}
  .lc-h b{display:block;font:700 14px "Source Sans 3",sans-serif;color:#f3dd9b;margin-bottom:2px}.lc-h p{color:#c9d5cf;font-size:12.5px}
  .lc-b .lc-flip{margin-top:auto;padding:0}
  .lc-note{margin:14px 0 0;font-size:12px;font-style:italic;color:#8fb8a2}
  @media (max-width:1100px){.lcg{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.lcg{grid-template-columns:1fr}}
  @media (prefers-reduced-motion:reduce){.lc-in{transition:none}.lc{opacity:1!important;transform:none!important}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* legends: flip cards */
document.querySelectorAll(".lc").forEach(c => c.addEventListener("click", () => c.setAttribute("aria-pressed", c.getAttribute("aria-pressed") !== "true")));
'''
k=s.index('/* ===== Games: Last game / Next game tabs'); s=s[:k]+js+'\n'+s[k:]

# ===== On the world stage: feature per competition =====
GOLD,SIL,BRZ='#e8c25a','#d5dbd8','#c98b55'
def medal(col,yr,lab='',rib='#1d6b43',kind=''):
    return f'<span class="ws-m{kind}" style="--mc:{col}"><svg viewBox="0 0 60 84" aria-hidden="true"><path d="M17 0h11l6 24H23zM43 0H32l-6 24h11z" fill="{rib}"/><path d="M22 0h4l5 22h-4zM38 0h-4l-5 22h4z" fill="#f3dd9b" opacity=".6"/><circle cx="30" cy="54" r="24" fill="var(--mc)"/><circle cx="30" cy="54" r="17" fill="none" stroke="rgba(0,0,0,.2)" stroke-width="2"/><circle cx="22" cy="44" r="6" fill="#fff" opacity=".35"/>{'<g fill="none" stroke-width="1.6"><circle cx="20" cy="52" r="4.5" stroke="#0081c8"/><circle cx="30" cy="52" r="4.5" stroke="#000"/><circle cx="40" cy="52" r="4.5" stroke="#ee334e"/><circle cx="25" cy="57" r="4.5" stroke="#fcb131"/><circle cx="35" cy="57" r="4.5" stroke="#00a651"/></g>' if kind else ''}</svg><b>{yr}</b>{f"<small>{lab}</small>" if lab else ""}</span>'
WS=[('oly',OLYU,'Olympic Games','Women’s hockey joined the Winter Olympics at Nagano in 1998. Only six to ten nations qualify, and the medal games are some of the most-watched in the sport.',
     'Two Pioneers have played on Olympic ice, as sisters on opposite benches in PyeongChang in 2018. Hannah won gold with the United States while Marissa skated for the unified Korean team in her birth country. Hannah added silver in Beijing in 2022, and co-head coach Krissy Wendell-Pohl brings two Olympic medals of her own to the bench.',
     [(GOLD,'2018','Hannah Brandt · USA'),('#f4f1e8','2018','Marissa Brandt · Unified Korea · Olympian','#2a5fa8',' oly-p'),(SIL,'2022','Hannah Brandt · USA'),(SIL,'2002','Krissy Wendell-Pohl · USA*'),(BRZ,'2006','Krissy Wendell-Pohl · USA*')],
     []),
    ('wc',WCU,'IIHF Women’s World Championship','Held since 1990 by the International Ice Hockey Federation, the Worlds is the sport’s biggest stage outside the Olympics.',
     'Hannah Brandt played in five World Championships and won three of them, in 2015, 2017 and 2019, with silver in 2012 and 2022. Krissy Wendell-Pohl was named tournament MVP in 2005, the year the U.S. won its first world title.',
     [(GOLD,'2015','Hannah Brandt'),(GOLD,'2017','Hannah Brandt'),(GOLD,'2019','Hannah Brandt'),(SIL,'2012','Hannah Brandt'),(SIL,'2022','Hannah Brandt'),(GOLD,'2005','Krissy Wendell-Pohl · MVP*')],[]),
    ('ncaa','','NCAA national championships','College hockey’s Frozen Four crowns one Division I champion each spring.',
     'Hannah Brandt won three national titles at Minnesota and was named Frozen Four Most Outstanding Player in 2015. Krissy Wendell-Pohl won back-to-back titles with the Gophers and the 2005 Patty Kazmaier Award as the nation’s top player.',
     [(GOLD,'2013','Hannah Brandt'),(GOLD,'2015','Hannah Brandt'),(GOLD,'2016','Hannah Brandt'),(GOLD,'2004','Krissy Wendell-Pohl*'),(GOLD,'2005','Krissy Wendell-Pohl*')],[]),
    ('hof','','Halls of Fame','The highest honor in the game.',
     'Krissy Wendell-Pohl was inducted into the U.S. Hockey Hall of Fame in 2019 and the Hockey Hall of Fame in Toronto in 2024, alongside longtime teammate Natalie Darwitz.',
     [(GOLD,'2024','Hockey Hall of Fame*'),(GOLD,'2019','U.S. Hockey Hall of Fame*'),(GOLD,'2017','MSHSL Hall of Fame*')],[])]
def ws(k,lg,t,intro,story,meds,extra):
    head=f'<img class="ws-lg {k}" src="{lg}" alt="{t}">' if lg else f'<span class="ws-ic">{"🏆" if k=="ncaa" else "★"}</span>'
    ex=''.join(f'<span class="ws-x"><b>{y}</b> {tx}</span>' for y,tx in extra)
    return f'<article class="ws-c"><div class="ws-hd">{head}<div><h4>{t}</h4><p class="ws-i">{intro}</p></div></div><p class="ws-s">{story}</p><div class="ws-ms">{"".join(medal(*m) for m in meds)}{ex}</div></article>'
blk='<div class="ws" id="hxW"><div class="ws-top"><span class="ws-k">Pioneers on the world stage</span><h3>Medals beyond Minnesota</h3></div><div class="ws-g">'+''.join(ws(*x) for x in WS)+'</div><p class="ws-n">* Krissy Wendell-Pohl’s playing honors came at Park Center and the University of Minnesota, before she coached at Hill-Murray. Olympic rings and IIHF logo identify the competitions and are trademarks of the IOC and IIHF.</p></div>\n'
a='<div class="hc" id="hxC">'; assert a in s; s=s.replace(a,blk+a,1)
s=s.replace('</style>','''
  /* world stage */
  .ws{background:linear-gradient(180deg,#06150d,#0b2a1c);color:#fff;padding:34px 30px}
  .ws-k{font:700 12px "Source Sans 3",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#f3dd9b}
  .ws h3{margin:6px 0 22px;font:700 clamp(30px,4vw,44px)/1 Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .ws-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
  .ws-c{padding:22px;border-radius:18px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);opacity:0;transform:translateY(20px);transition:opacity .6s,transform .6s}
  .ws.go .ws-c{opacity:1;transform:none}.ws.go .ws-c:nth-child(2){transition-delay:.12s}.ws.go .ws-c:nth-child(3){transition-delay:.24s}.ws.go .ws-c:nth-child(4){transition-delay:.36s}
  .ws-hd{display:flex;gap:16px;align-items:flex-start}
  .ws-lg{flex:none;height:44px;width:auto;filter:grayscale(1) brightness(1.8) contrast(.85);opacity:.95;margin-top:4px}.ws-lg.wc{height:58px}
  .ws-ic{flex:none;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-size:24px;color:#f3dd9b;border:1px solid rgba(243,221,155,.4)}
  .ws h4{margin:0;font:700 22px Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .ws-i{margin:4px 0 0;font-size:13.5px;color:#a9d3bd}
  .ws-s{margin:14px 0 16px;font-size:15.5px;line-height:1.55;color:#dfe7e2}
  .ws-ms{display:flex;flex-wrap:wrap;gap:14px 16px;align-items:flex-start}
  .ws-m{display:flex;flex-direction:column;align-items:center;width:92px;text-align:center}
  .ws-m svg{width:46px;height:64px;filter:drop-shadow(0 4px 8px rgba(0,0,0,.4));transform-origin:50% 0;transform:translateY(-14px) rotate(-8deg);opacity:0;transition:transform .8s cubic-bezier(.2,1.6,.4,1),opacity .4s}
  .ws.go .ws-m svg{transform:none;opacity:1}
  .ws-m:nth-child(2) svg{transition-delay:.1s}.ws-m:nth-child(3) svg{transition-delay:.2s}.ws-m:nth-child(4) svg{transition-delay:.3s}.ws-m:nth-child(5) svg{transition-delay:.4s}.ws-m:nth-child(6) svg{transition-delay:.5s}
  @media (hover:hover){.ws-m:hover svg{animation:wsSwing 1s ease-in-out}}
  @keyframes wsSwing{25%{transform:rotate(8deg)}50%{transform:rotate(-6deg)}75%{transform:rotate(3deg)}}
  .ws-m b{font:700 16px "Source Sans 3",sans-serif;margin-top:2px}.ws-m small{font-size:11.5px;color:#a9d3bd;line-height:1.25}
  .ws-x{align-self:center;padding:8px 12px;border-radius:10px;background:rgba(127,182,255,.12);border:1px solid rgba(127,182,255,.3);font-size:13px;color:#dfe7e2}.ws-x b{color:#9cc6ff}
  .ws-n{margin:16px 0 0;font-size:12px;font-style:italic;color:#8fb8a2}
  @media (max-width:900px){.ws-g{grid-template-columns:1fr}}
  @media (max-width:700px){.ws{padding:26px 18px}.ws-m{width:80px}}
  @media (prefers-reduced-motion:reduce){.ws-c,.ws-m svg{opacity:1!important;transform:none!important;transition:none}}
</style>''',1)
open(P,'w').write(s); print('legends ok')
