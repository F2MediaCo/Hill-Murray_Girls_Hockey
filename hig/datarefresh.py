# Data refresh from Strib Varsity (raw/games.json, raw/c2a.json, raw/rec.json via data.py) -> replace data constants in the page
import re,json,sys
sys.path.insert(0,'.'); import os; os.chdir('.')
from data import *
import datetime, zoneinfo
_d=datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago')).date()
SNAP=os.environ.get('SNAP') or f"{_d:%b} {_d.day}, {_d.year}"
P='v2.html'; s=open(P).read()
J=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
def setc(name,val):
    global s
    pat=re.compile(r'^const '+re.escape(name)+r' = .*?;\s*$',re.M)
    m=pat.search(s); assert m,name
    s=s[:m.start()]+f'const {name} = {val};'+s[m.end():]
setc('SNAP_DATE',J(SNAP))
s=s.replace('const SNAP_DATE = ','const OPP_REC = '+J(json.load(open('raw/rec.json')))+';   // overall records per Strib team pages\nconst SNAP_DATE = ',1)
s=re.sub(r'^const CONF_IDS  = new Set\(.*?\);',lambda m:'const CONF_IDS  = new Set(%s);'%J(CONF),s,count=1,flags=re.M)
for n,v in [('ABBR',ABBR),('SCHED',SCHED),('RESULTS',RESULTS),('DETAIL',DETAIL),('LINES',LINES),('PLAYERS',PLAYERS),('GOALIES',GOALIES),('C1A',C2A)]:
    setc(n,J(v))
# logos: keep existing data-URIs map shape
m=re.search(r'^const LOGOS = .*?;\s*$',s,re.M); s=s[:m.start()]+'const LOGOS = '+J(LOGOS)+';'+s[m.end():]
s=re.sub(r'for \(const \[n, o\] of Object\.entries\(\{[^}]*\}\)\)',lambda m:'for (const [n, o] of Object.entries('+J(OVR)+'))',s,count=1)
s=s.replace('saved snapshot (Nov 28, 2026)','saved snapshot ('+SNAP+')').replace('from Strib Varsity (Nov 28, 2026)','from Strib Varsity ('+SNAP+')').replace('(saved Nov 28, 2026)','(saved '+SNAP+')')
open(P,'w').write(s)
print('ok',len(SCHED['R']),'games',len(RESULTS),'finals')
# Player of the game = true top point-getter (photo if we have one, else the team photo)
s=open(P).read()
a='const top = (LINES[g.id] || []).filter(p => PHOTOS.gal[p[1]]).sort((a, b) => (b[2] + b[3]) - (a[2] + a[3]) || b[2] - a[2])[0];'
assert a in s
s=s.replace(a,'const top = (LINES[g.id] || []).slice().sort((a, b) => (b[2] + b[3]) - (a[2] + a[3]) || b[2] - a[2])[0];',1)
b='if (top) { const ph = PHOTOS.gal[top[1]]; el.style'
assert b in s
s=s.replace(b,'if (top && PHOTOS.gal[top[1]]) { const ph = PHOTOS.gal[top[1]]; el.style',1)
open(P,'w').write(s)
