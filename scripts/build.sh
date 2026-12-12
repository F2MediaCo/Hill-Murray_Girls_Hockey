#!/usr/bin/env bash
# Rebuild the page from the saved base page + raw data, then copy it to public/index.html.
# Works whether the site files are in site/ or were uploaded to the top of the repo.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$(pwd)"
LIST="$(find . -maxdepth 3 -name build_list.txt -not -path './public/*' | head -n 1)"
[ -n "$LIST" ] || { echo "Can't find build_list.txt. Upload the files from the zip's site folder." >&2; exit 1; }
SITE="$(dirname "$LIST")"
echo "site files: $SITE"
cd "$SITE"
cp v2_pre_ig.html v2.html
for f in $(cat build_list.txt); do
  python3 "hig/$f.py" >/dev/null || { echo "build step failed: $f" >&2; exit 1; }
done
mkdir -p "$REPO/public"
cp v2.html "$REPO/public/index.html"
echo "built public/index.html ($(du -h "$REPO/public/index.html" | cut -f1))"
