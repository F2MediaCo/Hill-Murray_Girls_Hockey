# Elite Prospects bios/career/program history + college logos, and MNHockey.TV watch links per game
import json,re
P='v2.html'; s=open(P).read()
E=json.load(open('raw/ep.json')); LOG=json.load(open('colleges/logos.json'))
J=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
# roster table: number -> bio
bio={}
for r in E['team'][0]:
    c=r.split('|')
    if len(c)<10 or not re.match(r'#\d+$',c[1]): continue
    n=int(c[1][1:]); bio[n]={'born':c[5] or None,'home':(c[6].replace(', USA','') if c[6] and c[6]!='MN, USA' else None),'ht':None if c[7]=='-' else c[7],'hand':None if c[9]=='-' else c[9]}
# player pages -> career rows, matched by slug
slug2n={}
for r in E['team'][0]:
    c=r.split('|')
    if len(c)>=10 and re.match(r'#\d+$',c[1]):
        nm=re.sub(r' \([GDF]\)$','',c[3]); slug2n[re.sub(r'[^a-z]+','-',nm.lower()).strip('-')]=int(c[1][1:])
for p in E['epp']:
    sl=p['u'].rstrip('/').split('/')[-1]; n=slug2n.get(sl)
    if n is None: continue
    b=bio.setdefault(n,{}); b['url']='https://www.eliteprospects.com'+p['u'] if p['u'].startswith('/') else p['u']
    if p['f'].get('dob') and p['f']['dob']!='-': b['dob']=p['f']['dob']
    rows=[]; goalie=False
    for r in p['stats']:
        c=r.split('|')
        if c[0]=='GP' and c[2]=='GAA': goalie=True
        m=re.search(r'(\d{4}-\d{2})$',c[0])
        if not m or len(c)<8 or c[3] in ('-',''): continue
        team=c[1].replace(' (W)','').replace(' (women)','')
        if goalie: rows.append([m.group(1),team,int(c[3]),c[5],c[6],int(c[9]) if c[9].isdigit() else c[9],c[10]])
        else: rows.append([m.group(1),team,int(c[3]),int(c[4]),int(c[5]),int(c[6]),int(c[7]) if c[7].isdigit() else 0])
    b['car']=rows; b['gk']=goalie
# program
hist=[]
for r in E['team'][2][1:]:
    c=r.split('|'); hist.append([c[0],int(c[2]),int(c[3]),int(c[5]),int(c[4]),int(c[7]),int(c[8]),c[11]])
state=[]
for r in E['team'][3][1:]:
    c=r.split('|'); state.append([c[0],int(c[3]),int(c[5]),int(c[7]),int(c[8]),c[11]])
COL={'Univ. of St. Thomas':'stt',"St. Michael's College":'smc','College of Saint Benedict':'csb','St. Cloud State Univ.':'scsu','Ohio State Univ.':'osu','Bemidji State Univ.':'bsu','Quinnipiac Univ.':'qu','Franklin Pierce Univ.':'fpu','Boston Univ.':'bu','Eisbären Juniors Berlin':'ejb','MN Loons 14U AAA':'loons'}
alum=[]
for r in E['team'][4][1:]:
    c=r.split('|'); alum.append([re.sub(r' \([GDF]\)$','',c[1]),c[3],c[4],int(c[5]),int(c[6]),int(c[7]),int(c[8]),COL.get(c[3])])
alum.append(['Haylee Blinkhorn','Boston Univ.','NCAA alum',None,None,None,None,'bu'])
lead=lambda i,cols: [[re.sub(r' \([GDF]\)$','',r.split('|')[1])]+[r.split('|')[k] for k in cols] for r in E['team'][i][1:]]
LEAD={'pts':lead(6,[2,5]),'g':lead(7,[2,3]),'a':lead(8,[2,4]),'gp':lead(10,[2,2]),'season':lead(12,[2,7])}
EPD={'bio':{str(k):v for k,v in bio.items()},'hist':hist,'state':state,'alum':alum,'lead':LEAD,'demo':{'age':'16.65','ht':"5'7\""},
     'team':'https://www.eliteprospects.com/team/20932/hill-murray-school'}
