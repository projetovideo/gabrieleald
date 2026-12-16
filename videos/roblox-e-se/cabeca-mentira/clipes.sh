# uso: bash clipes.sh prova | final [cenas...]   (rode da pasta do vídeo)
export CHROME_PATH=$(ls -d /c/Users/Pichau/.cache/hyperframes/chrome/chrome-headless-shell/*/chrome-headless-shell-win64/chrome-headless-shell.exe | head -1 | xargs cygpath -w)
m=$1; shift; cd jogo3d
for c in ${@:-balao mapa lua cai}; do
  if [ $m = prova ]; then
    case $c in balao) T="0.3 1.4 2.6 3.3 4.5 5.6";; mapa) T="0.4 1.2 2.6 4.1 4.6 6.5";; lua) T="0.3 1.1 1.8 2.4 3.2 4.2";; cai) T="0.3 1.1 1.9 2.4 3.0 4.5";; esac
    node render.mjs at $T --q=rascunho --w=320 --p="cena=$c" 2>&1 | grep -iv "^\s*$" | tail -2
    ../../../../ferramentas/.venv-voz/Scripts/python.exe -c "
import glob; from PIL import Image
F=sorted(glob.glob('out/teste/*.jpg')); I=[Image.open(f) for f in F]; w,h=I[0].size; o=Image.new('RGB',(w*len(I),h))
[o.paste(x,(k*w,0)) for k,x in enumerate(I)]; o.save('../snap/3d-$c.jpg')"
  else
    node render.mjs video --p="cena=$c" 2>&1 | tail -1 && ffmpeg -v error -y -i out/torre.mp4 -c:v libx264 -crf 16 -r 30 -g 30 -an ../assets/3d/$c.mp4
  fi
done
