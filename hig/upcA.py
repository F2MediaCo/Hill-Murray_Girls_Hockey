# Option A "Matchup tiles" for Coming up next (applied after igfeed.py)
P='v2.html'; s=open(P).read()
s=s.replace('<div class="tix" id="upcRow"></div>','<div class="ua-row" id="upcRow" role="list"></div>',1)
a=s.index('function renderUpcoming(list){'); b=s.index('\n}\n',a)+3
s=s[:a]+r'''function renderUpcoming(list){
  const row = $("#upcRow"), next = list.slice(1, 5);   // list[0] is featured in the header
  if (!next.length) { $("#upcoming").hidden = true; return; }
  $("#upcoming").hidden = false;
  const hm = window.BRAND.cg;
  const ab = t => ABBR[SCHED.T.indexOf(t.n)] || t.n.slice(0, 3).toUpperCase();
  const tm = d => fmt(d, {hour:"numeric", minute:"2-digit"}).replace(" AM", " a.m.").replace(" PM", " p.m.");
  row.innerHTML = next.map(g => {
    const away = g.home ? g.them.logo : hm, home = g.home ? hm : g.them.logo;
    const title = g.home ? `${ab(g.them)} vs. HM` : `HM @ ${ab(g.them)}`;
    const day = fmt(g.date, {weekday:"long", month:"long", day:"numeric"});
    const tile = (src, n) => `<span class="ua-t">${src ? `<img src="${src}" alt="" loading="lazy" decoding="async">` : `<b>${esc(n)}</b>`}</span>`;
    return `<div role="listitem"><button type="button" class="ua-c" data-open="${g.id}" aria-label="${esc((g.home ? "Home vs " : "Away at ") + oppName(g.them))}, ${esc(day)} at ${esc(tm(g.date))}, ${esc(rinkName(g.loc) || "rink to be announced")}">
      <span class="ua-ban" aria-hidden="true"><span class="ua-ha${g.home ? "" : " away"}">${g.home ? "Home" : "Away"}</span>${tile(away, g.home ? ab(g.them) : "HM")}${tile(home, g.home ? "HM" : ab(g.them))}</span>
      <span class="ua-ft"><span class="ua-h">${esc(title)}</span><span class="ua-d">${esc(day)}<i>${esc(tm(g.date))}</i></span><span class="ua-r">${esc(rinkName(g.loc) || "Rink TBA")}</span></span>
    </button></div>`;
  }).join("");
}
'''+s[b:]
css='''
  /* ---- Coming up next: Option A matchup tiles ---- */
  .upc2{background:#eef1ef;color:#111;padding:28px 0 40px}
  .upc2-hd h2{color:#111}
  .upc2-hd a{color:#1d6b43}
  .ua-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
  .ua-row>div{display:flex}
  .ua-c{display:flex;flex-direction:column;width:100%;height:100%;padding:0;border:0;border-radius:var(--r-sm);overflow:hidden;background:#fff;color:#111;text-align:left;font:inherit;cursor:pointer;box-shadow:0 1px 2px rgba(0,0,0,.06);transition:box-shadow var(--dur-fast) var(--ease-out),transform var(--dur-fast) var(--ease-out);--press:.98}
  @media (hover:hover){.ua-c:hover{box-shadow:0 10px 24px rgba(0,0,0,.12);transform:translateY(-2px)}.ua-c:hover .ua-t{transform:translateY(-3px)}}
  .ua-c:focus-visible{outline:3px solid #1d6b43;outline-offset:3px}
  .ua-ban{position:relative;display:flex;align-items:center;justify-content:center;gap:4.5%;aspect-ratio:16/9;background:#0c2a1b;
    background-image:repeating-linear-gradient(-28deg,transparent 0 14px,rgba(255,255,255,.045) 14px 16px,transparent 16px 30px,rgba(0,0,0,.18) 30px 33px),
    linear-gradient(-28deg,transparent 58%,rgba(79,208,138,.55) 58% 60%,transparent 60% 63%,rgba(79,208,138,.35) 63% 64.5%,transparent 64.5%),
    radial-gradient(120% 90% at 85% 10%,#1d5a3a 0,#0c2a1b 60%,#06150d 100%)}
  .ua-t{position:relative;flex:none;width:34%;aspect-ratio:1;background:#efe8d6;clip-path:polygon(0 0,82% 0,100% 18%,100% 100%,0 100%);transition:transform var(--dur-base) var(--ease-out)}
  .ua-t img{position:absolute;inset:14%;width:72%;height:72%;object-fit:contain}
  .ua-t b{position:absolute;inset:0;display:grid;place-items:center;font:700 var(--fs-title-3) Oswald,sans-serif;color:#0c2a1b}
  .ua-ha{position:absolute;top:10px;left:10px;font:800 var(--fs-caption)/1 "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:5px 8px;border-radius:var(--r-pill);background:#4fd08a;color:#06301b}
  .ua-ha.away{background:#fff;color:#111}
  .ua-ft{display:block;padding:16px 18px 18px;background:#f6f6f6;flex:1}
  .ua-h{display:block;font:700 var(--fs-headline)/1.1 Oswald,sans-serif;text-transform:uppercase;margin-bottom:10px}
  .ua-d{display:block;font:400 var(--fs-callout)/1.3 "Source Sans 3",sans-serif;color:#222;font-variant-numeric:tabular-nums}
  .ua-d i{font-style:normal;border-left:1px solid #111;margin-left:8px;padding-left:8px;white-space:nowrap}
  .ua-r{display:block;margin-top:6px;font:400 var(--fs-footnote)/1.3 "Source Sans 3",sans-serif;color:#5b6670}
  @media (max-width:1000px){.ua-row{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:700px){.ua-row{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:80%;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -16px;padding:0 16px 6px;scroll-padding:0 16px;scrollbar-width:none;overscroll-behavior-x:contain}
    .ua-row::-webkit-scrollbar{display:none}.ua-row>div{scroll-snap-align:start}}
  @media (prefers-reduced-motion:reduce){.ua-c,.ua-t{transition:none}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
open(P,'w').write(s); print('upcA ok')
