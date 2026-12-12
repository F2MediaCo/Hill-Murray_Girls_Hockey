# The Pioneers + Team stats: stat band on top, Roster | Offense | Defense | Goaltending | Players tabs; Special teams removed
P='v2.html'; s=open(P).read()
a='''      <div class="lu">
        <div class="lu-hd">'''
assert a in s
s=s.replace(a,'''      <div class="lu">
        <div class="tp-band" id="tpBand" aria-label="Team stats"></div>
        <div class="lu-hd">''',1)
a='''        <section class="ldr" aria-labelledby="ldrH">'''
assert a in s
s=s.replace(a,'''        <div class="tp-tabs" id="tpTabs" role="tablist" aria-label="Roster and team stats">
          <button type="button" role="tab" data-tp="roster" class="on" aria-selected="true">Roster</button><button type="button" role="tab" data-tp="off" aria-selected="false">Offense</button><button type="button" role="tab" data-tp="def" aria-selected="false">Defense</button><button type="button" role="tab" data-tp="gk" aria-selected="false">Goaltending</button><button type="button" role="tab" data-tp="pl" aria-selected="false">Players</button><button type="button" role="tab" data-tp="st" aria-selected="false">PP / PK</button><button type="button" role="tab" data-tp="stand" aria-selected="false">Standings</button>
        </div>
        <div id="tpRoster">
'''+a,1)
a='''        <div class="lu-note" id="rosterList"></div>
      </div>'''
assert a in s
s=s.replace(a,'''        <div class="lu-note" id="rosterList"></div>
        </div>
        <div id="tpStats" hidden></div>
        <div id="tpStand" hidden></div>
      </div>''',1)
