# "Games" section (CGHA Peewee B2 hub style): one card with a green header bar and Last game / Next game tabs.
P='v2.html'; s=open(P).read()
css='''
  /* ---- Games: Last game / Next game in one card ---- */
  .gm{padding:0;overflow:hidden;margin-bottom:24px}
  .gm-hd{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:14px 20px;background:linear-gradient(90deg,#1d6b43,#0c3a24);color:#fff}
  .gm-hd h2{margin:0;font:700 var(--fs-title-3)/1 Oswald,"Arial Narrow",sans-serif;text-transform:uppercase;letter-spacing:.03em;color:#fff}
  .gm-tabs{display:flex;gap:4px;background:rgba(0,0,0,.25);padding:4px;border-radius:var(--r-pill)}
  .gm-tab{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;min-height:44px;padding:6px 18px;border:0;border-radius:var(--r-pill);background:transparent;color:#d7eadf;cursor:pointer;font:inherit;text-align:left;transition:background var(--dur-fast) var(--ease-out),color var(--dur-fast) var(--ease-out);--press:.97}
  .gm-tab b{font:700 var(--fs-subhead)/1.1 "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase}
  .gm-tab small{font:400 var(--fs-footnote)/1.2 "Source Sans 3",sans-serif;font-variant-numeric:tabular-nums;color:inherit;opacity:.9}
  .gm-tab[aria-selected=true]{background:#fff;color:#0c3a24}
  @media (hover:hover){.gm-tab[aria-selected=false]:hover{background:rgba(255,255,255,.12);color:#fff}}
  .gm-tab:focus-visible{outline:2px solid #fff;outline-offset:2px}
  .gm-tab .gm-r{display:inline-block;margin-right:6px;padding:1px 6px;border-radius:4px;background:#4fd08a;color:#06301b;font-weight:800}
  .gm-tab .gm-r.L{background:#e5484d;color:#fff}.gm-tab .gm-r.T{background:#d9dee0;color:#111}
  .gm-p>.card{border:0;border-radius:0;margin:0;box-shadow:none}
  .gm-p>.card>.hd h2,.gm-p .lg-body>.hd h2{display:none}
  .gm-p:not([hidden]){animation:gmIn var(--dur-base) var(--ease-out)}
  @keyframes gmIn{from{opacity:0;transform:translateY(6px)}}
  @media (prefers-reduced-motion:reduce){.gm-p:not([hidden]){animation:none}}

  .gm-hd{position:relative}
  .nx-pick[hidden]{display:none!important}
  .gm-tabs{position:relative}
  .gm-tabs.has-pick #gmTabN{padding-right:50px}
  .gm-caret{position:absolute;right:10px;top:50%;transform:translateY(-50%);width:32px;height:32px;border-radius:50%;border:0;display:grid;place-items:center;cursor:pointer;background:rgba(255,255,255,.14);color:#fff;transition:background var(--dur-fast) var(--ease-out);--press:.92}
  .gm-caret::after{content:"";position:absolute;inset:-6px}
  .gm-tabs:has(#gmTabN[aria-selected=true]) .gm-caret{background:#e5f6ec;color:#0c3a24}
  .gm-caret[aria-expanded=true] svg{transform:rotate(180deg)}
  .gm-caret:focus-visible{outline:2px solid #fff;outline-offset:2px}
  .gm-menu{position:absolute;right:20px;top:calc(100% - 6px);z-index:30;min-width:280px;max-height:360px;overflow:auto;background:#fff;color:#111;border-radius:var(--r-lg);box-shadow:0 14px 36px rgba(0,0,0,.28);padding:6px;animation:gmIn var(--dur-base) var(--ease-out)}
  .gm-mk{padding:8px 10px 6px;font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:#6e767f}
  .gm-menu button{display:flex;justify-content:space-between;align-items:center;gap:16px;width:100%;min-height:44px;padding:0 12px;border:0;border-radius:var(--r-md);background:transparent;font:400 var(--fs-subhead) "Source Sans 3",sans-serif;color:#111;text-align:left;cursor:pointer}
  .gm-menu button small{color:#5b6670;font-size:var(--fs-footnote);white-space:nowrap}
  .gm-menu button[aria-checked=true]{background:#e5f6ec;font-weight:700}
  @media (hover:hover){.gm-menu button:hover{background:#f2f4f3}}
  .gm-menu button:focus-visible{outline:2px solid #1d6b43;outline-offset:-2px}
  @media (max-width:700px){.gm-menu{left:14px;right:14px;min-width:0}.gm-tabs.has-pick #gmTabN{padding-right:40px}.gm-caret{right:6px;width:30px;height:30px}.gm-tab{padding:6px 12px}.gm-tab small{font-size:.75rem;white-space:nowrap}}
  @media (max-width:700px){.gm-hd{padding:12px 14px}.gm-tabs{width:100%}.gm-tab{flex:1;padding:6px 12px}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js=r'''
