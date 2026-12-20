#!/bin/bash
cd /home/claude/lux
for k in "$@"; do
  python3 sep.py $k.mp3 $k.vocals.wav > sep_$k.log 2>&1
  cp $k.vocals.wav $k/vocals.wav
  (cd $k && python3 /home/claude/foundation/emit.py > emit.txt 2> emit.err)
  echo "$k done" >> sep_status.log
done
