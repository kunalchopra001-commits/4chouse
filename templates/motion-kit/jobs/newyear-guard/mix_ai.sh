set -e
G=$1; SC=$2; M=$3; OUT=$4; TB=27.2; TE=29.2; END=33.5
P="1:0:4.36:1.0:1.0:.18 2:1.78:4.05:6.0:.9:.2 4:0:1.85:10.0:.9:.2 3:0:4.75:11.4:.72:.38 5:1.6:4.24:16.4:1.0:.2 7:0.25:2.5:20.1:.95:.18 5:0.45:1.4:22.6:.9:.25 2:0:1.2:23.5:.8:.3 6:0.2:3.47:24.7:1.0:.18"
IN=""; FC=""; L=""; i=0
for p in $P; do IFS=: read f a b s gn wet <<<"$p"; IN="$IN -i $G/v$f.mp3"
  d=$(python3 -c "print(int($s*1000))")
  FC="$FC[$i:a]atrim=$a:$b,asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.03,highpass=f=160,lowpass=f=6500,equalizer=f=2500:t=q:w=1:g=3,aecho=1:1:37|61:$wet|$(python3 -c "print($wet*.6)"),volume=$gn,adelay=$d,apad[s$i];"
  L="$L[s$i]"; i=$((i+1)); done
FC="$FC anoisesrc=c=brown:a=.02:r=48000:d=$END,lowpass=f=400,volume='if(lt(t,$TE),1,0)':eval=frame[rt];"
FC="$FC [$i:a]atrim=0:$TB,asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=1.5,afade=t=out:st=$(python3 -c "print($TB-0.15)"):d=0.15,lowpass=f=5000,volume=0.32,apad[sc];"
FC="$FC [$((i+1)):a]atrim=30.2:34.5,asetpts=N/SR/TB,aformat=sample_rates=48000:channel_layouts=mono,afade=t=in:d=0.5,afade=t=out:st=2.7:d=1.6,volume=.5,adelay=$(python3 -c "print(int($TE*1000))"),apad[mu];"
FC="$FC $L[rt][sc][mu]amix=inputs=$((i+3)):normalize=0:duration=longest,atrim=0:$END[out]"
ffmpeg -v error -y $IN -i $SC -i $M -filter_complex "$FC" -map "[out]" -ac 2 -c:a pcm_s16le $OUT
