#!/bin/bash
set -e
IN=$1; OUT=$2; SS=$3; printf "%s" "$4" > h1.txt; printf "%s" "$5" > h2.txt; GRADE=$6
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $IN)
read A B F T < <(python3 -c "d=$D;a=round(d-0.06,2);b=round(d-0.9,2);f=round(a+0.84*1.25,2);print(a,b,f,round(f+2.5,2))")
BLK=/usr/share/fonts/opentype/inter/Inter-Black.otf; XB=/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf
TXT="fontcolor=white:shadowcolor=black@0.9:shadowx=4:shadowy=4:x=(w-text_w)/2"
E="enable=gte(t\,$F)"
FIRMA="drawtext=fontfile=$XB:textfile=$(dirname $0)/t1.txt:fontsize=44:fontcolor=white:x=(w-text_w)/2:y=170:$E,drawtext=fontfile=$BLK:textfile=$(dirname $0)/t2.txt:fontsize=108:fontcolor=white:x=(w-text_w)/2:y=225:$E,drawtext=fontfile=$BLK:textfile=$(dirname $0)/t3.txt:fontsize=124:fontcolor=0xF26A1B:x=(w-text_w)/2:y=1660:$E,drawtext=fontfile=$XB:textfile=$(dirname $0)/t4.txt:fontsize=40:fontcolor=0xF26A1B:x=(w-text_w)/2:y=1810:$E"
ffmpeg -v error -y -i $IN -ss $SS -i /home/user/Toros-publications/musica/acid-jazz-restaurant.mp3 -filter_complex "[0]$GRADE,scale=1080:1872:flags=lanczos,pad=1080:1920:0:24:color=0x0b0b0b,fps=30,split[a][b];[a]trim=0:$A,setpts=PTS-STARTPTS[p1];[b]trim=$B:$A,setpts=(PTS-STARTPTS)*1.25,tpad=stop_mode=clone:stop_duration=3[p2];[p1][p2]concat=n=2:v=1,trim=0:$T,drawtext=fontfile=$BLK:textfile=h1.txt:fontsize=84:$TXT:y=250:enable=lt(t\,$F),drawtext=fontfile=$BLK:textfile=h2.txt:fontsize=84:$TXT:y=355:enable=lt(t\,$F),$FIRMA[v];[1:a]afade=t=in:d=0.2,afade=t=out:st=$(python3 -c "print($T-0.5)"):d=0.5[au]" -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k -t $T -movflags +faststart $OUT
echo "$OUT $T"
