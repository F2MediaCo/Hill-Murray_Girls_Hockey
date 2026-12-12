# Player pop-up (desktop) -> "Poster" layout (option 2): giant italic last name across the player, number scroller,
# moving Pioneers crest in the background, animated stat rings on the right.
P='v2.html'; s=open(P).read()
def rep(a,b):
    global s
    assert a in s, a[:80]; s=s.replace(a,b,1)
# 1) stage: moving crest + player
rep('''<div class="pcd-stage" aria-hidden="true"><div class="pcd-circle"></div><div class="pcd-bignum">${n}</div>''',
    '''<div class="pcd-stage pst" aria-hidden="true"><div class="pst-crest"></div><div class="pcd-bignum">${n}</div>''')
# 2) poster title + number scroller + giant last name (spans left column and stage)
rep('''    <div class="pcd-body">
      <section>''','''    <div class="pcd-body pst-body">
      <div class="pst-head"><div class="pst-t">Hill-Murray <b>Roster</b></div><i class="pst-rule"></i></div>
      <div class="pst-name" aria-hidden="true" style="--L:${Math.max(6, splitName(x.name)[1].length)}">
        ${(() => { const nums = PEOPLE().map(o => o.n).sort((a, b) => a - b), k = nums.indexOf(n), at = d => nums[(k + d + nums.length) % nums.length];
          const btn = (d, c) => `<button type="button" class="${c}" data-pnav="${at(d)}" tabindex="-1" title="#${at(d)}">${at(d)}</button>`;
          return `<div class="pst-scroll">${btn(-2, "f2")}${btn(-1, "f1")}<div class="cur"><b>${n}</b><span class="fn">${esc(fn)}</span></div></div>
        <div class="pst-lastw"><div class="pst-nexts">${btn(1, "f1")}${btn(2, "f2")}</div><div class="pst-last">${esc(ln)}</div></div>
        <div class="pst-pos">${esc(POS_LONG[x.pos] || x.pos)}</div>`; })()}</div>
      <section>''')