# MNHockey.TV: varsity livestreams (upcoming) and replays, by Strib game id
CH='https://www.mnhockey.tv/en/channel?name=hillmurray-hs-mh'
MNH={'45937949':'https://www.mnhockey.tv/en/livestream/s-maple-grove-hill-murray-girls-varsity-hockey-9cuphr',
 '45706648':'https://www.mnhockey.tv/en/livestream/s-hastings-hill-murray-girls-varsity-hockey-1vkxs',
 '45706782':'https://www.mnhockey.tv/en/livestream/s-holy-family-catholic-hill-murray-girls-varsity-hockey-iwbeh5',
 '45706805':'https://www.mnhockey.tv/en/livestream/s-cretin-derham-hall-hill-murray-girls-varsity-hockey-crf9v',
 '45706864':'https://www.mnhockey.tv/en/livestream/s-centennialspring-lake-park-hill-murray-girls-varsity-hockey-pimnh',
 '45706954':'https://www.mnhockey.tv/en/livestream/s-dodge-county-hill-murray-girls-varsity-hockey-fnusd',
 '45706989':'https://www.mnhockey.tv/en/livestream/s-south-st-paul-hill-murray-girls-varsity-hockey-emp0i',
 '45706513':'https://www.mnhockey.tv/en/video/s-eden-prairie-hill-murray-girls-varsity-hockey-c214vl',
 '45937888':'https://www.mnhockey.tv/en/video/s-river-cities-hill-murray-girls-varsity-hockey-z2n9ym',
 '45706403':'https://www.mnhockey.tv/en/video/s-hill-murray-moorhead-girls-varsity-hockey-uj24gh',
 '45706392':'https://www.mnhockey.tv/en/video/s-hill-murray-alexandria-girls-varsity-hockey-rdkp6q'}
a='const lbUrl = x => STREAMS[x.id] || "";'; assert a in s
s=s.replace(a,'/* MNHockey.TV (Staylive) carries Hill-Murray varsity games: livestream links before the game, replays after (saved Dec 4, 2026) */\nconst MNH_CH = "'+CH+'";\nconst MNH = '+J(MNH)+';\nconst lbUrl = x => MNH[x.id] || STREAMS[x.id] || "";')
s=s.replace('title="Livestream on Strib Varsity"','title="Watch on MNHockey.TV"').replace('aria-label="Livestream on Strib Varsity"','aria-label="Watch on MNHockey.TV"')
s=s.replace('${done ? "Replay" : "Watch live"}</a>','${done ? "Replay" : "Watch live"}<small class="mnh-s">MNHockey.TV</small></a>')
s=s.replace('`<a href="${esc(lbUrl(nx))}" target="_blank" rel="noopener">Strib Varsity livestream ↗</a>` : "No livestream listed yet"',
            '`<a href="${esc(lbUrl(nx))}" target="_blank" rel="noopener">MNHockey.TV livestream ↗</a>` : `Not listed yet · <a href="${MNH_CH}" target="_blank" rel="noopener">MNHockey.TV channel ↗</a>`')
# coming-up cards: show where to watch
a='<span class="ua-r">${esc(rinkName(g.loc) || "Rink TBA")}</span>'; assert a in s
s=s.replace(a,a+'${MNH[g.id] ? `<span class="ua-tv">▶ Live on MNHockey.TV</span>` : ""}')
# player card: bio chips + career
a='<div class="pcd-chips">${chips}</div>'; assert a in s
s=s.replace(a,a+'${epBio(n)}',1)
a='<div class="pcd-cardx"><h3>Game log</h3>'; assert a in s
s=s.replace(a,'${epCareer(n)}'+a,1)
a='<div class="pcp-tiles">${tiles.map'; assert a in s
s=s.replace(a,'${epBio(n)}'+a,1)
a='<div class="pcp-box"><div class="k">${x.p ? "POINTS BY GAME"'; assert a in s
s=s.replace(a,'${epCareer(n)}'+a,1)
# program history section, after Splits & staff
hist_html='''<div class="card" id="history">
      <div class="hd"><h2 class="display">Program history</h2><a class="sub" href="'''+EPD['team']+'''" target="_blank" rel="noopener">Elite Prospects ↗</a></div>
      <div class="ph-band" id="phBand"></div>
      <div class="ph-grid">
        <section><h3>All-time leaders</h3><div class="ph-tabs" role="tablist" aria-label="All-time leaders" id="phTabs"></div><ol class="ph-lead" id="phLead"></ol><p class="ph-n">Active Pioneers in green.</p></section>
        <section><h3>Season by season</h3><div class="ph-tw"><table class="ph-t" id="phSeasons"></table></div></section>
        <section><h3>Where are they now</h3><ul class="ph-al" id="phAlum"></ul></section>
      </div>
      <p class="ph-src">Program history, career stats, birth years and heights from Elite Prospects (Dec 4, 2026).</p>
    </div>
'''
a='<div class="card spl" id="splits">'; i=s.index(a)
depth=0; j=i
for m in re.finditer(r'<div\b|</div>',s[i:]):
    depth+= 1 if m.group(0)=='<div' else -1
    if depth==0: j=i+m.end(); break
