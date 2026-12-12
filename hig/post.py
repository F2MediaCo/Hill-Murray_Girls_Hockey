# Postseason: MSHSL Section 4AA + State AA tournament dates added to the Schedule (calendar, list, day panel, print) plus a "Road to state" strip
P='v2.html'; s=open(P).read()
SEC='https://www.mshsl.org/tournaments/2027-section-4aa-hockey-girls-tournament'
ST='https://www.mshsl.org/tournaments/2027-state-class-aa-hockey-girls-tournament'

# 1. data rows: [id, start, end, title, location]  (all-day = date only; times in CST)
rows = '''const SE_SNAPSHOT = [
  ["ps1","2027-02-13","","Section 4AA quarterfinal","Higher seed's rink"],
  ["ps2","2027-02-16","","Section 4AA semifinal","Aldrich Arena"],
  ["ps3","2027-02-18","","Section 4AA final","Aldrich Arena"],
  ["ps4","2027-02-20","","State tournament seeding",""],
  ["ps5","2027-02-25","","State AA quarterfinals","Grand Casino Arena"],
  ["ps6","2027-02-26","","State AA semifinals","Grand Casino Arena"],
  ["ps7","2027-02-26","","State AA consolation semis","TRIA Rink"],
  ["ps8","2027-02-27T12:00:00-06:00","2027-02-27T14:00:00-06:00","State AA third place","Grand Casino Arena"],
  ["ps9","2027-02-27T19:00:00-06:00","2027-02-27T21:00:00-06:00","State AA championship","Grand Casino Arena"],
  ["ps10","2027-02-27","","State AA consolation final","TRIA Rink"]
];
const POST = {
  ps1:{n:"Quarterfinal at the higher seed's rink. Seeds and times set by the section.", u:"%s"},
  ps2:{n:"Semifinals at Aldrich Arena, Maplewood.", u:"%s"},
  ps3:{n:"Section championship at Aldrich Arena. Winner goes to state.", u:"%s"},
  ps4:{n:"MSHSL seeds the Class AA state bracket.", u:"%s"},
  ps5:{n:"Quarterfinals at 11 a.m., 1, 6 and 8 p.m.", u:"%s"},
  ps6:{n:"Semifinals at 6 and 8 p.m.", u:"%s"},
  ps7:{n:"Consolation semifinals at TRIA Rink, St. Paul.", u:"%s"},
  ps8:{n:"Third-place game.", u:"%s"},
  ps9:{n:"Class AA state championship.", u:"%s"},
  ps10:{n:"Consolation championship at TRIA Rink.", u:"%s"}
};''' % (SEC,SEC,SEC,ST,ST,ST,ST,ST,ST,ST)
a='const SE_SNAPSHOT = [];'; assert a in s; s=s.replace(a,rows,1)

a='const seOn = {game:true, tourney:true,'; assert a in s; s=s.replace(a,'const seOn = {post:true, game:true, tourney:true,',1)
a='const SE_KIND = {game:"Game",'; assert a in s; s=s.replace(a,'const SE_KIND = {post:"Postseason", game:"Game",',1)
a='function seCat(t){\n'; assert a in s; s=s.replace(a,a+'  if (/^(Section 4AA|State AA|State tournament)/.test(t)) return "post";\n',1)

# directions for the postseason rinks
a='const RINK_MAPQ = {'; assert a in s
s=s.replace(a,a+'"ALDRICH ARENA":"Aldrich Arena, 1850 White Bear Ave N, Maplewood","GRAND CASINO ARENA":"Grand Casino Arena, 199 W Kellogg Blvd, St. Paul","TRIA RINK":"TRIA Rink, 400 Wabasha St N, St. Paul",',1)

# 2. day panel: note + bracket link, no directions for "higher seed"
a='''      <div class="m">${ev.allDay ? "All day" : `${hm(ev.s)}–${hm(ev.e)}`}${ev.loc ? " · " + esc(/[a-z]/.test(ev.loc) ? ev.loc.replace(/, US$/, "") : pretty(ev.loc)) : ""}</div>
      <div class="a">${ev.c === "game" ? lbBtn(ev, ev.e < new Date()) : ""}${ev.loc ? `<a'''
