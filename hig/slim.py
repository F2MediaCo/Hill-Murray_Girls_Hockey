# Page weight: re-encode heavy inline photos, then store each repeated <img> image once (JS map) instead of many times
import re,base64,io,sys
from PIL import Image
P='v2.html'; s=open(P).read()
before=len(s)
# 1) re-encode heavy images (>70KB) to webp, max 1400px long side
cache={}
def shrink(m):
    u=m.group()
    if len(u)<40*1024: return u
    if u in cache: return cache[u]
    try:
        raw=base64.b64decode(u.split(',',1)[1]); im=Image.open(io.BytesIO(raw))
        alpha=im.mode in('RGBA','LA','P')
        im=im.convert('RGBA' if alpha else 'RGB')
        im.thumbnail((1280,1280))
        b=io.BytesIO(); im.save(b,'WEBP',quality=62,method=6)
        nu='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
        cache[u]=nu if len(nu)<len(u) else u
    except Exception as e:
        cache[u]=u
    return cache[u]
s=re.sub(r'data:image/(?:jpeg|jpg|png|webp);base64,[A-Za-z0-9+/=]+',shrink,s)
mid=len(s)
# 2) dedupe static <img src="data:..."> that repeat
body_start=s.index('<body')
scripts=[(m.start(),m.end()) for m in re.finditer(r'<script\b.*?</script>',s,re.S)]
def in_js(p): return any(a<=p<b for a,b in scripts)
from collections import Counter
cnt=Counter(m.group(1) for m in re.finditer(r'<img\b[^>]*?\ssrc="(data:image/[^"]+)"',s[body_start:]) if len(m.group(1))>1500)
reps=[u for u,c in cnt.items() if c>1]
idx={u:i for i,u in enumerate(reps)}
PIX='data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='
out=[];last=0
for m in re.finditer(r'(<img\b[^>]*?\s)src="(data:image/[^"]+)"',s):
    if m.start()<body_start or in_js(m.start()) or m.group(2) not in idx: continue
    out.append(s[last:m.start()]); out.append(f'{m.group(1)}src="{PIX}" data-ik="{idx[m.group(2)]}"'); last=m.end()
out.append(s[last:]); s=''.join(out)
if reps:
    setter='<script>(function(){var I=['+','.join('"'+u+'"' for u in reps)+'];document.querySelectorAll("img[data-ik]").forEach(function(e){e.src=I[+e.getAttribute("data-ik")];e.removeAttribute("data-ik")})})();</script>\n'
    # must run before any other body script
    lastimg=s.rfind('data-ik="')
    first=min((m.start() for m in re.finditer(r'<script\b',s) if m.start()>lastimg), default=None)
    # setter needs images to exist: insert right before </body>-adjacent first script only if all data-ik imgs come before it
    lastimg=s.rfind('data-ik="')
    pos=first if first and first>lastimg else s.index('</body>')
    s=s[:pos]+setter+s[pos:]
open(P,'w').write(s)
print(f'{before//1024}KB -> reencode {mid//1024}KB -> dedupe {len(s)//1024}KB; {len(reps)} repeated images')
