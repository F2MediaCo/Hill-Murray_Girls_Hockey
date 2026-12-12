# 2026-27 Leaders -> Team Poster (option 1). One photo per player: categories a player leads are merged into one column.
P='v2.html'; s=open(P).read()
a=s.index('  const POSN = {F: "F", D: "D", G: "G"};',s.index('function renderLeaders()'))
b=s.index('}).join("");\n}',a)+len('}).join("");\n}')
new='''  const G = [];
  for (const x of L) { const g = G.find(o => o.n === x.n); if (g) g.l.push(x.l); else G.push({...x, l: [x.l]}); }
  const P = n => PLAYERS.find(p => p[0] === n), K = n => GOALIES.find(q => q[0] === n);
  const lines = g => { if (g.pos === "G") { const q = K(g.n); return [[q[12], "SV%", g.l.includes("Save %")], [q[11], "GAA"], [`${q[5]}-${q[6]}-${q[7]}`, "W-L-T"]]; }
    const p = P(g.n); return [[p[7], "PTS", g.l.includes("Points")], [p[5], "G", g.l.includes("Goals")], [p[6], "A", g.l.includes("Assists")], [p[4], "GP"]]; };
  row.className = "ldr-row lp"; row.style.setProperty("--n", G.length);
  row.innerHTML = `<div class="lp-stage" aria-hidden="true"></div>` + G.map((g, i) => { const [fn, ln] = splitName(g.name);
    const ph = PHOTOS.cut[g.n] ? `<img class="lp-ph" src="${PHOTOS.cut[g.n]}" alt="">` : `<span class="lp-ini">${esc(initials(g.name))}</span>`;
    const lab = g.l.length > 1 ? g.l.slice(0, -1).join(", ") + " & " + g.l.slice(-1) : g.l[0];
    return `<button type="button" class="lp-c ldr-c" data-player="${g.n}" style="--i:${i}" aria-label="${esc(lab)} leader: #${g.n} ${esc(g.name)}">
      <span class="lp-top"><span class="lp-num">${g.n}</span>${ph}</span>
      <span class="lp-pan"><span class="lp-nm"><i>${esc(fn)}</i><b>${esc(ln)}</b></span><span class="lp-lab">${esc(lab)} leader</span>
      ${lines(g).map(([v, k, hi]) => `<span class="lp-ln${hi ? " hi" : ""}"><b>${v}</b><em>${k}</em></span>`).join("")}</span></button>`; }).join("");
}'''
s=s[:a]+new+s[b:]
css='''
  /* leaders: team poster */
  .ldr-row.lp{position:relative;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:6px;margin-top:14px;border-radius:18px;overflow:hidden;isolation:isolate;
    background:radial-gradient(70% 60% at 50% 0%,#2b3a32,#070b09 75%)}
  .lp-stage{position:absolute;inset:0 0 auto;height:330px;z-index:-1;background:conic-gradient(from 195deg at 50% -10%,transparent,rgba(255,255,255,.08) 8deg,transparent 16deg,transparent 340deg,rgba(255,255,255,.05) 350deg,transparent);pointer-events:none}
  .lp-c{all:unset;display:flex;flex-direction:column;cursor:pointer;min-width:0}
  .lp-top{position:relative;height:310px;display:flex;justify-content:center;align-items:flex-end;overflow:hidden}
  .lp-num{position:absolute;top:-10px;right:10px;font:700 150px/1 Oswald,sans-serif;color:rgba(255,255,255,.06)}
  .lp-ph{position:relative;height:330px;width:auto;max-width:none;margin-bottom:-60px;filter:drop-shadow(0 18px 24px rgba(0,0,0,.6));transition:transform .4s cubic-bezier(.2,1,.3,1)}
  .lp-ini{font:700 64px Oswald,sans-serif;color:rgba(255,255,255,.4);margin-bottom:80px}
  .lp-pan{position:relative;flex:1;padding:20px 20px 22px;background:linear-gradient(180deg,#1d6b43,#06150d);overflow:hidden}
  .lp-pan::after{content:"";position:absolute;right:-50px;bottom:-50px;width:200px;height:200px;background:var(--crest) center/contain no-repeat;opacity:.1;pointer-events:none}
  .lp-c:nth-child(3) .lp-pan{background:linear-gradient(180deg,#0f4f30,#06150d)}.lp-c:nth-child(4) .lp-pan{background:linear-gradient(180deg,#2a7a50,#06150d)}.lp-c:nth-child(5) .lp-pan{background:linear-gradient(180deg,#0b3a24,#06150d)}
  .lp-nm{display:flex;align-items:flex-end;gap:8px}
  .lp-nm i{font:600 11px "Source Sans 3",sans-serif;font-style:normal;letter-spacing:.3em;text-transform:uppercase;color:#a9cdb9;writing-mode:vertical-rl;transform:rotate(180deg)}
  .lp-nm b{font:700 clamp(22px,2.8vw,36px)/.9 Oswald,sans-serif;text-transform:uppercase;color:#7fe0a8;white-space:nowrap}
  .lp-lab{display:block;margin:12px 0 8px;font:700 12.5px Oswald,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#fff;opacity:.85}
  .lp-ln{display:flex;align-items:baseline;gap:12px;margin:4px 0;color:rgba(255,255,255,.6)}
  .lp-ln b{width:72px;font:700 26px Oswald,sans-serif}.lp-ln em{font:700 14px Oswald,sans-serif;font-style:normal;letter-spacing:.06em}
  .lp-ln.hi{color:#fff}.lp-ln.hi b{color:#7fe0a8}
  @media (hover:hover){.lp-c:hover .lp-ph{transform:translateY(-8px) scale(1.03)}}
  .lp-c:focus-visible{outline:3px solid #7fe0a8;outline-offset:-3px}
  @media (prefers-reduced-motion:no-preference){.ldr-row.lp .lp-c{animation:lpIn .7s cubic-bezier(.2,1,.3,1) both;animation-delay:calc(var(--i)*90ms)}}
  @keyframes lpIn{from{opacity:0;transform:translateY(24px)}}
  @media (max-width:760px){.lp-nm b{font-size:22px}.lp-pan{padding:16px 14px 18px}.lp-ln b{width:56px;font-size:22px}.ldr-row.lp{grid-template-columns:repeat(var(--n),minmax(170px,1fr));overflow-x:auto;scroll-snap-type:x mandatory}.lp-c{scroll-snap-align:start}.lp-top{height:240px}.lp-ph{height:260px}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
