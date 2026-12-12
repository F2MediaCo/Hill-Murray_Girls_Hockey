# Program history rebuilt: 1 Rafters (banners + podium finishes) · 4 Big numbers · 7 Era story · 6 Alumni marquee; old tables behind "Full records"
import json
P='v2.html'; s=open(P).read()
D=json.load(open('raw/epd_hist.json'))
st=D['state']; hist=D['hist']; _keep=[i for i,a in enumerate(D['alum']) if a[3] is not None and 'MNHP' not in a[2]]; alum=[D['alum'][i] for i in _keep]; AL=[D['alumL'][i] for i in _keep]
yr=lambda x:x[5:]
champs=[r for r in st if r[5]=='State Champion']; ru=[r for r in st if 'Final Loss' in r[5]]; third=[r for r in st if r[5].startswith('3rd')]
wins=sum(h[2] for h in hist); gf=sum(h[5] for h in hist); secs=sum(1 for h in hist if h[7] in('Champion','Section Champion'))
sw=sum(r[1] for r in st); sl=sum(r[2] for r in st)
kind=lambda r:'ch' if r[5]=='State Champion' else 'ru' if 'Final Loss' in r[5] else 'br'
klab={'ch':'State champions','ru':'State<br>Runner-Up','br':'3rd in state'}
podium=sorted(champs+ru+third,key=lambda r:r[0])
ban=''.join(f'<div class="hb-ban {kind(r)}" style="--d:{i*.16:.2f}s;--s:{1.5+i*.35:.2f}s"><svg class="hb-cord" viewBox="0 0 100 26" preserveAspectRatio="none" aria-hidden="true"><path d="M6 26 L50 4 L94 26" fill="none" stroke="#c9ced0" stroke-width="1.6" vector-effect="non-scaling-stroke"/></svg><i class="hb-hook"></i><i class="hb-rod"></i><div class="hb-cl"><div class="hb-in"><img class="hb-crest" alt=""><b>{yr(r[0])}</b><small>{klab[kind(r)]}</small><em>{r[1]}-{r[2]} · {r[3]}–{r[4]}</em></div></div></div>' for i,r in enumerate(podium))
yrs=lambda L:', '.join(yr(r[0]) for r in sorted(L,key=lambda r:r[0]))
# eras
def agg(a,b):
    hs=[x for x in hist if a<=x[0][:4]<=b]; return sum(x[2] for x in hs), sum(x[5] for x in hs)
w1,g1=agg('2010','2011'); w2,_=agg('2012','2014'); w3,_=agg('2015','2022'); w4,g4=agg('2023','2025')
secs3=sum(1 for x in hist if '2015'<=x[0][:4]<='2022' and x[7]=='Section Champion'); trips3=sum(1 for r in st if '2015'<=r[0][:4]<='2022')
def era(cls,big,k,h,p,sts): return f'<section class="he-sl {cls}"><span class="he-bg" aria-hidden="true">{big}</span><div class="he-tx"><small>{k}</small><h4>{h}</h4><p>{p}</p><div class="he-st">{"".join(f"<div><b>{a}</b><span>{b}</span></div>" for a,b in sts)}</div></div></section>'
eras=[era('','95','1995–2010','Where it began','Hill-Murray’s girls program took the ice for the first time in 1995–96. Bill Schafhauser took over in 2007 and began building one of the state’s top programs.',[('1995–96','first season'),('2007','Schafhauser era begins'),('13','seasons under Schafhauser')]),
 era('','11','2010–2012','Building the program','In 2011 sisters Hannah and Marissa Brandt led the Pioneers to their first state tournament, finishing fourth. Hannah’s 82-point 2011–12 season is still the best on record, and she was named Ms. Hockey.',[('2011','first state trip'),('82','record season pts'),('2012','Ms. Hockey')]),
 era('gold','14','2012–2015','Back-to-back champions','A state final in 2013, then the program’s first title in 2014, 5–3 over Benilde-St. Margaret’s, and a repeat in 2015, 2–1 over Minnetonka.',[('2','state titles'),('6-0','at state'),(w2,'wins')]),
 era('','16','2015–2023','Section powerhouse',f'{secs3} section championships, {trips3} trips to the state tournament and a third-place finish in 2016.',[(secs3,'section titles'),(trips3,'state trips'),(w3,'wins')]),
 era('gold','26','2023–2026','The new dynasty','A 2–0 loss to Edina in the 2024 final, then revenge: 5–4 over Edina in double overtime in 2025 and 4–3 over Centennial/Spring Lake Park in 2026.',[('2','state titles'),(w4,'wins'),(g4,'goals')])]
