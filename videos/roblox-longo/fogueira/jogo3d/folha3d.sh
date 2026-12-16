# uso: folha3d.sh "cena:t,t,t" ... → out/folha.jpg com 4 quadros por linha
cd "$(dirname "$0")"; export CHROME_PATH="$(find ~/.cache -name chrome-headless-shell.exe | head -1)"
export PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
mkdir -p fl; n=0
for a in "$@"; do c=${a%%:*}; ts=${a#*:}
  node render.mjs at ${ts//,/ } --q=rascunho --w=640 --p=cena=$c 2>&1 | grep -i "erro\|error"
  for t in ${ts//,/ }; do f=out/teste/$(printf "t%06.2f.jpg" $t); cp "$f" fl/$(printf %03d $n).jpg 2>/dev/null; n=$((n+1)); done
done
ffmpeg -v error -y -start_number 0 -i fl/%03d.jpg -frames:v $(((n+15)/16)) -vf "scale=480:-1,tile=4x4:nb_frames=$n" -update 1 out/folha.jpg; echo $n
