# Motion for the top half (hero, Next game card, ticker area, Coming up next). Everything is off under prefers-reduced-motion.
import json
P='v2.html'; s=open(P).read()
HERO=json.load(open('photos/hero.json'))
a='<section class="hA" id="overview">'; assert a in s
s=s.replace(a,a+'\n  <div class="hA-bg" aria-hidden="true"></div><div class="hA-bg b" aria-hidden="true"></div>',1)
css='''
  /* ---- Motion: top half ---- */
  .hA{background:var(--green-10)}
  .hA-bg{position:absolute;inset:0;z-index:0;background:var(--phlast) 70% 38%/cover no-repeat;transform-origin:70% 40%;transition:opacity 1.8s ease}
  .hA-bg.b{opacity:0}
  .hA::before{z-index:1}
  .hA-in,.hA-strip{position:relative;z-index:2}
  .nx4-live{display:inline-flex;align-items:center;gap:6px}
  .nx4-live i{width:8px;height:8px;border-radius:50%;background:#4fd08a}
  @media (prefers-reduced-motion:no-preference){
    .hA-bg{animation:hmKen 32s ease-in-out infinite alternate}
    .hA-bg.b{animation-delay:-11s}
    @keyframes hmKen{from{transform:scale(1.04) translate3d(0,0,0)}to{transform:scale(1.14) translate3d(-2%,1.5%,0)}}
    /* intro: content rises in, staggered */
    .hA-k,.hA-name,.hA-tags,.hA-rec,.hA-left .prog{animation:hmUp .7s cubic-bezier(.2,.8,.2,1) both}
    .hA-name{animation-delay:.08s}.hA-tags{animation-delay:.22s}.hA-rec{animation-delay:.32s}.hA-left .prog{animation-delay:.42s}
    @keyframes hmUp{from{opacity:0;transform:translateY(18px)}}
    .hA-name span{display:inline-block;background:linear-gradient(100deg,var(--gold) 40%,#eafff2 50%,var(--gold) 60%) 200% 0/250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:hmShine 2.4s .9s ease-out both}
    @keyframes hmShine{from{background-position:200% 0}to{background-position:-50% 0}}
    #form .chip{animation:hmPop .45s cubic-bezier(.3,1.6,.5,1) both}
    #form .chip:nth-child(2){animation-delay:.55s}#form .chip:nth-child(3){animation-delay:.62s}#form .chip:nth-child(4){animation-delay:.69s}#form .chip:nth-child(5){animation-delay:.76s}#form .chip:nth-child(6){animation-delay:.83s}
    @keyframes hmPop{from{opacity:0;transform:scale(.4)}}
    #progFill{transition:width 1.4s cubic-bezier(.2,.8,.2,1) .5s}
    /* Next game card */
    .hA-next{animation:hmIn .8s cubic-bezier(.2,.8,.2,1) .15s both}
    @keyframes hmIn{from{opacity:0;transform:translateX(40px)}}
    .nx4::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:linear-gradient(105deg,transparent 42%,rgba(255,255,255,.09) 50%,transparent 58%) 0 0/300% 100% no-repeat;animation:hmSheen 8s ease-in-out 1.6s infinite}
    @keyframes hmSheen{0%{background-position:100% 0}45%,100%{background-position:0 0}}
    .nx4 .nx4-wm.a{animation:hmDriftA 14s ease-in-out infinite alternate}
    .nx4 .nx4-wm.b{animation:hmDriftB 16s ease-in-out infinite alternate}
    @keyframes hmDriftA{to{transform:translate(18px,14px) rotate(-6deg)}}
    @keyframes hmDriftB{to{transform:translate(-18px,12px) rotate(6deg)}}
    .nx4 .nx4-t:first-child img,.nx4 .nx4-t:first-child .ini{animation:hmL .7s cubic-bezier(.2,.8,.2,1) .45s both}
    .nx4 .nx4-t:last-child img,.nx4 .nx4-t:last-child .ini{animation:hmR .7s cubic-bezier(.2,.8,.2,1) .45s both}
    @keyframes hmL{from{opacity:0;transform:translateX(-36px) scale(.85)}}
    @keyframes hmR{from{opacity:0;transform:translateX(36px) scale(.85)}}
    .nx4 .vs{animation:hmPop .5s cubic-bezier(.3,1.6,.5,1) .85s both}
    .hA-next .countdown b.tick{animation:hmTick .5s cubic-bezier(.2,.8,.2,1)}
    @keyframes hmTick{0%{transform:translateY(-40%);opacity:0}100%{transform:none;opacity:1}}
    .nx4-live i{animation:hmPulse 1.6s ease-out infinite}
    @keyframes hmPulse{0%{box-shadow:0 0 0 0 rgba(79,208,138,.7)}100%{box-shadow:0 0 0 9px rgba(79,208,138,0)}}
    /* Coming up next: cards rise in when they scroll into view; banner stripes drift */
    .ua-row.mo>div{opacity:0;transform:translateY(22px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.8,.2,1)}
    .ua-row.mo.on>div{opacity:1;transform:none}
    .ua-row.mo.on>div:nth-child(2){transition-delay:.08s}.ua-row.mo.on>div:nth-child(3){transition-delay:.16s}.ua-row.mo.on>div:nth-child(4){transition-delay:.24s}
    .ua-ban{background-size:200% 200%,200% 200%,auto,auto;animation:hmStreak 18s linear infinite alternate}
    @keyframes hmStreak{from{background-position:0 0,0 0,0 0,0 0}to{background-position:60px 0,40% 0,0 0,0 0}}
  }
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js=r'''
/* ===== Hero background: random photo from the team's Lightroom album on each visit, then a slow crossfade to another every 18s ===== */
const HERO_PH = '''+json.dumps(HERO,separators=(',',':'))+r''';
(function heroPhotos(){
  const L = [...document.querySelectorAll('.hA-bg')]; if (L.length < 2 || !HERO_PH.length) return;
  const set = (el, i) => { el.style.backgroundImage = `url("${HERO_PH[i][0]}")`; el.style.backgroundPosition = HERO_PH[i][1]; el.style.transformOrigin = HERO_PH[i][1]; };
  let cur = Math.floor(Math.random() * HERO_PH.length), front = 0; set(L[0], cur);
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  setInterval(() => { if (document.hidden) return; let n; do { n = Math.floor(Math.random() * HERO_PH.length); } while (n === cur && HERO_PH.length > 1); cur = n;
    const back = L[1 - front]; set(back, n); requestAnimationFrame(() => { back.style.opacity = 1; L[front].style.opacity = 0; front = 1 - front; }); }, 18000);
})();
/* ===== Motion helpers: countdown ticks, "today" pulse, Coming up cards reveal ===== */
(function motion(){
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const cd = document.querySelector(".hA-next .countdown");
  if (cd) { let last = [...cd.querySelectorAll("b")].map(b => b.textContent);
    new MutationObserver(() => { const now = [...cd.querySelectorAll("b")];
      now.forEach((b, i) => { if (b.textContent !== last[i]) { b.classList.remove("tick"); void b.offsetWidth; b.classList.add("tick"); } }); last = now.map(b => b.textContent);
    }).observe(cd, {childList: true, subtree: true, characterData: true}); }
  const nx = GAMES.filter(g => !g.done && g.date > new Date() && g.ours !== false).sort((a, b) => a.date - b.date)[0], t = document.getElementById("nextType");
  if (nx && t && nx.date - new Date() < 864e5) t.innerHTML = `<span class="nx4-live"><i></i>Today · ${nx.home ? "Home" : "Away"}</span>`;
  const row = document.getElementById("upcRow");
  if (row && "IntersectionObserver" in window) { row.classList.add("mo");
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { row.classList.add("on"); io.disconnect(); } }), {threshold: .15}); io.observe(row); }
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('motion ok')