cards=''.join(f'<div class="ha-c"><span class="ha-lg">{"<img src=%s alt=>"%AL[i] if AL[i] else "<b>%s</b>"%"".join(w[0] for w in a[1].split()[:2])}</span><div><b>{a[0]}</b><span>{a[1]}</span><em>{a[2]}{(" · %s pts"%a[6]) if a[6] is not None else ""}</em></div></div>' for i,a in enumerate(alum))
ncaa=sum(1 for a in alum if 'NCAA' in a[2]); apts=sum(a[6] or 0 for a in alum)
tick=''.join(f'<span>{yr(r[0])} State champions</span>' for r in sorted(champs,key=lambda r:r[0]))+''.join(f'<span>{yr(r[0])} State runner-up</span>' for r in sorted(ru,key=lambda r:r[0]))+''.join(f'<span>{yr(r[0])} 3rd in state</span>' for r in third)+f'<span>{len(st)} state tournaments</span>'
new=f'''<div class="hx">
        <div class="hb" id="hxR">
          <div class="hb-beam"></div><div class="hb-spot" aria-hidden="true"></div>
          <div class="hb-hd"><span class="hb-k">Hill-Murray girls hockey</span><h2 class="hb-t">Raise the Banners</h2></div>
          <div class="hb-rf">{ban}</div>
          <div class="hb-tot">
            <div class="ch"><b class="cnt" data-to="{len(champs)}">0</b><small>State titles</small><span>{yrs(champs)}</span></div>
            <div class="ru"><b class="cnt" data-to="{len(ru)}">0</b><small>State runner-up</small><span>{yrs(ru)}</span></div>
            <div class="br"><b class="cnt" data-to="{len(third)}">0</b><small>3rd in state</small><span>{yrs(third)}</span></div>
            <div><b class="cnt" data-to="{len(st)}">0</b><small>State tournaments</small><span>{sw}–{sl} in state games</span></div>
          </div>
          <p class="hb-pod">{len(podium)} top-three state finishes since 2011</p>
        </div>
        <div class="hnum" id="hxN"><div class="hn-ph" aria-hidden="true"></div><div class="hn-sh"></div>
          <div class="hn-in"><span class="hn-k">Since 2009–10</span><h3>A proud tradition <span>Built to win</span></h3>
            <div class="hn-nums"><div><b class="cnt" data-to="{wins}">0</b><small>Wins since 2009–10</small></div><div><b class="cnt" data-to="{gf}">0</b><small>Goals since 2009–10</small></div><div><b class="cnt" data-to="{secs}">0</b><small>Section titles</small></div></div></div>
          <div class="hn-tk" aria-hidden="true"><div>{tick}{tick}</div></div>
        </div>
        <div class="he-w"><div class="he" id="hxE" tabindex="0" aria-label="Program eras">{"".join(eras)}</div>
          <div class="he-ctl" aria-label="Era navigation"><button type="button" class="he-ar" data-d="-1" aria-label="Previous era"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 15l6-6 6 6"/></svg></button>
            <div class="he-dots">{"".join(f'<button type="button" class="he-dot" data-i="{i}" aria-label="Era {i+1}"></button>' for i in range(len(eras)))}</div>
            <button type="button" class="he-ar dn" data-d="1" aria-label="Next era"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button></div>
          <span class="he-hint" aria-hidden="true">Scroll or use the arrows</span></div>
        <div class="ha" id="hxA"><div class="ha-hd"><h3>Active Pioneers at the next level</h3><p>Hill-Murray alumni playing college or pro hockey this season, with their 2026–27 points.</p></div>
          <div class="ha-mq"><div class="ha-tr">{cards}{cards}</div><div class="ha-tr r">{cards}{cards}</div></div>
          <div class="ha-cm"><div><b class="cnt" data-to="{len(alum)}">0</b><small>Active alumni</small></div><div><b class="cnt" data-to="{ncaa}">0</b><small>Playing NCAA</small></div><div><b class="cnt" data-to="{apts}">0</b><small>Points this season</small></div></div>
        </div>
        <details class="hx-more"><summary>Full records <small>All-time leaders and season by season</small></summary>
'''
a='      <div class="ph-band" id="phBand"></div>\n      <div class="ph-grid">'; assert a in s
s=s.replace(a,'      <div class="ph-band" id="phBand" hidden></div>\n      '+new+'      <div class="ph-grid">',1)
a='        <section><h3>Where are they now</h3><ul class="ph-al" id="phAlum"></ul></section>\n      </div>'; assert a in s
s=s.replace(a,'        <section hidden><h3>Where are they now</h3><ul class="ph-al" id="phAlum"></ul></section>\n      </div>\n        </details>\n      </div>',1)
css=r'''
  /* ===== Program history: rafters / big numbers / eras / alumni ===== */
  #history{overflow:hidden}
  .hx{--gold:#d4b25a;--gold2:#f3dd9b}
  .hx .cnt{font-variant-numeric:tabular-nums}
  .hb{position:relative;overflow:hidden;background:radial-gradient(120% 90% at 50% -10%,#1d6b43 0%,#0c3a24 45%,#06150d 100%);color:#fff;padding:0 0 30px}
  #history{padding:0}
  .hb-hd{position:relative;text-align:center;padding:30px 20px 22px}
  .hb-k{display:block;font:700 12px "Source Sans 3",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#54c686}
  .hb-t{margin:6px 0 8px;font:700 clamp(40px,6vw,68px)/1 Oswald,sans-serif;text-transform:uppercase;letter-spacing:.02em;color:#fff;background:linear-gradient(180deg,#fff 30%,#f3dd9b);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
  .hb-ep{font-size:13px;color:#a9d3bd;text-decoration:underline;text-decoration-color:rgba(169,211,189,.4);text-underline-offset:3px}
  .hb-ep:hover{color:#fff}
  .hb-beam{height:14px;background:linear-gradient(#2b2f2d,#151817);box-shadow:0 6px 14px rgba(0,0,0,.5)}
  .hb-spot{position:absolute;top:-40%;left:-20%;width:40%;height:180%;background:linear-gradient(90deg,transparent,rgba(255,240,190,.10),transparent);transform:rotate(18deg);pointer-events:none}
  .hb.go .hb-spot{animation:hbSweep 7s ease-in-out 1.4s infinite alternate}
  @keyframes hbSweep{to{left:85%}}
  .hb-rf{display:flex;justify-content:center;gap:clamp(12px,2vw,24px);padding:0 16px;flex-wrap:wrap}
  .hb-ban{width:clamp(96px,10vw,120px);transform-origin:50% 0;opacity:0;transform:translateY(-110%);filter:drop-shadow(0 10px 14px rgba(0,0,0,.45))}
  .hb-ban{position:relative}
  .hb-cord{display:block;width:100%;height:26px}
  .hb-hook{position:absolute;top:0;left:50%;width:8px;height:8px;margin-left:-4px;border-radius:50%;background:#e0e4e2;box-shadow:0 1px 2px rgba(0,0,0,.5)}
  .hb-rod{display:block;height:7px;margin:0 -8px -2px;border-radius:4px;background:linear-gradient(#f3f0e6,#b8a36a 55%,#7d6a3a);box-shadow:0 2px 4px rgba(0,0,0,.45);position:relative;z-index:1}
  .hb-cl{padding:2px;background:var(--gold);clip-path:polygon(0 0,100% 0,100% 84%,50% 100%,0 84%)}
  .hb-in{padding:14px 8px 34px;text-align:center;background:linear-gradient(#0f4d2e,#0b3a22);clip-path:polygon(0 0,100% 0,100% 84%,50% 100%,0 84%)}
  .hb-ban.ru .hb-cl{background:#b9c4be}.hb-ban.ru .hb-in{background:linear-gradient(#f6f8f7,#dfe6e2);color:#0c3a24}
  .hb-ban.br .hb-cl{background:#c28a55}.hb-ban.br .hb-in{background:linear-gradient(#5a3a20,#3e2716)}
  .hb-crest{width:40px;height:40px;object-fit:contain;filter:drop-shadow(0 2px 3px rgba(0,0,0,.4))}
  .hb-in b{display:block;font:700 clamp(26px,2.6vw,32px)/1 Oswald,sans-serif;margin:6px 0 4px}
  .hb-in small{display:block;font:700 10.5px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--gold2);min-height:2.4em}
  .hb-ban.ru small{color:#1d6b43}.hb-ban.br small{color:#f1c9a1}
  .hb-in em{display:block;font-style:normal;font-size:12px;opacity:.85;margin-top:4px}
  .hb.go .hb-ban{animation:hbDrop .9s cubic-bezier(.2,1.4,.4,1) var(--d) forwards,hbSway 5s ease-in-out var(--s) infinite}
  @keyframes hbDrop{to{transform:translateY(0);opacity:1}}
  @keyframes hbSway{0%,100%{opacity:1;transform:rotate(-1.2deg)}50%{opacity:1;transform:rotate(1.2deg)}}
  .hb-tot{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;max-width:900px;margin:30px auto 0;padding:0 20px}
  .hb-tot div{text-align:center;opacity:0;transform:translateY(16px);transition:opacity .6s ease,transform .6s ease}
  .hb.go .hb-tot div{opacity:1;transform:none}.hb.go .hb-tot div:nth-child(1){transition-delay:1.3s}.hb.go .hb-tot div:nth-child(2){transition-delay:1.45s}.hb.go .hb-tot div:nth-child(3){transition-delay:1.6s}.hb.go .hb-tot div:nth-child(4){transition-delay:1.75s}
  .hb-tot b{display:block;font:800 clamp(40px,5vw,56px)/1 "Source Sans 3",sans-serif;color:#fff}
  .hb-tot .ch b{color:var(--gold2)}.hb-tot .ru b{color:#dfe6e2}.hb-tot .br b{color:#e8b689}
  .hb-tot small{display:block;margin-top:4px;font:700 12px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#a9d3bd}
  .hb-tot span{display:block;margin-top:3px;font-size:13px;color:#cfe3d8}
  .hb-pod{margin:20px 0 0;text-align:center;font:600 13px "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--gold2)}
  .hnum{position:relative;color:#fff;min-height:440px;overflow:hidden;background:#06150d}
  .hn-ph{position:absolute;inset:-6%;background-size:cover;background-position:center;filter:saturate(.7) brightness(.45)}
  .hnum.go .hn-ph{animation:hnKb 22s ease-in-out infinite alternate}@keyframes hnKb{to{transform:scale(1.12) translate(-2%,-2%)}}
  .hn-sh{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,21,13,.92) 0,rgba(6,21,13,.55) 55%,rgba(6,21,13,.2))}
  .hn-in{position:relative;padding:44px 40px 90px}
  .hn-k{font:700 13px "Source Sans 3",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#54c686}
  .hnum h3{margin:10px 0 24px;font:700 clamp(38px,6vw,70px)/.95 Oswald,sans-serif;text-transform:uppercase;max-width:760px;color:#fff}
  .hnum h3 span{display:block;color:var(--gold2);clip-path:inset(0 100% 0 0);transition:clip-path 1.1s cubic-bezier(.6,0,.2,1) .3s}.hnum.go h3 span{clip-path:inset(0 0 0 0)}
  .hn-nums{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));max-width:720px;border-top:1px solid rgba(255,255,255,.2)}
  .hn-nums div{padding:16px 18px 0 0}.hn-nums b{display:block;font:900 clamp(36px,4.6vw,56px)/1 "Source Sans 3",sans-serif}
  .hn-nums small{font:700 12px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#b9d8c6}
  .hn-tk{position:absolute;left:0;right:0;bottom:0;background:var(--gold);color:#0c3a24;overflow:hidden;white-space:nowrap;padding:12px 0;font:700 18px Oswald,sans-serif;text-transform:uppercase;letter-spacing:.06em}
  .hn-tk div{display:inline-block;animation:hnTk 34s linear infinite}.hn-tk span{margin:0 18px}.hn-tk span:after{content:"·";margin-left:36px;opacity:.5}
  @keyframes hnTk{to{transform:translateX(-50%)}}
  .he{position:relative;background:#06150d;color:#fff;height:480px;overflow-y:auto;scroll-snap-type:y mandatory;scrollbar-width:none;overscroll-behavior:contain}
  .he::-webkit-scrollbar{display:none}.he:focus-visible{outline:2px solid #54c686;outline-offset:-2px}
  .he-sl{position:relative;height:480px;scroll-snap-align:start;display:flex;align-items:center;padding:0 56px;overflow:hidden}
  .he-sl.gold{background:radial-gradient(80% 90% at 80% 50%,rgba(212,178,90,.25),transparent 70%)}
  .he-bg{position:absolute;right:-30px;top:50%;transform:translateY(-50%);font:700 320px/1 Oswald,sans-serif;color:rgba(255,255,255,.045)}
  .he-tx{position:relative;max-width:640px}.he-tx>*{opacity:0;transform:translateY(24px);transition:opacity .7s cubic-bezier(.2,.8,.2,1),transform .7s cubic-bezier(.2,.8,.2,1)}
  .he-sl.in .he-tx>*{opacity:1;transform:none}.he-sl.in .he-tx>*:nth-child(2){transition-delay:.12s}.he-sl.in .he-tx>*:nth-child(3){transition-delay:.24s}.he-sl.in .he-tx>*:nth-child(4){transition-delay:.36s}
  .he small{font:700 13px "Source Sans 3",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--gold2)}
  .he h4{margin:10px 0;font:700 clamp(40px,5.5vw,62px)/.95 Oswald,sans-serif;text-transform:uppercase;color:#fff}.he-sl.gold h4{color:var(--gold2)}
  .he p{font-size:18px;color:#c9d5cf;line-height:1.5;margin:0 0 18px}
  .he-st{display:flex;gap:30px}.he-st b{display:block;font:900 34px/1 "Source Sans 3",sans-serif}.he-st span{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#a9d3bd}
  .he-w{position:relative}
  .he-hint{position:absolute;bottom:16px;left:56px;font-size:13px;color:#9aa5a0;pointer-events:none;transition:opacity .4s}
  .he-w.done .he-hint{opacity:0}
  .he-ctl{position:absolute;right:22px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;gap:12px;z-index:2}
  .he-ar{width:48px;height:48px;border-radius:50%;border:1px solid rgba(243,221,155,.45);background:rgba(6,21,13,.6);color:#f3dd9b;display:grid;place-items:center;cursor:pointer;backdrop-filter:blur(4px);transition:background .2s,opacity .2s,transform .2s}
  @media (hover:hover){.he-ar:hover:not(:disabled){background:#f3dd9b;color:#06150d}}
  .he-ar:disabled{opacity:.3;cursor:default}
  .he-ar:focus-visible,.he-dot:focus-visible{outline:2px solid #f3dd9b;outline-offset:3px}
  .he-ar.dn:not(:disabled){animation:heBob 1.8s ease-in-out infinite}
  .he-dots{display:flex;flex-direction:column;gap:8px}
  .he-dot{width:10px;height:10px;padding:0;border-radius:50%;border:0;background:rgba(255,255,255,.28);cursor:pointer;transition:background .2s,transform .2s;position:relative}
  .he-dot:before{content:"";position:absolute;inset:-10px}
  .he-dot.on{background:#f3dd9b;transform:scale(1.35)}@keyframes heBob{50%{transform:translateY(6px)}}
  #hxA.ha{padding:30px 0;border-radius:0;font:inherit;letter-spacing:normal;background:#0b2a1c;color:#fff;text-align:left}
  .ha-hd{padding:0 30px}#hxA.ha h3{margin:0 0 4px;font:700 30px Oswald,sans-serif;text-transform:uppercase;color:#fff}.ha-hd p{margin:0 0 22px;color:#a9d3bd}
  .ha-mq{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
  .ha-tr{display:flex;gap:14px;width:max-content;animation:haMq 50s linear infinite}.ha-mq:hover .ha-tr{animation-play-state:paused}.ha-tr.r{animation-direction:reverse;animation-duration:64s;margin-top:14px}
  @keyframes haMq{to{transform:translateX(-50%)}}
  .ha-c{width:250px;flex:none;display:flex;align-items:center;gap:12px;padding:14px;border-radius:16px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);transition:transform .25s,background .25s}
  @media (hover:hover){.ha-c:hover{transform:translateY(-4px);background:rgba(255,255,255,.12)}}
  .ha-lg{width:56px;height:56px;flex:none;border-radius:12px;background:#fff;display:grid;place-items:center;padding:6px;color:#0c3a24}
  .ha-lg img{max-width:100%;max-height:100%;object-fit:contain}
  .ha-c div b{display:block;font-size:16px}.ha-c div span{display:block;font-size:13px;color:#b9d8c6}.ha-c em{font-style:normal;font-size:12px;color:var(--gold2);font-weight:700}
  .ha-cm{display:flex;gap:30px;margin:26px 30px 0;flex-wrap:wrap}.ha-cm b{display:block;font:900 40px/1 "Source Sans 3",sans-serif;color:var(--gold2)}.ha-cm small{font:700 12px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#a9d3bd}
  .hx-more{border-top:1px solid var(--line)}
  .hx-more>summary{display:flex;align-items:baseline;gap:10px;padding:16px 22px;cursor:pointer;list-style:none;font:700 var(--fs-headline) "Source Sans 3",sans-serif;color:var(--green-29)}
  .hx-more>summary::-webkit-details-marker{display:none}
  .hx-more>summary:before{content:"+";font-weight:700;color:var(--green-50);width:14px}.hx-more[open]>summary:before{content:"–"}
  .hx-more>summary small{font:400 var(--fs-footnote) "Source Sans 3",sans-serif;color:var(--muted)}
  #history .ph-grid{grid-template-columns:1fr 1.4fr}
  @media (max-width:900px){.hb-tot{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:20px}.hn-nums{grid-template-columns:repeat(2,minmax(0,1fr))}.hn-in{padding:34px 22px 80px}}
  @media (max-width:700px){#history .ph-grid{grid-template-columns:1fr}
    .he{height:auto;overflow:visible;scroll-snap-type:none}.he-sl{height:auto;min-height:340px;padding:40px 22px}.he-bg{font-size:200px}.he-hint,.he-ctl{display:none}.he p{font-size:16px}.he-st{gap:20px}
    .ha-hd{padding:0 18px}.ha-cm{margin:22px 18px 0}}
  @media (prefers-reduced-motion:reduce){.hx *{animation:none!important;transition:none!important}.hb-ban,.hb-tot div,.he-tx>*{opacity:1!important;transform:none!important}.hnum h3 span{clip-path:none!important}.ha-mq{overflow-x:auto}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js=r'''
