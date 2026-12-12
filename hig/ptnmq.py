# Data & video partners -> scrolling logo marquee (option 5)
import re
P='v2.html'; s=open(P).read()
m=re.search(r'<section class="orgs ptn".*?</section>',s,re.S)
items=re.findall(r'<a class="ptn-c (\w+)" href="([^"]+)"[^>]*><span class="ptn-lg"><img src="([^"]+)" alt="([^"]+)"></span><b>[^<]*<span[^>]*>[^<]*</span></b><small>([^<]*)</small>',m.group())
assert len(items)==4,len(items)
H={'mshsl':58,'strib':26,'mnh':38,'ep':44}
def row(hidden):
    at=' aria-hidden="true"' if hidden else ''
    ti=' tabindex="-1"' if hidden else ''
    return f'<ul class="pmq-set"{at}>'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener"{ti} title="{n}: {d}"><img src="{img}" alt="{"" if hidden else n}" style="height:{H[c]}px"></a></li><li class="pmq-st" aria-hidden="true">✦</li>' for c,u,img,n,d in items)+'</ul>'
new=f'''<section class="pmq" aria-labelledby="pmqH">
  <span class="pmq-k" id="pmqH">Data &amp; video partners</span>
  <div class="pmq-vp"><div class="pmq-t">{row(False)}{row(True)}{row(True)}{row(True)}</div></div>
</section>'''
s=s[:m.start()]+new+s[m.end():]
css='''
  /* partners marquee */
  .pmq{background:#0b0f0d;padding:28px 0 30px;border-top:1px solid #1f2724;overflow:hidden}
  .pmq-k{display:block;text-align:center;margin-bottom:18px;font:700 12px "Source Sans 3",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#d4b25a}
  .pmq-vp{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
  .pmq-t{display:flex;width:max-content}
  .pmq-set{list-style:none;margin:0;padding:0;display:flex;align-items:center}
  .pmq-set li{display:flex;align-items:center;padding:0 34px}
  .pmq-set a{display:flex;align-items:center;min-height:64px;opacity:.9;transition:opacity .2s,transform .2s}
  .pmq-set a:hover{opacity:1;transform:scale(1.05)}
  .pmq-set a:focus-visible{outline:2px solid #d4b25a;outline-offset:6px;border-radius:6px}
  .pmq-st{color:#d4b25a;font-size:20px;padding:0 4px!important}
  @media (prefers-reduced-motion:no-preference){
    .pmq-t{animation:pmq 34s linear infinite}
    .pmq:hover .pmq-t,.pmq:focus-within .pmq-t{animation-play-state:paused}
  }
  @keyframes pmq{to{transform:translateX(-25%)}}
  @media (prefers-reduced-motion:reduce){.pmq-t{width:auto;justify-content:center;flex-wrap:wrap}.pmq-set[aria-hidden]{display:none}.pmq-vp{-webkit-mask-image:none;mask-image:none}.pmq-st:last-child{display:none}}
  @media (max-width:700px){.pmq-set li{padding:0 22px}.pmq-set img{transform:scale(.8)}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
