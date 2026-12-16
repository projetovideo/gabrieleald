# uso: prova.sh cena... → teste/CENA.jpg com 6 quadros (folha) e prova.jpg com todas
cd "$(dirname "$0")"; export CHROME_PATH="$(cygpath -w "$(find ~/.cache/hyperframes/chrome -name chrome-headless-shell.exe | head -1)")"; mkdir -p teste
for c in "$@"; do d=$(node -e "const m={torre:7,foguete:6,elevador:8.5};const D=m['$c'];console.log([.05,.2,.4,.55,.7,.9].map(f=>(f*D).toFixed(2)).join(' '))")
  node render.mjs at $d --q=rascunho --w=270 --p=cena=$c 2>&1 | grep -i "erro\|error" ; ../../../../ferramentas/.venv-voz/Scripts/python.exe -c "
import glob,sys
from PIL import Image,ImageDraw
fs=sorted(glob.glob('out/teste/*'));o=Image.new('RGB',(810,960))
for i,f in enumerate(fs[:6]): q=Image.open(f).convert('RGB').resize((270,480)); ImageDraw.Draw(q).text((4,4),'$c '+'$d'.split()[i],fill='yellow'); o.paste(q,(i%3*270,i//3*480))
o.save('teste/$c.jpg')"; done
