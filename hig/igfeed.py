# Adds the "Photo galleries" feed (latest @hmgirlshockey posts) to v2.html, replacing the old Reels link card.
import re,io,base64,json
from PIL import Image
P='v2.html'; s=open(P).read()
IG='https://www.instagram.com/hmgirlshockey/p/'
# newest first: (file, code, title, date, kind, game id)
FEED=[('0b_DgkqqjyBgfQ.jpg','DgkqqjyBgfQ','Gameday at Maple Grove','2026-12-05','game','45937949'),
      ('1_DgIFW1URMpe.jpg','DgIFW1URMpe','Gameday at Eden Prairie','2026-11-24','game','45706513'),
      ('2_DgAiJt8OsN0.jpg','DgAiJt8OsN0','Gameday at River Cities','2026-11-21','game','45937888'),
      ('3_Df19c9CuPX7.jpg','Df19c9CuPX7','Home opener vs Rosemount','2026-11-17','game','45706429'),
      ('4_DfudR0KuDXf.jpg','DfudR0KuDXf','Gameday vs Moorhead','2026-11-14','game','45706403'),
      ('5_DfrsuU4OuFV.jpg','DfrsuU4OuFV','Gameday vs Alexandria','2026-11-13','game','45706392'),
      ('6_Dfn5pRikX8I.jpg','Dfn5pRikX8I','NCAA signing day','2026-11-11','team',None),
      ('0_DdAXGK3jS7R.jpg','DdAXGK3jS7R','2026–27 schedule','2026-09-07','team',None),
      ('7_Dcl9Tl2R0xa.jpg','Dcl9Tl2R0xa','HMGH alumni in the NCAA','2026-08-28','team',None),
      ('8_DcCQX-3uEnQ.jpg','DcCQX-3uEnQ','Pioneers with Team USA','2026-08-14','team',None),
      ('9_Da_w2_UBPHS.jpg','Da_w2_UBPHS','USA U18 festival invites','2026-07-19','team',None)]
