# Ghosted team photos (user-owned 2026 state tournament shots) behind "The new dynasty" era and Legends
import json
P='v2.html'; s=open(P).read()
G=json.load(open('photos/state/state.json'))
team=G[0]['src']; crowd=G[3]['src']
s=s.replace('<section class="he-sl gold"><span class="he-bg" aria-hidden="true">26</span>','<section class="he-sl gold ph"><span class="he-ph" aria-hidden="true"></span><span class="he-bg" aria-hidden="true">26</span>',1)
assert 'he-sl gold ph' in s
css='''
  .he-sl.ph .he-ph{position:absolute;inset:0;background:url(%s) center 40%%/cover no-repeat;opacity:.3;filter:saturate(.8);-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 55%%);mask-image:linear-gradient(90deg,transparent 0,#000 55%%)}
  .he-sl.ph.in .he-ph{animation:heKb 20s ease-in-out infinite alternate}@keyframes heKb{to{transform:scale(1.08)}}
  .hl{position:relative;isolation:isolate;overflow:hidden}
  .hl:before{content:"";position:absolute;inset:0;z-index:-1;background:url(%s) center 35%%/cover no-repeat;opacity:.16;filter:grayscale(.4)}
  @media (prefers-reduced-motion:reduce){.he-sl.ph .he-ph{animation:none}}
''' % (team,crowd)
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('histph ok')
