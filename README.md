# Hill-Murray Pioneers · Girls Varsity Hockey (fan page)

This repository holds the page and the scripts that keep it up to date. A scheduled
GitHub Action refreshes the data from Strib Varsity twice a day, rebuilds the page and
publishes it to GitHub Pages. It runs on its own, so no computer needs to stay on.

## What's in here

| Path | What it is |
|---|---|
| `site/v2_pre_ig.html` | The page template the build starts from |
| `site/hig/*.py` | Build steps, run in the order listed in `site/build_list.txt` |
| `site/data.py` | Turns the raw Strib data into the page's data tables |
| `site/raw/` | Data saved from Strib Varsity (games, Class AA scores, records, opponent stats) |
| `site/photos/`, `site/logos/`, `site/colleges/`, `site/ig/`, `site/partners/` | Images used by the page |
| `scripts/fetch_strib.mjs` | Downloads the latest data from Strib Varsity into `site/raw/` |
| `scripts/build.sh` | Rebuilds the page into `public/index.html` |
| `.github/workflows/daily.yml` | The schedule: fetch → save → build → publish |

## One-time setup (about 10 minutes)

1. Create a free account at github.com if you don't have one.
2. Create a new **public** repository, for example `hm-girls-hockey`. Free GitHub Pages needs a public repo; a private one needs a paid plan.
3. Put these files in it. The easiest way is **GitHub Desktop**: clone the empty repo,
   copy everything from this folder into it (including the hidden `.github` folder), then commit and push.
   Uploading through the website also works, but drag the `.github` folder in separately, because some browsers skip hidden folders.
4. In the repo, go to **Settings → Pages**, and under *Build and deployment* set **Source** to **GitHub Actions**.
5. Go to **Actions → Daily refresh → Run workflow**. After about two minutes the page is live at
   `https://<your-username>.github.io/<repo-name>/`.

### Custom domain (optional)
In **Settings → Pages → Custom domain**, enter your domain (for example `hmgirlshockey.com`).
Then add the DNS record GitHub shows you at your domain registrar.

## What updates automatically

Every run (11:17 PM and 7:17 AM Central):
- Hill-Murray results, box scores, scoring summaries, player and goalie stats, and leaders
- The schedule: dates, times and rinks
- Metro East standings and every opponent's overall record
- Opponent scouting stats for game previews
- The Class AA scores ribbon at the top of the page
- The "as of" date

To refresh right away, for example right after a game, open **Actions → Daily refresh → Run workflow**.

## What stays manual

These have no automatic source, so update them by editing the files, or by asking Claude to update the page and sending the new files:
- Player headshots, roster changes (`ROS` in `site/data.py`) and college commitments
- Instagram posts in the Socials section (`site/ig/`)
- Legends, medals, history text and photos
- Elite Prospects career rows (`site/raw/ep.json`)

## If a refresh fails

If Strib Varsity changes its page layout or blocks the request, the run stops before
publishing. The live page keeps the last good version, and GitHub emails the repo owner
about the failed run. Fixing it usually means adjusting `scripts/fetch_strib.mjs`.

## Please note

- This is an unofficial fan page. The data comes from Strib Varsity (Minnesota Star Tribune).
  Before going public, check Strib Varsity's terms of use about automated access. It's a good idea to
  ask the Star Tribune or Hill-Murray athletics for permission, and to keep the source credit in the footer.
- Use only photos you have the rights to. Several came from team, college and league media.
- The refresh asks Strib for about 100 pages per run, 4 at a time with short pauses between requests.
  Please don't make it run more often than it needs to.

## Building locally

```bash
node scripts/fetch_strib.mjs     # optional: get the latest data (Node 20+)
pip install pillow
./scripts/build.sh               # writes public/index.html
```
