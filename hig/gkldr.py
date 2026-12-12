# Leaders: top goalie by shutouts (then wins, then SV%), highlight shutouts
P='v2.html'; s=open(P).read()
a='const gk = GOALIES.filter(g => g[4] !== "0:00" && g[3] >= 2).sort((a, b) => parseFloat(b[12]) - parseFloat(a[12]))[0];'
assert a in s
s=s.replace(a,'const gk = GOALIES.filter(g => g[4] !== "0:00" && g[3] >= 2).sort((a, b) => (b[13] - a[13]) || (b[5] - a[5]) || (parseFloat(b[12]) - parseFloat(a[12])))[0];',1)
a='if (gk) L.push({n: gk[0], name: gk[1], pos: "G", v: gk[12], l: "Save %"});'
assert a in s
s=s.replace(a,'if (gk) L.push({n: gk[0], name: gk[1], pos: "G", v: gk[13], l: "Shutouts"});',1)
a='return [[q[12], "SV%", g.l.includes("Save %")], [q[11], "GAA"], [`${q[5]}-${q[6]}-${q[7]}`, "W-L-T"]];'
assert a in s
s=s.replace(a,'return [[q[13], "SO", g.l.includes("Shutouts")], [`${q[5]}-${q[6]}-${q[7]}`, "W-L-T"], [q[11], "GAA"], [q[12], "SV%"]];',1)
open(P,'w').write(s)
