# Records: open (not collapsed). All-time leaders as a team poster (like 2026-27 Leaders) + top-5 boards, then season by season.
import base64
P='v2.html'; s=open(P).read()
def ph(k): return 'data:image/webp;base64,'+base64.b64encode(open(f'photos/leg/{k}.webp','rb').read()).decode()
i=s.index('<details class="hx-more">'); j=s.index('</details>',i)+len('</details>')
new=f'''<section class="hx-more rec" aria-labelledby="recH">
  <div class="rec-hd"><h3 id="recH">Program records</h3><p>All-time leaders in Hill-Murray girls hockey. Current Pioneers in green; tap one to open her card.</p></div>
  <div class="ldr-row lp rec-p" id="recPoster"></div>
  <div class="rec-top" id="recTop"></div>
  <div class="rec-ss"><h3>Season by season</h3><div class="ph-tw"><table class="ph-t" id="phSeasons"></table></div></div>
  <div hidden><div id="phTabs"></div><ol id="phLead"></ol><ul id="phAlum"></ul></div>
</section>'''
s=s[:i]+new+s[j:]
css='''
  /* records: open poster */
  .hx-more.rec{border-top:1px solid rgba(212,178,90,.3);padding:30px 30px 34px;color:#fff;background:radial-gradient(80% 50% at 50% 0%,#14402a,#07170f 70%)}
  .rec-hd h3,.rec-ss h3{margin:0;font:700 34px Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .rec-hd p{margin:6px 0 0;color:#a9cdb9;font:500 15px "Source Sans 3",sans-serif}
  .rec-p{margin-top:18px}
  .rec-p .lp-ph.rect{height:100%;width:100%;object-fit:cover;object-position:50% 15%;margin:0;filter:none;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent);mask-image:linear-gradient(180deg,#000 70%,transparent)}
  .rec-p .lp-c:not([data-player]){cursor:default}
  .rec-p .lp-yr{display:block;margin:-4px 0 6px;font:600 13px "Source Sans 3",sans-serif;color:#a9cdb9}
  .rec-top{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:18px}
  .rec-b{border-radius:16px;background:rgba(6,20,13,.8);border:1px solid rgba(255,255,255,.1);padding:14px 16px}
  .rec-b h4{margin:0 0 8px;font:700 13px "Source Sans 3",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#d4b25a}
  .rec-b ol{margin:0;padding:0;list-style:none}
  .rec-b li{display:flex;align-items:center;gap:10px;padding:7px 0;border-top:1px solid rgba(255,255,255,.07)}
  .rec-b li:first-child{border-top:0}
  .rec-b li i{width:18px;font:700 14px Oswald,sans-serif;font-style:normal;color:rgba(255,255,255,.45)}
  .rec-b li span{flex:1;min-width:0;display:flex;flex-direction:column;font:700 15px "Source Sans 3",sans-serif;color:#fff}
  .rec-b li small{font:600 12px "Source Sans 3",sans-serif;color:#a9cdb9}
  .rec-b li b{font:700 22px Oswald,sans-serif;color:#fff}
  .rec-b li:first-child b{color:#f3dd9b}
  .rec-b li.on span{color:#7fe0a8}
  .rec-b li[data-player]{cursor:pointer}@media (hover:hover){.rec-b li[data-player]:hover span{text-decoration:underline}}
  .rec-ss{margin-top:28px}
  .rec-ss .ph-tw{margin-top:12px;border-radius:16px;overflow:auto;border:1px solid rgba(255,255,255,.1);background:rgba(6,20,13,.8)}
  .rec-ss .ph-t{width:100%;border-collapse:collapse;color:#dfeee6;font:500 15px "Source Sans 3",sans-serif}
  .rec-ss .ph-t th{position:sticky;top:0;background:#0b2a1c;color:#d4b25a;font:700 12px "Source Sans 3",sans-serif;letter-spacing:.14em;text-transform:uppercase;text-align:left;padding:11px 14px}
  .rec-ss .ph-t td,.rec-ss .ph-t th{text-align:left!important;white-space:nowrap}
  .rec-ss .ph-t td{padding:10px 14px;border-top:1px solid rgba(255,255,255,.07);font-variant-numeric:tabular-nums}
  .rec-ss .ph-t tr.ch td{background:rgba(212,178,90,.12);color:#fff}.rec-ss .ph-t tr.ch td:last-child{color:#f3dd9b;font-weight:700}
  @media (max-width:900px){.rec-top{grid-template-columns:1fr 1fr}}
  @media (max-width:560px){.hx-more.rec{padding:24px 14px}.rec-top{grid-template-columns:1fr 1fr;gap:10px}.rec-b{padding:12px 10px}.rec-b li{gap:6px}.rec-b li span{font-size:13px}.rec-b li b{font-size:18px}.rec-b li i{width:12px}.rec-ss .ph-t td,.rec-ss .ph-t th{padding:9px 8px;font-size:13.5px}.rec-hd h3,.rec-ss h3{font-size:28px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* records poster */
(function(){const row=document.getElementById("recPoster");if(!row||typeof EPD==="undefined")return;
 const LEG={"Hannah Brandt":"%HB%","Chloe Boreen":"%CB%","Abigail Boreen":"%AB%"};
 const ppl=PEOPLE(),num=nm=>{const o=ppl.find(p=>p.name===nm);return o?o.n:null};
 const L=EPD.lead,find=(k,nm)=>(L[k]||[]).find(r=>r[0]===nm);
 const car=nm=>{const p=find("pts",nm),g=find("g",nm),a=find("a",nm);const P=p?+p[2]:null,G=g?+g[2]:null,A=a?+a[2]:(P!=null&&G!=null?P-G:null);return {gp:(p||g||a||[])[1],P,G,A}};
 const cats=[["pts","Points"],["g","Goals"],["a","Assists"],["season","Best season"]];
 const G=cats.map(([k,l])=>{const r=L[k][0];return {nm:r[0],l:[[k,l,r]]}});
 row.style.setProperty("--n",G.length);row.style.setProperty("--crest",`url(${BRAND.cg})`);
 row.innerHTML=`<div class="lp-stage" aria-hidden="true"></div>`+G.map((g,i)=>{const n=num(g.nm),[fn,ln]=splitName(g.nm),c=car(g.nm),ks=g.l.map(x=>x[0]);
  const cut=n!=null&&PHOTOS.cut[n],img=cut?`<img class="lp-ph" src="${cut}" alt="">`:LEG[g.nm]?`<img class="lp-ph rect" src="${LEG[g.nm]}" alt="">`:`<span class="lp-ini">${esc(initials(g.nm))}</span>`;
  const lab=g.l.map(x=>x[1]),labs=lab.length>1?lab.slice(0,-1).join(", ")+" & "+lab.slice(-1):lab[0];
  const sea=g.l.find(x=>x[0]==="season");
  const lines=sea&&ks.length===1?[[sea[2][2],"PTS in "+sea[2][1].replace(/^(\\d{4})-\\d{2}(\\d{2})$/,"$1–$2"),1],[c.P,"career PTS"],[c.G,"career G"]]:[[c.P,"PTS",ks.includes("pts")],[c.G,"G",ks.includes("g")],[c.A,"A",ks.includes("a")],[c.gp,"GP"]];
  return `<${n!=null?"button type=\\"button\\" data-player=\\""+n+"\\"":"div"} class="lp-c ldr-c" style="--i:${i}" aria-label="All-time ${esc(labs)} leader: ${esc(g.nm)}">
   <span class="lp-top">${n!=null?`<span class="lp-num">${n}</span>`:""}${img}</span>
   <span class="lp-pan"><span class="lp-nm"><i>${esc(fn)}</i><b>${esc(ln)}</b></span><span class="lp-lab">All-time ${esc(labs)} leader</span>${n!=null?"":`<span class="lp-yr">Pioneers alumna</span>`}
   ${lines.filter(x=>x[0]!=null).map(([v,k,hi])=>`<span class="lp-ln${hi?" hi":""}"><b>${v}</b><em>${k}</em></span>`).join("")}</span></${n!=null?"button":"div"}>`}).join("");
 const act=new Set(PLAYERS.map(p=>p[1]).concat(GOALIES.map(q=>q[1])));
 document.getElementById("recTop").innerHTML=cats.map(([k,l])=>`<section class="rec-b"><h4>${l}</h4><ol>${L[k].slice(0,5).map((r,i)=>{const n=num(r[0]),on=act.has(r[0]);
   return `<li class="${on?"on":""}"${on&&n!=null?` data-player="${n}" tabindex="0"`:""}><i>${i+1}</i><span>${esc(r[0])}<small>${k==="season"?r[1].replace(/^(\\d{4})-\\d{2}(\\d{2})$/,"$1–$2"):r[1]+" GP"}</small></span><b>${r[2]}</b></li>`}).join("")}</ol></section>`).join("");
 const go=e=>{const b=e.target.closest("[data-player]");if(b&&(e.type==="click"||e.key==="Enter"))openPlayer(+b.dataset.player)};
 [row,document.getElementById("recTop")].forEach(x=>{x.addEventListener("click",go);x.addEventListener("keydown",go)});
})();
'''.replace('%HB%',ph('HB')).replace('%CB%',ph('CBp')).replace('%AB%',ph('AB'))
k=s.rindex('</script>'); s=s[:k]+js+s[k:]
open(P,'w').write(s)
