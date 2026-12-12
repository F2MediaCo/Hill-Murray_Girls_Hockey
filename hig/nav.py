# Nav links in the order the sections appear on the page
P='v2.html'; s=open(P).read()
i=s.index('<nav class="tabs" id="tabs">'); j=s.index('</nav>',i)
s=s[:i]+'''<nav class="tabs" id="tabs">
      <a href="#overview" class="on">Overview</a>
      <a href="#gamesHub">Games</a>
      <a href="#roster">Players</a>
      <a href="#stats">Stats</a>
      <a href="#gallery">Photos</a>
      <a href="#schedule">Schedule</a>
      <a href="#opponents">Opponents</a>
      <a href="#standings">Standings</a>
      <a href="#rinks">Rinks</a>
    '''+s[j:]
open(P,'w').write(s); print('nav ok')
s=open(P).read()
a='["overview","schedule","roster","stats","opponents","standings","rinks"].forEach(id => spy.observe(document.getElementById(id)));'
assert a in s
s=s.replace(a,'const spyIds = () => links.map(a => a.getAttribute("href").slice(1)); const spyOn = () => spyIds().forEach(id => { const el = document.getElementById(id); if (el && !el.__spy) { el.__spy = 1; spy.observe(el); } }); spyOn(); addEventListener("load", spyOn); setTimeout(spyOn, 0);')
open(P,'w').write(s); print('spy ok')
