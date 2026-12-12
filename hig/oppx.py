# Opponents: folded into the Schedule as an "Opponents" view (Calendar · List · Full Season · Opponents)
P='v2.html'; s=open(P).read()
a='          <button data-v="season">Full Season</button>\n'; assert a in s
s=s.replace(a,a+'          <button data-v="opp">Opponents</button>\n',1)
# move the opponents grid into the schedule body, drop the standalone card + nav link
a='''    <div class="card fold" id="opponents">
      <div class="hd"><h2 class="display">Opponents</h2><span class="sub">Record and meetings by team</span></div>
      <div class="opps" id="opps"></div>
    </div>
'''; assert a in s; s=s.replace(a,'',1)
a='        <div id="calv"></div>'; assert a in s
s=s.replace(a,a+'\n        <div class="opps sch-opps" id="opps" hidden></div>',1)
s=s.replace('      <a href="#opponents">Opponents</a>\n','',1)
# drawSchedule: opponents view
a='function drawSchedule(){\n'; assert a in s
s=s.replace(a,a+'''  const oppV = state.view === "opp";
  $("#opps").hidden = !oppV;
  document.querySelectorAll("#roadState, .sch-head, #seLegend").forEach(e => e.classList.toggle("opp-hide", oppV));
  if (oppV) {
    document.querySelectorAll("#vtabs button").forEach(b => { const on = b.dataset.v === "opp"; b.classList.toggle("on", on); b.setAttribute("role", "tab"); b.setAttribute("aria-selected", on); b.tabIndex = on ? 0 : -1; });
    $("#calv").hidden = true; $("#games").hidden = true; $("#mnav").style.visibility = "hidden"; $("#mTitle").textContent = "Opponents";
    return;
  }
''',1)
css='''
  /* opponents inside the schedule */
  .opp-hide{display:none !important}
  .sch-opps{margin-top:4px}
'''
k=s.index('</style>'); s=s[:k]+css+s[k:]
open(P,'w').write(s); print('oppx ok')
