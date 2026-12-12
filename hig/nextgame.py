# Next game: same layout as Last game (photo 1/3 + preview/matchup 2/3) plus NHL-gamecenter style modules.
import json,re
P='v2.html'; s=open(P).read()
# ---- opponent season stats from Strib Varsity player-stats pages (saved Dec 5, 2026)
O=json.load(open('raw/opp_stats.json')); OPP={}
for team,tabs in O.items():
    sk=gk=None
    for t in tabs:
        h=t[0].split('|')
        if h[:5]==['Name','GP','G','A','PTS'] and sk is None: sk=t[1:]
        elif h[:3]==['Name','GP','MIN'] and gk is None: gk=t[1:]
    S=[];G=[]
    for r in sk or []:
        c=r.split('|'); m=re.match(r'(.*) #(\d+)$',c[0]);
        if not m: continue
        S.append([m.group(1),int(m.group(2)),int(c[1]),int(c[2]),int(c[3]),int(c[4]),int(c[7]),int(c[11])])
    for r in gk or []:
        c=r.split('|'); m=re.match(r'(.*) #(\d+)$',c[0])
        if not m or c[2] in ('0:00',''): continue
        G.append([m.group(1),int(m.group(2)),int(c[1]),c[2],int(c[3]),int(c[4]),int(c[5]),int(c[6]),int(c[7]),int(c[8]),c[9],c[10],int(c[11])])
    S.sort(key=lambda x:(-x[5],-x[3])); OPP[team]={'sk':S[:12],'gk':G}
J=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
# ---- markup: rebuild the #preview card
a=s.index('<div class="card" id="preview">'); b=s.index('<div class="pvx-art">',a)
c=s.index('<div class="pvx-info" id="pvBody">',b); d=s.index('</div>',s.index('</div>',c)+6)+6   # end of .pvx
art=s[b:c].rstrip()
art=re.sub(r'\s*<label>Matchup<select id="pgGame"></select></label>','',art)
art=art[:art.rindex('</div>')]   # drop .pvx-art closing div (re-added below)
new=f'''<div class="card" id="preview">
      <div class="nxg">
        <div class="lg-photo" id="nxPhoto" role="img" aria-label="Team action photo">
          <div class="lg-cap"><span class="lbl">Game preview</span><h3 id="nxCap">Next game</h3><div class="lg-sub" id="nxSub"></div><div class="nx-cd" id="nxCd" aria-label="Time until face-off"></div></div>
        </div>
        <div class="lg-body">
          <span id="pvMeta" hidden></span>
          <label class="nx-pick">Preview another game<select id="pgGame"></select></label>
          <div class="box" id="pvBody"><div class="empty">No upcoming games.</div></div>
        </div>
      </div>
      <div class="nx-more" id="nxMore"></div>
      <details class="nx-share">
        <summary><span>Share graphic</span><small>Ready-to-post preview image for this game</small></summary>
        {art}
        </div>
      </details>
    </div>'''
