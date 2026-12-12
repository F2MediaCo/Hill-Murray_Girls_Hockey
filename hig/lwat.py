# Move the Alumni tracker into "Where Pioneers have played" as an expandable panel at the bottom
import re
P='v2.html'; s=open(P).read()
i=s.index('<div class="at" id="hxAT">')
# find matching close of the hxAT div
d=0;j=i
for m in re.finditer(r'<div\b|</div>',s[i:]):
    d+=1 if m.group()=='<div' else -1
    if d==0: j=i+m.end(); break
at=s[i:j]; s=s[:i]+s[j:]
n=at.count('<tr data-l=')
btn=f'<div class="lwx"><button type="button" class="lwx-b" id="lwxB" aria-expanded="false" aria-controls="lwxP"><span>Alumni tracker</span><small>{n} Pioneers · class by class</small><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div><div class="lwx-p" id="lwxP" hidden>{at}</div>'
a='<p class="lw-n">'; k=s.index(a,s.index('id="hxLW"')); s=s[:k]+btn+s[k:]
css='''
  /* alumni tracker drawer inside the logo collage */
  .lwx{display:flex;align-items:center;gap:16px;margin:22px 0 4px}
  .lwx::before,.lwx::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,rgba(212,178,90,.6))}
  .lwx::after{background:linear-gradient(270deg,transparent,rgba(212,178,90,.6))}
  .lwx-b{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 20px 0 24px;border-radius:999px;border:1.5px solid #d4b25a;background:rgba(0,0,0,.18);color:#fff;cursor:pointer;
    font:700 15px "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;transition:background .2s,color .2s}
  .lwx-b small{font:600 12.5px "Source Sans 3",sans-serif;letter-spacing:0;text-transform:none;color:#cfe0d6}
  .lwx-b svg{width:20px;height:20px;color:#d4b25a;transition:transform .3s}
  .lwx-b:hover{background:#d4b25a;color:#0c3a24}.lwx-b:hover small,.lwx-b:hover svg{color:#0c3a24}
  .lwx-b[aria-expanded="true"] svg{transform:rotate(180deg)}
  .lwx-b:focus-visible{outline:3px solid #fff;outline-offset:3px}
  .lwx-p{margin-top:16px}.lwx-p[hidden]{display:none!important}
  .lwx-p .at{color:#1d2a23;text-align:left;border-radius:14px;box-shadow:0 10px 26px rgba(0,0,0,.35)}
  @media (prefers-reduced-motion:no-preference){.lwx-p:not([hidden]){animation:lwxIn .35s ease}}
  @keyframes lwxIn{from{opacity:0;transform:translateY(-8px)}}
  @media (max-width:700px){.lwx{gap:10px}.lwx-b{padding:0 14px 0 16px;font-size:13.5px}.lwx-b small{display:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* alumni tracker drawer */
(function(){const b=document.getElementById("lwxB"),p=document.getElementById("lwxP");if(!b||!p)return;
 b.addEventListener("click",()=>{const on=b.getAttribute("aria-expanded")!=="true";b.setAttribute("aria-expanded",on);p.hidden=!on;if(on)p.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"nearest"})});
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