s=s[:j]+'\n\n    '+hist_html+s[j:]
css='''
  /* ---- Elite Prospects + MNHockey.TV ---- */
  .mnh-s{display:block;font-size:.75rem;font-weight:600;opacity:.8;margin-top:1px}
  .btn .mnh-s{display:inline;margin:0 0 0 6px;padding-left:6px;border-left:1px solid currentColor}
  .ua-tv{display:inline-block;margin-top:8px;font:700 var(--fs-caption)/1 "Source Sans 3",sans-serif;letter-spacing:.04em;color:#1d6b43;background:#e5f6ec;border-radius:var(--r-pill);padding:5px 9px}
  .ep-bio{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:14px;font:600 var(--fs-footnote) "Source Sans 3",sans-serif;color:inherit;opacity:.92}
  .ep-bio b{font-weight:400;opacity:.75;margin-right:4px;text-transform:uppercase;letter-spacing:.06em;font-size:.75rem}
  .pcp .ep-bio{color:#222;margin:0 0 12px}
  .ep-car h3{display:flex;justify-content:space-between;align-items:baseline}
  .ep-car h3 a{font:600 var(--fs-caption) "Source Sans 3",sans-serif;color:inherit;opacity:.85}
  .ep-car table{width:100%;border-collapse:collapse;font-size:var(--fs-footnote);font-variant-numeric:tabular-nums}
  .ep-car th{font:700 .75rem "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;opacity:.7;text-align:right;padding:4px 3px}
  .ep-car td{text-align:right;padding:5px 3px;border-top:1px solid rgba(127,127,127,.25)}
  .ep-car th:first-child,.ep-car td:first-child{text-align:left}
  .ep-car tr.now td{font-weight:700}
  .ep-car small{display:block;font-size:.75rem;opacity:.7}
  .pcp .ep-car{background:#fff!important;box-shadow:none;border:1px solid var(--line);border-radius:var(--r-lg);padding:12px 14px;margin:12px 0;color:#222}
  .pcp .ep-car h3{margin:0 0 8px;font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--muted)}
  #history .hd a.sub{color:#06301b}
  .ph-band{display:flex;gap:10px;overflow-x:auto;padding:18px 20px;background:linear-gradient(90deg,#0c3a24,#1d6b43);scrollbar-width:none}
  .ph-band::-webkit-scrollbar{display:none}
  .ph-ban{flex:none;width:92px;padding:12px 8px 14px;background:#fff;color:#0c3a24;text-align:center;clip-path:polygon(0 0,100% 0,100% 88%,50% 100%,0 88%)}
  .ph-ban.f{background:#d9efe3}
  .ph-ban b{display:block;font:700 var(--fs-title-3)/1 Oswald,sans-serif}
  .ph-ban small{display:block;font:700 .75rem/1.2 "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;margin-top:6px}
  .ph-ban span{display:block;font-size:.75rem;margin-top:4px;color:#3d5a4b}
  .ph-grid{display:grid;grid-template-columns:1fr 1.25fr 1fr}
  .ph-grid>section{padding:18px 20px;min-width:0}
  .ph-grid>section+section{border-left:1px solid var(--line)}
  .ph-grid h3{margin:0 0 12px;font:700 var(--fs-headline)/1.1 Oswald,sans-serif;text-transform:uppercase;color:var(--green-29)}
  .ph-tabs{display:flex;gap:4px;margin-bottom:10px;flex-wrap:wrap}
  .ph-tabs button{min-height:44px;padding:0 12px;border:1px solid var(--line);border-radius:var(--r-pill);background:#fff;font:600 var(--fs-footnote) "Source Sans 3",sans-serif;cursor:pointer;color:#333}
  .ph-tabs button[aria-selected=true]{background:#0c3a24;border-color:#0c3a24;color:#fff}
  .ph-lead{list-style:none;margin:0;padding:0}
  .ph-lead li{display:grid;grid-template-columns:22px 1fr auto;gap:8px;align-items:center;padding:8px 0;border-bottom:1px solid var(--line);font-size:var(--fs-subhead)}
  .ph-lead li i{font-style:normal;color:var(--muted);font-weight:700}
  .ph-lead li b{font:700 var(--fs-lede) Oswald,sans-serif;font-variant-numeric:tabular-nums}
  .ph-lead li small{display:block;color:var(--muted);font-size:var(--fs-caption)}
  .ph-lead li.on span{color:#1d6b43;font-weight:700}
  .ph-n{margin:8px 0 0;font-size:var(--fs-caption);color:#6e767f;font-style:italic}
  .ph-tw{max-height:420px;overflow:auto}
  .ph-t{width:100%;border-collapse:collapse;font-size:var(--fs-footnote);font-variant-numeric:tabular-nums}
  .ph-t th{position:sticky;top:0;background:#fff;font:700 .75rem "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);text-align:right;padding:6px 4px;border-bottom:1px solid var(--line)}
  .ph-t td{text-align:right;padding:6px 4px;border-bottom:1px solid var(--line)}
  .ph-t th:first-child,.ph-t td:first-child,.ph-t th:last-child,.ph-t td:last-child{text-align:left}
  .ph-t tr.ch td{background:#eef7f1;font-weight:700}
  .ph-al{list-style:none;margin:0;padding:0;display:grid;gap:8px}
  .ph-al li{display:grid;grid-template-columns:44px 1fr auto;gap:10px;align-items:center;font-size:var(--fs-subhead)}
  .ph-al img{width:44px;height:44px;object-fit:contain}
  .ph-al .nl{width:44px;height:44px;border-radius:50%;background:#eef1ef;display:grid;place-items:center;font:700 .75rem "Source Sans 3",sans-serif;color:#555}
  .ph-al b{display:block}.ph-al small{color:var(--muted);font-size:var(--fs-caption)}
  .ph-al em{font-style:normal;font:700 var(--fs-subhead) Oswald,sans-serif;font-variant-numeric:tabular-nums;color:#333}
  .ph-src{margin:0;padding:10px 20px 14px;border-top:1px solid var(--line);font-size:var(--fs-footnote);font-style:italic;color:#6e767f}
  @media (max-width:1100px){.ph-grid{grid-template-columns:1fr 1fr}.ph-grid>section:nth-child(2){grid-column:1/-1;grid-row:2;border-left:0;border-top:1px solid var(--line)}}
  @media (max-width:700px){.ph-grid{grid-template-columns:1fr}.ph-grid>section{border-left:0!important;border-top:1px solid var(--line)}.ph-grid>section:first-child{border-top:0}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js=r'''
