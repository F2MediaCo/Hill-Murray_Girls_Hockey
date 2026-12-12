# History tabs -> segmented slider (gold thumb glides between tabs)
P='v2.html'; s=open(P).read()
a='<div class="htab" role="tablist" aria-label="Program history">'
i=s.index(a)+len(a); j=s.index('</div>',i)
s=s[:i]+'<div class="htab-g"><span class="htab-th" aria-hidden="true"></span>'+s[i:j]+'</div>'+s[j:]
css='''
  /* history tabs: segmented slider */
  .htab-g{position:relative;display:flex;padding:5px;border-radius:999px;background:#06140d;border:1px solid rgba(255,255,255,.12);box-shadow:inset 0 2px 6px rgba(0,0,0,.5)}
  .htab-th{position:absolute;top:5px;bottom:5px;left:5px;width:0;border-radius:999px;background:linear-gradient(180deg,#f3dd9b,#d4b25a);box-shadow:0 4px 12px rgba(0,0,0,.4);transition:left .35s cubic-bezier(.3,1.25,.4,1),width .35s cubic-bezier(.3,1.25,.4,1)}
  .htab .htab-g button{position:relative;z-index:1;min-height:42px;padding:0 26px;border:0;border-radius:999px;background:transparent;color:#cfe3d7;letter-spacing:.12em;transition:color .25s}
  .htab .htab-g button:hover{background:transparent;color:#fff}
  .htab .htab-g button.on{background:transparent;color:#0c3a24}
  .htab:not(.rdy) .htab-g button.on{background:linear-gradient(180deg,#f3dd9b,#d4b25a)}
  @media (prefers-reduced-motion:reduce){.htab-th{transition:none}}
  @media (max-width:700px){.htab{display:flex!important;justify-content:center}.htab-g{width:100%;max-width:440px}.htab .htab-g button{flex:1;padding:0 4px;letter-spacing:.04em;font-size:12.5px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* history tabs: slider thumb */
(function(){const bar=document.querySelector(".htab"),g=bar&&bar.querySelector(".htab-g");if(!g)return;const th=g.querySelector(".htab-th");
 const place=()=>{const b=g.querySelector("button.on");if(!b||!b.offsetWidth)return;th.style.left=b.offsetLeft+"px";th.style.width=b.offsetWidth+"px";bar.classList.add("rdy")};
 new MutationObserver(place).observe(g,{subtree:true,attributes:true,attributeFilter:["class"]});
 addEventListener("resize",place);addEventListener("load",place);if(document.fonts)document.fonts.ready.then(place);
 if("IntersectionObserver"in window)new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting&&place())).observe(bar);place();
})();
'''
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
