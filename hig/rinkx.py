# Rinks & game day -> "Rinks" view inside the Schedule (Calendar · List · Full Season · Opponents · Rinks)
P='v2.html'; s=open(P).read()
a='          <button data-v="opp">Opponents</button>\n'; assert a in s
s=s.replace(a,a+'          <button data-v="rinks">Rinks</button>\n',1)
i=s.index('    <div class="card fold" id="rinks">'); j=s.index('\n    </div>\n',i)+len('\n    </div>\n')
blk=s[i:j]; s=s[:i]+s[j:]
blk=blk.replace('<div class="card fold" id="rinks">','<div class="sch-rinks" id="rinks" hidden>',1).replace('<h2 class="display">Rinks & game day</h2>','<h3 class="sch-rk-t">Rinks &amp; game day</h3>',1)
a='        <div class="opps sch-opps" id="opps" hidden></div>'; assert a in s
s=s.replace(a,a+'\n'+blk.rstrip('\n'),1)
s=s.replace('      <a href="#rinks">Rinks</a>\n','',1)
a='  const oppV = state.view === "opp";\n  $("#opps").hidden = !oppV;'; assert a in s
s=s.replace(a,'  const rkV = state.view === "rinks", oppV = state.view === "opp" || rkV;\n  $("#opps").hidden = state.view !== "opp"; $("#rinks").hidden = !rkV;',1)
a='$("#mTitle").textContent = "Opponents";'; assert a in s
s=s.replace(a,'$("#mTitle").textContent = rkV ? "Rinks & game day" : "Opponents";',1)
a='    document.querySelectorAll("#vtabs button").forEach(b => { const on = b.dataset.v === "opp";'; assert a in s
s=s.replace(a,'    document.querySelectorAll("#vtabs button").forEach(b => { const on = b.dataset.v === state.view;',1)
css='''
  /* rinks inside the schedule */
  .sch-rinks{margin-top:4px}
  .sch-rinks[hidden],.sch-opps[hidden]{display:none!important}
  .sch-rinks>.hd{display:none}
  .sch-rinks .sch-rk-t{display:none}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('rinkx ok')
