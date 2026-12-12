# Games: drop the green meta bar on Last game; condense Next game to Last-game height with an expander for the detail modules
P='v2.html'; s=open(P).read()
a='''      <div class="nx-more" id="nxMore"></div>
      <details class="nx-share">'''
assert a in s
s=s.replace(a,'''      <div class="nx-exp" id="nxExp"><i></i><button type="button" class="nx-pill" id="nxBtn" aria-expanded="false" aria-controls="nxDrawer"><span>More on this game</span><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button><i></i></div>
      <div class="nx-drawer" id="nxDrawer"><div class="nx-dr-in">
      <div class="nx-more" id="nxMore"></div>
      <details class="nx-share">''',1)
# close the drawer after the share <details>
i=s.index('<details class="nx-share">'); j=s.index('</details>',i)+len('</details>')
s=s[:j]+'\n      <div class="nx-close"><button type="button" id="nxHide">Hide details <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 15l6-6 6 6"/></svg></button></div>\n      </div></div>'+s[j:]
css='''
  /* Last game: no meta bar */
  #results .lg-body > .hd{display:none}
  /* Next game: same height as Last game, details behind an expander */
  #preview .recap p{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
  .nx-exp{display:flex;align-items:center;gap:16px;padding:14px 22px 18px}
  .nx-exp>i{flex:1;height:1px;background:rgba(12,58,36,.18)}
  .nx-pill{flex:none;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 20px;border-radius:999px;border:1px solid rgba(12,58,36,.28);background:transparent;color:#0c3a24;font:600 var(--fs-subhead) "Source Sans 3",sans-serif;cursor:pointer;transition:background var(--dur-fast) var(--ease-out),border-color var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.nx-pill:hover{background:#fff;border-color:rgba(12,58,36,.5)}}
  .nx-pill svg{transition:transform var(--dur-base) var(--ease-out)}
  .nx-pill[aria-expanded=true] svg{transform:rotate(180deg)}
  .nx-pill:focus-visible{outline:2px solid #1d6b43;outline-offset:3px}
  .nx-drawer{display:grid;grid-template-rows:0fr;transition:grid-template-rows var(--dur-slow,.4s) var(--ease-out)}
  .nx-drawer.open{grid-template-rows:1fr}
  .nx-dr-in{overflow:hidden;min-height:0}
  .nx-drawer:not(.open) .nx-dr-in{visibility:hidden;transition:visibility 0s .4s}
  @media (prefers-reduced-motion:reduce){.nx-drawer,.nx-pill svg{transition:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* ===== Next game: "More on this game" pill opens the details drawer ===== */
(function(){
  const btn = document.getElementById("nxBtn"), d = document.getElementById("nxDrawer"), bar = document.getElementById("nxExp"); if (!btn || !d) return;
  const set = on => { btn.setAttribute("aria-expanded", on); d.classList.toggle("open", on); btn.querySelector("span").textContent = on ? "Less on this game" : "More on this game"; };
  btn.addEventListener("click", () => set(btn.getAttribute("aria-expanded") !== "true"));
  document.getElementById("nxHide")?.addEventListener("click", () => { set(false); const rm = matchMedia("(prefers-reduced-motion: reduce)").matches; scrollTo({top: bar.getBoundingClientRect().top + scrollY - 160, behavior: rm ? "auto" : "smooth"}); });
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs')
s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('nxc ok')
