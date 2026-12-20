#!/bin/bash
# usage: encup.sh "Song Title"   -> up/<Title> - lyric video.mkv  (<3.8MB, 720p + Opus)
cd /home/claude/lux
n="Lateral Frequency - $1 - lyric video.mp4"; out="up/$1 - lyric video.mkv"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$n")
tot=$(python3 -c "print(int(3.30e6*8/$dur/1000))")
ab=$(python3 -c "t=$tot; print(max(64,min(96,int(t*0.62))))"); vb=$((tot-ab-3))
ffmpeg -y -loglevel error -i "$n" -vf scale=1280:720:flags=lanczos -c:v libx264 -preset slow -tune stillimage -b:v ${vb}k -maxrate $((vb*2))k -bufsize $((vb*4))k -g 600 -pix_fmt yuv420p -c:a libopus -b:a ${ab}k -vbr on -application audio "$out"
echo "$1: ${tot}k total, audio ${ab}k, video ${vb}k, size $(stat -c%s "$out")"
