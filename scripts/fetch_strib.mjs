// Daily data refresh from Strib Varsity (varsity.startribune.com).
// Writes site/raw/games.json, site/raw/c2a.json, site/raw/rec.json and site/raw/opp_stats.json,
// the files site/data.py and the build scripts read. Node 20+, no dependencies.
//
//   node scripts/fetch_strib.mjs
//
// If a request fails, the previous file is kept and the script exits non-zero so the
// workflow can skip publishing a half-updated page.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

// site files may live in site/ or at the top of the repo: use whichever raw/ folder exists
const REPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ROOT = [path.join(REPO, "site/raw"), path.join(REPO, "raw")].find(d => fs.existsSync(path.join(d, "games.json")));
if (!ROOT) { console.error("Can't find raw/games.json. Upload the files from the zip's site folder."); process.exit(1); }
const BASE = "https://varsity.startribune.com";
const TEAM = "/schools/hill-murray/girls-hockey";
const UA = "Mozilla/5.0 (compatible; HillMurrayGirlsHockeyFanPage/1.0; +daily refresh)";
const Z = s => typeof s === "string" ? s.replace(/​/g, "").trim() : s;
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function get(url, tries = 3) {
  for (let i = 1; ; i++) {
    try {
      const r = await fetch(BASE + url, { headers: { "user-agent": UA, accept: "text/html" } });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return await r.text();
    } catch (e) {
      if (i >= tries) throw new Error(`${url}: ${e.message}`);
      await sleep(1500 * i);
    }
  }
}
// run tasks with a small concurrency limit (be polite to Strib)
async function pool(items, n, fn) {
  const out = new Array(items.length); let k = 0;
  await Promise.all(Array.from({ length: n }, async () => { while (k < items.length) { const i = k++; out[i] = await fn(items[i], i); await sleep(250); } }));
  return out;
}
// Next.js flight data embedded in the page
const flight = html => [...html.matchAll(/self\.__next_f\.push\(\[1,"((?:[^"\\]|\\.)*)"\]\)/g)].map(m => JSON.parse('"' + m[1] + '"')).join("");
// balanced {...} / [...] starting at index i
function bal(t, i) {
  let d = 0, s = false, e = false;
  for (let k = i; k < t.length; k++) {
    const c = t[k];
    if (s) { if (e) e = false; else if (c === "\\") e = true; else if (c === '"') s = false; continue; }
    if (c === '"') s = true; else if (c === "{" || c === "[") d++; else if (c === "}" || c === "]") { d--; if (d === 0) return t.slice(i, k + 1); }
  }
  return null;
}
const ent = s => s.replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&nbsp;/g, " ").replace(/\s+/g, " ").trim();

