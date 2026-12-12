# Footer partners band: "Data & video partners" with logos + links (MSHSL, Strib Varsity, MNHockey.TV, Elite Prospects)
import base64,io
from PIL import Image
P='v2.html'; s=open(P).read()
B='partners/'
svg=lambda f:'data:image/svg+xml;base64,'+base64.b64encode(open(B+f,'rb').read()).decode()
im=Image.open(B+'mnh.png'); im.thumbnail((520,100)); b=io.BytesIO(); im.save(b,'WEBP',quality=90)
mnh='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
STRIB_TEAM='https://varsity.startribune.com/schools/hill-murray/girls-hockey'
P_=[('https://www.mshsl.org/sports-and-activities/hockey-girls',svg('mshsl.svg'),'MSHSL','Sections &amp; state tournament','mshsl'),
    (STRIB_TEAM,svg('strib.svg'),'Strib Varsity','Scores, schedules &amp; stats','strib'),
    ('https://www.mnhockey.tv/en/channel?name=hillmurray-hs-mh',mnh,'MNHockey.TV','Live games &amp; replays','mnh'),
    ('https://www.eliteprospects.com/team/20932/hill-murray-school',svg('ep.svg'),'Elite Prospects','Rosters, alumni &amp; commitments','ep')]
i=s.index('<section class="orgs"'); j=s.index('</section>',i)+len('</section>')
new='''<section class="orgs ptn" aria-labelledby="ptnH">
  <div class="wrap">
    <div class="ptn-hd"><span class="ptn-k" id="ptnH">Data &amp; video partners</span><span class="ptn-s">Where this page gets its schedules, stats and video</span></div>
    <div class="ptn-row">'''+''.join(f'''
      <a class="ptn-c {c}" href="{u}" target="_blank" rel="noopener"><span class="ptn-lg"><img src="{img}" alt="{n}"></span><b>{n} <span aria-hidden="true">↗</span></b><small>{d}</small></a>''' for u,img,n,d,c in P_)+'''
    </div>
  </div>
</section>'''
s=s[:i]+new+s[j:]
css='''
  /* data & video partners */
  .orgs.ptn{background:#0b0f0d;border-top:0;color:#fff}
  .ptn .wrap{padding:34px 20px 30px;text-align:left}
  .ptn-hd{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:18px}
  .ptn-k{font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#7fe0a8}
  .ptn-s{font-size:var(--fs-footnote);color:#9aa5a0}
  .ptn-row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
  .ptn-c{display:flex;flex-direction:column;gap:4px;padding:18px 18px 16px;border-radius:16px;background:#151b18;border:1px solid rgba(255,255,255,.08);color:#fff;text-decoration:none;transition:border-color var(--dur-fast) var(--ease-out),transform var(--dur-fast) var(--ease-out),background var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.ptn-c:hover{border-color:rgba(127,224,168,.45);background:#18211c;transform:translateY(-2px)}}
  .ptn-c:focus-visible{outline:2px solid #7fe0a8;outline-offset:3px}
  .ptn-lg{height:64px;display:flex;align-items:center;margin-bottom:10px}
  .ptn-lg img{max-height:100%;max-width:100%;width:auto;height:auto;display:block}
  .ptn-c.mshsl .ptn-lg img{height:64px}
  .ptn-c.strib .ptn-lg img{height:26px}
  .ptn-c.mnh .ptn-lg img{height:40px}
  .ptn-c.ep .ptn-lg img{height:48px}
  .ptn-c b{font:700 var(--fs-subhead) "Source Sans 3",sans-serif}
  .ptn-c b span{color:#7fe0a8;font-weight:600}
  .ptn-c small{font-size:var(--fs-footnote);color:#9aa5a0}
  @media (max-width:900px){.ptn-row{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:420px){.ptn-row{grid-template-columns:1fr}}
  @media (prefers-reduced-motion:reduce){.ptn-c{transition:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('partners ok')