assert a in s
s=s.replace(a,'''      <div class="m">${ev.c === "post" ? (ev.allDay ? "Time TBA" : hm(ev.s)) : ev.allDay ? "All day" : `${hm(ev.s)}–${hm(ev.e)}`}${ev.loc ? " · " + esc(/[a-z]/.test(ev.loc) ? ev.loc.replace(/, US$/, "") : pretty(ev.loc)) : ""}</div>
      ${POST[ev.id] ? `<div class="m">${esc(POST[ev.id].n)}</div>` : ""}
      <div class="a">${POST[ev.id] ? `<a class="btn pri" href="${POST[ev.id].u}" target="_blank" rel="noopener">MSHSL bracket</a>` : ""}${ev.c === "game" ? lbBtn(ev, ev.e < new Date()) : ""}${ev.loc && !/seed/i.test(ev.loc) ? `<a''',1)
a='`</ul><p class="src" style="margin-top:12px">Schedule from Strib Varsity (saved ${SNAP_DATE}).</p>`'; assert a in s
s=s.replace(a,'`</ul><p class="src" style="margin-top:12px">${items.some(ev => ev.c === "post") ? "Postseason dates from MSHSL; Hill-Murray plays only if it advances." : `Schedule from Strib Varsity (saved ${SNAP_DATE}).`}</p>`',1)

# 3. list + full-season views: add postseason rows after the games
a='''  $("#games").innerHTML = html;
}'''; assert a in s
s=s.replace(a,'''  const ps = SE.filter(ev => ev.c === "post" && (state.view === "season" || monthKey(ev.allDay ? new Date(ev.s + "T18:00:00Z") : ev.s) === state.month));
  for (const ev of ps) {
    const d = ev.allDay ? new Date(ev.s + "T18:00:00Z") : ev.s, m = fmt(d,{month:"long",year:"numeric"});
    if (state.view === "season" && m !== lastM) { html += `<li class="month">${m}</li>`; lastM = m; }
    html += `<li class="game post" data-day="${ymd(d)}" tabindex="0" role="button">
      <div class="date"><b>${fmt(d,{month:"short",day:"numeric"})}</b><small>${fmt(d,{weekday:"short"})}</small></div>
      <div class="ha ps">${/^Section/.test(ev.label) ? "SECTION" : "STATE"}</div>
      <div class="opp"><span class="ps-ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4zM17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/></svg></span><div style="min-width:0"><div class="nm">${esc(ev.label)}</div><div class="rk">${esc(ev.loc || "MSHSL")}</div></div></div>
      <div class="res"><span class="tm2">${ev.allDay ? "TBA" : fmt(ev.s,{hour:"numeric",minute:"2-digit"})}</span></div>
      <div class="rowacts"></div>
    </li>`;
  }
  if (!arr.length && !ps.length) html = `<li class="empty">No games this month.</li>`;
  $("#games").innerHTML = html;
}''',1)
a='''  if (!arr.length) { $("#games").innerHTML = `<li class="empty">No games this month.</li>`; return; }
  let lastM = "", html = "";'''
assert a in s; s=s.replace(a,'  let lastM = "", html = "";',1)

# 4. "Road to state" strip above the calendar
strip='''<div class="rts" id="roadState" aria-label="Postseason path">
          <div class="rts-hd"><img class="rts-lg" src="MSHSL_LOGO_URI" alt="MSHSL"><div><b>Road to state</b><span>Class AA · Section 4 · MSHSL</span></div></div>
          <ol class="rts-steps">
            <li><a href="%s" target="_blank" rel="noopener"><i></i><small>Section QF</small><b>Feb 13</b><span>Higher seed</span></a></li>
            <li><a href="%s" target="_blank" rel="noopener"><i></i><small>Section SF</small><b>Feb 16</b><span>Aldrich Arena</span></a></li>
            <li><a href="%s" target="_blank" rel="noopener"><i></i><small>Section final</small><b>Feb 18</b><span>Aldrich Arena</span></a></li>
            <li class="st"><a href="%s" target="_blank" rel="noopener"><i></i><small>State QF</small><b>Feb 25</b><span>Grand Casino Arena</span></a></li>
            <li class="st"><a href="%s" target="_blank" rel="noopener"><i></i><small>State SF</small><b>Feb 26</b><span>Grand Casino Arena</span></a></li>
            <li class="st fin"><a href="%s" target="_blank" rel="noopener"><i></i><small>State final</small><b>Feb 27 · 7 p.m.</b><span>Grand Casino Arena</span></a></li>
          </ol>
          <p class="rts-note">Dates from MSHSL. Section seeds and times are set in February. State streams on <a href="https://nspn.tv/MSHSL" target="_blank" rel="noopener">NSPN</a> (quarterfinals) and <a href="https://prep45.com/" target="_blank" rel="noopener">Prep45</a> (semifinals and final).</p>
        </div>
        <div id="calv"></div>''' % (SEC,SEC,SEC,ST,ST,ST)
