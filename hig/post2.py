# Postseason tiles on the calendar: MSHSL-blue tile (like a game tile) with the MSHSL logo
P='v2.html'; s=open(P).read()
URI=open('logos/mshsl_mark.uri').read()
a='const POST = {'; assert a in s
s=s.replace(a,'''const MSHSL_LOGO = "%s";
const PS_SHORT = {ps1:"Section QF", ps2:"Section SF", ps3:"Section final", ps5:"State QF", ps6:"State SF", ps9:"State final"};
const PS_RANK = {ps9:9, ps6:6, ps5:5, ps3:3, ps2:2, ps1:1};
%s''' % (URI,a),1)

a='''    const seHtml = items.length ? `<ul class="se">${items.slice(0, MAX).map(ev =>'''
assert a in s
s=s.replace(a,'''    const pp = !gs && items.filter(ev => PS_SHORT[ev.id]).sort((x, y) => PS_RANK[y.id] - PS_RANK[x.id])[0];
    const rest = pp ? items.filter(ev => ev !== pp) : items;
    const seHtml = rest.length ? `<ul class="se">${rest.slice(0, MAX).map(ev =>''',1)
a='${items.length > MAX ? `<li class="se-more">+${items.length - MAX} more</li>` : ""}</ul>` : "";'
assert a in s
s=s.replace(a,'${rest.length > MAX ? `<li class="se-more">+${rest.length - MAX} more</li>` : ""}</ul>` : "";',1)
a='    if (!gs) { html += `<div class="tile${past?" past":""}'
assert a in s
s=s.replace(a,'''    if (pp) { html += `<div class="tile game mshsl${isToday?" today":""}" data-day="${key}" tabindex="0" role="button" aria-label="${esc(fmt(new Date(Date.UTC(y, m-1, d, 18)),{weekday:"long",month:"long",day:"numeric"}) + ": " + pp.label + (pp.allDay ? ", time TBA" : ", " + hm(pp.s)))}">
      <span class="dn">${d}</span><div class="clogo"><img src="${MSHSL_LOGO}" alt=""></div>
      <div class="tr">${pp.allDay ? "TBA" : fmt(pp.s,{hour:"numeric",minute:"2-digit"})}</div>
      <div class="ta">${PS_SHORT[pp.id]}</div>${seHtml}</div>`; continue; }
'''+a,1)

# list rows: MSHSL logo instead of trophy
a='<span class="ps-ic" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4zM17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/></svg></span>'
assert a in s
s=s.replace(a,'<span class="ps-ic" aria-hidden="true"><img src="${MSHSL_LOGO}" alt=""></span>',1)

css='''
  /* postseason tiles: MSHSL blue */
  .tile.mshsl{background:linear-gradient(165deg,#032845 0%,#00467f 100%);color:#fff;border:0}
  .tile.mshsl .dn{color:#c6ac76}
  .tile.mshsl .clogo{border-color:#c6ac76;background:#fff;padding:7px}
  .tile.mshsl .clogo img{width:100%;height:100%;object-fit:contain}
  .tile.mshsl .ta{color:#e4d6b4;font-weight:600}
  .tile.mshsl .se{border-top-color:rgba(198,172,118,.35)}
  .tile.mshsl .se-i,.tile.mshsl .se-i.c-post{color:#dfe7f0;font-weight:400}
  .tile.mshsl .se-i.c-post:before{background:#c6ac76}
  .tile.mshsl.today{box-shadow:0 0 0 3px #c6ac76}
  .ps-ic{background:#fff !important;border:1px solid #d9e1ea;padding:5px;box-sizing:border-box}
  .ps-ic img{width:100%;height:100%;object-fit:contain}
  @media print{.tile.mshsl{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('post2 ok')
