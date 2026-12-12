# Instagram section, option A: "Follow the Pioneers" banner with a phone (newest post) + Instagram-style post cards below
P='v2.html'; s=open(P).read()
IG='https://www.instagram.com/hmgirlshockey/'
ICO_IG='<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
i=s.index('    <section class="card igf" id="gallery"'); j=s.index('</section>',i)+len('</section>')
s=s[:i]+f'''    <section class="card igf igA" id="gallery" aria-labelledby="igfH">
      <div class="igA-bn">
        <div class="igA-tx">
          <span class="igA-k">{ICO_IG} Instagram</span>
          <h2 class="display" id="igfH">Follow the Pioneers</h2>
          <p>Gameday graphics, finals, signing days and Team USA news, straight from @hmgirlshockey.</p>
          <a class="igA-fb" href="{IG}" target="_blank" rel="noopener">Follow @hmgirlshockey</a>
        </div>
        <a class="igA-ph" id="igaPhone" href="{IG}" target="_blank" rel="noopener" aria-label="Newest post on Instagram"></a>
      </div>
      <div class="igf-hd igA-hd">
        <h3>Latest posts</h3>
        <div class="igf-nav">
          <a class="igf-all" href="{IG}" target="_blank" rel="noopener">See all on Instagram ↗</a>
          <button class="igf-arr" data-d="-1" aria-label="Previous posts"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
          <button class="igf-arr" data-d="1" aria-label="More posts"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
        </div>
      </div>
      <ul class="igA-row" id="igfRow" role="list"></ul>
      <p class="igf-note">Latest posts from the team’s Instagram, saved Nov 29, 2026. Each card opens the post.</p>
    </section>'''+s[j:]
