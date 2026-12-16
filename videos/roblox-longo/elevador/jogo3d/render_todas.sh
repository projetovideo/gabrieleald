export CHROME_PATH=$(find ~/.cache/hyperframes/chrome -name "chrome-headless-shell.exe" | head -1)
export PATH="/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin:$PATH"
mkdir -p ../assets/3d
for c in torre slime speedy lava topo; do
  node render.mjs video --p="cena=$c" 2>&1 | tail -1
  ffmpeg -v error -y -i out/jogo.mp4 -c:v libx264 -crf 16 -r 30 -g 30 -an ../assets/3d/$c.mp4 && echo "ok $c"
done
