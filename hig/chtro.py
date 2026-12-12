# Championship nights: trophy photo above each year
import json,re
P='v2.html'; s=open(P).read()
T=json.load(open('photos/troph/t.json'))
i=s.index('id="hxT"'); j=s.index('</ol>',i)
seg=s[i:j]
for y,u in T.items():
    a=f'<li class="w"><span class="tg-y">{y}</span>'
    assert a in seg,y
    seg=seg.replace(a,f'<li class="w"><span class="tg-tr"><img src="{u}" alt="{y} MSHSL Class AA girls hockey state championship trophy" loading="lazy"></span><span class="tg-y">{y}</span>',1)
s=s[:i]+seg+s[j:]
css='''
  /* championship trophies */
  .tg-tr{display:flex;align-items:flex-end;justify-content:center;height:150px;margin:-4px -4px 10px;padding:12px 8px 6px;border-radius:10px;
    background:radial-gradient(70% 80% at 50% 70%,rgba(243,221,155,.16),transparent 70%)}
  .tg-tr img{max-width:100%;max-height:100%;object-fit:contain;filter:drop-shadow(0 10px 12px rgba(0,0,0,.5));transition:transform .35s cubic-bezier(.2,1.2,.3,1)}
  @media (hover:hover){.ht-l li:hover .tg-tr img{transform:translateY(-4px) scale(1.03)}}
  @media (max-width:700px){.tg-tr{height:118px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
# Back-to-back pairing: 2014+2015 and 2025+2026 grouped under a gold bracket
s=open(P).read()
i=s.index('<ol class="ht-l">',s.index('id="hxT"')); j=s.index('</ol>',i)
lis=re.findall(r'<li class="w">.*?</li>',s[i:j],re.S); assert len(lis)==4
def grp(a,b,y1,y2,note):
    return (f'<div class="b2b"><div class="b2b-hd"><div class="b2x"><span class="b2x-x" aria-hidden="true">2×</span><span class="b2x-t"><i>Back to back</i><b>State Champions</b><s>{y1} &amp; {y2} · Class AA</s></span></div></div>'
            f'<ol class="ht-l b2b-l">{a}{b}</ol><p class="b2b-n">{note}</p></div>')
new='<div class="b2b-w">'+grp(lis[0],lis[1],'2014','2015','The program’s first two state titles.')+grp(lis[2],lis[3],'2025','2026','Champions again, eleven years later.')+'</div>'
s=s[:i]+new+s[j+5:]
css='''
  /* back-to-back pairs */
  .b2b-w{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  .b2b{position:relative;padding:0 0 6px}
  .b2b-hd{display:flex;align-items:center;gap:12px;margin:0 0 14px}
  .b2b-br{flex:1;height:14px;border-top:2px solid #d4b25a;border-left:2px solid #d4b25a;border-radius:8px 0 0 0;opacity:.85}
  .b2b-br+.b2b-tag+.b2b-br{border-left:0;border-right:2px solid #d4b25a;border-radius:0 8px 0 0}
  .b2b-tag{flex:none;padding:6px 16px;border-radius:999px;background:linear-gradient(180deg,#f3dd9b,#d4b25a);color:#0c3a24;font:700 13px Oswald,sans-serif;letter-spacing:.12em;text-transform:uppercase;box-shadow:0 4px 12px rgba(0,0,0,.35)}
  .b2b-l{grid-template-columns:repeat(2,minmax(0,1fr))!important;position:relative}
  .b2b-l::before{content:"";position:absolute;left:50%;top:80px;width:20px;height:10px;margin-left:-10px;border:2px solid #d4b25a;border-radius:6px;background:#0b1f15;z-index:2}
  .b2b-hd{justify-content:center}
  .b2x{display:flex;align-items:center;gap:16px;padding:10px 24px 10px 16px;border-radius:16px;background:linear-gradient(90deg,rgba(212,178,90,.16),rgba(212,178,90,0));border-left:4px solid #d4b25a}
  .b2x-x{font:italic 700 78px/0.8 Oswald,sans-serif;color:transparent;-webkit-text-stroke:2px #f3dd9b;letter-spacing:-.02em}
  .b2x-t{display:flex;flex-direction:column;text-align:left}
  .b2x-t i{font:normal 700 13px Oswald,sans-serif;letter-spacing:.2em;color:#d4b25a;text-transform:uppercase}
  .b2x-t b{font:italic 700 32px/1 Oswald,sans-serif;color:#fff;text-transform:uppercase}
  .b2x-t s{text-decoration:none;font:600 13px "Source Sans 3",sans-serif;color:#a9cdb9;margin-top:3px}
  @media (max-width:520px){.b2x-x{font-size:60px}.b2x-t b{font-size:25px}}
  .b2b-n{margin:10px 0 0;text-align:center;font:600 13.5px "Source Sans 3",sans-serif;color:#a9cdb9}
  @media (max-width:900px){.b2b-w{grid-template-columns:1fr;gap:26px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
