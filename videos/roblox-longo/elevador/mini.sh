cd /c/Users/Pichau/Desktop/gabrieleald/videos/roblox-longo/elevador/miniatura
export PYTHONUTF8=1 PATH="$PATH:/c/Users/Pichau/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.1-full_build/bin"
../../../../ferramentas/.venv-voz/Scripts/python.exe montar.py 2>&1 | tail -4
rm -rf snap; npx hyperframes snapshot . --at 0.5 --no-end -o snap --timeout 170000 2>&1 | tail -2
ffmpeg -loglevel error -y -i snap/frame-00-at-0.5s.png -vf scale=1280:720:flags=lanczos -q:v 2 miniatura.jpg
ffmpeg -loglevel error -y -i miniatura.jpg -vf "scale=246:138,drawbox=x=204:y=118:w=40:h=16:color=black:t=fill" -update 1 snap/peq.png; ls -la miniatura.jpg
