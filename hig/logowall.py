# "Where Pioneers have played" logo collage, grouped by level, above the alumni tracker
import json,sys,html
sys.path.insert(0,'raw'); from alumni_all import A
P='v2.html'; s=open(P).read()
L=json.load(open('logos/next/logos.json'))
import base64
ev=lambda f:'data:image/png;base64,'+base64.b64encode(open('logos/events/'+f,'rb').read()).decode()
ALIAS={'USA Olympics':'USA Hockey','Korea Olympics':'Korea','China national team':'China'}
G={'d1':{},'d3':{},'club':{},'pro':{},'oly':{},'nat':{}}
def lv(l):
    if 'OGQ' in l: return 'nat'
    if 'OG' in l: return 'oly'
    if 'PWHL' in l or 'NWHL' in l: return 'pro'
    if 'NCAA III' in l: return 'd3'
    if 'NCAA' in l: return 'd1'
    return 'club'
for n,yrs,path in A:
    for st in path.split(' | '):
        t,l=st.split(' · '); t=ALIAS.get(t,t); g=lv(l)
        G[g].setdefault(t,[]); 
        if n not in G[g][t]: G[g][t].append(n)
# Hannah Brandt also played for Team USA at the IIHF World Championship (2012-2022; see Legends)
G['nat']['USA Hockey']=['Hannah Brandt']
# a school listed at both D-I and D-III stays in each level it was played at
LBL={'d1':('NCAA Division I','D-I'),'d3':('NCAA Division III','D-III'),'club':('ACHA club','ACHA'),'pro':('Professional','Pro'),'oly':('Winter Olympic Games','Olympics'),'nat':('IIHF &amp; national teams','National')}
SHOW={'USA Hockey':'Team USA','Korea':'Unified Korea','China':'Team China','PWHL Minnesota':'Minnesota Frost'}
GR={n:yrs.split('-')[1][2:] for n,yrs,_ in A}
LVN={'oly':'Olympic Games','nat':'National team','pro':'Pro','d1':'NCAA D-I','d3':'NCAA D-III','club':'ACHA'}
NOTE={('oly','USA Hockey'):'2018 gold · 2022 silver',('oly','Korea'):'PyeongChang 2018',('nat','USA Hockey'):'IIHF Worlds · 3 golds',('nat','China'):'Olympic qualifying'}
ACT={a[0] for a in json.load(open('raw/epd_hist.json'))['alum'] if a[3] is not None and 'MNHP' not in a[2]}
PATH={}
for n_,y_,p_ in A:
    PATH[n_]=[(ALIAS.get(x.split(' · ')[0],x.split(' · ')[0]),x.split(' · ')[1]) for x in p_.split(' | ')]
def pth(n,t):
    out=['Hill-Murray'];seen=set()
    for tm,l in PATH[n]:
        if tm in seen: continue
        seen.add(tm); lab=html.escape(SHOW.get(tm,tm))
        out.append(f'<em>{lab}</em>' if tm==t else lab)
    return ' → '.join(out)
def tile(t,names,i,g):
    src=L[t]; nm=html.escape(SHOW.get(t,t)); c=len(names)
    rws=min(c,4)
    pl=''.join(f'<span class="lw-p"><span class="lw-pn">{html.escape(n)} <small>’{GR[n]}</small>{"<u>Active</u>" if n in ACT else ""}</span><span class="lw-pp">{pth(n,t)}</span></span>' for n in names)
    return (f'<li class="lw-t" style="--i:{i}"><button type="button" class="lw-in" aria-pressed="false" aria-label="{nm}: {c} Pioneer{"s" if c>1 else ""}. Show players">'
            f'<span class="lw-f"><span class="lw-im"><img src="{src}" alt="" loading="lazy"></span><span class="lw-nm">{nm}</span></span>'
            f'<span class="lw-b"><span class="lw-bl"><img src="{src}" alt="" loading="lazy"></span><span class="lw-bc"><b>{nm}</b><span class="lw-pl" style="--r:{rws}">{pl}</span><i>{NOTE.get((g,t),LVN[g])} · {c} Pioneer{"s" if c>1 else ""}</i></span></span></button>'
            f'{f"<b class=lw-c>×{c}</b>" if c>1 else ""}</li>')