strip=strip.replace("MSHSL_LOGO_URI", open('logos/mshsl_mark.uri').read())
a='        <div id="calv"></div>'; assert a in s; s=s.replace(a,strip,1)

css='''
  /* postseason */
  .se-i.c-post:before{background:#c99a2e;width:7px;height:7px;border-radius:50%}
  .se-i.c-post{color:#6b4e0e;font-weight:600}
  .tile.home .se-i.c-post,.tile.away .se-i.c-post{color:inherit}
  .dlist .k.c-post{background:#fbf1d9;color:#6b4e0e}
  .games li.post{background:#fffaf0}
  .games li.post .ha.ps{background:#fbf1d9;color:#6b4e0e;border-color:transparent}
  .ps-ic{flex:none;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:#fbf1d9;color:#8a6412}
  .rts{margin:0 0 16px;padding:18px 22px 14px;border-radius:16px;background:linear-gradient(120deg,#032845,#00467f);color:#fff}
  .rts-hd{display:flex;align-items:center;gap:12px;margin-bottom:18px}
  .rts-lg{width:46px;height:46px;object-fit:contain;flex:none;background:#fff;border-radius:50%;padding:6px;box-sizing:border-box;box-shadow:0 0 0 2px #c6ac76}
  .rts-hd>div{display:flex;flex-direction:column}
  .rts-hd b{font:700 var(--fs-title-3) "Source Sans 3",sans-serif;letter-spacing:.02em;text-transform:uppercase;line-height:1.1}
  .rts-hd span{font-size:var(--fs-footnote);color:#c6ac76}
  .rts-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,1fr);position:relative}
  .rts-steps:before{content:"";position:absolute;left:8px;right:8px;top:7px;height:2px;background:rgba(198,172,118,.45)}
  .rts-steps li{position:relative;min-width:0}
  .rts-steps a{display:flex;flex-direction:column;gap:1px;min-height:44px;padding:24px 8px 4px 0;color:#fff;text-decoration:none;border-radius:8px}
  .rts-steps i{position:absolute;top:0;left:0;width:16px;height:16px;border-radius:50%;background:#032845;border:2px solid #c6ac76;box-sizing:border-box;transition:transform var(--dur-fast) var(--ease-out)}
  .rts-steps li.st i{background:#c6ac76}
  .rts-steps li.fin i{width:22px;height:22px;top:-3px;left:-3px;box-shadow:0 0 0 4px rgba(198,172,118,.25)}
  @media (hover:hover){.rts-steps a:hover i{transform:scale(1.15)}.rts-steps a:hover b{text-decoration:underline;text-underline-offset:3px;text-decoration-color:#c6ac76}}
  .rts-steps a:focus-visible{outline:2px solid #c6ac76;outline-offset:2px}
  .rts-steps small{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#c6ac76}
  .rts-steps b{font:700 var(--fs-headline) "Source Sans 3",sans-serif}
  .rts-steps span{font-size:var(--fs-caption);color:#c9d5e3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .rts-note{margin:12px 0 0;padding-top:10px;border-top:1px solid rgba(255,255,255,.14);font-size:var(--fs-caption);font-style:italic;color:#b7c4d4}
  .rts-note a{color:#e4d6b4}
  @media (max-width:900px){.rts-steps{grid-template-columns:repeat(3,1fr);row-gap:14px}.rts-steps:before{display:none}
    .rts-steps li:before{content:"";position:absolute;left:8px;right:0;top:7px;height:2px;background:rgba(198,172,118,.45)}.rts-steps li:nth-child(3n):before{right:auto;width:0}}
  @media (max-width:520px){.rts{padding:16px}.rts-steps{grid-template-columns:repeat(2,1fr)}.rts-steps li:nth-child(3n):before{right:0;width:auto}.rts-steps li:nth-child(2n):before{right:auto;width:0}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('post ok')
