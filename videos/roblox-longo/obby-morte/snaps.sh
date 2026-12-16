# uso: snaps.sh INI FIM → quadros INI..FIM-1 do mid.json em snap/INI/
AT=$(python -c "import json,sys;print(','.join(map(str,json.load(open('mid.json'))[$1:$2])))")
[ -f snap/$1/contact-sheet-1.jpg -a -z "$NOVO" ] || npx hyperframes snapshot . --at "$AT" --no-end -o snap/$1 --timeout 170000 2>&1 | tail -2
../../../ferramentas/.venv-voz/Scripts/python.exe - $1 <<'PY'
import glob,sys,re
from PIL import Image,ImageDraw
k0=int(sys.argv[1]); fs=sorted(glob.glob(f'snap/{k0}/frame-*.png'),key=lambda f:int(re.search(r'frame-(\d+)',f)[1]))
for k in range(0,len(fs),20):
    im=Image.new('RGB',(1920,1350))
    for j,f in enumerate(fs[k:k+20]):
        q=Image.open(f).convert('RGB').resize((480,270)); d=ImageDraw.Draw(q); d.rectangle((0,255,40,270),fill='black'); d.text((2,257),f'#{k0+k+j}',fill='yellow'); im.paste(q,(j%4*480,j//4*270))
    im.save(f'snap/f{k0+k:03}.jpg',quality=88)
PY
