# Legibility + tap-target floor (from measured offenders)
P='v2.html'; s=open(P).read()
css='''
  /* legibility floor: no text under 12px */
  .ga-b small,i.W,.hb-in small,.rtr-steps small,.st small,.hof span,span.lc-tag,.lc-strip small,.ws-m small,.lw-st span,span.lw-nm,.lw-bc b,.lw-pn small,span.lw-pp,.lw-pp em,.lw-bc i,.lw-pn u{font-size:12px!important}
  .lw-pn u{font-size:10.5px!important;padding:2px 7px}
  /* tap targets: invisible 40px+ hit areas */
  a.ig-pill::after,.ticons button::after,.ticons a::after,button.gm-caret::after,.nx-info a::after,.nx-close button::after{content:"";position:absolute;inset:-10px;min-width:44px;min-height:44px}
  .nx-info a,.nx-close button,a.ig-pill{position:relative}
  a.ig-pill{min-height:36px;display:inline-flex;align-items:center}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s)
