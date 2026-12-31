set -e
G=$1; M=$2; OUT=$3
# label:file:in:out:start:gain:wet
P="1:0:4.36:3.1:1.0:.18 2:1.78:4.05:7.0:.9:.2 4:0:1.85:9.7:.9:.2 3:0:4.75:12.3:.72:.38 2:0:1.2:17.2:.8:.3 5:0:4.28:19.5:1.0:.2 7:0.25:2.5:24.5:.95:.18 6:0.2:3.47:26.4:1.0:.18"
IN=""; FC=""; L=""; i=0
for p in $P; do IFS=: read f a b s gn wet <<<"$p"; IN="$IN -i $G/v$f.mp3"
  d=$(python3 -c "print(int($s*1000))")
  FC="$FC[$i:a]atrim=$a:$b,asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.03,highpass=f=160,lowpass=f=6500,equalizer=f=2500:t=q:w=1:g=3,aecho=1:1:37|61:$wet|$(python3 -c "print($wet*.6)"),volume=$gn,adelay=$d,apad[s$i];"
  L="$L[s$i]"; i=$((i+1)); done
FC="$FC anoisesrc=c=brown:a=.02:r=48000:d=34.5,lowpass=f=400,volume='if(lt(t,30.2),1,0)':eval=frame[rt];"
FC="$FC sine=f=100:r=48000:d=34.5,volume='if(lt(t,30.2),.004,0)':eval=frame[hum];"
FC="$FC [$i:a]atrim=30.2:34.5,asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.5,afade=t=out:st=2.7:d=1.6,volume=.5,adelay=30200,apad[mu];"
FC="$FC $L[rt][hum][mu]amix=inputs=$((i+3)):normalize=0:duration=longest,atrim=0:34.5,loudnorm=I=-14:TP=-1.5,aresample=48000[out]"
ffmpeg -v error -y $IN -i $M -filter_complex "$FC" -map "[out]" -ac 2 -c:a aac -b:a 192k $OUT