# renderer
i=s.index('(function renderIgFeed(){'); j=s.index('})();',i)+len('})();')
s=s[:i]+r'''(function renderIgFeed(){
  const row = document.getElementById("igfRow"); if (!row) return;
  const MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
  const fmtD = d => { const [y,m,dd] = d.split("-").map(Number); return `${MON[m-1]} ${dd}`; };
  const crest = TEAM_LOGO();
  const I = {heart:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-4.5-9.5-9A5.5 5.5 0 0 1 12 6a5.5 5.5 0 0 1 9.5 6c-2.5 4.5-9.5 9-9.5 9z"/></svg>',
    com:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/></svg>',
    send:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 3L9 13M22 3l-7 18-3-8-8-3z"/></svg>',
    save:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 3h12v18l-6-4-6 4z"/></svg>'};
  const result = p => { const r = p.g && SCHED.R.find(x => String(x[0]) === p.g), sc = p.g && RESULTS[p.g]; if (!r || !sc) return null;
    const home = r[3] === 0, us = home ? sc[1] : sc[0], th = home ? sc[0] : sc[1]; return {k: us > th ? "W" : us < th ? "L" : "T", s: `${us}–${th}`}; };
  const head = d => `<header><span class="av"><img src="${crest}" alt=""></span><b>hmgirlshockey</b>${d ? `<small>${d}</small>` : ""}</header>`;
  const acts = `<div class="ac" aria-hidden="true">${I.heart}${I.com}${I.send}<span></span>${I.save}</div>`;
  const cap = p => { const r = result(p); return `<p><b>hmgirlshockey</b> ${esc(p.t)}${r ? ` · <span class="rs ${r.k}">${r.k} ${r.s}</span>` : ""}</p>`; };
  const [first, ...rest] = IGFEED;
  const ph = document.getElementById("igaPhone");
  if (ph && first) { ph.href = first.u; ph.innerHTML = `<span class="scr">${head("")}<img class="im" src="${first.img}" alt="">${acts}${cap(first)}</span>`; }
  row.innerHTML = rest.map(p => `<li><a class="pc" href="${p.u}" target="_blank" rel="noopener" aria-label="${esc(p.t)}, ${fmtD(p.d)}. Opens on Instagram">${head(fmtD(p.d))}<img class="im" src="${p.img}" alt="" loading="lazy" decoding="async">${acts}${cap(p)}</a></li>`).join("");
  const arrows = [...document.querySelectorAll("#gallery .igf-arr")];
  const sync = () => { arrows[0].disabled = row.scrollLeft < 4; arrows[1].disabled = row.scrollLeft + row.clientWidth > row.scrollWidth - 4; };
  arrows.forEach(b => b.addEventListener("click", () => row.scrollBy({left: +b.dataset.d * row.clientWidth * .9, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"})));
  row.addEventListener("scroll", sync, {passive: true}); addEventListener("resize", sync); sync();
})();'''+s[j:]
css='''
  /* Instagram: banner + phone + post cards */
  .igA{padding:22px 0 18px}
  .igA-bn{display:grid;grid-template-columns:1.2fr 1fr;gap:30px;align-items:center;margin:0 22px;background:linear-gradient(135deg,#0f3a26,#0b2a1c);border-radius:18px;padding:30px 36px 0;overflow:hidden;color:#fff}
  .igA-tx{padding-bottom:30px}
  .igA-k{display:inline-flex;gap:6px;align-items:center;font:700 var(--fs-caption) "Source Sans 3",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#7fe0a8}
  .igA-bn h2{margin:8px 0;font-size:clamp(28px,3.4vw,40px);line-height:1;color:#fff}
  .igA-bn p{margin:0 0 18px;color:#b9d8c6;font-size:var(--fs-body);max-width:420px}
  .igA-fb{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:12px;background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888);color:#fff;font:700 var(--fs-subhead) "Source Sans 3",sans-serif;text-decoration:none;box-shadow:0 8px 20px rgba(220,39,67,.3);transition:transform var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.igA-fb:hover{transform:translateY(-1px)}}
  .igA-fb:focus-visible,.igA-ph:focus-visible,.igA .pc:focus-visible{outline:2px solid #7fe0a8;outline-offset:3px}
  .igA-ph{justify-self:center;align-self:end;display:block;width:250px;height:400px;border-radius:38px 38px 0 0;background:#111;padding:10px 10px 0;box-shadow:0 30px 60px rgba(0,0,0,.45);text-decoration:none;transition:transform var(--dur-base) var(--ease-out)}
  @media (hover:hover){.igA-ph:hover{transform:translateY(-6px)}}
  .igA-ph .scr{display:block;height:100%;border-radius:30px 30px 0 0;overflow:hidden;background:#fff;color:#111}
  .igA header{display:flex;align-items:center;gap:8px;padding:10px 10px 8px}
  .igA header b{font:700 13px "Source Sans 3",sans-serif;color:#111}
  .igA header small{margin-left:auto;font-size:12px;color:#737b83}
  .igA .av{width:28px;height:28px;flex:none;border-radius:50%;padding:2px;background:linear-gradient(45deg,#f09433,#e6683c,#dc2743,#cc2366,#bc1888)}
  .igA .av img{width:100%;height:100%;border-radius:50%;background:#fff;object-fit:contain;padding:2px;box-sizing:border-box;display:block}
  .igA .im{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
  .igA .ac{display:flex;gap:12px;padding:9px 10px 4px;color:#222}
  .igA .ac svg{width:21px;height:21px}
  .igA .ac span{flex:1}
  .igA .pc p,.igA-ph p{margin:0;padding:0 10px 12px;font-size:13px;line-height:1.35;color:#222}
  .igA .rs{font-weight:700;color:#1d6b43}.igA .rs.L{color:#b3261e}
  .igA-hd{padding:20px 22px 12px;align-items:center}
  .igA-hd h3{margin:0;font:700 var(--fs-title-3) Oswald,sans-serif;text-transform:uppercase;color:var(--green-29)}
  .igA-row{list-style:none;margin:0;padding:0 22px 6px;display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 42px)/4);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 22px;scrollbar-width:none}
  .igA-row::-webkit-scrollbar{display:none}
  .igA-row li{scroll-snap-align:start}
  .igA .pc{display:block;height:100%;border:1px solid #e3e6e5;border-radius:14px;overflow:hidden;background:#fff;text-decoration:none;color:#222;transition:transform var(--dur-fast) var(--ease-out),box-shadow var(--dur-fast) var(--ease-out)}
  @media (hover:hover){.igA .pc:hover{transform:translateY(-3px);box-shadow:0 12px 26px rgba(0,0,0,.12)}}
  .igA .igf-note{margin:12px 22px 0}
  @media (max-width:900px){.igA-row{grid-auto-columns:calc((100% - 14px)/2.3)}}
  @media (max-width:700px){.igA-bn{grid-template-columns:1fr;margin:0 14px;padding:24px 22px 0;text-align:left}.igA-tx{padding-bottom:6px}.igA-ph{width:220px;height:300px}.igA-hd{padding:18px 16px 10px}.igA-row{padding:0 16px 6px;scroll-padding:0 16px;grid-auto-columns:72%}.igA .igf-note{margin:12px 16px 0}}
  @media (prefers-reduced-motion:reduce){.igA-ph,.igA .pc,.igA-fb{transition:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
URI=open('photos/igbg.uri').read()
s=s.replace('</style>','''
  /* ghosted team photo behind the Instagram banner */
  .igA-bn{position:relative;isolation:isolate}
  .igA-bn:before{content:"";position:absolute;inset:0;z-index:-1;background:url(%s) center 55%%/cover no-repeat;opacity:.32;filter:grayscale(.35) contrast(1.05)}
  .igA-bn:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(11,42,28,.92) 0%%,rgba(11,42,28,.7) 45%%,rgba(11,42,28,.35) 100%%)}
  @media (prefers-reduced-motion:no-preference){.igA-bn:before{animation:igbgKb 26s ease-in-out infinite alternate}}
  @keyframes igbgKb{from{transform:scale(1)}to{transform:scale(1.08)}}
  .igA-bn{overflow:hidden}
</style>''' % URI,1)
open(P,'w').write(s); print('igA ok')
