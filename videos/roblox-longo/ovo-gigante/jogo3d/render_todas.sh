# Renderiza as cenas 3D e recodifica com quadro-chave por segundo. Uso: render_todas.sh [cenas...]
cd "$(dirname "$0")"; export CHROME_PATH="$(find ~/.cache -name chrome-headless-shell.exe | head -1)"
export PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
for c in ${@:-cresce abelha formigas rola mar chefe zoom volta dino come cortador}; do
  touch out/marca; node render.mjs video --p="cena=$c" 2>&1 | tail -1
  f=$(find out -name "*.mp4" -newer out/marca | head -1)
  ffmpeg -v error -y -i "$f" -c:v libx264 -crf 16 -pix_fmt yuv420p -r 30 -g 30 -an ../assets/3d/$c.mp4 && echo "ok $c $f"
done
