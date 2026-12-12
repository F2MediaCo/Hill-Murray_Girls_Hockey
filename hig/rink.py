# Rinks & game day: ghosted Polar Arena photo behind the home-ice header; drop "Home games elsewhere"
P='v2.html'; s=open(P).read()
URI=open('photos/polar.uri').read()
a='''      <div class="sheets two">
        <div class="sh"><div class="shn">Polar Arena</div>'''
assert a in s
s=s.replace(a,'''      <div class="sheets one">
        <div class="sh"><div class="shn">Polar Arena</div>''',1)
i=s.index('        <div class="sh"><div class="shn">Home games elsewhere</div>')
j=s.index('</div>\n      </div></div>`;',i)
s=s[:i]+s[j+len('</div>\n'):]   # remove the whole sheet (its markup ends just before the sheets close)
a='$("#homeRink").innerHTML = `<div class="homerink">'
assert a in s; s=s.replace(a,'$("#homeRink").innerHTML = `<div class="homerink"><div class="hr-ph" aria-hidden="true"></div>',1)
a='<div class="haddr">2444 11th Ave E, North St. Paul · Pioneers home ice</div>'
assert a in s; s=s.replace(a,'<div class="haddr">2444 11th Ave E, North St. Paul · Pioneers home ice</div>',1)
css='''
  /* home ice: ghosted Polar Arena photo */
  .homerink{position:relative;isolation:isolate}
  .homerink .hr-ph{position:absolute;inset:0 0 auto 0;height:var(--hrh,170px);z-index:-1;background:url(%s) center 58%%/cover no-repeat;opacity:.38;filter:saturate(.6);-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 38%%,#000 100%%);mask-image:linear-gradient(90deg,transparent 0,#000 38%%,#000 100%%)}
  .homerink .hh{min-height:170px;box-sizing:border-box}
  .homerink .sheets.one{display:grid;grid-template-columns:1fr}
  .homerink .sheets{position:relative;z-index:1}
  @media (prefers-reduced-motion:no-preference){.homerink .hr-ph{animation:hrDrift 30s ease-in-out infinite alternate}}
  @keyframes hrDrift{from{background-position:center 52%%}to{background-position:center 66%%}}
''' % URI
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('rink ok')
