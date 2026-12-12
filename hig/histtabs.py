# History: Raise the Banners always shown; everything else behind 4 tabs (Championships · Eras · Legends · Alumni)
import re
P='v2.html'; s=open(P).read()
def grab(start_pat):
    """cut a top-level block inside .hx starting at start_pat (balanced <div>)"""
    global s
    i=s.index(start_pat); d=0
    for m in re.finditer(r'<div\b|</div>',s[i:]):
        d+=1 if m.group()=='<div' else -1
        if d==0: j=i+m.end(); break
    blk=s[i:j]; s=s[:i]+s[j:]; return blk
G={}
G['T']=grab('<div class="ht" id="hxT">')
G['G']=grab('<div class="sg" id="hxG"')
G['LB']=grab('<div class="sg-lb" id="sgLb"')
G['N']=grab('<div class="hnum" id="hxN"')
G['E']=grab('<div class="he-w">')
G['L']=grab('<div class="hl" id="hxL">')
G['W']=grab('<div class="ws" id="hxW">')
G['W']=''  # replaced by the Medals beyond Minnesota wall in Legends (legmore.py)
G['C']=grab('<div class="hc" id="hxC">')
G['A']=grab('<div class="ha" id="hxA">')
G['LW']=grab('<div class="lw" id="hxLW">')
tabs=[('champ','<span class="tl">Championships</span><span class="ts">Titles</span>',['T','G']),('eras','Eras',['N','E','C']),('legends','Legends',['L','W']),('alumni','Alumni',['A','LW'])]
bar='<div class="htab" role="tablist" aria-label="Program history">'+''.join(f'<button type="button" role="tab" id="htab-{k}" aria-controls="hpan-{k}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}"{" class=on" if i==0 else ""}>{t}</button>' for i,(k,t,_) in enumerate(tabs))+'</div>'
pans=''.join(f'<div class="hpan" id="hpan-{k}" role="tabpanel" aria-labelledby="htab-{k}"{"" if i==0 else " hidden"}>'+''.join(G[x] for x in parts)+'</div>' for i,(k,t,parts) in enumerate(tabs))
a='<details class="hx-more">'; k=s.index(a,s.index('id="hxR"'))
s=s[:k]+bar+pans+G['LB']+s[k:]
css='''
  /* history tabs */
  .htab{position:sticky;top:68px;z-index:6;display:flex;justify-content:center;gap:8px;flex-wrap:wrap;padding:14px 16px;background:#08291a;border-top:1px solid rgba(212,178,90,.3);border-bottom:1px solid rgba(255,255,255,.08)}
  .htab button{min-height:44px;padding:0 20px;border-radius:999px;border:1px solid rgba(243,221,155,.4);background:transparent;color:#f3dd9b;font:700 14px "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;cursor:pointer;transition:background .2s,color .2s}
  .htab button:hover{background:rgba(243,221,155,.12)}
  .htab button.on{background:#d4b25a;border-color:#d4b25a;color:#0c3a24}
  .htab button:focus-visible{outline:3px solid #fff;outline-offset:2px}
  .htab{scroll-margin-top:68px}@media (max-width:700px){.htab{scroll-margin-top:110px}}
  .hpan[hidden]{display:none!important}
  @media (prefers-reduced-motion:no-preference){.hpan:not([hidden]){animation:lwxIn .35s ease}}
  .htab .ts{display:none}
  @media (max-width:700px){.htab{top:110px;display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:10px 8px}.htab button{padding:0 4px;font-size:12.5px;letter-spacing:.03em}.htab .tl{display:none}.htab .ts{display:inline}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* history tabs */
(function(){const bar=document.querySelector(".htab");if(!bar)return;const bs=[...bar.querySelectorAll("button")];
 const show=(b,focus)=>{bs.forEach(x=>{const on=x===b;x.classList.toggle("on",on);x.setAttribute("aria-selected",on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute("aria-controls")).hidden=!on});
  if(focus)b.focus();const p=document.getElementById(b.getAttribute("aria-controls"));
  p.querySelectorAll(".hc,.ws,.lw,.ha,.ht,.sg,.hl,.hnum").forEach(e=>e.classList.add("go"));
  const r=bar.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.6)bar.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});
  dispatchEvent(new Event("resize"))};
 bar.addEventListener("click",e=>{const b=e.target.closest("button");if(b)show(b)});
 bar.addEventListener("keydown",e=>{const i=bs.indexOf(document.activeElement);if(i<0)return;let n=null;if(e.key==="ArrowRight")n=bs[(i+1)%bs.length];if(e.key==="ArrowLeft")n=bs[(i-1+bs.length)%bs.length];if(e.key==="Home")n=bs[0];if(e.key==="End")n=bs[bs.length-1];if(n){e.preventDefault();show(n,true)}});
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
# Full records -> bottom of the Legends tab
s=open(P).read()
i=s.index('<details class="hx-more">'); j=s.index('</details>',i)+len('</details>')
blk=s[i:j]; s=s[:i]+s[j:]
k=s.index('id="hpan-legends"'); e=s.index('<div class="hpan" id="hpan-alumni"',k)
s=s[:e]+'</div>'+s[e:] if False else s
# insert just before the closing </div> of the legends panel (the char sequence right before alumni panel)
cl=s.rindex('</div>',k,e)
s=s[:cl]+blk+s[cl:]
open(P,'w').write(s)
