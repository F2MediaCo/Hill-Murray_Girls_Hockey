# Remove "Splits & staff"; real college logos for committed players in The Pioneers
import json
P='v2.html'; s=open(P).read()
L=json.load(open('colleges/commit_logos.json'))
L['OSU']=json.load(open('colleges/logos.json'))['osu']
import base64
def mono(t,bg,fg):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="{bg}" stroke="{fg}" stroke-width="4"/><text x="50" y="50" dy=".35em" text-anchor="middle" font-family="Oswald,Arial Narrow,sans-serif" font-weight="700" font-size="{38 if len(t)<4 else 30}" fill="{fg}">{t}</text></svg>'
    return 'data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
L.setdefault('PSU',mono('PSU','#041e42','#ffffff'));L.setdefault('ASMP',mono('AC','#002f6c','#ffffff'));L.setdefault('LIND',mono('LU','#000000','#b5a36a'))
a='const comLogo = (n, cls) =>'; assert a in s
s=s.replace(a,'Object.assign(COL_LOGO, %s);\n%s' % (json.dumps(L),a),1)
# drop the Splits & staff card from the page
i=s.index('    <div class="card spl" id="splits">')
j=s.index('\n    <div class="card',i+10)
blk=s[i:j]
s=s[:i]+'<div hidden aria-hidden="true">'+blk+'</div>\n'+s[j:]   # kept hidden so the scripts that fill it still run
s=s.replace('<a href="#splits">Splits</a>','')
css='''
  /* college logos on roster cards */
  .lu-seal img{object-fit:contain;padding:3px;box-sizing:border-box}
  .lu-wm{object-fit:contain}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('col ok', blk[:60].strip())
