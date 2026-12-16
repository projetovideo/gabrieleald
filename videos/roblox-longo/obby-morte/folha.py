import glob,sys
from PIL import Image
fs=sorted(glob.glob('snap/frame-*.png')); n=18
for k in range(0,len(fs),n):
    im=Image.new('RGB',(1800,338*6))
    for j,f in enumerate(fs[k:k+n]): im.paste(Image.open(f).convert('RGB').resize((600,338)),((j%3)*600,(j//3)*338))
    im.save(f'snap/folha{k//n+1}.jpg',quality=88)