/* ===== Program history: motion ===== */
(function(){
  const crest = TEAM_LOGO(); document.querySelectorAll(".hb-crest").forEach(i => i.src = crest);
  const ph = document.querySelector(".hn-ph"); if (ph && typeof HERO_PH !== "undefined") { const h = HERO_PH[1] || HERO_PH[0]; ph.style.backgroundImage = `url(${Array.isArray(h) ? h[0] : h})`; }
  const rm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const count = el => { const to = +el.dataset.to; if (rm) { el.textContent = to; return; } const t0 = performance.now(), dur = 1600;
    const f = t => { const p = Math.min(1, (t - t0) / dur); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; e.target.classList.add("go"); e.target.querySelectorAll(".cnt").forEach(count); io.unobserve(e.target); }), {threshold: .3});
  ["hxR", "hxN", "hxA"].forEach(id => { const el = document.getElementById(id); if (el) io.observe(el); });
  const he = document.getElementById("hxE"); if (!he) return;
  const mob = matchMedia("(max-width:700px)").matches;
  const sio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) e.target.classList.add("in"); }), {root: mob ? null : he, threshold: .55});
  he.querySelectorAll(".he-sl").forEach(sl => sio.observe(sl));
  const w = he.parentElement, arrs = w.querySelectorAll(".he-ar"), dots = [...w.querySelectorAll(".he-dot")], n = dots.length;
  const cur = () => Math.round(he.scrollTop / he.clientHeight);
  const to = i => he.scrollTo({top: Math.max(0, Math.min(n - 1, i)) * he.clientHeight, behavior: rm ? "auto" : "smooth"});
  const sync = () => { const i = cur(); dots.forEach((d, k) => { d.classList.toggle("on", k === i); d.setAttribute("aria-current", k === i ? "step" : "false"); }); arrs[0].disabled = i <= 0; arrs[1].disabled = i >= n - 1; if (he.scrollTop > 40) w.classList.add("done"); };
  arrs.forEach(b => b.addEventListener("click", () => { to(cur() + +b.dataset.d); w.classList.add("done"); }));
  dots.forEach((d, k) => d.addEventListener("click", () => to(k)));
  he.addEventListener("keydown", e => { if (e.key === "ArrowDown" || e.key === "PageDown") { e.preventDefault(); to(cur() + 1); } if (e.key === "ArrowUp" || e.key === "PageUp") { e.preventDefault(); to(cur() - 1); } });
  he.addEventListener("scroll", sync, {passive: true}); sync();
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
a='      <div class="hd"><h2 class="display">Program history</h2><a class="sub" href="https://www.eliteprospects.com/team/20932/hill-murray-school" target="_blank" rel="noopener">Elite Prospects ↗</a></div>\n'
assert a in s; s=s.replace(a,'',1)
s=s.replace('      <div class="ph-band" id="phBand" hidden></div>\n','      <div id="phBand" hidden></div>\n',1)
open(P,'w').write(s); print('history ok', len(podium), sw, sl)
