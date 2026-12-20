#!/bin/bash
# usage: go_live.sh LIVE_KEYS   e.g. magnificat | magnificat,principio | magnificat,principio,vidimus
set -e
cd /home/claude/lateral-frequency && git pull -q --rebase origin main
cd /home/claude/lux && LIVE="$1" python3 lux_pages.py && python3 publish_lux.py /home/claude/lateral-frequency
cd /home/claude/lateral-frequency && git add -A && git commit -q -m "Lux in Tenebris: publish pages (live: $1)" && git push -q origin HEAD && git log --oneline | head -1
