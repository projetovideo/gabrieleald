# uso: fix.sh 0 1 17 ... → quadros do meio desses planos em snap/fixN.jpg
PY=../../../ferramentas/.venv-voz/Scripts/python.exe
AT=$(python -c "
import json,sys;m=json.load(open('mid.json'));print(','.join(str(m[int(i)]) for i in sys.argv[1:]))" "$@")
D=snap/fix-$(date +%s); npx hyperframes snapshot . --at "$AT" --no-end -o $D --timeout 170000 2>&1 | grep -v "frame " | tail -2
$PY - $D "$@" <<'PY'
import glob,sys
from PIL import Image,ImageDraw
D=sys.argv[1]; I=sys.argv[2:]; fs=sorted(glob.glob(D+'/frame-*.png')); print(len(fs),len(I))
for k in range(0,len(fs),20):
    im=Image.new('RGB',(1920,1350))
    for j,f in enumerate(fs[k:k+20]):
        q=Image.open(f).convert('RGB').resize((480,270)); ImageDraw.Draw(q).text((2,257),'#'+I[k+j],fill='yellow'); im.paste(q,(j%4*480,j//4*270))
    im.save(f'snap/fix{k//20}.jpg',quality=88)
PY
