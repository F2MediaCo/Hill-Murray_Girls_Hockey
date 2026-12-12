# Final consistency pass: section frames, heading scale, eyebrows, ledes, corner radii
P='v2.html'; s=open(P).read()
css='''
  /* ===== unify: one system for frames, type and corners ===== */
  :root{--u-r:14px;--u-r-in:12px;--u-gold:#d4b25a;--u-lede-dk:#b9d4c5}
  body{background:#eef1ef}
  /* section frames: same radius, gap and edge everywhere */
  main>.wrap>.card{border-radius:var(--u-r)!important;overflow:hidden;margin-bottom:28px;border:1px solid #dde5e0}
  main>.wrap>#roster.card{border:0;border-radius:var(--u-r)!important}
  main>.wrap>#gallery.card{padding:24px 0 20px}
  /* section titles: two sizes only */
  .lu-h,#igfH,.sg-hd h3,.ws h3,.lw h3{font-size:clamp(32px,4vw,44px)!important;line-height:1.02!important;letter-spacing:0!important}
  .upc2-hd h2,.sch-title,.ht-hd h3,.hl-hd h3,.hc-hd h3,#hxA .ha-hd h3{font-size:clamp(26px,3vw,32px)!important;line-height:1.05!important;letter-spacing:0!important}
  #gallery h3:not(.display){font-size:26px!important;letter-spacing:0!important}
  /* eyebrows: gold, same size and tracking */
  .hb-k,.hn-k,.sg-k,.ws-k,.lw-k,.pmq-k,.lu-k,.igA-k,.he-tx>small{font:700 12px/1.3 "Source Sans 3",sans-serif!important;letter-spacing:.16em!important;text-transform:uppercase;color:var(--u-gold)!important}
  .hc .lu-k,.hc-hd .k{color:#8a6418!important}
  /* ledes under titles */
  .ht-hd p,.hl-hd p,#hxA .ha-hd p,.sg-hd p,.lw-top p{font-size:16px!important;line-height:1.5;color:var(--u-lede-dk)!important;max-width:720px}
  .hc-hd p{font-size:16px!important;line-height:1.5}
  .hb-beam{display:none}
  /* inner cards: one radius */
  .ht-l li,.ws-c,.ha-c,.sg-t,.lw-f,.lw-b,.hof,.igA-bn,.lc-f,.lc-b{border-radius:var(--u-r-in)!important}
  .igA-bn{margin:0 24px!important}
  @media (max-width:700px){.ws-ms{display:grid!important;grid-template-columns:repeat(3,1fr);gap:14px 8px}.ws-m{width:auto!important}}
  @media (max-width:700px){main>.wrap>.card{margin-bottom:20px}.igA-bn{margin:0 14px!important}}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