/* ===== Games: Last game / Next game tabs (CGHA Peewee B2 hub pattern) ===== */
(function setupGames(){
  const r = document.getElementById("results"), pv = document.getElementById("preview");
  if (!r || !pv || document.getElementById("gamesHub")) return;
  const g = document.createElement("section");
  g.className = "card gm"; g.id = "gamesHub"; g.setAttribute("aria-labelledby", "gmH");
  g.innerHTML = `<div class="gm-hd"><h2 id="gmH">Games</h2>
      <div class="gm-tabs" role="tablist" aria-label="Last game or next game">
        <button class="gm-tab" role="tab" id="gmTabL" aria-controls="gmPL" data-k="L"><b>Last game</b><small id="gmSubL"></small></button>
        <button class="gm-tab" role="tab" id="gmTabN" aria-controls="gmPN" data-k="N"><b>Next game</b><small id="gmSubN"></small></button>
      </div></div>
    <div class="gm-p" role="tabpanel" id="gmPL" aria-labelledby="gmTabL"></div>
    <div class="gm-p" role="tabpanel" id="gmPN" aria-labelledby="gmTabN"></div>`;
  r.before(g);
  document.getElementById("gmPL").append(r);
  document.getElementById("gmPN").append(pv);
  const tabs = [...g.querySelectorAll(".gm-tab")];
  const show = (k, focus) => {
    tabs.forEach(t => { const on = t.dataset.k === k; t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on; if (on && focus) t.focus(); });
    if (k === "N" && typeof drawGraphic === "function") try { drawGraphic(); } catch (e) {}
  };
  tabs.forEach(t => t.addEventListener("click", () => show(t.dataset.k)));
  // Secondary action: a small caret on the Next game tab opens a menu of other upcoming games
  const pk = document.querySelector(".nx-pick"), sel = document.getElementById("pgGame");
  if (pk && sel) {
    pk.hidden = true;
    const tw = g.querySelector(".gm-tabs"); tw.classList.add("has-pick");
    const cb = document.createElement("button");
    cb.type = "button"; cb.className = "gm-caret"; cb.setAttribute("aria-haspopup", "true"); cb.setAttribute("aria-expanded", "false"); cb.setAttribute("aria-controls", "gmMenu");
    cb.setAttribute("aria-label", "Preview another game"); cb.title = "Preview another game";
    cb.innerHTML = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.6" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
    tw.append(cb);
    const menu = document.createElement("div"); menu.className = "gm-menu"; menu.id = "gmMenu"; menu.hidden = true; menu.setAttribute("role", "menu"); menu.setAttribute("aria-label", "Preview another game");
    g.querySelector(".gm-hd").append(menu);
    const items = () => [...menu.querySelectorAll("[role=menuitemradio]")];
    const build = () => {
      menu.innerHTML = `<div class="gm-mk">Preview another game</div>` + [...sel.options].map(o => { const [d, ...rest] = o.text.split(" · ");
        return `<button type="button" role="menuitemradio" aria-checked="${o.value === sel.value}" data-v="${o.value}"><span>${rest.join(" · ")}</span><small>${d}</small></button>`; }).join("");
    };
    const close = (focus) => { menu.hidden = true; cb.setAttribute("aria-expanded", "false"); if (focus) cb.focus(); };
    const open = () => { build(); menu.hidden = false; cb.setAttribute("aria-expanded", "true"); (items().find(b => b.getAttribute("aria-checked") === "true") || items()[0])?.focus(); };
    cb.addEventListener("click", e => { e.stopPropagation(); if (!menu.hidden) return close(true); show("N"); open(); });
    menu.addEventListener("click", e => { const b = e.target.closest("[data-v]"); if (!b) return;
      sel.value = b.dataset.v; sel.dispatchEvent(new Event("change", {bubbles: true}));
      const o = sel.options[sel.selectedIndex]; const nx = PG.games.find(x => String(x.id) === sel.value);
      if (nx) document.getElementById("gmSubN").textContent = `${nx.home ? "vs" : "@"} ${ab(nx.them)} · ${d(nx)}, ${tm(nx)}`;
      close(true); });
    menu.addEventListener("keydown", e => { const it = items(), i = it.indexOf(document.activeElement);
      if (e.key === "Escape") { e.preventDefault(); close(true); }
      else if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); it[(i + (e.key === "ArrowDown" ? 1 : -1) + it.length) % it.length].focus(); }
      else if (e.key === "Home" || e.key === "End") { e.preventDefault(); it[e.key === "Home" ? 0 : it.length - 1].focus(); }
      else if (e.key === "Tab") close(false); });
    document.addEventListener("click", e => { if (!menu.hidden && !menu.contains(e.target) && e.target !== cb) close(false); });
  }
  g.querySelector(".gm-tabs").addEventListener("keydown", e => {
    if (!["ArrowLeft","ArrowRight","Home","End"].includes(e.key)) return; e.preventDefault();
    const cur = tabs.findIndex(t => t.getAttribute("aria-selected") === "true");
    const n = e.key === "Home" ? 0 : e.key === "End" ? tabs.length - 1 : (cur + (e.key === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length;
    show(tabs[n].dataset.k, true);
  });
  // Tab captions from the schedule; open "Last game" for 2 days after a game, otherwise "Next game"
  const now = new Date(), ours = (typeof GAMES !== "undefined" ? GAMES : []).filter(x => x.ours !== false);
  const last = ours.filter(x => x.done).sort((a, b) => b.date - a.date)[0];
  const next = ours.filter(x => !x.done && x.date > now).sort((a, b) => a.date - b.date)[0];
  const ab = t => (typeof ABBR !== "undefined" && ABBR[SCHED.T.indexOf(t.n)]) || t.n;
  const d = x => x.date.toLocaleString("en-US", {timeZone: "America/Chicago", month: "short", day: "numeric"});
  const tm = x => x.date.toLocaleString("en-US", {timeZone: "America/Chicago", hour: "numeric", minute: "2-digit"});
  if (last) document.getElementById("gmSubL").innerHTML = `<span class="gm-r ${last.res === "W" ? "" : last.res}">${last.res} ${last.us.g}–${last.them.g}</span>${last.home ? "vs" : "@"} ${ab(last.them)} · ${d(last)}`;
  else document.getElementById("gmSubL").textContent = "No games yet";
  if (next) document.getElementById("gmSubN").textContent = `${next.home ? "vs" : "@"} ${ab(next.them)} · ${d(next)}, ${tm(next)}`;
  else document.getElementById("gmSubN").textContent = "Season complete";
  show(!next || (last && now - last.date < 2 * 864e5) ? "L" : "N");
})();
'''
i=s.rindex('</script>'); s=s[:i]+js+s[i:]
open(P,'w').write(s); print('games ok')