// ---- one game page -> same shape as raw/games.json entries
async function game(id) {
  const html = await get(`/sports/girls-hockey/game/${id}`);
  const t = flight(html);
  const ld = [...html.matchAll(/<script type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]).filter(x => /SportsEvent/.test(x));
  const gi = t.indexOf(`"gameId":"${id}"`);
  if (gi < 0 || !ld.length) throw new Error(`game ${id}: page layout changed`);
  const ai = t.indexOf('"awayTeam":', gi), hi = t.indexOf('"homeTeam":', gi);
  const objs = []; let p = 0;
  while ((p = t.indexOf('{"skater":', p)) >= 0) { objs.push(bal(t, p)); p += 10; }
  const gs = objs.filter(o => o.startsWith('{"skater":{')), as = objs.filter(o => o.startsWith('{"skater":['));
  const pi = t.search(/\{"[^"{}]{1,24}":\[\{"clock":/);   // scoring summary, keyed by period
  return { id, ld, hdrA: bal(t, ai + 11), hdrH: bal(t, hi + 11), ags: gs[0] || null, hgs: gs[1] || null, aas: as[0] || null, has: as[1] || null, ss: pi >= 0 ? bal(t, pi) : null, links: [] };
}

// ---- a team's full schedule (every game, with scores) from its scores-schedules page
async function schedule(slug) {
  const t = flight(await get(`/schools/${slug}/girls-hockey/scores-schedules`));
  const i = t.indexOf('{"schedules":');
  if (i < 0) throw new Error(`${slug}: no schedule found`);
  return JSON.parse(bal(t, i)).schedules;
}
// ---- overall record (e.g. "7-0-0") from a team page
async function record(uri) {
  const html = (await get(uri)).replace(/<!--.*?-->/g, "");
  const m = html.match(/(\d+-\d+-\d+)\s*(?:<[^>]*>\s*)*·/);
  return m ? m[1] : null;
}
// ---- player-stats tables -> ["Name|GP|G|...", "Jane Doe #9|..."]
async function playerStats(uri) {
  const html = await get(uri + "/player-stats");
  return [...html.matchAll(/<table[\s\S]*?<\/table>/g)].map(tb => [...tb[0].matchAll(/<tr[\s\S]*?<\/tr>/g)]
    .map(tr => [...tr[0].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => ent(c[1])).join("|")).filter(Boolean));
}

const read = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8"));
const write = (f, o) => { fs.writeFileSync(path.join(ROOT, f) + ".tmp", JSON.stringify(o)); fs.renameSync(path.join(ROOT, f) + ".tmp", path.join(ROOT, f)); };

async function main() {
  // 1. Hill-Murray games
  const sched = await get(`${TEAM}/scores-schedules`);
  const ids = [...new Set([...sched.matchAll(/game\/(\d{8})/g)].map(m => m[1]))];
  if (ids.length < 10) throw new Error(`only ${ids.length} Hill-Murray games found`);
  const games = await pool(ids, 4, game);
  write("games.json", games);
  console.log(`games: ${games.length} (${games.filter(g => /"score":\d/.test(g.hdrA || "")).length} final)`);

  // 2. opponents: overall records + player stats
  const teams = {};
  for (const g of games) for (const k of ["hdrA", "hdrH"]) { const o = JSON.parse(g[k]); teams[Z(o.name)] = o.uri; }
  const names = Object.keys(teams);
  const recs = await pool(names, 4, n => record(teams[n]));
  const rec = read("rec.json"); names.forEach((n, i) => { if (recs[i]) rec[n] = recs[i]; });
  write("rec.json", rec);
  const opps = names.filter(n => n !== "Hill-Murray");
  const stats = await pool(opps, 3, n => playerStats(teams[n]));
  const opp = read("opp_stats.json"); opps.forEach((n, i) => { if (stats[i] && stats[i].length) opp[n] = stats[i]; });
  write("opp_stats.json", opp);
  console.log(`records: ${recs.filter(Boolean).length}/${names.length}, opponent stats: ${stats.filter(s => s && s.length).length}/${opps.length}`);

  // 3. Class AA scores ribbon: every Class AA team's schedule
  const c2a = read("c2a.json");
  const slugs = [...new Set(Object.values(c2a.TM).filter(v => v.cls === "Class 2A" && v.uri).map(v => v.uri.split("/")[2]))];
  const all = await pool(slugs, 4, schedule);
  const S = {};
  for (const list of all) for (const g of list) {
    S[g.id] = [g.date, g.hasLiveStream ? 1 : 0, g.location, g.status, [g.team1.name, g.team1.score ?? null], [g.team2.name, g.team2.score ?? null]];
    for (const tm of [g.team1, g.team2]) {
      const n = Z(tm.name);
      if (!c2a.TM[n] && tm.uri) c2a.TM[n] = { logo: tm.logo, uri: tm.uri, cls: tm.class || "", sec: tm.section || "" };
    }
  }
  if (Object.keys(S).length < 300) throw new Error(`only ${Object.keys(S).length} Class AA games found`);
  c2a.S = S;
  write("c2a.json", c2a);
  console.log(`class AA games: ${Object.keys(S).length} from ${slugs.length} teams`);
}

main().catch(e => { console.error("Refresh failed:", e.message); process.exit(1); });
