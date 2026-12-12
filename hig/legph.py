# Legends cards: real photos in place of initials where we have them
import base64
P='v2.html'; s=open(P).read()
POS={'HB':'50% 12%','MB':'50% 10%','KW':'55% 15%','JP':'82% 40%','AB':'50% 20%','MK':'50% 18%','BS':'50% 25%'}
for k,pos in POS.items():
    u='data:image/webp;base64,'+base64.b64encode(open(f'photos/leg/{k}.webp','rb').read()).decode()
    a=f'<span class="lc-top"><span class="lc-mono">{k}</span>'
    assert a in s,k
    s=s.replace(a,f'<span class="lc-top ph"><img class="lc-ph" src="{u}" alt="" loading="lazy" style="object-position:{pos}">',1)
css='''
  /* legends photos */
  .lc-top.ph{height:220px;background:#0b2a1c;overflow:hidden}
  .lc-ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
  .lc-top.ph::after{content:"";position:absolute;inset:auto 0 0;height:45%;background:linear-gradient(transparent,#14513a)}
  .lc-top.ph .lc-tag{z-index:1}
  @media (hover:hover){.lc:hover .lc-ph{transform:scale(1.04)}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