rows='';i=0;progs=set()
for g in ['oly','nat','pro','d1','d3','club']:
    items=sorted(G[g].items(),key=lambda kv:(-len(kv[1]),kv[0]))
    progs|={k for k in G[g] if g not in ('oly','nat')}
    tiles=''
    for t,ns in items: tiles+=tile(t,ns,i,g); i+=1
    nP=sum(len(v) for v in G[g].values())
    rows+=f'<div class="lw-r {g}"><div class="lw-h"><span>{LBL[g][1]}</span><small>{LBL[g][0]}<em>{len(items)} {"team" if len(items)==1 else ("teams" if g in ("oly","nat","pro") else "programs")}</em></small></div><ul class="lw-g">{tiles}</ul></div>'
ORG=[(L['NCAA'],'NCAA'),(L['ACHA'],'ACHA'),(L['PWHL'],'PWHL'),(L['USA Hockey'],'USA Hockey'),(ev('oly.png'),'Olympic Games'),(ev('wc.png'),'IIHF World Championship')]
org=''.join(f'<span><img src="{u}" alt="{a}" title="{a}"></span>' for u,a in ORG)
nAl=len(A)
blk=f'''<div class="lw" id="hxLW"><div class="lw-top"><div><span class="lw-k">From Polar Arena to the world</span><h3>Where Pioneers have played</h3>
  <p>Every college, pro and national team a Hill-Murray alum has suited up for since 2009–10. Flip a card to see who played there.</p></div>
  <div class="lw-st"><div><b>{len(progs)}</b><span>Programs &amp; teams</span></div><div><b>{nAl}</b><span>Alumni</span></div><div><b>{len(set(G['oly'])|set(G['nat']))}</b><span>Nations</span></div></div></div>
  <div class="lw-org" aria-label="Leagues and governing bodies">{org}</div>
  {rows}
  <p class="lw-n">Logos are trademarks of their owners, shown to identify each program. Logos via Wikipedia; player histories via Elite Prospects.</p></div>
'''
a='<div class="at" id="hxAT">'; j=s.index(a); s=s[:j]+blk+'        '+s[j:]
css='''
  /* logo collage */
  .lw{position:relative;background:radial-gradient(120% 90% at 85% 0%,#14543a 0%,#0c3a24 55%,#08291a 100%);color:#fff;padding:34px 30px 26px;overflow:hidden}
  .lw::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.025) 0 2px,transparent 2px 22px);pointer-events:none}
  .lw>*{position:relative}
  .lw-top{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap;margin-bottom:18px}
  .lw-k{font:700 12px "Source Sans 3",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#d4b25a}
  .lw h3{margin:4px 0 6px;font:700 clamp(30px,4.4vw,46px)/1 Oswald,sans-serif;text-transform:uppercase}
  .lw-top p{margin:0;max-width:560px;color:#cfe0d6}
  .lw-st{display:flex;gap:10px}
  .lw-st div{min-width:96px;padding:10px 12px;border:1px solid rgba(212,178,90,.45);border-radius:12px;text-align:center;background:rgba(0,0,0,.15)}
  .lw-st b{display:block;font:700 34px/1 Oswald,sans-serif;color:#d4b25a}.lw-st span{font:600 11.5px "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#cfe0d6}
  .lw-org{display:flex;align-items:center;justify-content:center;gap:clamp(10px,2.4vw,24px);flex-wrap:wrap;padding:14px 10px;margin:0 0 18px;border-top:1px solid rgba(255,255,255,.12);border-bottom:1px solid rgba(255,255,255,.12)}
  .lw-org span{display:flex;align-items:center;justify-content:center;height:52px;padding:6px 14px;background:#fff;border-radius:10px;box-shadow:0 4px 12px rgba(0,0,0,.25)}.lw-org img{height:38px;max-width:96px;object-fit:contain}
  .lw-r{display:grid;grid-template-columns:132px 1fr;gap:16px;align-items:start;padding:12px 0;border-bottom:1px dashed rgba(255,255,255,.12)}
  .lw-r:last-of-type{border-bottom:0}
  .lw-h span{display:block;font:700 26px/1 Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .lw-h small em{display:block;font-style:normal}.lw-h small{display:block;margin-top:4px;font:600 12px/1.35 "Source Sans 3",sans-serif;color:#9fbfae}
  .lw-r.oly .lw-h span{color:#d4b25a}.lw-r.nat .lw-h span{color:#9cc3e6}.lw-r.nat .lw-f{box-shadow:0 0 0 2px #9cc3e6,0 6px 16px rgba(0,0,0,.25)}
  .lw-r.oly{border-bottom:0;padding-bottom:4px}.lw-r.oly+.lw-r.nat{padding-top:8px}.lw-r.pro .lw-h span{color:#c9b6ec}
  .lw-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px}
  .lw-t{position:relative;perspective:900px;transition:transform .25s ease}
  .lw-t{height:136px}
  .lw-in{position:absolute;top:0;left:0;display:block;width:100%;height:136px;padding:0;border:0;background:none;cursor:pointer;transform-style:preserve-3d;transition:transform .6s cubic-bezier(.3,.7,.2,1),width .45s cubic-bezier(.3,.7,.2,1),height .45s cubic-bezier(.3,.7,.2,1),left .45s cubic-bezier(.3,.7,.2,1);font:inherit;color:inherit;text-align:center}
  .lw-f,.lw-b{position:absolute;inset:0;border-radius:12px;-webkit-backface-visibility:hidden;backface-visibility:hidden;box-shadow:0 6px 16px rgba(0,0,0,.25);overflow:hidden}
  .lw-f{background:#fff;padding:10px 8px 8px;display:flex;flex-direction:column;justify-content:center}
  .lw-b{transform:rotateY(180deg);background:linear-gradient(160deg,#1d6b43,#0c3a24);border:1px solid rgba(212,178,90,.55);padding:10px 16px 10px 10px;display:flex;align-items:stretch;gap:12px;color:#fff;text-align:left}
  .lw-bl{flex:none;align-self:center;width:62px;height:62px;display:flex;align-items:center;justify-content:center;background:#fff;border-radius:9px;padding:6px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}
  .lw-bl img{max-width:46px;max-height:46px;object-fit:contain}
  .lw-bc{flex:1;display:flex;flex-direction:column;gap:5px;min-width:0}
  .lw-bc>b{font:700 11px/1.15 "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#d4b25a;white-space:nowrap}
  .lw-pl{flex:1;display:grid;grid-template-rows:repeat(var(--r),auto);grid-auto-flow:column;align-content:center;column-gap:22px;row-gap:5px;white-space:nowrap}
  .lw-p{display:flex;flex-direction:column;gap:1px}
  .lw-pn{font:700 12.5px/1.2 "Source Sans 3",sans-serif}.lw-pn small{font-weight:600;font-size:11px;color:#a9cdb9}
  .lw-pn u{text-decoration:none;margin-left:6px;padding:1px 6px;border-radius:999px;background:#d4b25a;color:#0c3a24;font:700 9px/1.4 "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;vertical-align:1px}
  .lw-pp{font:600 10.5px/1.2 "Source Sans 3",sans-serif;color:#a9cdb9}.lw-pp em{font-style:normal;color:#fff}
  .lw-bc>i{font:700 9.5px "Source Sans 3",sans-serif;font-style:normal;letter-spacing:.12em;text-transform:uppercase;color:#a9cdb9;white-space:nowrap}
  .lw-t.tight .lw-b{flex-direction:column;gap:8px;padding:12px 14px}.lw-t.tight .lw-bl{align-self:flex-start;width:52px;height:52px}.lw-t.tight .lw-bl img{max-width:40px;max-height:40px}
  .lw-t.tight .lw-pl{grid-template-rows:none;grid-auto-flow:row;white-space:normal}
  .lw-r.oly .lw-f{box-shadow:0 0 0 2px #d4b25a,0 6px 16px rgba(0,0,0,.25)}
  .lw-im{display:flex;align-items:center;justify-content:center;height:62px}
  .lw-im img{max-height:62px;max-width:86px;object-fit:contain}
  .lw-nm{display:block;margin-top:6px;font:700 11.5px/1.2 "Source Sans 3",sans-serif;color:#3b4148;min-height:28px}
  .lw-c{position:absolute;top:-7px;right:-7px;z-index:2;min-width:26px;height:26px;padding:0 6px;border-radius:999px;background:#d4b25a;color:#0c3a24;font:700 13px/26px Oswald,sans-serif;pointer-events:none;box-shadow:0 2px 6px rgba(0,0,0,.3)}
  .lw-in:focus-visible{outline:3px solid #d4b25a;outline-offset:3px;border-radius:12px}
  .lw-t.flip .lw-c{opacity:0}.lw-c{transition:opacity .2s}
  .lw-t.flip{z-index:5}.lw-t.flip .lw-in{transform:rotateY(180deg)}
  @media (hover:hover){.lw-t:hover{transform:translateY(-4px);z-index:5}}
  @media (prefers-reduced-motion:reduce){.lw-in,.lw-t.flip .lw-in{transform:none!important;transition:none}.lw-b{transform:none;opacity:0;transition:opacity .2s}.lw-t.flip .lw-b{opacity:1}}
  .lw-n{margin:14px 0 0;font-size:12px;font-style:italic;color:#9fbfae}
  @media (prefers-reduced-motion:no-preference){
    .lw:not(.go) .lw-t{opacity:0}
    .lw.go .lw-t{animation:lwIn .5s cubic-bezier(.2,.8,.2,1.2) backwards;animation-delay:calc(var(--i)*28ms)}
  }
  @keyframes lwIn{from{opacity:0;transform:translateY(14px) scale(.92)}}
  @media (max-width:700px){.lw{padding:26px 14px 20px}.lw-r{grid-template-columns:1fr;gap:8px}.lw-h{display:flex;align-items:baseline;gap:10px}.lw-h small em{display:inline}.lw-h small em::before{content:" · "}
    .lw-t,.lw-in{height:132px}
    .lw-g{grid-template-columns:repeat(auto-fill,minmax(86px,1fr));gap:8px}.lw-im{height:50px}.lw-im img{max-height:50px;max-width:70px}.lw-st div{min-width:80px}.lw-st b{font-size:28px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* logo collage: reveal + flip cards */
(function(){const w=document.getElementById("hxLW");if(!w)return;
 if(!("IntersectionObserver" in window)){w.classList.add("go")}else{const o=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){w.classList.add("go");o.disconnect()}})},{threshold:.12});o.observe(w)}
 const fit=t=>{const b=t.querySelector(".lw-in"),k=t.querySelector(".lw-b"),g=t.parentNode.getBoundingClientRect(),r=t.getBoundingClientRect(),w0=t.offsetWidth,h0=t.offsetHeight;
   t.classList.remove("tight");k.style.cssText="inset:0 auto auto 0;width:max-content;height:auto";let W=k.offsetWidth+2;
   if(W>g.width){t.classList.add("tight");W=g.width}W=Math.max(w0,W);k.style.cssText="inset:0 auto auto 0;width:"+W+"px;height:auto";const H=Math.max(h0,k.offsetHeight);k.style.cssText="";
   let L=0;if(r.left+W>g.right)L=Math.max(g.left-r.left,g.right-r.left-W);b.style.width=W+"px";b.style.height=H+"px";b.style.left=L+"px"};
 const set=(t,on)=>{const b=t.querySelector(".lw-in");t.classList.toggle("flip",on);b.setAttribute("aria-pressed",on);if(on)fit(t);else{b.style.width="";b.style.height="";b.style.left=""}};
 const hov=matchMedia("(hover: hover)").matches;
 if(hov){w.addEventListener("pointerover",e=>{const t=e.target.closest(".lw-t");if(t&&e.pointerType==="mouse"&&!t.classList.contains("flip"))set(t,true)});
   w.addEventListener("pointerout",e=>{const t=e.target.closest(".lw-t");if(t&&e.pointerType==="mouse"&&!t.contains(e.relatedTarget)&&!t.dataset.pin)set(t,false)})}
 w.addEventListener("click",e=>{const b=e.target.closest(".lw-in");if(!b)return;const t=b.parentNode;
   if(hov&&e.pointerType==="mouse"){t.dataset.pin=t.dataset.pin?"":"1";if(!t.dataset.pin){}return}
   const on=!t.classList.contains("flip");w.querySelectorAll(".lw-t.flip").forEach(x=>{if(x!==t)set(x,false)});set(t,on)});
 addEventListener("resize",()=>w.querySelectorAll(".lw-t.flip").forEach(fit));
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