items=[]
for f,code,title,date,kind,gid in FEED:
    im=Image.open('ig/'+f).convert('RGB'); w=480
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=78,optimize=True,progressive=True)
    items.append({'u':IG+code+'/','t':title,'d':date,'k':kind,'g':gid,'img':'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()})
html='''<section class="card igf" id="gallery" aria-labelledby="igfH">
      <div class="igf-hd">
        <div><span class="igf-k">From @hmgirlshockey</span><h2 class="display" id="igfH">Photo galleries</h2></div>
        <div class="igf-nav">
          <a class="igf-all" href="https://www.instagram.com/hmgirlshockey/" target="_blank" rel="noopener">See all on Instagram ↗</a>
          <button class="igf-arr" data-d="-1" aria-label="Previous posts"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
          <button class="igf-arr" data-d="1" aria-label="More posts"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
        </div>
      </div>
      <ul class="igf-row" id="igfRow" role="list"></ul>
      <p class="igf-note">Latest posts from the team’s Instagram, saved Dec 5, 2026. Each card opens the post.</p>
    </section>'''
a=s.index('<a class="card igc"'); b=s.index('</a>',a)+4
s=s[:a]+html+s[b:]
css='''
  /* ---- Photo galleries: latest Instagram posts ---- */
  .igf{padding:24px 0 20px;background:#fff}
  .igf-hd{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;padding:0 24px 16px;flex-wrap:wrap}
  .igf-k{display:block;font:700 var(--fs-caption)/1 "Source Sans 3",sans-serif;letter-spacing:var(--track-caps);text-transform:uppercase;color:var(--green-50);margin-bottom:6px}
  .igf-hd h2{margin:0;font-size:var(--fs-title-3);color:var(--green-29)}
  .igf-nav{display:flex;align-items:center;gap:8px}
  .igf-all{font:600 var(--fs-subhead)/1 "Source Sans 3",sans-serif;color:var(--green-50);text-decoration:none;min-height:44px;display:inline-flex;align-items:center;padding:0 6px}
  .igf-all:hover{text-decoration:underline}
  .igf-arr{width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:#fff;color:#111;display:grid;place-items:center;cursor:pointer;transition:background var(--dur-fast) var(--ease-out),opacity var(--dur-fast)}
  .igf-arr:disabled{opacity:.35;cursor:default}
  @media (hover:hover){.igf-arr:not(:disabled):hover{background:#f2f4f3}}
  .igf-row{list-style:none;margin:0;padding:0 24px 4px;display:grid;grid-auto-flow:column;grid-auto-columns:clamp(220px,23%,300px);gap:4px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 24px;scrollbar-width:none;overscroll-behavior-x:contain}
  .igf-row::-webkit-scrollbar{display:none}
  .igf-row li{scroll-snap-align:start}
  .igf-c{position:relative;display:block;aspect-ratio:3/4;overflow:hidden;background:#0b1f15;color:#fff;text-decoration:none;--press:.98}
  .igf-c img{width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block;transition:transform var(--dur-slow) var(--ease-out)}
  .igf-c::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 45%,rgba(0,0,0,.82) 100%)}
  @media (hover:hover){.igf-c:hover img{transform:scale(1.04)}}
  .igf-ic{position:absolute;top:14px;left:14px;z-index:1;width:30px;height:30px;color:#fff;filter:drop-shadow(0 1px 2px rgba(0,0,0,.5))}
  .igf-tx{position:absolute;left:16px;right:16px;bottom:16px;z-index:1}
  .igf-t{font:700 var(--fs-headline)/1.1 Oswald,sans-serif;text-transform:uppercase;letter-spacing:.01em;margin:0 0 8px;text-wrap:balance}
  .igf-m{display:flex;align-items:center;gap:8px;font:600 var(--fs-subhead)/1 "Source Sans 3",sans-serif;font-variant-numeric:tabular-nums}
  .igf-r{font:800 var(--fs-caption)/1 "Source Sans 3",sans-serif;padding:5px 8px;border-radius:var(--r-pill);background:#4fd08a;color:#06301b;letter-spacing:.02em}
  .igf-r.l{background:#e5484d;color:#fff}.igf-r.t{background:#d9dee0;color:#111}
  .igf-c:focus-visible{outline-offset:-4px;outline:3px solid #fff}
  .igf-note{margin:12px 24px 0}
  /* ---- Footnotes & source lines: lighter, italic (still >= 4.5:1 contrast) ---- */
  .igf-note,.pg-note,.cmp-note,.rinks-note,.stand-note,.sx-note,.sx-foot,.pcd-src,.lu-note{font-style:italic;font-weight:400;letter-spacing:.005em;line-height:1.45}
  .igf-note,.pg-note,.cmp-note,.rinks-note,.stand-note,.sx-note,.sx-foot{color:#6e767f}
  .igf-note{font-size:var(--fs-footnote)}
  .lu-note{color:#a9d3bd}
  .sx-note{color:#5d656e}
  @media (max-width:700px){.igf-hd{padding:0 16px 14px}.igf-row{padding:0 16px 4px;scroll-padding:0 16px;grid-auto-columns:72%}.igf-note{margin:12px 16px 0}.igf-arr{display:none}.igf-hd{gap:0;padding-bottom:8px}.igf-all{padding:0}}
  @media (prefers-reduced-motion:reduce){.igf-c img{transition:none}.igf-row{scroll-behavior:auto}}
'''
i=s.rindex('</style>'); s=s[:i]+css+s[i:]
js='''
/* ===== Photo galleries: latest @hmgirlshockey posts (saved Dec 5, 2026). Game cards pull their score from RESULTS. */
const IGFEED = '''+json.dumps(items,separators=(',',':'))+''';
(function renderIgFeed(){
  const row = document.getElementById("igfRow"); if (!row) return;
  const MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  const fmtD = d => { const [y,m,dd] = d.split("-").map(Number); return `${MON[m-1]} ${dd}, ${y}`; };
  const icon = '<svg class="igf-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="7" y="3" width="14" height="14" rx="2"/><path d="M3 7v12a2 2 0 0 0 2 2h12"/><path d="M7 14l4-4 3 3 2-2 5 5"/></svg>';
  row.innerHTML = IGFEED.map(p => {
    let res = "", title = p.t;
    const r = p.g && SCHED.R.find(x => String(x[0]) === p.g), sc = p.g && RESULTS[p.g];
    if (r) {
      const home = r[3] === 0, opp = ABBR[home ? r[2] : r[3]];
      title = `HM ${home ? "vs" : "@"} ${opp}`;
      if (sc) { const us = home ? sc[1] : sc[0], th = home ? sc[0] : sc[1], k = us > th ? "W" : us < th ? "L" : "T";
        res = `<span class="igf-r ${k === "W" ? "" : k.toLowerCase()}">${k} ${us}–${th}</span>`; }
    }
    const label = `${p.t}, ${fmtD(p.d)}${sc ? ", " + res.replace(/<[^>]+>/g, "") : ""}. Opens on Instagram`;
    return `<li><a class="igf-c" href="${p.u}" target="_blank" rel="noopener" aria-label="${label}"><img src="${p.img}" alt="" loading="lazy" decoding="async">${icon}<div class="igf-tx"><h3 class="igf-t">${title}</h3><div class="igf-m">${res}<span>${fmtD(p.d)}</span></div></div></a></li>`;
  }).join("");
  const arrows = [...document.querySelectorAll(".igf-arr")];
  const sync = () => { arrows[0].disabled = row.scrollLeft < 4; arrows[1].disabled = row.scrollLeft + row.clientWidth > row.scrollWidth - 4; };
  arrows.forEach(b => b.addEventListener("click", () => row.scrollBy({left: +b.dataset.d * row.clientWidth * .9, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"})));
  row.addEventListener("scroll", sync, {passive: true}); addEventListener("resize", sync); sync();
})();
'''
i=s.rindex('</script>'); s=s[:i]+js+s[i:]
open(P,'w').write(s); print('igfeed ok',len(s))