e=s.index('</div>',s.index('</div>',d)+6)+6   # .pvx and card closes
s=s[:a]+new+s[e:]
open('/tmp/nx_check.html','w').write(s[a:a+len(new)+400])
css='''
  /* ---- Next game: Last-game layout + gamecenter modules ---- */
  .nxg{display:grid;grid-template-columns:1fr 2fr}
  .nxg .lg-photo{background-position:var(--pos,50% 25%)}
  .nxg .lg-cap h3{font-size:var(--fs-title-2)}
  .nxg .lg-photo{min-height:340px}
  .nxg .lg-body .box{padding-top:18px}
  .nx-rk{display:block;font-weight:400;font-size:var(--fs-footnote);opacity:.9;margin-top:2px}
  .gm-hd .nx-pick{margin-left:auto;color:#d7eadf;font:600 var(--fs-footnote) "Source Sans 3",sans-serif}
  .gm-hd .nx-pick select{border-color:rgba(255,255,255,.35)}
  .gm-hd .nx-pick[hidden]{display:none}
  #preview .lg-body>.hd{background:var(--gold);color:var(--green-29);border-bottom:0;padding:12px 18px;flex-direction:row;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px}
  #preview .lg-body>.hd .sub{color:#06301b!important;font-size:var(--fs-footnote)}
  .nx-pick{display:flex;align-items:center;gap:8px;font:600 var(--fs-footnote) "Source Sans 3",sans-serif;color:#06301b}
  .nx-pick select{min-height:44px;border:1px solid rgba(6,48,27,.3);border-radius:var(--r-sm);background:#fff;padding:0 8px;font:600 var(--fs-footnote) "Source Sans 3",sans-serif;color:#111}
  .nx-cd{display:flex;gap:8px;margin-top:14px}
  .nx-cd div{background:rgba(0,0,0,.55);backdrop-filter:blur(4px);border-radius:var(--r-sm);padding:6px 10px;min-width:56px;text-align:center}
  .nx-cd b{display:block;font:700 var(--fs-title-3)/1 Oswald,sans-serif;font-variant-numeric:tabular-nums}
  .nx-cd small{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;opacity:.85}
  .nx-mt{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
  .nx-mt th{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--muted);padding:8px 6px;text-align:center;border-bottom:1px solid var(--line)}
  .nx-mt th:first-child,.nx-mt td:first-child{text-align:left}
  .nx-mt td{padding:10px 6px;text-align:center;border-bottom:1px solid var(--line)}
  .nx-mt td.rc{font:700 var(--fs-lede) Oswald,sans-serif}
  .nx-form{display:inline-flex;gap:3px}
  .nx-form i{width:20px;height:20px;border-radius:4px;display:inline-grid;place-items:center;font:700 var(--fs-caption) "Source Sans 3",sans-serif;font-style:normal;color:#fff;background:#9aa3a0}
  .nx-form i.W{background:var(--win)}.nx-form i.L{background:var(--loss)}.nx-form i.T{background:var(--tie)}
  .nx-cmp{margin-top:14px;display:grid;gap:8px}
  .nx-cr{display:grid;grid-template-columns:64px 1fr 64px;align-items:center;gap:10px;font-variant-numeric:tabular-nums}
  .nx-cr b{font:700 var(--fs-lede) Oswald,sans-serif;color:#5f6871}.nx-cr b.best{color:var(--accent)} .nx-cr b:last-child{text-align:right}
  .nx-cr span{text-align:center;font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--muted)}
  .nx-more{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line)}
  .nx-more>section.ptw{grid-column:1/-1;border-bottom:1px solid var(--line)}
  .nx-more>section.ptw+section{border-left:0}
  .nx-ptw{max-width:760px;margin:0 auto;gap:0}
  .nx-tn{font-weight:700;white-space:nowrap}
  .nx-more>section{padding:18px 20px;min-width:0}
  .nx-more>section+section{border-left:1px solid var(--line)}
  .nx-more h3{margin:0 0 12px;font:700 var(--fs-headline)/1.1 Oswald,sans-serif;text-transform:uppercase;color:var(--green-29)}
  .nx-more h3 small{display:block;font:600 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);color:var(--muted);margin-top:4px}
  .nx-ptw{display:grid;gap:10px}
  .nx-pr{display:grid;grid-template-columns:minmax(0,1fr) 40px 64px 40px minmax(0,1fr);align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid var(--line)}
  .nx-pr:last-child{border-bottom:0}
  .nx-pl{display:flex;align-items:center;gap:8px;min-width:0}.nx-pl.r{flex-direction:row-reverse;text-align:right}
  .nx-pl img,.nx-pl .av{width:38px;height:38px;border-radius:50%;object-fit:cover;flex:none;background:var(--accent-soft);display:grid;place-items:center;font:700 var(--fs-footnote) Oswald,sans-serif;color:var(--accent)}
  .nx-pl .av.o{background:#eceeed;color:#555}
  .nx-pl span{min-width:0}.nx-pl b{display:block;font:700 var(--fs-subhead)/1.15 "Source Sans 3",sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.nx-pl small{font-size:var(--fs-caption);color:var(--muted)}
  .nx-pr>em{font:700 var(--fs-title-3) Oswald,sans-serif;font-style:normal;text-align:center;font-variant-numeric:tabular-nums}
  .nx-pr>span{text-align:center;font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--muted)}
  .nx-gt{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:var(--fs-subhead)}
  .nx-gt th{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--muted);text-align:right;padding:6px 4px;border-bottom:1px solid var(--line)}
  .nx-gt td{text-align:right;padding:8px 4px;border-bottom:1px solid var(--line)} .nx-gt th:first-child,.nx-gt td:first-child{text-align:left}
  .nx-gt tr.tm{background:#f4f6f5}
  .nx-gt tr.tm td{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--green-29)}
  .nx-ser{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:6px}
  .nx-ser li{display:flex;align-items:center;justify-content:space-between;gap:10px;border:1px solid var(--line);border-radius:var(--r-md);padding:8px 12px;font-size:var(--fs-subhead)}
  .nx-ser li b{font:700 var(--fs-lede) Oswald,sans-serif}
  .nx-ser li small{color:var(--muted);font-size:var(--fs-footnote)}
  .nx-ser li.up{background:var(--accent-soft);border-color:#cfe5d8}
  .nx-info{display:grid;grid-template-columns:auto 1fr;gap:8px 14px;margin:0;font-size:var(--fs-subhead)}
  .nx-info dt{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--muted);padding-top:2px}
  .nx-info dd{margin:0}
  .nx-l5{display:grid;gap:8px;margin-bottom:16px}
  .nx-l5 div{display:flex;align-items:center;justify-content:space-between;gap:10px;font-size:var(--fs-subhead)}
  .nx-l5 b{font-weight:700}
  .nx-share{border-top:1px solid var(--line)}
  .nx-share>summary{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;padding:14px 20px;min-height:44px;cursor:pointer;list-style:none;font:700 var(--fs-callout) "Source Sans 3",sans-serif;color:var(--green-29)}
  .nx-share>summary::-webkit-details-marker{display:none}
  .nx-share>summary::before{content:"+";font:700 var(--fs-title-3)/1 Oswald,sans-serif;width:18px}
  .nx-share[open]>summary::before{content:"–"}
  .nx-share>summary small{font-weight:400;color:var(--muted)}
  .nx-share .pvx-art{padding:0 20px 20px}
  @media (max-width:700px){.nx-pl img,.nx-pl .av,.nx-pl .ps{display:none}.nx-pl b{white-space:normal;overflow:visible;font-size:var(--fs-footnote)}.nx-pr{grid-template-columns:minmax(0,1fr) 28px 58px 28px minmax(0,1fr)}.nx-pr>em{font-size:var(--fs-lede)}.nx-pr>span{font-size:.75rem;letter-spacing:.02em}}
  .nx-gcap{margin:14px 0 4px;font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--green-29)}
  #pvBody .actions{flex-wrap:wrap}
  @media (max-width:700px){#pvBody .lg-gk{grid-template-columns:1fr}.nx-pick{flex-direction:column;align-items:stretch;gap:4px}}
  @media (max-width:980px){.nxg{grid-template-columns:1fr}.nxg .lg-photo{min-height:0;aspect-ratio:16/10}.nxg .lg-body{border-left:0}}
  @media (max-width:700px){.nx-more{grid-template-columns:1fr}.nx-more>section{border-left:0!important}.nx-more>section{padding:16px}.nx-pr{grid-template-columns:minmax(0,1fr) 30px 52px 30px minmax(0,1fr);gap:4px}.nx-pl img,.nx-pl .av{width:30px;height:30px}.gm-hd .nx-pick{width:100%;margin-left:0;order:3}.nx-pick select{flex:1}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js=r'''
