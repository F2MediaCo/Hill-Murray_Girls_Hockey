# Universal game action grid (drawer, Next game, Last game): Watch · Calendar/Photos · Directions · Share · Details/Box score; unavailable = greyed
P='v2.html'; s=open(P).read()
helper=r'''
/* universal game action grid */
const ICON_BOX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 10v10"/></svg>';
const ICON_INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/></svg>';
const ICON_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>';
function gameActs(g, where){
  const ic = s => s.replace("<svg", '<svg width="18" height="18"');
  const off = (icon, label, why) => `<span class="ga-b off" aria-disabled="true" title="${why}">${ic(icon)}<span>${label}<small>${why}</small></span></span>`;
  const u = lbUrl(g), watch = u ? `<a class="ga-b" href="${esc(u)}" target="_blank" rel="noopener">${ic(ICON_PLAY)}<span>${g.done ? "Replay" : "Watch live"}<small>MNHockey.TV</small></span></a>` : off(ICON_PLAY, g.done ? "Replay" : "Watch live", "No stream listed");
  const cal = !g.done && g.date > new Date() ? `<button type="button" class="ga-b pri" data-ics="${g.id}">${ic(ICON.cal)}<span>Add to calendar</span></button>`
    : g.ours && g.done ? `<a class="ga-b" href="${IG_URL}" target="_blank" rel="noopener">${ic(ICON_IG)}<span>Photos<small>Instagram</small></span></a>` : off(ICON.cal, "Add to calendar", "Game played");
  const dir = g.loc ? `<a class="ga-b" href="${mapsUrl(g.loc)}" target="_blank" rel="noopener">${ic(ICON.map)}<span>Directions</span></a>` : off(ICON.map, "Directions", "Rink TBA");
  const sh = `<button type="button" class="ga-b" data-share="${g.id}">${ic(ICON.share)}<span>Share</span></button>`;
  const last = where === "drawer" ? `<a class="ga-b wide" href="${STRIB_GAME(g.id)}" target="_blank" rel="noopener">${ic(ICON_BOX)}<span>Box score on Strib ↗</span></a>`
    : `<button type="button" class="ga-b wide" data-open="${g.id}">${ic(ICON_INFO)}<span>${g.done ? "Full game details" : "Game details"}</span></button>`;
  return `<div class="ga">${watch}${cal}${g.done ? "" : dir + sh}${last}</div>`;
}
'''
a='const ICON_PLAY = '; i=s.index(a); j=s.index('\n',i)+1
s=s[:j]+helper+s[j:]
# drawer
i=s.index('    <div class="actions" style="justify-content:flex-start">\n      ${lbBtn(g, g.done)}'); j=s.index('</div>`;',i)+len('</div>')
s=s[:i]+'    ${gameActs(g, "drawer")}'+s[j:]
# next game panel
a='<div class="actions" style="justify-content:flex-start">${lbBtn(nx, false)}<button class="btn pri" data-ics="${nx.id}">'
i=s.index(a); j=s.index('</div>',s.index('Game details</button>',i))+len('</div>')
s=s[:i]+'${gameActs(nx, "panel")}'+s[j:]
# last game
a='<div class="actions" style="justify-content:flex-start">${lbBtn(lg, true)}${igBtn()}<button class="btn" data-open="${lg.id}">Full game details</button></div>'
assert a in s; s=s.replace(a,'${gameActs(lg, "panel")}',1)
css='''
  /* universal game action grid */
  .ga{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px;max-width:440px}
  .ga-b{display:flex;align-items:center;gap:10px;min-height:48px;padding:8px 14px;border:1px solid var(--line);border-radius:12px;background:#fff;color:var(--ink);font:700 var(--fs-footnote) "Source Sans 3",sans-serif;text-decoration:none;text-align:left;cursor:pointer;transition:background var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out)}
  .ga-b svg{flex:none;color:var(--green-50,#1d6b43)}
  .ga-b>span{display:flex;flex-direction:column;line-height:1.15;min-width:0}
  .ga-b small{font-weight:600;font-size:11.5px;color:var(--muted)}
  @media (hover:hover){.ga-b:not(.off):hover{border-color:#1d6b43;background:#f4f8f6}}
  .ga-b:focus-visible{outline:2px solid #1d6b43;outline-offset:2px}
  .ga-b.pri{background:#1d6b43;border-color:#1d6b43;color:#fff}.ga-b.pri svg{color:#fff}
  @media (hover:hover){.ga-b.pri:hover{background:#17573a;border-color:#17573a}}
  .ga-b.wide{grid-column:1/-1;justify-content:center}
  .ga-b.off{background:#f3f4f4;border-style:dashed;color:#8a9298;cursor:not-allowed}.ga-b.off svg{color:#a8afb4}.ga-b.off small{color:#8a9298}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('acts ok')