# 3) rings at top of the right column
rep('''      <aside class="pcd-side">''','''      <div class="pst-rcol">${pstRings(x)}</div><aside class="pcd-side pst-panels">''')
# helper
rep('function openPlayer(n){','''function pstRing(v, mx, label, col, d){ const r = 46, C = 2 * Math.PI * r, f = C * Math.max(0, Math.min(1, mx ? v / mx : 0));
  return `<div class="pst-ring" style="--d:${d}s"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="${r}" class="bg"/><circle cx="60" cy="60" r="${r}" class="fg" style="--c:${col};--f:${f.toFixed(1)};--C:${C.toFixed(1)}"/></svg><b>${v}</b><small>${label}</small></div>`; }
function pstRank(arr, v){ return 1 + arr.filter(a => a > v).length; }
function pstRings(x){
  const ord = k => ["", "1st", "2nd", "3rd"][k] || k + "th", rk = (arr, v) => { const r = pstRank(arr, v); return r <= 5 ? " · " + ord(r) : ""; };
  if (x.p) { const P = PLAYERS, pts = P.map(p => p[7]), a = P.map(p => p[6]), g = P.map(p => p[5]);
    return `<div class="pst-rings">${pstRing(x.p[7], Math.max(...pts), "Points" + rk(pts, x.p[7]), "#54c686", .35)}${pstRing(x.p[6], Math.max(...a), "Assists" + rk(a, x.p[6]), "#ffffff", .5)}${pstRing(x.p[5], Math.max(...g), "Goals" + rk(g, x.p[5]), "#54c686", .65)}</div>`; }
  const sv = parseFloat(x.g[12]) || 0;
  return `<div class="pst-rings">${pstRing(x.g[12], 1, "Save %", "#54c686", .35)}${pstRing(x.g[5], Math.max(...GOALIES.map(q => q[5])), "Wins", "#ffffff", .5)}${pstRing(x.g[13], Math.max(1, ...GOALIES.map(q => q[13])), "Shutouts", "#54c686", .65)}</div>`;
}
function openPlayer(n){''')
crest='window.BRAND && BRAND.cg'
css='''
  /* ===== player pop-up: poster layout ===== */
  .pcd{position:relative;overflow:hidden}
  .pst-body{position:relative;grid-template-columns:minmax(0,1fr) 420px 300px;padding-top:24px}
  .pst-body::before{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(70% 60% at 55% 35%,rgba(84,198,134,.14),transparent 70%)}
  .pst-head{grid-column:1;grid-row:1;position:relative;z-index:5;margin-bottom:-6px}
  .pst-k{font:italic 300 22px "Source Sans 3",sans-serif;color:#cfe0d6}
  .pst-t{font:700 38px/1.1 Oswald,sans-serif;text-transform:uppercase;letter-spacing:.02em}.pst-t b{color:#7fe0a8}
  .pst-rule{display:block;height:4px;width:260px;margin-top:6px;background:linear-gradient(90deg,#1d6b43 33%,#fff 33% 66%,#54c686 66%);transform-origin:0 50%}
  .pst-body>section{grid-column:1;grid-row:2;padding-top:320px;position:relative;z-index:2}
  .pst-body .pcd-kick{display:none}
  .pst-body .pcd-badges,.pst-body .pcd-name{display:none}
  .pst-body .pcd-stage{grid-column:2;grid-row:1/3;height:600px;margin-top:-10px}
  .pst-rcol{grid-column:3;grid-row:1/3}
  .pst-body .pst-panels{grid-column:1/-1;grid-row:3;display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;align-items:start;margin-top:14px;position:relative;z-index:3}
  .pst-body .pst-panels>*{margin:0;max-height:330px;overflow:auto}
  .pst .pcd-bignum{top:30px;color:rgba(255,255,255,.05);font-size:320px;transform:translateX(190px)}
  .pst-crest{position:absolute;left:50%;top:44%;width:520px;height:520px;margin:-260px 0 0 -260px;background:var(--crest) center/contain no-repeat;opacity:.16;filter:grayscale(.3) brightness(1.3)}
  .pst .pcd-cut{height:580px;bottom:0;-webkit-mask-image:linear-gradient(180deg,#000 82%,transparent);mask-image:linear-gradient(180deg,#000 82%,transparent)}
  .pst-name{position:absolute;left:30px;top:120px;z-index:4;pointer-events:none;--nx:64px;--L2:min(150px, calc(1440px / var(--L)))}
  .pst-scroll,.pst-nexts{display:flex;flex-direction:column;font:700 32px/1.05 Oswald,sans-serif;pointer-events:auto}
  .pst-scroll button,.pst-nexts button{all:unset;cursor:pointer;color:rgba(255,255,255,.28);width:max-content;transition:color .2s,transform .2s}
  .pst-scroll .f2,.pst-nexts .f2{color:rgba(255,255,255,.12);font-size:26px}
  .pst-scroll .cur{position:relative;display:flex;align-items:baseline;gap:0;margin-top:2px}.pst-scroll .cur b{flex:none;width:var(--nx,56px);font-size:54px;line-height:1;color:#fff;letter-spacing:-.02em}
  .pst-scroll .cur .fn{padding-left:calc(var(--L2,150px) * .14)}
  .pst-scroll .cur .fn{font:400 34px "Source Sans 3",sans-serif;letter-spacing:.06em;color:#fff}
  .pst-scroll .ar{position:absolute;left:8px;font-size:12px;color:rgba(255,255,255,.55)}.pst-scroll .ar.up{top:-10px}.pst-scroll .ar.dn{bottom:-12px}
  .pst-lastw{position:relative;margin-top:-6px}
  .pst-nexts{position:absolute;left:0;top:14px}
  .pst-last{font:700 var(--L2)/.85 Oswald,sans-serif;text-transform:uppercase;font-style:italic;letter-spacing:-.02em;white-space:nowrap;margin-left:var(--nx,56px);color:#fff;text-shadow:0 10px 30px rgba(0,0,0,.45)}
  .pst-pos{margin:10px 0 0 var(--nx,56px);font:700 22px/1 Oswald,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#7fe0a8}
  .pst-rings{display:flex;flex-direction:column;align-items:center;gap:14px;padding:10px 0 6px}
  .pst-ring{position:relative;width:118px;text-align:center}
  .pst-ring svg{width:118px;height:118px;transform:rotate(-90deg)}
  .pst-ring circle{fill:none;stroke-width:13}.pst-ring .bg{stroke:rgba(255,255,255,.1)}
  .pst-ring .fg{stroke:var(--c);stroke-linecap:round;stroke-dasharray:var(--f) var(--C)}
  .pst-ring b{position:absolute;left:0;right:0;top:34px;font:700 34px Oswald,sans-serif}
  .pst-ring small{display:block;margin-top:4px;font:700 11.5px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#a9d3bd}
  @media (prefers-reduced-motion:no-preference){
    .pst-crest{animation:pstFloat 18s ease-in-out infinite}
    .pst-body.in .pcd-cut{animation:pstUp .8s cubic-bezier(.2,1,.3,1) both}
    .pst-body.in .pst-last{animation:pstSlide .7s .15s cubic-bezier(.2,1,.3,1) both}
    .pst-body.in .pst-scroll{animation:pstFade .6s .05s both}
    .pst-body.in .pst-pos{animation:pstFade .5s .5s both}
    .pst-body.in .pst-rule{animation:pstRule .7s .1s cubic-bezier(.2,1,.3,1) both}
    .pst-body.in .pcd-bignum{animation:pstFade 1s both}
    .pst-body.in .pst-ring .fg{animation:pstRing 1.2s var(--d) cubic-bezier(.2,.8,.2,1) both}
    .pst-body.in .pst-ring{animation:pstPop .5s var(--d) both}
  }
  @keyframes pstFloat{0%{transform:translate(0,0) rotate(-4deg) scale(1)}25%{transform:translate(-18px,10px) rotate(2deg) scale(1.04)}50%{transform:translate(8px,-14px) rotate(5deg) scale(1.02)}75%{transform:translate(16px,8px) rotate(-1deg) scale(1.05)}100%{transform:translate(0,0) rotate(-4deg) scale(1)}}
  @keyframes pstUp{from{opacity:0;transform:translateY(60px) scale(.96)}}
  @keyframes pstSlide{from{opacity:0;transform:translateX(-80px) skewX(-8deg)}}
  @keyframes pstFade{from{opacity:0}}
  @keyframes pstRule{from{transform:scaleX(0)}}
  @keyframes pstRing{from{stroke-dasharray:0 var(--C)}}
  @keyframes pstPop{from{opacity:0;transform:scale(.85)}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
# set crest var + replay entrance animation on every open/next/prev
js='''
/* poster pop-up: crest + entrance animation on each open */
(function(){const ov=document.getElementById("pcOv");if(!ov)return;
 try{document.documentElement.style.setProperty("--crest",`url("${BRAND.cg}")`)}catch(e){}
 const kick=()=>{const b=ov.querySelector(".pst-body");if(!b)return;b.classList.remove("in");void b.offsetWidth;b.classList.add("in")};
 new MutationObserver(kick).observe(ov,{childList:true,subtree:true,attributes:true,attributeFilter:["hidden"]});
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
# Roster order: Forwards, then Defense, then Goalies; jersey number order within each
s=open(P).read()
a='.sort((a, b) => (a.g ? 1 : 0) - (b.g ? 1 : 0) || (b.p ? b.p[7] : 0) - (a.p ? a.p[7] : 0) || (b.p ? b.p[5] : 0) - (a.p ? a.p[5] : 0) || a.n - b.n);'
assert a in s
s=s.replace(a,'.sort((a, b) => ({F:0, D:1, G:2}[a.pos] ?? 3) - ({F:0, D:1, G:2}[b.pos] ?? 3) || a.n - b.n);',1)
open(P,'w').write(s)
# Compact panels: career newest-first (current season from live Strib totals), last 5 games newest-first, capped height
s=open(P).read()
a='<div class="pcd-cardx"><h3>Game log</h3>${log.map(({g, line})'
assert a in s
s=s.replace(a,'<div class="pcd-cardx"><h3>Last 5 games</h3>${log.slice(-5).reverse().map(({g, line})',1)
a='  const rows = b.car.map(r =>'
assert a in s
s=s.replace(a,'''  const live = (() => { const p = PLAYERS.find(q => q[0] === +n), k = GOALIES.find(q => q[0] === +n);
    if (b.gk && k) return ["2026-27", "Hill-Murray", k[3], k[11], k[12], k[13], `${k[5]}-${k[6]}-${k[7]}`];
    if (!b.gk && p) return ["2026-27", "Hill-Murray", p[4], p[5], p[6], p[7], p[12]]; return null; })();
  const car = b.car.map(r => r[0] === "2026-27" && live ? live : r).slice().reverse().slice(0, 4);
  const rows = car.map(r =>''',1)
css='''
  /* pop-up panels: no taller than the college commitment card */
  .pst-body .pst-panels{align-items:stretch}
  .pst-body .pst-panels>*{max-height:320px!important;overflow:hidden!important}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
# Profile badges under the position (college commitment + USA U18); lower bar = Career / Last 5 / Standings for everyone
s=open(P).read()
USA=open('logos/usa/usa.uri').read()
a='<div class="pst-pos">${esc(POS_LONG[x.pos] || x.pos)}</div>'
assert a in s
s=s.replace(a,a+'${pstBadges(n)}',1)
s=s.replace('function pstRank(arr, v){','''const PST_USA = "'''+USA+'''";
function pstBadges(n){
  const out = [], com = COMMITS[n], car = (EPD.bio[n] || {}).car || [];
  if (com) out.push(`<span class="pb com" style="--cc:${com[2]}"><span class="pl"><img src="${COL_LOGO[com[1]]}" alt=""></span><span><small>Committed</small><b>${esc(com[0])}</b></span></span>`);
  const u18 = car.filter(r => /USA U18/.test(r[1]));
  if (u18.length) out.push(`<span class="pb usa"><span class="pl"><img src="${PST_USA}" alt=""></span><span><small>Team USA · U18 Worlds</small><b>${u18.map(r => { const y = "20" + r[0].slice(-2), m = {"2023": "bronze", "2024": "gold", "2025": "silver", "2026": "gold"}[y]; return m ? `<i class="md ${m}"></i>${m[0].toUpperCase() + m.slice(1)} ${y}` : y; }).join(", ")}</b></span></span>`);
  return out.length ? `<div class="pst-badges">${out.join("")}</div>` : "";
}
function pstRank(arr, v){''',1)
css='''
  /* profile badges + uniform lower bar */
  .pb .md{display:inline-block;width:10px;height:10px;border-radius:50%;margin:0 5px 0 0;vertical-align:0}.md.gold{background:radial-gradient(circle at 35% 30%,#fff3c4,#d4a72c)}.md.silver{background:radial-gradient(circle at 35% 30%,#fff,#a9b4bb)}.md.bronze{background:radial-gradient(circle at 35% 30%,#ffd7b0,#b06a34)}
  .pst-badges{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 0 var(--nx,56px);pointer-events:auto}
  .pb{display:inline-flex;align-items:center;gap:10px;padding:6px 14px 6px 6px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(4px)}
  .pb .pl{width:40px;height:40px;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none;box-shadow:0 0 0 2px var(--cc,#fff)}
  .pb .pl img{max-width:30px;max-height:28px;object-fit:contain}
  .pb.usa .pl{box-shadow:0 0 0 2px #bf311a}.pb.usa .pl img{max-width:34px}
  .pb small{display:block;font:700 10.5px "Source Sans 3",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#a9d3bd}
  .pb b{display:block;font:700 14px "Source Sans 3",sans-serif;color:#fff;white-space:nowrap}
  .pst-panels .pcd-colx{display:none!important}
  .pst-body .pst-panels{grid-template-columns:repeat(3,minmax(0,1fr))!important}
  .pst-body>section{padding-top:var(--secTop,345px)!important}
  .pst-body:has(.pst-badges)>section{--secTop:405px}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
# Other players bar -> mini roster cards (option 1): next 6 players in roster order
s=open(P).read()
a='const mates = [...new Set([1, 2, 3, 4].map('
assert a in s; s=s.replace(a,'const mates = [...new Set([1, 2, 3, 4, 5, 6].map(',1)
a='<div class="pcd-mates">${mates.map(m => `<button type="button" class="pc-mate" data-pnav="${m.n}">${PHOTOS.head[m.n] ? `<img src="${PHOTOS.head[m.n]}" alt="">` : `<span class="ini">${esc(initials(m.name))}</span>`}<span><b>${esc(m.name)} · #${m.n}</b><small>${esc(cardStat(m))}${CAPT[m.n] ? " · " + CAPT_LONG[CAPT[m.n]] : ""}${COMMITS[m.n] ? " · " + esc(COMMITS[m.n][0]) : ""}</small></span></button>`).join("")}</div>'
assert a in s, 'mates tpl'
s=s.replace(a,'''<div class="pcd-mates mm"><div class="mm-h"><b>More Pioneers</b><span>${PEOPLE().length} players</span></div>${mates.map(m => { const [mf, ml] = splitName(m.name);
      return `<button type="button" class="mm-c" data-pnav="${m.n}" aria-label="#${m.n} ${esc(m.name)}"><span class="mm-n" aria-hidden="true">${m.n}</span>${PHOTOS.cut[m.n] ? `<img src="${PHOTOS.cut[m.n]}" alt="">` : `<span class="mm-i">${esc(initials(m.name))}</span>`}<span class="mm-b"><small>${esc(mf)}</small><b>${esc(ml)}</b><small>${m.pos} · ${esc(cardStat(m))}</small></span></button>`; }).join("")}</div>''',1)
css='''
  /* other players: mini roster cards */
  .pcd-mates.mm{display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:12px;padding:14px 30px 26px}
  .mm-h{grid-column:1/-1;display:flex;justify-content:space-between;align-items:baseline}.mm-h b{font:700 15px "Source Sans 3",sans-serif}.mm-h span{font-size:13px;color:#a9d3bd}
  .mm-c{all:unset;position:relative;height:200px;border-radius:14px;overflow:hidden;cursor:pointer;background:linear-gradient(160deg,#1d6b43,#0c3a24);transition:transform .25s}
  .mm-c:hover{transform:translateY(-4px)}.mm-c:focus-visible{outline:3px solid #7fe0a8;outline-offset:2px}
  .mm-n{position:absolute;right:8px;top:-6px;font:700 80px/1 Oswald,sans-serif;color:rgba(255,255,255,.1)}
  .mm-c img{position:absolute;left:50%;top:8px;width:92%;transform:translateX(-50%);transition:transform .35s}
  .mm-c:hover img{transform:translateX(-50%) scale(1.04)}
  .mm-i{position:absolute;left:0;right:0;top:50px;text-align:center;font:700 40px Oswald,sans-serif;color:rgba(255,255,255,.4)}
  .mm-b{position:absolute;left:0;right:0;bottom:0;padding:28px 10px 9px;background:linear-gradient(transparent,#06150d 60%)}
  .mm-b small{display:block;font-size:12px;color:#a9d3bd}.mm-b b{display:block;font:700 17px/1 Oswald,sans-serif;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  @media (max-width:900px){.pcd-mates.mm{grid-template-columns:repeat(3,minmax(0,1fr))!important}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
