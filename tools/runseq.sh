#!/bin/bash
cd /home/claude/lux
while pgrep -f "sep.py paternoster" >/dev/null; do sleep 3; done
[ -f paternoster.vocals.wav ] && { cp paternoster.vocals.wav paternoster/vocals.wav; (cd paternoster && python3 /home/claude/foundation/emit.py > emit.txt 2> emit.err); echo "paternoster ok" >> seq_status.log; }
for k in aquaviva beati luxmundi; do
  python3 sep.py $k.mp3 $k.vocals.wav > sep_$k.log 2>&1
  [ -f $k.vocals.wav ] && { cp $k.vocals.wav $k/vocals.wav; (cd $k && python3 /home/claude/foundation/emit.py > emit.txt 2> emit.err); echo "$k ok" >> seq_status.log; } || echo "$k FAILED" >> seq_status.log
done
