// Run in a browser tab on https://varsity.startribune.com (paste into the console or a JS tool).
// Collects Hill-Murray games, opponent records + player stats, and every Class AA team's schedule,
// then downloads one file: strib_raw_YYYY-MM-DD.json  ->  {games, rec, opp_stats, c2a:{S,TM}}
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const Z = s => typeof s === "string" ? s.replace(/​/g, "").trim() : s;
  const get = async u => { for (let i = 1; ; i++) { try { const r = await fetch(u); if (!r.ok) throw new Error(r.status); return await r.text(); } catch (e) { if (i >= 3) throw new Error(u + ": " + e.message); await sleep(1500 * i); } } };
  const pool = async (items, n, fn) => { const out = []; let k = 0; await Promise.all(Array.from({ length: n }, async () => { while (k < items.length) { const i = k++; out[i] = await fn(items[i]); await sleep(200); } })); return out; };
  const flight = h => [...h.matchAll(/self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)/g)].map(m => JSON.parse('"' + m[1] + '"')).join("");
  const bal = (t, i) => { let d = 0, s = false, e = false; for (let k = i; k < t.length; k++) { const c = t[k]; if (s) { if (e) e = false; else if (c === "\\") e = true; else if (c === '"') s = false; continue; } if (c === '"') s = true; else if (c === "{" || c === "[") d++; else if (c === "}" || c === "]") { d--; if (d === 0) return t.slice(i, k + 1); } } return null; };
  const game = async id => {
    const h = await get("/sports/girls-hockey/game/" + id), t = flight(h);
    const ld = [...h.matchAll(/<script type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(x => /SportsEvent/.test(x));
    const gi = t.indexOf('"gameId":"' + id + '"'); if (gi < 0 || !ld.length) throw new Error("game " + id + ": layout changed");
    const objs = []; let p = 0; while ((p = t.indexOf('{"skater":', p)) >= 0) { objs.push(bal(t, p)); p += 10; }
    const gs = objs.filter(o => o.startsWith('{"skater":{')), as = objs.filter(o => o.startsWith('{"skater":['));
    const pi = t.search(/\{"[^"{}]{1,24}":\[\{"clock":/);
    return { id, ld, hdrA: bal(t, t.indexOf('"awayTeam":', gi) + 11), hdrH: bal(t, t.indexOf('"homeTeam":', gi) + 11), ags: gs[0] || null, hgs: gs[1] || null, aas: as[0] || null, has: as[1] || null, ss: pi >= 0 ? bal(t, pi) : null, links: [] };
  };
  const tables = h => { const d = new DOMParser().parseFromString(h, "text/html"); return [...d.querySelectorAll("table")].map(tb => [...tb.querySelectorAll("tr")].map(r => [...r.children].map(c => c.textContent.trim().replace(/\s+/g, " ")).join("|"))); };

  const ids = [...new Set([...(await get("/schools/hill-murray/girls-hockey/scores-schedules")).matchAll(/game\/(\d{8})/g)].map(m => m[1]))];
  if (ids.length < 10) throw new Error("only " + ids.length + " Hill-Murray games found");
  const games = await pool(ids, 4, game);
  const teams = {}; for (const g of games) for (const k of ["hdrA", "hdrH"]) { const o = JSON.parse(g[k]); teams[Z(o.name)] = o.uri; }
  const names = Object.keys(teams), rec = {}, opp_stats = {};
  await pool(names, 4, async n => { const h = (await get(teams[n])).replace(/<!--.*?-->/g, ""); const m = h.match(/(\d+-\d+-\d+)\s*(?:<[^>]*>\s*)*·/); if (m) rec[n] = m[1]; });
  await pool(names.filter(n => n !== "Hill-Murray"), 3, async n => { const t = tables(await get(teams[n] + "/player-stats")); if (t.length) opp_stats[n] = t; });
  const slugs = ["white-bear-lake","wayzata","east-ridge","alexandria","bloomington-jefferson","chanhassen","benilde-st.-margaret's","owatonna","monticello","minnetonka","buffalo","maple-grove","blaine","champlin-park","anoka","moorhead","delasalle","edina","eden-prairie","northfield","lakeville-north","lakeville-south","cotter-high-school","rosemount","farmington","rochester-mayo","mankato-east","rochester-century","gentry-academy","eagan","prior-lake","shakopee","hastings","rogers","cretin-derham-hall","park-of-cottage-grove","centennial","holy-family","elk-river","cambridge-isanti","armstrong","andover","legacy-christian-academy","forest-lake","duluth-denfeld","grand-rapids","brainerd","math-science-academy","columbia-heights","concordia-academy","roseau","bemidji","new-prague","north-st.-paul","hill-murray","stillwater"];
  const S = {}, TM = {};
  await pool(slugs, 4, async sl => { const t = flight(await get("/schools/" + sl + "/girls-hockey/scores-schedules")); const i = t.indexOf('{"schedules":'); if (i < 0) return;
    for (const g of JSON.parse(bal(t, i)).schedules) { S[g.id] = [g.date, g.hasLiveStream ? 1 : 0, g.location, g.status, [g.team1.name, g.team1.score ?? null], [g.team2.name, g.team2.score ?? null]];
      for (const tm of [g.team1, g.team2]) if (tm.uri && !TM[tm.name]) TM[tm.name] = { logo: tm.logo, uri: tm.uri, cls: tm.class || "", sec: tm.section || "" }; } });
  if (Object.keys(S).length < 300) throw new Error("only " + Object.keys(S).length + " Class AA games found");
  const out = { fetched: new Date().toISOString(), games, rec, opp_stats, c2a: { S, TM } };
  const day = new Date().toLocaleDateString("en-CA", { timeZone: "America/Chicago" });
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(out)], { type: "application/json" })); a.download = "strib_raw_" + day + ".json"; document.body.appendChild(a); a.click(); a.remove();
  window.__stribSummary = { file: a.download, games: games.length, finals: games.filter(g => /"score":\d/.test(g.hdrA || "")).length, records: Object.keys(rec).length, oppStats: Object.keys(opp_stats).length, classAA: Object.keys(S).length };
  return window.__stribSummary;
})()
