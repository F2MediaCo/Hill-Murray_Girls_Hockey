# Footer option 8: sign-off statement + link list; sources & credits open full-width below
import re
P='v2.html'; s=open(P).read()
m=re.search(r'<footer>.*?</footer>',s,re.S); F=m.group()
links=re.findall(r'<a href="([^"]+)" target="_blank" rel="noopener">([^<]+)</a>',re.search(r'<nav class="ft-links".*?</nav>',F,re.S).group())
inner=re.search(r'<details id="ftSrc">.*?</summary>(.*)</details>',F,re.S).group(1)
n=re.search(r'(\d+) sources',F).group(1)
note=re.search(r'<span id="srcNote">.*?</span>',F).group()
ARW='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHV='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SH={'Strib Varsity team page':'Strib Varsity','MN Girls Hockey Hub history':'MN Girls Hockey Hub'}
lk=''.join(f'<a href="{u}" target="_blank" rel="noopener"><span>{SH.get(t,t)}</span>{ARW}</a>' for u,t in links)
new=f'''<footer class="f8">
  <div class="wrap f8-w">
    <div class="f8-l"><span class="b-img b-cg" style="width:48px;height:48px" role="img" aria-label="Hill-Murray Pioneers"></span>
      <p class="f8-q">Once a Pioneer,<br><span>always a Pioneer.</span></p>
      <p class="f8-s">Hill-Murray girls varsity hockey · schedules, stats, history and alumni.</p></div>
    <nav class="f8-lk" aria-label="Team links">{lk}<button type="button" id="ftSrcB" aria-expanded="false" aria-controls="ftSrcP"><span>Sources &amp; credits <small>({n})</small></span>{CHV}</button></nav>
  </div>
  <div class="wrap f8-src" id="ftSrcP" hidden>{inner}</div>
  <div class="wrap f8-bot"><span>Unofficial fan page. Times, rinks and results follow Strib Varsity.</span>{note}</div>
</footer>'''
s=s[:m.start()]+new+s[m.end():]
css='''
  /* footer: sign-off + link list */
  footer.f8{padding:0;background:#0b0f0d;color:#cfd6d2}
  footer.f8::before{display:none}
  .f8-w{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start;padding-top:44px;padding-bottom:28px}
  .f8-q{margin:16px 0 8px;font:700 clamp(28px,3.4vw,38px)/1.02 Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .f8-q span{color:#d4b25a}
  .f8-s{margin:0;max-width:420px;color:#9aa5a0;font-size:14.5px;line-height:1.5}
  .f8-lk{display:grid;grid-template-columns:1fr 1fr;column-gap:28px}
  .f8-lk a,.f8-lk button{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:48px;padding:0 2px;border:0;border-bottom:1px solid #1f2724;background:none;
    color:#e6ece9;font:600 15px "Source Sans 3",sans-serif;text-decoration:none;text-align:left;cursor:pointer}
  .f8-lk svg{flex:none;width:16px;height:16px;color:#d4b25a;transition:transform .2s}
  .f8-lk a:hover,.f8-lk button:hover{color:#fff}.f8-lk a:hover svg{transform:translate(2px,-2px)}
  .f8-lk a:focus-visible,.f8-lk button:focus-visible{outline:3px solid #d4b25a;outline-offset:2px;border-radius:4px}
  .f8-lk button small{color:#9aa5a0;font-weight:600}
  .f8-lk button[aria-expanded="true"] svg{transform:rotate(180deg)}
  .f8-src{border-top:1px solid #1f2724;padding-top:18px}.f8-src[hidden]{display:none!important}
  @media (prefers-reduced-motion:no-preference){.f8-src:not([hidden]){animation:lwxIn .35s ease}}
  .f8-bot{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;border-top:1px solid #1f2724;padding-top:14px;padding-bottom:22px;font-size:12.5px;color:#7f8a85}
  @media (max-width:760px){.f8-w{grid-template-columns:1fr;gap:24px;padding-top:34px}.f8-lk{column-gap:18px}.f8-lk a,.f8-lk button{font-size:14px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* footer sources toggle */
(function(){const b=document.getElementById("ftSrcB"),p=document.getElementById("ftSrcP");if(!b||!p)return;
 b.addEventListener("click",()=>{const on=b.getAttribute("aria-expanded")!=="true";b.setAttribute("aria-expanded",on);p.hidden=!on;if(on)p.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"nearest"})});
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
