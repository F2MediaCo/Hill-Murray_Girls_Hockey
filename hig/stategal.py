# State tournament photo wall in History (after Championship nights), with reveal animation + lightbox
import json
P='v2.html'; s=open(P).read()
G=json.load(open('photos/state/state.json'))
tiles=''.join(f'<button type="button" class="sg-t{" w" if g["k"]=="wide" else ""}" data-i="{i}" style="--d:{(i%6)*.08:.2f}s" aria-label="Open photo: {g["cap"]}"><img src="{g["src"]}" alt="{g["cap"]}" loading="lazy" decoding="async"><span>{g["cap"]}</span></button>' for i,g in enumerate(G))
blk=f'''<div class="sg" id="hxG"><div class="sg-hd"><span class="sg-k">2025 &amp; 2026 state tournaments</span><h3>Back to back</h3><p>Moments from the Pioneers’ back-to-back Class 2A title runs in the 2024–25 and 2025–26 seasons.</p></div>
          <div class="sg-g">{tiles}</div></div>
        <div class="sg-lb" id="sgLb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button type="button" class="sg-x" aria-label="Close">×</button><button type="button" class="sg-a p" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption></figcaption></figure><button type="button" class="sg-a n" aria-label="Next photo">›</button></div>
'''
a='        <div class="hnum" id="hxN">'; assert a in s
s=s.replace(a,blk+a,1)
css='''
  /* state tournament photo wall */
  .sg{background:#06150d;color:#fff;padding:32px 30px 34px}
  .sg-k{font:700 12px "Source Sans 3",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#f3dd9b}
  .sg h3{margin:6px 0 4px;font:700 clamp(30px,4vw,44px)/1 Oswald,sans-serif;text-transform:uppercase;color:#fff}
  .sg-hd p{margin:0 0 20px;color:#a9d3bd}
  .sg-g{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:210px;grid-auto-flow:dense;gap:10px}
  .sg-t{position:relative;padding:0;border:0;border-radius:14px;overflow:hidden;cursor:zoom-in;background:#111;opacity:0;transform:translateY(24px) scale(.97);transition:opacity .7s var(--d),transform .7s cubic-bezier(.2,.8,.2,1) var(--d)}
  .sg-t:nth-child(4n+2),.sg-t:nth-child(5n){grid-row:span 2}
  .sg-t.w{grid-column:span 2;grid-row:span 2}
  .sg-t:last-child{grid-column:span 2}
  @media (max-width:900px){.sg-t:last-child{grid-column:span 2}}
  .sg.go .sg-t{opacity:1;transform:none}
  .sg-t img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s cubic-bezier(.2,.8,.2,1),filter .4s}
  .sg-t span{position:absolute;left:0;right:0;bottom:0;padding:30px 12px 10px;background:linear-gradient(transparent,rgba(0,0,0,.75));font:700 13.5px "Source Sans 3",sans-serif;text-align:left;color:#fff;opacity:0;transform:translateY(8px);transition:opacity .3s,transform .3s}
  @media (hover:hover){.sg-t:hover img{transform:scale(1.06)}.sg-t:hover span{opacity:1;transform:none}}
  .sg-t:focus-visible{outline:3px solid #f3dd9b;outline-offset:2px}.sg-t:focus-visible span{opacity:1;transform:none}
  .sg-lb{position:fixed;inset:0;z-index:300;background:rgba(3,10,6,.94);display:flex;align-items:center;justify-content:center;gap:10px;padding:20px}
  .sg-lb[hidden]{display:none}
  .sg-lb figure{margin:0;max-width:min(1000px,86vw);text-align:center}
  .sg-lb img{max-width:100%;max-height:82vh;border-radius:12px;box-shadow:0 20px 60px rgba(0,0,0,.6);animation:sgIn .35s ease}
  @keyframes sgIn{from{opacity:0;transform:scale(.96)}}
  .sg-lb figcaption{margin-top:12px;color:#dfe7e2;font:600 15px "Source Sans 3",sans-serif}
  .sg-a,.sg-x{width:52px;height:52px;flex:none;border-radius:50%;border:1px solid rgba(243,221,155,.4);background:rgba(255,255,255,.06);color:#f3dd9b;font:400 32px/1 "Source Sans 3",sans-serif;cursor:pointer}
  .sg-x{position:absolute;top:18px;right:18px;font-size:30px}
  @media (hover:hover){.sg-a:hover,.sg-x:hover{background:#f3dd9b;color:#06150d}}
  @media (max-width:900px){.sg-g{grid-template-columns:repeat(2,1fr);grid-auto-rows:170px}}
  @media (max-width:700px){.sg-t:nth-child(n){grid-row:span 1}.sg-t.w{grid-row:span 2}.sg{padding:26px 14px}.sg-t span{opacity:1;transform:none}.sg-a{position:absolute;bottom:20px}.sg-a.p{left:calc(50% - 64px)}.sg-a.n{right:calc(50% - 64px)}}
  @media (prefers-reduced-motion:reduce){.sg-t{opacity:1!important;transform:none!important;transition:none}.sg-lb img{animation:none}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
js='''
/* ===== State tournament photo wall: lightbox ===== */
(function(){
  const lb = document.getElementById("sgLb"); if (!lb) return;
  const tiles = [...document.querySelectorAll(".sg-t")], img = lb.querySelector("img"), cap = lb.querySelector("figcaption");
  let i = 0, last = null;
  const show = k => { i = (k + tiles.length) % tiles.length; const t = tiles[i].querySelector("img"); img.src = t.src; img.alt = t.alt; cap.textContent = `${t.alt} · ${i + 1} of ${tiles.length}`; img.style.animation = "none"; void img.offsetWidth; img.style.animation = ""; };
  const open = k => { last = document.activeElement; show(k); lb.hidden = false; document.body.style.overflow = "hidden"; lb.querySelector(".sg-x").focus(); };
  const close = () => { lb.hidden = true; document.body.style.overflow = ""; last && last.focus(); };
  tiles.forEach((t, k) => t.addEventListener("click", () => open(k)));
  lb.querySelector(".sg-x").onclick = close; lb.querySelector(".p").onclick = () => show(i - 1); lb.querySelector(".n").onclick = () => show(i + 1);
  lb.addEventListener("click", e => { if (e.target === lb) close(); });
  addEventListener("keydown", e => { if (lb.hidden) return; if (e.key === "Escape") close(); if (e.key === "ArrowRight") show(i + 1); if (e.key === "ArrowLeft") show(i - 1); });
  let x0 = null; lb.addEventListener("touchstart", e => x0 = e.touches[0].clientX, {passive: true});
  lb.addEventListener("touchend", e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); x0 = null; });
})();
'''
k=s.index('/* ===== Games: Last game / Next game tabs'); s=s[:k]+js+'\n'+s[k:]
a='["hxR", "hxT", "hxN", "hxL", "hxC", "hxA"]'; assert a in s
s=s.replace(a,'["hxR", "hxT", "hxG", "hxN", "hxL", "hxW", "hxC", "hxA"]',1)
open(P,'w').write(s); print('stategal ok')
