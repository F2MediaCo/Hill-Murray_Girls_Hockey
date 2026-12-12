# Bill Schafhauser: MGHCA Hall of Fame (Class of 2026) honor badge in "Behind the bench"
P='v2.html'; s=open(P).read()
u=open('logos/mghca_hof.uri').read()
a='Caesare Engstrom was co-head coach for his last two seasons. </p></div></li>'
assert a in s
badge=(f'Caesare Engstrom was co-head coach for his last two seasons. </p>'
 f'<div class="hof"><img src="{u}" alt="Minnesota Girls Hockey Coaches Association Hall of Fame logo"><div><span>Hall of Fame · Class of 2026</span>'
 f'<b>Minnesota Girls Hockey Coaches Association</b><small>Inducted Feb. 20, 2026 · 297–73–14 career record (.791)</small></div></div></div></li>')
s=s.replace(a,badge,1)
src='<li><a href="https://www.mghca.com/news_article/show/1354647" target="_blank" rel="noopener">MGHCA · 2026 Hall of Fame inductees: Bill Schafhauser</a></li>'
k=s.index('</ul>',s.index('<div class="hx-src">')); s=s[:k]+src+s[k:]
css='''
  .hof{display:flex;align-items:center;gap:14px;margin-top:10px;padding:10px 16px 10px 10px;max-width:520px;border-radius:12px;background:linear-gradient(135deg,#fbf6e6,#f3e6bd);border:1px solid #e2c97a;box-shadow:0 4px 12px rgba(120,90,20,.12)}
  .hof img{flex:none;width:92px;height:auto;mix-blend-mode:multiply}
  .hof span{display:block;font:700 11px "Source Sans 3",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#8a6418}
  .hof b{display:block;font:700 15.5px/1.25 "Source Sans 3",sans-serif;color:#0c3a24}
  .hof small{display:block;margin-top:2px;font-size:13px;color:#4d5a53}
  @media (max-width:700px){.hof img{width:72px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
# Krissy Wendell-Pohl: National High School Hall of Fame (NFHS, Class of 2026)
s=open(P).read()
u2=open('logos/nfhs_hof.uri').read()
a='2024 state runner-up, then state champions in 2025 and 2026. </p></div></li>'
assert a in s
s=s.replace(a,'2024 state runner-up, then state champions in 2025 and 2026. </p>'
 f'<div class="hof nf"><img src="{u2}" alt="NFHS logo"><div><span>Hall of Fame · Class of 2026</span>'
 '<b>National High School Hall of Fame</b><small>Krissy Wendell-Pohl · inducted June 29, 2026, Salt Lake City · the most prolific scorer in high school girls hockey history (Park Center)</small></div></div></div></li>',1)
k=s.index('</ul>',s.index('<div class="hx-src">'))
s=s[:k]+'<li><a href="https://www.mshsl.org/about/news/league-news/krissy-wendell-pohl-national-high-school-hall-fame-induction-full-circle" target="_blank" rel="noopener">MSHSL · Krissy Wendell-Pohl National High School Hall of Fame induction</a></li><li><a href="https://nfhs.org/stories/five-former-multi-sport-athletes-headline-2026-class-of-the-national-high-school-hall-of-fame" target="_blank" rel="noopener">NFHS · 2026 National High School Hall of Fame class</a></li>'+s[k:]
s=s.replace('</style>','  .hof.nf img{mix-blend-mode:normal;width:72px;border-radius:10px}\n</style>',1)
open(P,'w').write(s)
