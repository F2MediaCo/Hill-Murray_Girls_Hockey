# Road to state: slim full-width ribbon just above the footer (replaces the card in the Schedule)
P='v2.html'; s=open(P).read()
i=s.index('<div class="rts" id="roadState"'); j=s.index('</div>\n        <div id="calv"></div>',i)+len('</div>\n')
blk=s[i:j]; s=s[:i]+s[j:].lstrip(' ')
if not s[:s.index('<div id="calv"></div>')].endswith('        '):
    s=s.replace('<div id="calv"></div>','        <div id="calv"></div>',1)
import re
logo=re.search(r'<img class="rts-lg" src="([^"]+)"',blk).group(1)
steps=re.findall(r'<li( class="[^"]*")?><a href="([^"]+)"[^>]*><i></i><small>([^<]+)</small><b>([^<]+)</b><span>([^<]+)</span></a></li>',blk)
lis=''.join(f'<li{c}><a href="{u}" target="_blank" rel="noopener" title="{sm} · {b} · {sp}"><i></i><small>{sm}</small><b>{b}</b></a></li>' for c,u,sm,b,sp in steps)
rib=f'''<section class="rtr" id="roadState" aria-label="Road to State 2027">
  <div class="wrap rtr-in">
    <div class="rtr-hd"><img src="{logo}" alt="MSHSL"><div><b>Road to State 2027</b><span>2026–27 season · Class AA · Section 4</span></div></div>
    <ol class="rtr-steps">{lis}</ol>
    <a class="rtr-more" href="https://www.mshsl.org/sports-and-activities/hockey-girls" target="_blank" rel="noopener">MSHSL brackets ↗</a>
  </div>
</section>
'''
k=s.index('<footer'); s=s[:k]+rib+s[k:]
css='''
  /* Road to state ribbon above the footer */
  .rtr{background:linear-gradient(90deg,#032845,#00467f);color:#fff;border-top:3px solid #c6ac76}
  .rtr-in{display:flex;align-items:center;gap:44px;padding:32px 20px 34px}
  .rtr-hd{display:flex;align-items:center;gap:14px;flex:none}
  .rtr-hd img{width:48px;height:48px;object-fit:contain;background:#fff;border-radius:50%;padding:5px;box-sizing:border-box;box-shadow:0 0 0 2px #c6ac76}
  .rtr-hd div{display:flex;flex-direction:column;gap:3px;line-height:1.15}
  .rtr-hd b{font:700 var(--fs-subhead) "Source Sans 3",sans-serif;letter-spacing:.04em;text-transform:uppercase}
  .rtr-hd span{font-size:var(--fs-caption);color:#c6ac76}
  .rtr-steps{list-style:none;margin:0;padding:0 8px;flex:1;display:grid;grid-template-columns:repeat(6,1fr);position:relative;min-width:0}
  .rtr-steps:before{content:"";position:absolute;left:14px;right:14px;top:6px;height:2px;background:rgba(198,172,118,.45)}
  .rtr-steps li{position:relative;min-width:0}
  .rtr-steps a{display:flex;flex-direction:column;gap:2px;padding:22px 10px 2px 0;color:#fff;text-decoration:none;min-height:44px;box-sizing:border-box}
  .rtr-steps i{position:absolute;top:0;left:0;width:14px;height:14px;border-radius:50%;background:#032845;border:2px solid #c6ac76;box-sizing:border-box}
  .rtr-steps li.st i{background:#c6ac76}
  .rtr-steps li.fin i{width:18px;height:18px;top:-2px;left:-2px;box-shadow:0 0 0 3px rgba(198,172,118,.3)}
  .rtr-steps small{font:700 11px "Source Sans 3",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#c6ac76;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .rtr-steps b{font:700 var(--fs-footnote) "Source Sans 3",sans-serif;white-space:nowrap}
  @media (hover:hover){.rtr-steps a:hover b{text-decoration:underline;text-decoration-color:#c6ac76;text-underline-offset:3px}}
  .rtr-steps a:focus-visible,.rtr-more:focus-visible{outline:2px solid #c6ac76;outline-offset:2px}
  .rtr-more{flex:none;font:600 var(--fs-footnote) "Source Sans 3",sans-serif;color:#e4d6b4;text-decoration:none;padding:10px 14px;border:1px solid rgba(198,172,118,.5);border-radius:999px;min-height:40px;box-sizing:border-box;display:inline-flex;align-items:center}
  @media (hover:hover){.rtr-more:hover{background:rgba(198,172,118,.15)}}
  @media (max-width:1000px){.rtr-in{flex-wrap:wrap;gap:22px 18px;padding:26px 20px 28px}.rtr-steps{order:3;flex-basis:100%}.rtr-more{margin-left:auto}}
  @media (max-width:560px){.rtr-steps{grid-template-columns:repeat(3,1fr);row-gap:10px}.rtr-steps:before{display:none}.rtr-steps li:before{content:"";position:absolute;left:6px;right:0;top:6px;height:2px;background:rgba(198,172,118,.45)}.rtr-steps li:nth-child(3n):before{display:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('rtsmove ok', len(steps))