/* ===== Elite Prospects: player bios + career, program history (saved Dec 4, 2026) ===== */
const EPD = '''+J(EPD)+r''';
const EPLOGO = '''+J(LOG)+r''';
function epBio(n){ const b = EPD.bio[n]; if (!b) return "";
  const it = [["Born", b.dob || b.born], ["Height", b.ht], [PEOPLE().find(o => o.n === +n)?.pos === "G" ? "Catches" : "Shoots", b.hand], ["Hometown", b.home]].filter(x => x[1]);
  return it.length ? `<div class="ep-bio">${it.map(([k, v]) => `<span><b>${k}</b>${esc(v)}</span>`).join("")}</div>` : ""; }
function epCareer(n){ const b = EPD.bio[n]; if (!b || !b.car || !b.car.length) return "";
  const head = b.gk ? "<th>Season</th><th>GP</th><th>GAA</th><th>SV%</th><th>SO</th><th>W-L-T</th>" : "<th>Season</th><th>GP</th><th>G</th><th>A</th><th>PTS</th><th>PIM</th>";
  const rows = b.car.map(r => `<tr class="${r[0] === "2026-27" ? "now" : ""}"><td>${r[0]}${/Hill-Murray/.test(r[1]) ? "" : `<small>${esc(r[1])}</small>`}</td>${r.slice(2).map(v => `<td>${esc(String(v))}</td>`).join("")}</tr>`).join("");
  return `<div class="pcd-cardx ep-car"><h3>Career ${b.url ? `<a href="${b.url}" target="_blank" rel="noopener">Elite Prospects ↗</a>` : ""}</h3><table><thead><tr>${head}</tr></thead><tbody>${rows}</tbody></table></div>`; }
