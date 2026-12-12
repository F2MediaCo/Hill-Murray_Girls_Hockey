# Program history, part 2: title games, legends, coaching timeline, sources (researched Dec 5, 2026)
P='v2.html'; s=open(P).read()
SRC={
 'st14':('Star Tribune · Hill-Murray wins first girls’ hockey title (Feb 23, 2014)','https://www.startribune.com/hill-murray-wins-first-girls-hockey-title/246729901/'),
 'st15':('Star Tribune · Hill-Murray upends Minnetonka for Class 2A championship (Feb 22, 2015)','https://www.startribune.com/hill-murray-upends-minnetonka-for-class-2a-championship/293341991/'),
 'st24':('Star Tribune · Edina 2, Hill-Murray 0, Class 2A final (Feb 2024)','https://www.startribune.com/edina-hill-murray-high-school-girls-hockey-state-championship-class-2a-minnesota/600345929'),
 'ms25':('MSHSL · Hill-Murray outlasts Edina for Class AA crown (Feb 22, 2025)','https://www.mshsl.org/about/news/tournament-news/girls-hockey-2025-hill-murray-outlasts-edina-class-aa-crown'),
 'sv25':('Strib Varsity · Hill-Murray topples Edina in two overtimes (Feb 2025)','https://varsity.startribune.com/girls-hockey-state-championship-final-class-2a-hill-murray-edina-two-overtimes/601227149'),
 'sv26':('Strib Varsity · Hill-Murray wins Class 2A girls hockey state championship (Feb 2026)','https://varsity.startribune.com/hill-murray-wins-the-2026-mn-class-2a-girls-hockey-championship/601573085'),
 'ks26':('KSTP · Hill-Murray successfully defends Class 2A title (Feb 21, 2026)','https://kstp.com/minnesota-sports/girls-state-hockey-hill-murray-successfully-defends-class-2a-title-with-4-3-win-over-centennial-slp/'),
 'prog':('HMGH 2017–18 season program (first season 1995–96)','https://issuu.com/hmgh/docs/hmghprogram'),
 'prog19':('HMGH 2019–20 season program (2011 first state tournament, 4th place)','https://issuu.com/hmgh/docs/hm_girls_hockey_program_2019-2020_final_proof_2'),
 'schaf':('Star Tribune via MN Girls Hockey Hub · Bill Schafhauser retires (Apr 13, 2020)','https://www.mngirlshockeyhub.com/news_article/show/1100875'),
 'eng':('Star Tribune · Hill-Murray hires Caesare Engstrom (May 5, 2020)','https://www.startribune.com/minnesota-scene-hill-murray-cretin-derham-hall-hire-new-girls-hockey-coaches/570194482'),
 'hm23':('Hill-Murray School · Darwitz and Bobrowski named co-head coaches (June 7, 2023)','https://hill-murray.org/?p=20695'),
 'pohl24':('Star Tribune · Hill-Murray aims for elusive state berth; Pohls coaching (Jan 15, 2024)','https://www.startribune.com/hill-murray-high-school-girls-hockey-johnny-pohl-krissy-wendell/600335261'),
 'cbs':('CBS Minnesota · Pohl family shaping Hill-Murray girls hockey','https://www.cbsnews.com/amp/minnesota/news/pohl-family-hill-murray-girls-hockey'),
 'hb_usa':('Team USA · Hannah Brandt profile','https://teamusa.com/profiles/hannah-brandt-845521'),
 'hb_ol':('Olympedia · Hannah Brandt','https://www.olympedia.org/athletes/138311'),
 'hb_ncaa':('NCAA.com · Where the 2022 U.S. Olympians played college hockey','https://www.ncaa.com/news/icehockey-women/article/2022-01-02/usa-womens-hockey-roster-where-2022-olympics-players-went-college'),
 'hb_wiki':('Wikipedia · Hannah Brandt (2011–12 Hill-Murray stats, Ms. Hockey)','https://en.wikipedia.org/wiki/Hannah_Brandt'),
 'hb_st':('Star Tribune · Hannah Brandt named Hill-Murray assistant coach','https://www.startribune.com/hannah-brandt-named-hill-murray-girls-hockey-assistant-coach/559961592/'),
 'mb_si':('Sports Illustrated · Family ties: Marissa and Hannah Brandt (Nov 2017)','https://www.si.com/nhl/2017/11/16/marissa-hannah-brandt-olympic-hockey'),
 'mb_gus':('Gustavus Adolphus College · Long Shot: Marissa Brandt ’15','https://news.blog.gustavus.edu/?p=32114'),
 'kw_hhof':('Hockey Hall of Fame · Class of 2024: Krissy Wendell','https://hhof.com/induction/induction2024/about_wendell.html'),
 'kw_wiki':('Wikipedia · Krissy Wendell-Pohl','https://en.wikipedia.org/wiki/Krissy_Wendell-Pohl'),
 'kw_nfhs':('NFHS · It All Started Here: Krissy Wendell','https://www.nfhs.org/stories/it-all-started-here-krissy-wendell'),
 'ep':('Elite Prospects · Hill-Murray School (W) team history and alumni','https://www.eliteprospects.com/team/20932/hill-murray-school'),
}
ref=lambda *k:''
# --- title games
TG=[('2014','W','5–3','Benilde-St. Margaret’s','First state championship in program history',('st14',)),
    ('2015','W','2–1','Minnetonka','Back-to-back, after rallying from an early deficit',('st15',)),
    ('2025','W','5–4','Edina','Double overtime; Ella Hornung’s winner at 2:04 of 2OT',('ms25','sv25')),
    ('2026','W','4–3','Centennial/Spring Lake Park','Back-to-back again, at Grand Casino Arena',('sv26','ks26'))]
