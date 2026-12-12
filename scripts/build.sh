#!/usr/bin/env bash
# Rebuild site/v2.html from the saved base page + raw data, then copy it to public/index.html
set -euo pipefail
cd "$(dirname "$0")/../site"
cp v2_pre_ig.html v2.html
for f in $(cat build_list.txt); do
  python3 "hig/$f.py" >/dev/null || { echo "build step failed: $f" >&2; exit 1; }
done
mkdir -p ../public
cp v2.html ../public/index.html
echo "built public/index.html ($(du -h ../public/index.html | cut -f1))"