/* ===== Next game: preview in the Last-game layout + gamecenter modules (players to watch, goaltending, series, form, info) ===== */
const OPP = ''' + J(OPP) + r''';   // opponent skaters [name,#,GP,G,A,PTS,PPG,PIM] and goalies [name,#,GP,MIN,W,L,T,SA,GA,SV,GAA,SV%,SO] from Strib Varsity, Dec 5, 2026
renderPreview = function(nx){
  const picked = PG.games.find(g => String(g.id) === $("#pgGame").value);
  nx = picked || nx || PG.games[0];
  if (!nx) { $("#pvBody").innerHTML = `<div class="empty">No upcoming games.</div>`; $("#pvMeta").textContent = ""; $("#nxMore").innerHTML = ""; return; }
  const oN = nx.them.n, O = OPP[oN] || {sk: [], gk: []}, opp = oppName(nx.them);
  const abO = ABBR[SCHED.T.indexOf(oN)] || opp.slice(0, 3).toUpperCase();
  const done = GAMES.filter(g => g.done && g.ours !== false);
  const f1 = n => n.toFixed(1), f2 = n => n.toFixed(2);
  // Hill-Murray season
  const hm = {gp: done.length, w: done.filter(g => g.res === "W").length, l: done.filter(g => g.res === "L").length, t: done.filter(g => g.res === "T").length,
    gf: done.reduce((a, g) => a + g.us.g, 0), ga: done.reduce((a, g) => a + g.them.g, 0), form: done.slice(-5).map(g => g.res)};
  const hmSA = GOALIES.reduce((a, x) => a + x[8], 0), hmSV = GOALIES.reduce((a, x) => a + x[10], 0);
  hm.sv = hmSA ? hmSV / hmSA : null; hm.so = GOALIES.reduce((a, x) => a + x[13], 0); hm.ppg = PLAYERS.reduce((a, p) => a + (p[8] || 0), 0);
  // opponent season (goalie W-L-T and goals from their Strib stats page; recent form from the Class 2A scores)
  const op = {w: O.gk.reduce((a, x) => a + x[4], 0), l: O.gk.reduce((a, x) => a + x[5], 0), t: O.gk.reduce((a, x) => a + x[6], 0),
    gf: O.sk.reduce((a, x) => a + x[3], 0), ga: O.gk.reduce((a, x) => a + x[8], 0), sa: O.gk.reduce((a, x) => a + x[7], 0), so: O.gk.reduce((a, x) => a + x[12], 0), ppg: O.sk.reduce((a, x) => a + x[6], 0), form: []};
  op.gp = op.w + op.l + op.t; op.sv = op.sa ? (op.sa - op.ga) / op.sa : null;
  const ti = C1A.teams.findIndex(t => t[0].replace(/​/g, "") === oN);
  if (ti >= 0) op.form = C1A.games.filter(x => x[4] && (x[2] === ti || x[3] === ti)).sort((a, b) => a[1] < b[1] ? -1 : 1).slice(-5)
    .map(x => { const me = x[2] === ti ? x[5] : x[6], th = x[2] === ti ? x[6] : x[5]; return me > th ? "W" : me < th ? "L" : "T"; });
  if (typeof OPP_REC !== "undefined" && OPP_REC[oN]) op.r = OPP_REC[oN];   // official overall record from the Strib team page
  const rec = x => x.r || (x.gp ? `${x.w}-${x.l}-${x.t}` : "0-0-0");
  const per = (v, gp) => gp ? v / gp : null;
  const form = a => a.length ? `<span class="nx-form">${a.map(r => `<i class="${r}">${r}</i>`).join("")}</span>` : "—";
  // caption on the photo
  const lead = [...PLAYERS].sort((a, b) => b[7] - a[7] || b[5] - a[5]).find(p => PHOTOS.gal[p[0]]);
  const ph = $("#nxPhoto");
  ph.style.setProperty("--img", "var(--ph1)"); ph.style.setProperty("--pos", "55% 40%"); ph.setAttribute("aria-label", "Hill-Murray action photo, #17 Taylor Miller");
  $("#nxCap").textContent = `${nx.home ? "vs" : "@"} ${opp}`;
  $("#nxSub").innerHTML = `${fmt(nx.date, {weekday: "short", month: "short", day: "numeric"})} · ${fmt(nx.date, {hour: "numeric", minute: "2-digit"})} · ${nx.home ? "Home" : "Away"}${nx.loc ? `<span class="nx-rk">${esc(rinkName(nx.loc))}</span>` : ""}`;
  clearInterval(window.__nxT);
  const tick = () => { let s = Math.max(0, (nx.date - new Date()) / 1000); const d = Math.floor(s / 86400); s -= d * 86400; const h = Math.floor(s / 3600); s -= h * 3600;
    $("#nxCd").innerHTML = [["Days", d], ["Hrs", h], ["Min", Math.floor(s / 60)]].map(([k, v]) => `<div><b>${v}</b><small>${k}</small></div>`).join(""); };
  tick(); window.__nxT = setInterval(tick, 30000);
  $("#pvMeta").textContent = `${fmt(nx.date, {month: "short", day: "numeric"})} · ${rinkName(nx.loc) || "Rink TBA"}`;
  // series
  const meet = GAMES.filter(g => g.them.n === oN && g.ours !== false);
  const sw = meet.filter(g => g.done && g.res === "W").length, sl = meet.filter(g => g.done && g.res === "L").length, st = meet.filter(g => g.done && g.res === "T").length;
  const serTxt = sw + sl + st ? (sw > sl ? `Hill-Murray leads ${sw}-${sl}${st ? "-" + st : ""}` : sl > sw ? `${opp} leads ${sl}-${sw}${st ? "-" + st : ""}` : `Series tied ${sw}-${sl}${st ? "-" + st : ""}`) : `First of ${meet.length} meeting${meet.length > 1 ? "s" : ""} this season`;
  // preview text
  const hmLead = [...PLAYERS].sort((a, b) => b[7] - a[7])[0], opLead = O.sk[0];
  const hmG = GOALIES[0], opG = [...O.gk].sort((a, b) => parseInt(b[3]) - parseInt(a[3]))[0];
  const head = `${hm.w && !hm.l ? "Unbeaten " : ""}Pioneers ${nx.home ? "host" : "visit"} ${opp}`;
  const bits = [`Hill-Murray (${rec(hm)}) ${nx.home ? "hosts" : "visits"} ${opp}${op.gp ? ` (${rec(op)})` : ""} on ${fmt(nx.date, {weekday: "long"})}, ${fmt(nx.date, {month: "long", day: "numeric"})} at ${fmt(nx.date, {hour: "numeric", minute: "2-digit"})}${nx.loc ? `, ${rinkName(nx.loc)}` : ""}.`];
  if (hm.gp) bits.push(`The Pioneers are scoring ${f1(hm.gf / hm.gp)} goals a game and allowing ${f1(hm.ga / hm.gp)}.`);
  if (op.gp) bits.push(`${opp} ${op.gf / op.gp >= 3 ? "averages" : "has"} ${f1(op.gf / op.gp)} goals for and ${f1(op.ga / op.gp)} against per game${opLead ? `, led by ${opLead[0]} (${opLead[3]}G, ${opLead[4]}A)` : ""}.`);
  bits.push(serTxt + ".");
  const chips = [hmLead && `<span><b>#${hmLead[0]} ${esc(hmLead[1])}</b> ${hmLead[5]}G ${hmLead[6]}A</span>`, opLead && `<span><b>${esc(abO)} #${opLead[1]} ${esc(opLead[0])}</b> ${opLead[3]}G ${opLead[4]}A</span>`,
    hmG && `<span><b>${esc(hmG[1])}</b> ${hmG[11]} GAA · ${hmG[12]}</span>`, opG && `<span><b>${esc(abO)} ${esc(opG[0])}</b> ${opG[10]} GAA · ${opG[11]}</span>`].filter(Boolean).join("");
  const us = {logo: TEAM_LOGO(), n: TEAM_NAME}, th = nx.them;
  const row = (t, x, lab) => `<tr><td><div class="tm">${logo(t.logo, t.n)}<span class="nx-tn">${esc(lab)}</span></div></td><td class="rc">${rec(x)}</td><td>${x.gp ? f1(x.gf / x.gp) : "—"}</td><td>${x.gp ? f1(x.ga / x.gp) : "—"}</td></tr>`;
  const cr = (lab, a, b, fmtv, lowBetter) => { if (a == null || b == null) return ""; const best = a === b ? 0 : (lowBetter ? a < b : a > b) ? 1 : 2;
    return `<div class="nx-cr"><b class="${best === 1 ? "best" : ""}">${fmtv(a)}</b><span>${lab}</span><b class="${best === 2 ? "best" : ""}">${fmtv(b)}</b></div>`; };
  const gcard = (lab, g, hmRow) => g ? `<div><small>${lab}</small><b>${esc(hmRow ? g[1] : g[0])}</b><span>${hmRow ? `${g[5]}-${g[6]}-${g[7]} · ${g[11]} GAA · ${g[12]}` : `${g[4]}-${g[5]}-${g[6]} · ${g[10]} GAA · ${g[11]}`}</span></div>` : "";
  $("#pvBody").innerHTML = `<div class="lg-cols"><div class="lg-c1">
      <div class="recap"><span class="lbl">Preview</span><h3>${esc(head)}</h3><p>${esc(bits.join(" "))}</p></div>
      <div class="stars">${chips}</div>
      <div class="actions" style="justify-content:flex-start">${lbBtn(nx, false)}<button class="btn pri" data-ics="${nx.id}">${ICON.cal}Add to calendar</button>${nx.loc ? `<a class="btn" href="${mapsUrl(nx.loc)}" target="_blank" rel="noopener">${ICON.map}Directions</a>` : ""}<button class="btn" data-open="${nx.id}">Game details</button></div>
    </div><div class="lg-c2">
      <div class="final">Matchup · <span>${nx.home ? "Home" : "Away"}</span></div>
      <table class="nx-mt"><thead><tr><th>Team</th><th>Record</th><th>GF/G</th><th>GA/G</th></tr></thead><tbody>${row(us, hm, "Hill-Murray")}${row(th, op, opp)}</tbody></table>
      <div class="nx-cmp">${cr("Goals / game", per(hm.gf, hm.gp), per(op.gf, op.gp), f2)}${cr("Against / game", per(hm.ga, hm.gp), per(op.ga, op.gp), f2, true)}${cr("Save %", hm.sv, op.sv, v => v.toFixed(3).replace(/^0/, ""))}${cr("Shutouts", hm.so, op.gp ? op.so : null, v => v)}${cr("PP goals", hm.ppg, op.gp ? op.ppg : null, v => v)}</div>
      <div class="lg-gk">${gcard("Hill-Murray goalie", hmG, true)}${gcard(opp + " goalie", opG, false)}</div>
    </div></div>`;
  // ---- modules below (NHL gamecenter pattern)
  const hmTop = k => [...PLAYERS].sort((a, b) => b[k] - a[k] || b[7] - a[7])[0], opTop = k => [...O.sk].sort((a, b) => b[k] - a[k] || b[5] - a[5])[0];
  const pl = (p, mine) => !p ? `<div class="nx-pl${mine ? "" : " r"}"><span><small>—</small></span></div>` : mine
    ? `<div class="nx-pl" data-player="${p[0]}" style="cursor:pointer">${PHOTOS.head[p[0]] ? `<img src="${PHOTOS.head[p[0]]}" alt="">` : `<span class="av">${p[0]}</span>`}<span><b>${esc(p[1])}</b><small>#${p[0]}<span class="ps">&nbsp;·&nbsp;${({F: "Forward", D: "Defense", G: "Goalie"})[p[2]] || ""}</span></small></span></div>`
    : `<div class="nx-pl r"><span class="av o">${esc(p[0].split(/\s+/).map(w => w[0]).join("").slice(0, 2))}</span><span><b>${esc(p[0])}</b><small>#${p[1]}&nbsp;·&nbsp;${esc(abO)}</small></span></div>`;
  const ptw = [["Points", 7, 5], ["Goals", 5, 3], ["Assists", 6, 4]].map(([lab, hk, ok]) => { const a = hmTop(hk), b = opTop(ok);
    return `<div class="nx-pr">${pl(a, true)}<em>${a ? a[hk] : "—"}</em><span>${lab}</span><em>${b ? b[ok] : "—"}</em>${pl(b, false)}</div>`; }).join("");
  const gtab = (lab, rows) => `<div class="nx-gcap">${esc(lab)}</div><table class="nx-gt"><thead><tr><th>Goalie</th><th>GP</th><th>W-L-T</th><th>GAA</th><th>SV%</th><th>SO</th></tr></thead><tbody>${rows.length ? rows.join("") : `<tr><td colspan="6">No goalie stats yet</td></tr>`}</tbody></table>`;
  const gt = gtab("Hill-Murray", GOALIES.map(g => `<tr><td>${esc(g[1])}</td><td>${g[3]}</td><td>${g[5]}-${g[6]}-${g[7]}</td><td>${g[11]}</td><td>${g[12]}</td><td>${g[13]}</td></tr>`))
    + gtab(opp, O.gk.map(g => `<tr><td>${esc(g[0])}</td><td>${g[2]}</td><td>${g[4]}-${g[5]}-${g[6]}</td><td>${g[10]}</td><td>${g[11]}</td><td>${g[12]}</td></tr>`));
  const ser = meet.map(g => `<li class="${g.done ? "" : g.id === nx.id ? "up" : ""}"><span>${g.done ? `<span class="badge ${g.res}">${g.res}</span> ` : ""}${g.home ? "vs" : "@"} ${esc(abO)}<br><small>${fmt(g.date, {weekday: "short", month: "short", day: "numeric"})}${g.done ? "" : " · " + fmt(g.date, {hour: "numeric", minute: "2-digit"})}</small></span><b>${g.done ? `${g.us.g}–${g.them.g}` : g.id === nx.id ? "Next" : "—"}</b></li>`).join("");
  const watch = lbUrl(nx) ? `<a href="${esc(lbUrl(nx))}" target="_blank" rel="noopener">Strib Varsity livestream ↗</a>` : "No livestream listed yet";
  $("#nxMore").innerHTML = `
    <section class="ptw" aria-labelledby="nxPtw"><h3 id="nxPtw">Players to watch<small>Season leaders</small></h3><div class="nx-ptw">${ptw}</div></section>
    <section aria-labelledby="nxGt"><h3 id="nxGt">Goaltending<small>Season</small></h3>${gt}</section>
    <section aria-labelledby="nxSer"><h3 id="nxSer">Season series<small>${esc(serTxt)}</small></h3><ul class="nx-ser">${ser}</ul>
      <h3>Last 5 games</h3><div class="nx-l5"><div><b>Hill-Murray</b>${form(hm.form)}</div><div><b>${esc(opp)}</b>${form(op.form)}</div></div>
      <h3>Game info</h3><dl class="nx-info"><dt>Face-off</dt><dd>${fmt(nx.date, {weekday: "long", month: "long", day: "numeric"})}, ${fmt(nx.date, {hour: "numeric", minute: "2-digit"})} CT</dd>
        <dt>Rink</dt><dd>${nx.loc ? `<a href="${mapsUrl(nx.loc)}" target="_blank" rel="noopener">${esc(rinkName(nx.loc))} ↗</a>` : "TBA"}</dd>
        <dt>Watch</dt><dd>${watch}</dd><dt>HM coaches</dt><dd>${STAFF.map(x => esc(x[0])).join(", ")}</dd>
        <dt>Game page</dt><dd><a href="${STRIB_GAME(nx.id)}" target="_blank" rel="noopener">Strib Varsity ↗</a></dd></dl></section>`;
};
renderPreview(PG.games[0]);
'''
# put it before the Games tabs setup so captions/tabs are built after
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('nextgame ok', len(OPP))
