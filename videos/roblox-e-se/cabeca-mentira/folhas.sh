# uso: bash folhas.sh VIDEO : 2 quadros por cena → snap/f0.jpg, f1.jpg, ...
python -c "
import re,subprocess,sys,glob,os
s=open('index.html',encoding='utf-8').read(); o=[0]
for g in re.findall(r'<div[^>]*data-composition-src=[^>]*>',s):
    if 'rewind' in g[:40] or 'legend' in g[:40]: continue
    a=float(re.search(r'data-start=\"([\d.]+)',g)[1]); d=float(re.search(r'data-duration=\"([\d.]+)',g)[1])
    if d<12: o+=[a+d*.35,a+d*.9]
o=sorted(set(round(x,2) for x in o)); open('snap/t.txt','w').write(' '.join(map(str,o)))
for i,t in enumerate(o): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i','$1','-frames:v','1','-vf','scale=240:-1',f'snap/z{i:03}.png'])
print(len(o))"
../../../ferramentas/.venv-voz/Scripts/python.exe -c "
from PIL import Image,ImageDraw
T=open('snap/t.txt').read().split(); n=24
for k in range(0,len(T),n):
    im=Image.new('RGB',(1920,1281))
    for j,i in enumerate(range(k,min(k+n,len(T)))):
        q=Image.open(f'snap/z{i:03}.png').convert('RGB'); ImageDraw.Draw(q).text((4,4),T[i],fill='black',stroke_width=2,stroke_fill='white'); im.paste(q,(j%8*240,j//8*427))
    im.save(f'snap/f{k//n}.jpg',quality=90)"