tg=''.join(f'<li class="{r.lower()}"><span class="tg-y">{y}</span><span class="tg-r">{"Won" if r=="W" else "Lost"} <b>{sc}</b></span><span class="tg-o">vs {o}</span><small>{n} {ref(*k)}</small></li>' for y,r,sc,o,n,k in TG)
tgblk=f'''<div class="ht" id="hxT"><div class="ht-hd"><h3>Championship nights</h3><p>Four Class 2A state championships.</p></div><ol class="ht-l">{tg}</ol></div>
'''
# --- legends
med=lambda c,t:f'<span class="lg-m {c}">{t}</span>'
LG=[('HB','Hannah Brandt','Hill-Murray ’12 · forward','alum',
     [med('g','Olympic gold 2018'),med('s','Olympic silver 2022'),med('g','3× World champion'),med('k','Ms. Hockey 2012')],
     'Scored 59 goals with 31 assists in 26 games as a senior. Won NCAA titles at Minnesota in 2013, 2015 and 2016, and later came back to coach at Hill-Murray.',
     ('hb_wiki','hb_usa','hb_ol','hb_ncaa','hb_st')),
    ('MB','Marissa Brandt','Hill-Murray alumna · defense','alum',
     [med('o','2018 Olympian · Korea'),med('k','Gustavus Adolphus ’15')],
     'Hannah’s older sister and linemate on the 2011 team that reached Hill-Murray’s first state tournament. Played for the unified Korean team at the 2018 Winter Olympics.',
     ('mb_si','mb_gus')),
    ('KW','Krissy Wendell-Pohl','Hill-Murray co-head coach','coach',
     [med('g','Hockey Hall of Fame 2024'),med('s','Olympic silver 2002'),med('b','Olympic bronze 2006'),med('k','Patty Kazmaier 2005')],
     'One of the greatest players in Minnesota history, at Park Center and the University of Minnesota. Now coaches the Pioneers alongside John Pohl.',
     ('kw_hhof','kw_wiki','kw_nfhs','cbs')),
    ('JP','John Pohl','Hill-Murray co-head coach · activities director','coach',
     [med('k','Red Wing state champion 1997'),med('k','Former NHL forward')],
     'Former Gopher and NHL forward. Co-head coach since 2023–24, leading the Pioneers to the 2024 final and the 2025 and 2026 titles.',
     ('cbs','pohl24','ks26'))]
lg=''.join(f'<article class="lg-c {k}"><div class="lg-top"><span class="lg-av">{a}</span><div><b>{n}</b><small>{r}</small></div><em class="lg-tag">{"Alumna" if k=="alum" else "Coach"}</em></div><div class="lg-ms">{"".join(m)}</div><p>{t} {ref(*src)}</p></article>' for a,n,r,k,m,t,src in LG)
lgblk=f'''<div class="hl" id="hxL"><div class="hl-hd"><h3>Legends of the program</h3><p>Pioneers who reached the top of the sport, and the Hall of Famers behind the bench. Krissy Wendell-Pohl played at Park Center, so her playing honors are her own, not Hill-Murray’s.</p></div><div class="hl-g">{lg}</div></div>
'''
# --- coaching timeline
CT=[('1995–96','First season','Hill-Murray girls hockey begins.',('prog',)),
    ('2007–2020','Bill Schafhauser','13 seasons, 8 state tournaments, state titles in 2014 and 2015. Caesare Engstrom was co-head coach for his last two seasons.',('schaf','eng')),
    ('2020–2023','Caesare Engstrom','Named head coach after 11 seasons as an assistant.',('eng',)),
    ('2023','A change of plans','Natalie Darwitz and Jake Bobrowski were hired as co-head coaches in June 2023, then both left for PWHL Minnesota before the season.',('hm23','pohl24')),
    ('2023–present','John Pohl & Krissy Wendell-Pohl','2024 state runner-up, then state champions in 2025 and 2026.',('pohl24','cbs','ks26'))]
