# Split the browser download (strib_raw_YYYY-MM-DD.json) into the four files the build reads.
#   python3 scripts/split_raw.py strib_raw_2026-12-12.json OUT_DIR
import json, sys, os
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
assert len(d["games"]) >= 10 and len(d["c2a"]["S"]) >= 300, "download looks incomplete"
os.makedirs(out, exist_ok=True)
for name, obj in (("games.json", d["games"]), ("rec.json", d["rec"]), ("opp_stats.json", d["opp_stats"]), ("c2a.json", d["c2a"])):
    json.dump(obj, open(os.path.join(out, name), "w"))
print("games", len(d["games"]), "| records", len(d["rec"]), "| opponent stats", len(d["opp_stats"]), "| class AA games", len(d["c2a"]["S"]), "| fetched", d.get("fetched"))