s=s.replace('<a class="ldr-h" id="ldrH" href="#stats">','<a class="ldr-h" id="ldrH" href="#roster" data-tpgo="pl">',1)
s=s.replace('      <a href="#stats">Stats</a>\n','',1)
s=s.replace('      <a href="#standings">Standings</a>\n','',1)
a='["st","Special teams"]'; assert a in s
s=s.replace(a,'["st","PP / PK"]',1)
css='''
  /* The Pioneers: team stat band + tabs */
  .tp-band{display:flex;align-items:center;gap:20px;padding:18px 22px;border-radius:16px;background:linear-gradient(120deg,rgba(84,198,134,.22),rgba(84,198,134,.06));border:1px solid rgba(255,255,255,.1);margin-bottom:22px}
  .tp-band:empty{display:none}
  .tp-band .cr{width:64px;height:64px;flex:none;background:#fff;border-radius:14px;padding:8px;box-sizing:border-box;object-fit:contain}
  .tp-band .rec{display:flex;flex-direction:column;gap:5px}
  .tp-band .rec b{font:800 44px/1 "Source Sans 3",sans-serif;color:#fff;font-variant-numeric:tabular-nums}
  .tp-band .rec small{font:600 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#a9d3bd}
  .tp-band .w5{display:flex;gap:4px}
  .tp-band .w5 i{font:700 11px "Source Sans 3",sans-serif;font-style:normal;background:#fff;color:#0f5132;border-radius:4px;padding:2px 5px}
  .tp-band .w5 i.L{background:#f3c9c9;color:#7a1414}.tp-band .w5 i.T{background:#e5e7e9;color:#333}
  .tp-band .kp{margin-left:auto;display:flex;gap:34px}
  .tp-band .kp div{text-align:center}
  .tp-band .kp b{display:block;font:800 28px "Source Sans 3",sans-serif;color:#fff;font-variant-numeric:tabular-nums}
  .tp-band .kp b.pos{color:#7fe0a8}
  .tp-band .kp small{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#a9d3bd}
  .tp-tabs{display:flex;gap:4px;border-bottom:1px solid rgba(255,255,255,.14);margin:14px 0 22px;overflow-x:auto;scrollbar-width:none}
  .tp-tabs::-webkit-scrollbar{display:none}
  .tp-tabs button{flex:none;background:none;border:0;color:#b9d8c6;font:600 var(--fs-subhead) "Source Sans 3",sans-serif;padding:12px 14px;min-height:44px;border-bottom:3px solid transparent;cursor:pointer;transition:color var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.tp-tabs button:hover{color:#fff}}
  .tp-tabs button.on{color:#fff;border-bottom-color:#54c686}
  .tp-tabs button:focus-visible{outline:2px solid #54c686;outline-offset:-2px}
  #tpStats #stats{margin:0;border:0;border-radius:16px;overflow:hidden;box-shadow:none;color:var(--ink,#14231b);background:#eef1ef;position:relative;z-index:1}
  #tpStats #stats .sx-band,#tpStats #stats .sx-tabs{display:none}
  #tpStand #standings{margin:0;border:0;border-radius:16px;overflow:hidden;box-shadow:none;background:#fff;color:var(--ink,#14231b);position:relative;z-index:1}
  .lu.tp-st .lu-chips{visibility:hidden}
  @media (max-width:900px){.tp-band{flex-wrap:wrap}.tp-band .kp{margin-left:0;width:100%;justify-content:space-between;gap:10px}.tp-band .kp b{font-size:22px}}
  @media (max-width:520px){.tp-band{padding:14px}.tp-band .rec b{font-size:36px}.tp-band .cr{width:52px;height:52px}.tp-band .kp{display:grid;grid-template-columns:repeat(3,1fr);row-gap:10px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* ===== The Pioneers: team stat band + tabs (Team stats card lives inside) ===== */
function renderTeamBand(){
  const el = document.getElementById("tpBand"); if (!el) return;
  const G = sxGames(); if (!G.length) { el.innerHTML = ""; return; }
  const c = r => G.filter(g => g.res === r).length;
  const gf = sxSum(G, g => g.us.g), ga = sxSum(G, g => g.them.g), sf = sxSum(G, g => g.us.sh || 0), sa = sxSum(G, g => g.them.sh || 0);
  const m = gf - ga, sh = sf ? (100 * gf / sf).toFixed(1) + "%" : "—", sv = sa ? ((sa - ga) / sa).toFixed(3).replace(/^0/, "") : "—";
  const lg = TEAM_LOGO();
  el.innerHTML = `${lg ? `<img class="cr" src="${lg}" alt="Hill-Murray">` : ""}<div class="rec"><b>${c("W")}–${c("L")}–${c("T")}</b><small>2026–27 season · ${G.length} played</small>
    <span class="w5" aria-label="Last ${Math.min(5, G.length)} results">${G.slice(-5).map(g => `<i class="${g.res}" title="${esc(sxOpp(g).replace(/&amp;/g, "&"))} ${g.us.g}–${g.them.g}">${g.res}</i>`).join("")}</span></div>
    <div class="kp">${[[gf, "Goals for"], [ga, "Against"], [(m > 0 ? "+" : "") + m, "Margin", m > 0], [sh, "Shooting"], [sv, "Save %"]].map(([v, k, p]) => `<div><b class="${p ? "pos" : ""}">${v}</b><small>${k}</small></div>`).join("")}</div>`;
}
(function(){
  const st = document.getElementById("stats"), box = document.getElementById("tpStats"), lu = document.querySelector("#roster .lu"), tabs = document.getElementById("tpTabs");
  if (!st || !box || !tabs) return;
  box.appendChild(st);
  const sd = document.getElementById("standings"); if (sd) document.getElementById("tpStand").appendChild(sd);
  const show = k => {
    tabs.querySelectorAll("[data-tp]").forEach(b => { const on = b.dataset.tp === k; b.classList.toggle("on", on); b.setAttribute("aria-selected", on); });
    const roster = k === "roster";
    const stand = k === "stand";
    document.getElementById("tpRoster").hidden = !roster; box.hidden = roster || stand; document.getElementById("tpStand").hidden = !stand; lu.classList.toggle("tp-st", !roster);
    if (!roster && !stand) { SX.tab = k; SX.open = null; renderStats(); }
  };
  tabs.addEventListener("click", e => { const b = e.target.closest("[data-tp]"); if (b) show(b.dataset.tp); });
  document.addEventListener("click", e => { const a = e.target.closest("[data-tpgo]"); if (!a) return; e.preventDefault(); show(a.dataset.tpgo); tabs.scrollIntoView({block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}); });
  setTimeout(renderTeamBand, 0);
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
a='      ${card("Special teams", "PP and short-handed points", sp, ["PPG", "PPA", "SHP"], "sp", 6, "#1d8f56")}\n'
assert a in s; s=s.replace(a,'',1)
i=s.index('    <div class="sx-sum"><div class="k">Summary</div>'); j=s.index('\n',i)+1
s=s[:i]+s[j:]
s=s.replace('Special-teams points','PP / PK points')
open(P,'w').write(s); print('merge ok')
