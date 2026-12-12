# The Pioneers: "2026-27 Leaders" row (points, goals, assists, save %) above the roster cards
P='v2.html'; s=open(P).read()
a='''        <div class="lu-grid" id="luGrid"></div>'''
assert a in s
s=s.replace(a,'''        <section class="ldr" aria-labelledby="ldrH"><a class="ldr-h" id="ldrH" href="#stats">2026–27 Leaders<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a>
          <div class="ldr-row" id="ldrRow"></div></section>
'''+a,1)
css='''
  /* roster leaders */
  .ldr{margin:6px 0 26px;padding:0 0 24px;border-bottom:1px solid rgba(255,255,255,.12)}
  .ldr-h{display:inline-flex;align-items:center;gap:6px;min-height:44px;color:#fff;text-decoration:none;font:700 var(--fs-title-3) "Source Sans 3",sans-serif}
  .ldr-h svg{transition:transform var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.ldr-h:hover svg{transform:translateX(3px)}}
  .ldr-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:10px}
  .ldr-c{display:flex;flex-direction:column;align-items:center;text-align:center;gap:0;padding:12px 8px 14px;border:0;border-radius:16px;background:transparent;color:#fff;font:inherit;cursor:pointer;transition:background var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.ldr-c:hover{background:rgba(255,255,255,.06)}.ldr-c:hover .ldr-ph{transform:scale(1.04)}}
  .ldr-c:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
  .ldr-v{font:800 clamp(34px,4.2vw,52px)/1 "Source Sans 3",sans-serif;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
  .ldr-l{margin-top:4px;font:600 var(--fs-footnote) "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#a9d3bd}
  .ldr-ph{width:clamp(84px,10vw,132px);aspect-ratio:1;margin:18px 0 12px;border-radius:50%;overflow:hidden;background:#e9eeeb;border:3px solid rgba(255,255,255,.85);box-shadow:0 8px 22px rgba(0,0,0,.28);display:grid;place-items:center;transition:transform var(--dur-base) var(--ease-out)}
  .ldr-ph img{width:100%;height:100%;object-fit:cover;object-position:50% 20%}
  .ldr-ph span{font:800 clamp(26px,3vw,38px) "Source Sans 3",sans-serif;color:#1d6b43}
  .ldr-n{font:700 var(--fs-headline) "Source Sans 3",sans-serif;line-height:1.2}
  .ldr-m{font-size:var(--fs-subhead);color:#a9d3bd}
  @media (max-width:760px){.ldr-row{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:6px}}
  @media (prefers-reduced-motion:reduce){.ldr-ph,.ldr-h svg{transition:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* ===== Roster leaders ===== */
const LDR_NOPHOTO = new Set();
function renderLeaders(){
  const row = document.getElementById("ldrRow"); if (!row || !PLAYERS.length) return;
  const sk = PLAYERS.filter(p => p[4] > 0);
  const top = (k, tb) => sk.slice().sort((a, b) => b[k] - a[k] || b[tb] - a[tb] || a[0] - b[0])[0];
  const gk = GOALIES.filter(g => g[4] !== "0:00" && g[3] >= 2).sort((a, b) => parseFloat(b[12]) - parseFloat(a[12]))[0];
  const L = [[top(7, 5), "Points", p => p[7]], [top(5, 7), "Goals", p => p[5]], [top(6, 7), "Assists", p => p[6]]].map(([p, l, f]) => ({n: p[0], name: p[1], pos: p[2], v: f(p), l}));
  if (gk) L.push({n: gk[0], name: gk[1], pos: "G", v: gk[12], l: "Save %"});
  const POSN = {F: "F", D: "D", G: "G"};
  row.innerHTML = L.map(x => {
    const ph = PHOTOS.head[x.n] && !LDR_NOPHOTO.has(x.n) ? `<img src="${PHOTOS.head[x.n]}" alt="">` : `<span aria-hidden="true">${esc(initials(x.name))}</span>`;
    return `<button type="button" class="ldr-c lu-card-lite" data-player="${x.n}" aria-label="${esc(x.l)} leader: #${x.n} ${esc(x.name)}, ${x.v}">
      <span class="ldr-v">${x.v}</span><span class="ldr-l">${x.l}</span>
      <span class="ldr-ph">${ph}</span><span class="ldr-n">${esc(x.name)}</span><span class="ldr-m">#${x.n} · ${POSN[x.pos] || x.pos}</span></button>`; }).join("");
}
document.addEventListener("click", e => { const c = e.target.closest(".ldr-c[data-player]"); if (c) openPlayer(c.dataset.player); });
setTimeout(renderLeaders, 0);
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('leaders ok')