ct=''.join(f'<li><span class="ct-y">{y}</span><div><b>{n}</b><p>{d} {ref(*k)}</p></div></li>' for y,n,d,k in CT)
ctblk=f'''<div class="hc" id="hxC"><div class="hc-hd"><h3>Behind the bench</h3><p>Head coaches through the years.</p></div><ol class="hc-l">{ct}</ol></div>
'''
srcs=''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t,u in SRC.values())
srcblk=f'''<div class="hx-src"><h3>Sources</h3><ul>{srcs}</ul><p>Researched December 5, 2026. Career stats and season records from Elite Prospects. Founding coach and full season records before 2009–10 are not yet confirmed and are left out on purpose.</p></div>
'''
# insert
a='        <div class="hnum" id="hxN">'; assert a in s
s=s.replace(a,tgblk+a,1)
a='        <div class="ha" id="hxA">'; assert a in s
s=s.replace(a,lgblk+ctblk+a,1)
a='        </details>\n      </div>\n      <p class="ph-src">'; assert a in s, 'src anchor'
s=s.replace(a,'        '+srcblk+'        </details>\n      </div>\n      <p class="ph-src" hidden>',1)
a='<summary>Full records <small>All-time leaders and season by season</small></summary>'; assert a in s
s=s.replace(a,'<summary>Full records &amp; sources <small>All-time leaders, season by season, and where this history comes from</small></summary>',1)
css='''
  /* history part 2 */
  .hs-ref{display:inline-grid;place-items:center;min-width:17px;height:17px;padding:0 4px;margin-left:2px;border-radius:9px;font:700 10.5px/1 "Source Sans 3",sans-serif;background:rgba(127,224,168,.18);color:#7fe0a8;text-decoration:none;vertical-align:2px}
  .hs-ref:hover{background:#7fe0a8;color:#06150d}
  .ht{background:#071a10;color:#fff;padding:30px 30px 34px;border-top:1px solid rgba(212,178,90,.25)}
  .ht-hd h3,.hl-hd h3,.hc-hd h3{margin:0 0 4px;font:700 30px Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .ht-hd p,.hl-hd p,.hc-hd p{margin:0 0 20px;color:#a9d3bd;max-width:760px}
  .ht-l{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
  .ht-l li{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);border-top:4px solid #d4b25a;opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s}
  .ht-l li.l{border-top-color:#b9c4be}
  .ht.go .ht-l li{opacity:1;transform:none}.ht.go .ht-l li:nth-child(2){transition-delay:.1s}.ht.go .ht-l li:nth-child(3){transition-delay:.2s}.ht.go .ht-l li:nth-child(4){transition-delay:.3s}.ht.go .ht-l li:nth-child(5){transition-delay:.4s}
  .tg-y{font:700 34px/1 Oswald,sans-serif;color:#f3dd9b}.ht-l li.l .tg-y{color:#dfe6e2}
  .tg-r{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#a9d3bd}.tg-r b{font:900 22px "Source Sans 3",sans-serif;color:#fff;letter-spacing:0;margin-left:4px}
  .tg-o{font-weight:700;color:#fff}
  .ht-l small{font-size:13px;color:#b9c9c0;line-height:1.35}
  .hl{background:linear-gradient(180deg,#0b2a1c,#0c3a24);color:#fff;padding:32px 30px}
  .hl-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
  .lg-c{padding:20px;border-radius:16px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);opacity:0;transform:translateY(18px);transition:opacity .6s,transform .6s,background .25s}
  .hl.go .lg-c{opacity:1;transform:none}.hl.go .lg-c:nth-child(2){transition-delay:.12s}.hl.go .lg-c:nth-child(3){transition-delay:.24s}.hl.go .lg-c:nth-child(4){transition-delay:.36s}
  @media (hover:hover){.lg-c:hover{background:rgba(255,255,255,.1)}}
  .lg-top{display:flex;align-items:center;gap:14px}
  .lg-av{width:58px;height:58px;flex:none;border-radius:50%;display:grid;place-items:center;font:700 22px Oswald,sans-serif;color:#06150d;background:linear-gradient(135deg,#f3dd9b,#d4b25a);box-shadow:0 0 0 3px rgba(243,221,155,.25)}
  .lg-c.coach .lg-av{background:linear-gradient(135deg,#e6f2eb,#9fd5b6)}
  .lg-top b{display:block;font:700 20px "Source Sans 3",sans-serif}.lg-top small{color:#a9d3bd;font-size:13px}
  .lg-tag{margin-left:auto;font-style:normal;font:700 11px "Source Sans 3",sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:4px 9px;border-radius:999px;background:rgba(243,221,155,.15);color:#f3dd9b}
  .lg-c.coach .lg-tag{background:rgba(127,224,168,.15);color:#7fe0a8}
  .lg-ms{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 10px}
  .lg-m{font:700 12px "Source Sans 3",sans-serif;padding:5px 10px;border-radius:999px;background:rgba(255,255,255,.08);color:#e7eee9}
  .lg-m:before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px;background:#a9d3bd;vertical-align:0}
  .lg-m.g:before{background:#e8c25a}.lg-m.s:before{background:#d5dbd8}.lg-m.b:before{background:#c98b55}.lg-m.o:before{background:#7fb6ff}
  .lg-c p{margin:0;color:#c9d5cf;font-size:15px;line-height:1.5}
  .hc{background:#fff;padding:30px}
  .hc .hc-hd h3{color:var(--green-29,#0c3a24)}.hc .hc-hd p{color:var(--muted)}
  .hc-l{list-style:none;margin:0;padding:0 0 0 18px;position:relative}
  .hc-l:before{content:"";position:absolute;left:5px;top:6px;bottom:6px;width:2px;background:linear-gradient(#d4b25a,#1d6b43)}
  .hc-l li{position:relative;display:grid;grid-template-columns:140px 1fr;gap:16px;padding:0 0 18px 18px;opacity:0;transform:translateX(-12px);transition:opacity .5s,transform .5s}
  .hc.go .hc-l li{opacity:1;transform:none}.hc.go .hc-l li:nth-child(2){transition-delay:.1s}.hc.go .hc-l li:nth-child(3){transition-delay:.2s}.hc.go .hc-l li:nth-child(4){transition-delay:.3s}.hc.go .hc-l li:nth-child(5){transition-delay:.4s}
  .hc-l li:before{content:"";position:absolute;left:-19px;top:4px;width:14px;height:14px;border-radius:50%;background:#fff;border:3px solid #1d6b43}
  .hc-l li:last-child:before{background:#d4b25a;border-color:#d4b25a}
  .ct-y{font:700 16px "Source Sans 3",sans-serif;color:#1d6b43}
  .hc-l b{font:700 17px "Source Sans 3",sans-serif;color:var(--ink)}.hc-l p{margin:2px 0 0;color:#4d5a53;font-size:15px}
  .hc .hs-ref{background:#e3f1e9;color:#1d6b43}.hc .hs-ref:hover{background:#1d6b43;color:#fff}
  .hx-src{border-top:1px solid var(--line);padding:18px 0 4px}
  .hx-src h3{margin:0 22px 10px;font:700 var(--fs-title-3) Oswald,sans-serif;text-transform:uppercase;color:var(--green-29)}
  .hx-src>summary{display:flex;align-items:baseline;gap:10px;padding:16px 22px;cursor:pointer;list-style:none;font:700 var(--fs-headline) "Source Sans 3",sans-serif;color:var(--green-29)}
  .hx-src>summary::-webkit-details-marker{display:none}.hx-src>summary:before{content:"+";color:var(--green-50);width:14px}.hx-src[open]>summary:before{content:"–"}
  .hx-src>summary small{font:400 var(--fs-footnote) "Source Sans 3",sans-serif;color:var(--muted)}
  .hx-src ul{margin:0 22px 10px 40px;padding:0;columns:2;column-gap:28px;font-size:14px}.hx-src li{break-inside:avoid;margin:0 0 6px;color:var(--muted)}.hx-src a{color:#1d6b43}
  .hx-src p{margin:0 22px 18px;font-size:13px;font-style:italic;color:#6e767f}
  @media (max-width:1000px){.ht-l{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:700px){.ht,.hl,.hc{padding:26px 18px}.ht-l{grid-template-columns:1fr 1fr}.hl-g{grid-template-columns:1fr}.hc-l li{grid-template-columns:1fr;gap:2px}.hx-src ul{columns:1;margin-left:36px}}
  @media (prefers-reduced-motion:reduce){.ht-l li,.lg-c,.hc-l li{opacity:1!important;transform:none!important;transition:none!important}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
a='["hxR", "hxN", "hxA"]'; assert a in s
s=s.replace(a,'["hxR", "hxT", "hxN", "hxL", "hxC", "hxA"]',1)
open(P,'w').write(s); print('history2 ok')
