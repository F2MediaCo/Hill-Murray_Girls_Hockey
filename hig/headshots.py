# 2026 roster headshots (transparent cutouts from "HMGH - Headshots", resized to 800px) -> PHOTOS.cut + face crops -> PHOTOS.head
import json,re,sys
sys.path.insert(0,'.')
P='v2.html'; s=open(P).read()
H=json.load(open('photos/hs/hs.json'))
roster={str(r[0]) for r in json.loads(s.split('const PLAYERS = ',1)[1].split(';',1)[0])}|{str(r[0]) for r in json.loads(s.split('const GOALIES = ',1)[1].split(';',1)[0])}
cut={k:v for k,v in H['cut'].items() if k in roster}; head={k:v for k,v in H['head'].items() if k in roster}
m=re.search(r'^const PHOTOS = .*?;\s*$',s,re.M); assert m
s=s[:m.end()]+'\n/* 2026 roster headshots (HMGH - Headshots, Dec 2026) */\nObject.assign(PHOTOS.cut, '+json.dumps(cut,separators=(',',':'))+');\nObject.assign(PHOTOS.head, '+json.dumps(head,separators=(',',':'))+');\n'+s[m.end():]
s=s.replace('const LDR_NOPHOTO = new Set([26]);','const LDR_NOPHOTO = new Set();')
s=s.replace('<span class="lu-ini" aria-hidden="true">','<span class="lu-ini" aria-hidden="true">',1)
open(P,'w').write(s)
print('cut',sorted(map(int,cut)),'missing',sorted(map(int,roster-set(cut))),'unused',sorted(map(int,set(H['cut'])-roster)))
# bigger players in roster cards: fill the card from the top, crop below the waist
s=open(P).read()
css='''
  /* roster cards: larger cutouts */
  .lu-card .lu-cut{left:50%!important;right:auto!important;top:14px!important;bottom:auto!important;width:92%!important;height:auto!important;max-width:none;transform:translateX(-50%)!important;object-fit:contain;object-position:50% 0;z-index:1}
  .lu-card .lu-name{z-index:2}.lu-card .lu-tag,.lu-card .capb,.lu-card .lu-seal{z-index:3}
  @media (max-width:700px){.lu-card .lu-cut{width:96%!important;top:10px!important}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