(function renderHistory(){
  if (!document.getElementById("history")) return;
  const S = EPD.state.map(r => r[0].slice(5)).reverse ? EPD.state : [];
  $("#phBand").innerHTML = EPD.state.filter(r => /Champion|Final/.test(r[5])).map(r => `<div class="ph-ban${/Champion/.test(r[5]) ? "" : " f"}"><b>${r[0].slice(5)}</b><small>${/Champion/.test(r[5]) ? "State champions" : "State runner-up"}</small><span>${r[1]}-${r[2]} · ${r[3]}–${r[4]}</span></div>`).join("");
  const active = new Set(PLAYERS.map(p => p[1]).concat(GOALIES.map(g => g[1])));
  const tabs = [["pts", "Points", 2], ["g", "Goals", 2], ["a", "Assists", 2], ["season", "Best season", 2]];
  const show = k => { document.querySelectorAll("#phTabs button").forEach(b => b.setAttribute("aria-selected", b.dataset.k === k));
    const t = tabs.find(x => x[0] === k);
    $("#phLead").innerHTML = EPD.lead[k].map((r, i) => `<li class="${active.has(r[0]) ? "on" : ""}"><i>${i + 1}</i><span>${esc(r[0])}<small>${k === "season" ? esc(r[1]) : r[1] + " GP"}</small></span><b>${r[2]}</b></li>`).join(""); };
  $("#phTabs").innerHTML = tabs.map(([k, l]) => `<button type="button" role="tab" data-k="${k}">${l}</button>`).join("");
  $("#phTabs").addEventListener("click", e => { const b = e.target.closest("button"); if (b) show(b.dataset.k); }); show("pts");
  $("#phSeasons").innerHTML = `<thead><tr><th>Season</th><th>GP</th><th>W-L-T</th><th>GF</th><th>GA</th><th>Finish</th></tr></thead><tbody>${EPD.hist.map(r => `<tr class="${r[7] === "Champion" ? "ch" : ""}"><td>${r[0].replace(/^(\d{4})-\d{2}(\d{2})$/, "$1-$2")}</td><td>${r[1]}</td><td>${r[2]}-${r[3]}-${r[4]}</td><td>${r[5]}</td><td>${r[6]}</td><td>${r[7] === "Champion" ? "State champion" : esc(r[7])}</td></tr>`).join("")}</tbody>`;
  $("#phAlum").innerHTML = EPD.alum.map(r => `<li>${r[7] && EPLOGO[r[7]] ? `<img src="${EPLOGO[r[7]]}" alt="${esc(r[1])} logo">` : `<span class="nl">${esc(r[1].split(/\s+/).map(w => w[0]).join("").slice(0, 3))}</span>`}<span><b>${esc(r[0])}</b><small>${esc(r[1])} · ${esc(r[2])}</small></span><em>${r[6] != null ? r[6] + " pts" : ""}</em></li>`).join("");
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
# nav
s=s.replace('<a href="#gallery">Photos</a>\n      <a href="#schedule">Schedule</a>','<a href="#gallery">Photos</a>\n      <a href="#history">History</a>\n      <a href="#schedule">Schedule</a>')
# footer / sources
s=s.replace('<a href="https://www.instagram.com/hmgirlshockey/" target="_blank" rel="noopener">Instagram</a>','<a href="https://www.instagram.com/hmgirlshockey/" target="_blank" rel="noopener">Instagram</a>\n      <a href="'+CH+'" target="_blank" rel="noopener">MNHockey.TV</a>\n      <a href="'+EPD['team']+'" target="_blank" rel="noopener">Elite Prospects</a>',1)
open(P,'w').write(s); print('ep_mnh ok', len(bio))
