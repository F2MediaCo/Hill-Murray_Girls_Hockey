# Consolidate every source / credit on the page into one expandable "Sources & credits" panel in the footer
import re
P='v2.html'; s=open(P).read()
def cut(pat):
    global s
    m=re.search(pat,s,flags=re.S); assert m,pat; s=s[:m.start()]+s[m.end():]; return m.group()
# 1. program-history source list (inside Full records)
hx=cut(r'<div class="hx-src">.*?</ul>.*?</div>')
lis=re.findall(r'<li>.*?</li>',hx)
s=s.replace('<summary>Full records &amp; sources <small>All-time leaders, season by season, and where this history comes from</small></summary>','<summary>Full records <small>All-time leaders and season by season</small></summary>',1)
# 2. collage + tracker notes, hidden ph-src
cut(r'<p class="lw-n">.*?</p>'); cut(r'<p class="at-n">.*?</p>'); cut(r'<p class="ph-src"[^>]*>.*?</p>')
# 3. trademark sentence out of the medals footnote
s=s.replace(' Olympic rings and IIHF logo identify the competitions and are trademarks of the IOC and IIHF.','',1)
# 4. instagram note keeps only the how-to
s=re.sub(r'(<[^>]*class="igf-note"[^>]*>)Latest posts from the team’s Instagram, saved Nov 29, 2026\. Each card opens the post\.',r'\1Each card opens the post on Instagram.',s,count=1)
A=lambda u,t:f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>'
groups=[
 ('Schedule, scores &amp; stats',[A('https://varsity.startribune.com/schools/hill-murray/girls-hockey','Strib Varsity · schedule, results, rinks and team page'),A('https://varsity.startribune.com/schools/hill-murray/girls-hockey/player-stats','Strib Varsity · player stats'),A('https://www.mshsl.org/section-events?field_activity_target_id=133','MSHSL · Section 4AA events'),A('https://www.mshsl.org/sports-and-activities/hockey-girls','MSHSL · girls hockey state tournament'),A('https://www.mnhockey.tv/en/channel?name=hillmurray-hs-mh','MNHockey.TV · live and replay video')],'Times, rinks and results follow Strib Varsity.'),
 ('Players, alumni &amp; next level',[A('https://www.eliteprospects.com/team/20932/hill-murray-school','Elite Prospects · rosters 2009–10 to today, career stats, birth years and heights'),'<li>Elite Prospects player histories · alumni tracker and “Where Pioneers have played”, Dec 5, 2026. Class is the last season on the Hill-Murray roster; earlier seasons are not yet in the record.</li>',A('https://www.wikipedia.org/','Wikipedia · college, pro, league and national-team logos')],''),
 ('Program history',lis,'Researched December 5, 2026. Founding coach and full season records before 2009–10 are not yet confirmed and are left out on purpose.'),
 ('Photos &amp; social',[A('https://www.instagram.com/hmgirlshockey/','Instagram @hmgirlshockey · feed saved Dec 5, 2026'),'<li>State tournament, team and archive photos courtesy of Hill-Murray Girls Hockey, used with permission.</li>'],''),
]
cols=''.join(f'<section><h4>{h}</h4><ul>{"".join(l)}</ul>{f"<p>{n}</p>" if n else ""}</section>' for h,l,n in groups)
n=sum(len(l) for _,l,_ in groups)
panel=f'''  <div class="wrap ft-src"><details id="ftSrc"><summary><span>Sources &amp; credits</span><small>{n} sources for everything on this page</small><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></summary>
    <div class="fs-g">{cols}</div>
    <p class="fs-tm">Logos are trademarks of their owners and are shown only to identify each school, team, league or event. Olympic rings © IOC; IIHF logo © IIHF. This is an unofficial fan page.</p></details></div>
'''
a='  <div class="wrap ft-bot">'; assert a in s; s=s.replace(a,panel+a,1)
css='''
  /* consolidated sources in footer */
  .ft-src details{border-top:1px solid var(--grey-12);padding:4px 0}
  .ft-src summary{list-style:none;display:flex;align-items:center;gap:12px;min-height:48px;cursor:pointer;color:#fff;font:700 14px "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase}
  .ft-src summary::-webkit-details-marker{display:none}
  .ft-src summary small{font:600 13px "Source Sans 3",sans-serif;letter-spacing:0;text-transform:none;color:var(--grey-57)}
  .ft-src summary svg{width:18px;height:18px;margin-left:auto;color:#d4b25a;transition:transform .3s}
  .ft-src details[open] summary svg{transform:rotate(180deg)}
  .ft-src summary:hover span{text-decoration:underline}
  .ft-src summary:focus-visible{outline:3px solid #d4b25a;outline-offset:2px;border-radius:6px}
  .fs-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 36px;padding:8px 0 16px}
  .fs-g h4{margin:0 0 8px;font:700 12px "Source Sans 3",sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#d4b25a}
  .fs-g ul{margin:0;padding:0 0 0 16px;display:grid;gap:5px;font-size:13.5px;line-height:1.4;color:var(--grey-86)}
  .fs-g a{color:var(--grey-86);text-decoration:none}.fs-g a:hover{color:#fff;text-decoration:underline}
  .fs-g p,.fs-tm{margin:8px 0 0;font-size:12.5px;font-style:italic;color:var(--grey-57)}
  .fs-tm{margin:0 0 14px}
  @media (prefers-reduced-motion:no-preference){.ft-src details[open] .fs-g{animation:lwxIn .35s ease}}
  @media (max-width:700px){.fs-g{grid-template-columns:1fr}.ft-src summary small{display:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
