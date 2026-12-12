# Hero Next game card, option 4: faded team logos behind, team-colour gradient, big logos + records
import json
P='v2.html'; s=open(P).read()
G=json.load(open('raw/games.json'))
col={}
for g in G:
    for k in ('hdrA','hdrH'):
        h=json.loads(g[k]); 
        if h.get('color') and h.get('name'): col[h['name'].replace('​','')]='#'+h['color']
J=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
css='''
  /* ---- Hero Next game: option 4 (watermark logos + team colours) ---- */
  .hA-next.nx4{position:relative;overflow:hidden;isolation:isolate;
    background:linear-gradient(100deg,color-mix(in srgb,var(--ca) 78%,#000) 0%,rgba(18,20,19,.92) 50%,color-mix(in srgb,var(--cb) 72%,#000) 100%);border-color:rgba(255,255,255,.18)}
  .nx4 .nx4-wm{position:absolute;z-index:-1;width:270px;height:270px;object-fit:contain;opacity:.15;top:-34px;pointer-events:none;-webkit-mask-image:radial-gradient(closest-side,#000 55%,transparent 100%);mask-image:radial-gradient(closest-side,#000 55%,transparent 100%)}
  .nx4 .nx4-wm.a{left:-80px}.nx4 .nx4-wm.b{right:-80px}
  .nx4 .matchup{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;text-align:center;margin-top:10px}
  .nx4 .nx4-t{display:flex;flex-direction:column;align-items:center;gap:6px;color:#fff;min-width:0}
  .nx4 .nx4-t img,.nx4 .nx4-t .ini{width:108px;height:108px;object-fit:contain;filter:drop-shadow(0 6px 14px rgba(0,0,0,.5))}
  .nx4 .nx4-t .ini{display:grid;place-items:center;border-radius:50%;background:#fff;color:#111;font:700 var(--fs-title-2) Oswald,sans-serif}
  .nx4 .nx4-t b{font:700 var(--fs-callout)/1.15 "Source Sans 3",sans-serif}
  .nx4 .nx4-t small{font:400 var(--fs-footnote) "Source Sans 3",sans-serif;opacity:.85;font-variant-numeric:tabular-nums}
  .nx4 .vs{font:700 var(--fs-title-1) Oswald,sans-serif;color:#fff;opacity:.8}
  .nx4 .when{text-align:center}
  .nx4 .countdown div{background:rgba(0,0,0,.32)}
  .nx4 .countdown small{color:#d7eadf}
  .nx4 .actions{justify-content:center;flex-wrap:wrap}
  @media (max-width:700px){.nx4 .nx4-t img,.nx4 .nx4-t .ini{width:88px;height:88px}.nx4 .nx4-wm{width:210px;height:210px}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js=r'''
/* ===== Hero Next game card: team colours + big logos (option 4). Colours are each team's Strib Varsity colour. ===== */
const TEAM_COLOR = ''' + J(col) + r''';
function decorateHeroNext(){
  const card = document.querySelector(".hA-next"), body = document.getElementById("nextBody");
  const nx = GAMES.filter(g => !g.done && g.date > new Date() && g.ours !== false).sort((a, b) => a.date - b.date)[0];
  if (!card || !body || !nx) return;
  const done = GAMES.filter(g => g.done && g.ours !== false);
  const hmRec = `${done.filter(g => g.res === "W").length}-${done.filter(g => g.res === "L").length}-${done.filter(g => g.res === "T").length}`;
  const O = (typeof OPP !== "undefined" && OPP[nx.them.n]) || {gk: []};
  const opRec = (typeof OPP_REC === "object" && (OPP_REC[nx.them.n] || OPP_REC[oppName(nx.them)])) || (O.gk.length ? `${O.gk.reduce((a, x) => a + x[4], 0)}-${O.gk.reduce((a, x) => a + x[5], 0)}-${O.gk.reduce((a, x) => a + x[6], 0)}` : "");
  const side = (t, isUs) => ({logo: isUs ? TEAM_LOGO() : t.logo, name: isUs ? "Hill-Murray" : oppName(t), rec: isUs ? hmRec : opRec,
    col: isUs ? (TEAM_COLOR["Hill-Murray"] || "#006633") : (TEAM_COLOR[t.n] || "#55595c"), ab: isUs ? "HM" : (ABBR[SCHED.T.indexOf(t.n)] || "")});
  const away = nx.home ? side(nx.them, false) : side(null, true), home = nx.home ? side(null, true) : side(nx.them, false);
  card.classList.add("nx4"); card.style.setProperty("--ca", away.col); card.style.setProperty("--cb", home.col);
  card.querySelectorAll(".nx4-wm").forEach(e => e.remove());
  [["a", away], ["b", home]].forEach(([k, t]) => { if (!t.logo) return; const im = document.createElement("img"); im.className = "nx4-wm " + k; im.src = t.logo; im.alt = ""; im.setAttribute("aria-hidden", "true"); card.prepend(im); });
  const team = t => `<div class="nx4-t">${t.logo ? `<img src="${t.logo}" alt="">` : `<span class="ini">${esc(t.ab)}</span>`}<b>${esc(t.name)}</b>${t.rec ? `<small>${t.rec}</small>` : ""}</div>`;
  const m = body.querySelector(".matchup");
  if (m) m.outerHTML = `<div class="matchup" aria-label="${esc(away.name)} at ${esc(home.name)}">${team(away)}<div class="vs">@</div>${team(home)}</div>`;
}
decorateHeroNext();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('hero4 ok', len(col))
