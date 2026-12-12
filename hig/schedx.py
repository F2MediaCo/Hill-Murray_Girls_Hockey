# "Full schedule": a quiet centred button under Coming up next that expands the Schedule (calendar view) in place
P='v2.html'; s=open(P).read()
a='<div class="upc2-hd"><h2>Coming up next</h2><a href="#schedule">Full schedule →</a></div>'; assert a in s
s=s.replace(a,'<div class="upc2-hd"><h2>Coming up next</h2></div>',1)
a='<div class="ua-row" id="upcRow" role="list"></div>'; assert a in s
s=s.replace(a,a+'''
    <div class="fsx-more"><button type="button" class="fsx-full" id="schBtn" aria-expanded="false" aria-controls="schDrawer"><span>Full schedule</span><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button></div>''',1)
# drawer directly after the Coming up section
i=s.index('<section class="upc2" id="upcoming"'); j=s.index('</section>',i)+len('</section>')
s=s[:j]+'\n<div class="sch-drawer" id="schDrawer"><div class="sch-dr-in"><div class="wrap"></div></div></div>'+s[j:]
# nav: Schedule now sits right after Overview
s=s.replace('\n      <a href="#schedule">Schedule</a>','',1)
s=s.replace('<a href="#overview" class="on">Overview</a>','<a href="#overview" class="on">Overview</a>\n      <a href="#schedule">Schedule</a>',1)
css='''
  /* ---- Full schedule drawer ---- */
  .upc2{padding-bottom:28px}
  .fsx-more{display:flex;align-items:center;gap:16px;margin-top:22px}.fsx-more::before,.fsx-more::after{content:"";flex:1;height:1px;background:rgba(12,58,36,.18)}
  .fsx-full{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 22px;border-radius:var(--r-pill);border:1px solid rgba(12,58,36,.28);background:transparent;color:#0c3a24;flex:none;font:600 var(--fs-subhead) "Source Sans 3",sans-serif;cursor:pointer;transition:background var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out);--press:.97}
  @media (hover:hover){.fsx-full:hover{background:#fff;border-color:rgba(12,58,36,.5)}}
  .fsx-full svg{transition:transform var(--dur-base) var(--ease-out)}
  .fsx-full[aria-expanded=true] svg{transform:rotate(180deg)}
  .fsx-full:focus-visible{outline:2px solid #1d6b43;outline-offset:3px}
  .sch-drawer{display:grid;grid-template-rows:0fr;background:#eef1ef;transition:grid-template-rows .55s cubic-bezier(.2,.8,.2,1)}
  .sch-drawer.open{grid-template-rows:1fr}
  .sch-dr-in{overflow:hidden;min-height:0}
  .sch-drawer .wrap{padding-bottom:36px}
  .sch-drawer #schedule{margin:0;opacity:0;transform:translateY(-12px);transition:opacity .4s ease .1s,transform .5s cubic-bezier(.2,.8,.2,1) .05s}
  .sch-drawer.open #schedule{opacity:1;transform:none}
  .sch-drawer:not(.open) .sch-dr-in{visibility:hidden;transition:visibility 0s .55s}
  @media (prefers-reduced-motion:reduce){.sch-drawer,.sch-drawer #schedule,.fsx-full svg{transition:none}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js=r'''
/* ===== Full schedule: expands below Coming up next, opening on the calendar ===== */
(function schedDrawer(){
  const dr = document.getElementById("schDrawer"), btn = document.getElementById("schBtn"), sc = document.getElementById("schedule");
  if (!dr || !btn || !sc) return;
  dr.querySelector(".wrap").append(sc);
  const setView = v => { const b = document.querySelector(`#vtabs button[data-v="${v}"]`); if (b && !b.classList.contains("on")) b.click(); };
  const open = (scroll) => { if (!dr.classList.contains("open")) { setView("cal"); dr.classList.add("open"); btn.setAttribute("aria-expanded", "true"); btn.querySelector("span").textContent = "Hide schedule"; }
    if (scroll) setTimeout(() => sc.scrollIntoView({behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start"}), 120); };
  const close = () => { dr.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.querySelector("span").textContent = "Full schedule"; };
  btn.addEventListener("click", () => dr.classList.contains("open") ? close() : open(false));
  document.addEventListener("click", e => { const a = e.target.closest('a[href="#schedule"]'); if (!a) return; e.preventDefault(); open(true); }, true);
  if (location.hash === "#schedule") open(true);
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('schedx ok')
