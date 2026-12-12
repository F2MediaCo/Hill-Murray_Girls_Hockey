# Static alumni tracker: every past Pioneer at the next level (Elite Prospects rosters 2009-10 to 2022-23)
import json,sys
sys.path.insert(0,'raw'); from alumni_all import A
P='v2.html'; s=open(P).read()
active={a[0] for a in json.load(open('raw/epd_hist.json'))['alum'] if a[3] is not None and 'MNHP' not in a[2]}
def lv(l):
    if 'OGQ' in l: return ('intl','Intl')
    if 'OG' in l: return ('oly','Olympics')
    if 'PWHL' in l or 'NWHL' in l: return ('pro','Pro')
    if 'NCAA III' in l: return ('d3','D-III')
    if 'NCAA' in l: return ('d1','D-I')
    return ('club','ACHA')
rows=[]
for n,yrs,path in A:
    stops=[p.split(' · ') for p in path.split(' | ')]
    seen=[];lvls=[]
    for t,l in stops:
        k=lv(l)
        if k not in lvls: lvls.append(k)
    top=['oly','pro','intl','d1','d3','club']; best=min(lvls,key=lambda k:top.index(k[0]))
    grad=yrs.split('-')[1]
    teams=' → '.join(dict.fromkeys(t for t,l in stops))
    rows.append((int(grad),n,teams,lvls,best[0],n in active))
rows.sort(key=lambda r:(-r[0],r[1]))
cnt=lambda k:sum(1 for r in rows if any(x[0]==k for x in r[3]))
tr=''.join(f'<tr data-l="{" ".join(x[0] for x in r[3])}"><td class="g">{r[0]}</td><td class="n">{r[1]}{" <em>Active</em>" if r[5] else ""}</td><td class="t">{r[2]}</td><td class="l">{"".join(f"<span class=\"at-b {k}\">{v}</span>" for k,v in r[3])}</td></tr>' for r in rows)
chips=[('all',f'All {len(rows)}'),('d1',f'D-I {cnt("d1")}'),('d3',f'D-III {cnt("d3")}'),('club',f'ACHA {cnt("club")}'),('pro',f'Pro {cnt("pro")}'),('oly',f'Olympics {cnt("oly")}')]
blk=f'''<div class="at" id="hxAT"><div class="at-hd"><div><h3>Alumni tracker</h3><p>Every Pioneer from the 2009–10 through 2022–23 rosters who went on to play college, pro or international hockey. Current players are marked Active.</p></div>
  <div class="at-f" role="group" aria-label="Filter by level">{"".join(f'<button type="button" data-f="{k}" class="{"on" if k=="all" else ""}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in chips)}</div></div>
  <div class="at-w"><table class="at-t"><thead><tr><th>Class</th><th>Player</th><th>Next level</th><th>Level</th></tr></thead><tbody>{tr}</tbody></table></div>
  <p class="at-n">From Elite Prospects player histories, Dec 5, 2026. Class is the last season on the Hill-Murray roster. Earlier seasons are not yet in the record.</p></div>
'''
a='<div class="ha" id="hxA">'; i=s.index(a); j=s.index('<details class="hx-more">',i)
s=s[:j]+blk+'        '+s[j:]
css='''
  /* alumni tracker (static) */
  .at{background:#fff;padding:30px}
  .at-hd{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;margin-bottom:14px}
  .at h3{margin:0 0 4px;font:700 30px Oswald,sans-serif;text-transform:uppercase;color:var(--green-29,#0c3a24)}
  .at-hd p{margin:0;color:var(--muted);max-width:640px}
  .at-f{display:flex;gap:6px;flex-wrap:wrap}
  .at-f button{min-height:40px;padding:0 14px;border-radius:999px;border:1px solid #d6e0da;background:#fff;color:#1d6b43;font:600 13.5px "Source Sans 3",sans-serif;cursor:pointer}
  .at-f button.on{background:#0c3a24;border-color:#0c3a24;color:#fff}
  .at-w{max-height:560px;overflow:auto;border:1px solid var(--line);border-radius:14px}
  .at-t{width:100%;border-collapse:collapse;font-size:14.5px}
  .at-t th{position:sticky;top:0;background:#f4f7f5;text-align:left;font:700 11.5px "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#4d5a53;padding:10px 14px;border-bottom:1px solid var(--line)}
  .at-t td{padding:10px 14px;border-bottom:1px solid #eef1ef;vertical-align:top}
  .at-t tr:nth-child(even) td{background:#fafcfb}
  .at-t .g{font-weight:700;color:#1d6b43;width:70px}.at-t .n{font-weight:700;white-space:nowrap}.at-t .t{color:#3b4148}
  .at-t em{font-style:normal;font:700 10.5px "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;background:#e3f1e9;color:#1d6b43;padding:2px 7px;border-radius:999px;margin-left:6px;vertical-align:1px}
  .at-b{display:inline-block;margin:0 4px 3px 0;padding:2px 8px;border-radius:999px;font:700 11.5px "Source Sans 3",sans-serif;background:#eef1ef;color:#3b4148}
  .at-b.d1{background:#0c3a24;color:#fff}.at-b.d3{background:#cfe6d9;color:#0c3a24}.at-b.club{background:#eef1ef;color:#4d5a53}
  .at-b.pro{background:#5c3d8f;color:#fff}.at-b.oly{background:#d4b25a;color:#0c3a24}.at-b.intl{background:#dbe6f1;color:#1f4f7a}
  .at-n{margin:10px 0 0;font-size:12.5px;font-style:italic;color:#6e767f}
  @media (max-width:700px){.at{padding:24px 14px}.at-t .t{font-size:13px}.at-t th:first-child,.at-t td.g{width:48px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* alumni tracker filter (static, no animation) */
(function(){const f=document.querySelector(".at-f");if(!f)return;f.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const k=b.dataset.f;
 f.querySelectorAll("button").forEach(x=>{const on=x===b;x.classList.toggle("on",on);x.setAttribute("aria-pressed",on)});
 document.querySelectorAll(".at-t tbody tr").forEach(r=>{r.hidden=k!=="all"&&!r.dataset.l.split(" ").includes(k)});});})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs'); s=s[:k]+js+'\n'+s[k:]
open(P,'w').write(s); print('alumtrack ok',len(rows))
