# Move "Medals beyond Minnesota" to just before Program records; collapse Season by season
import re
P='v2.html'; s=open(P).read()
i=s.index('<div class="mw" aria-labelledby="mwh">'); d=0
for m in re.finditer(r'<div\b|</div>',s[i:]):
    d+=1 if m.group()=='<div' else -1
    if d==0: j=i+m.end(); break
blk=s[i:j]; s=s[:i]+s[j:]
a='<section class="hx-more rec"'; k=s.index(a)
s=s[:k]+'<section class="mw-sec">'+blk+'</section>'+s[k:]
a='<div class="rec-ss"><h3>Season by season</h3><div class="ph-tw">'
assert a in s
s=s.replace(a,'<details class="rec-ss"><summary><h3>Season by season</h3><small>Every Hill-Murray season, record and finish</small></summary><div class="ph-tw">',1)
a='<table class="ph-t" id="phSeasons"></table></div></div>'
assert a in s
s=s.replace(a,'<table class="ph-t" id="phSeasons"></table></div></details>',1)
css='''
  .mw-sec{padding:30px 30px 6px;background:radial-gradient(80% 50% at 50% 0%,#14402a,#07170f 70%);border-top:1px solid rgba(212,178,90,.3)}
  .mw-sec .mw{margin-bottom:0}
  .mw-sec h5{margin:0 0 8px;font:700 13px "Source Sans 3",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#d4b25a}
  .mw-sec .hl2-h{margin:0;font:700 28px Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .mw-sec + .hx-more.rec{border-top:0;background:#07170f}
  details.rec-ss>summary{display:flex;align-items:baseline;gap:14px;cursor:pointer;list-style:none;padding:14px 18px;border-radius:14px;background:rgba(6,20,13,.8);border:1px solid rgba(255,255,255,.1)}
  details.rec-ss>summary::-webkit-details-marker{display:none}
  details.rec-ss>summary:before{content:"+";font:700 26px Oswald,sans-serif;color:#d4b25a;width:18px}
  details.rec-ss[open]>summary:before{content:"–"}
  details.rec-ss>summary h3{font-size:26px!important}
  details.rec-ss>summary small{font:500 14px "Source Sans 3",sans-serif;color:#a9cdb9}
  @media (hover:hover){details.rec-ss>summary:hover{border-color:#d4b25a}}
  @media (max-width:560px){.mw-sec{padding:24px 14px 4px}details.rec-ss>summary small{display:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
