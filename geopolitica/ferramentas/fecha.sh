# fecha.sh <pasta do episodio, ex. ep11-natal> <mix.wav> <fim em s = duracao da voz> <pasta de saida>: renderiza, junta o som, cola a capa e confere
G=$(cd "$(dirname "$0")/.."; pwd); E=$1; W=$(realpath "$2"); O=$(realpath "$4"); N=${E%%-*}; cd $G/../.claude/skills/reverse-engineer-video
node scripts/render.cjs $G/$E/src work/$N.mp4 --size 1080x1920 --start 0 --end $3 --workers 4 > work/$N.log 2>&1
ffmpeg -y -v error -i work/$N.mp4 -i $W -c:v copy -c:a aac -b:a 192k -shortest $O/$N-corpo.mp4 && bash $G/ferramentas/cola-capa.sh $O/$N-corpo.mp4 $G/$E/capa/tiktok.jpg $O/$N-shorts.mp4
ffmpeg -y -v error -i $O/$N-shorts.mp4 -vf "fps=0.55,scale=150:-1,tile=16x5" -frames:v 1 $O/$N-grade.jpg
ls -l $O/$N-shorts.mp4; ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,duration -of csv=p=0 $O/$N-shorts.mp4; ffmpeg -nostats -i $O/$N-shorts.mp4 -vn -af volumedetect -f null - 2>&1 | grep -E "mean|max"
