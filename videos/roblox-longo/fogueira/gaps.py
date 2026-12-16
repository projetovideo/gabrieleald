import json,subprocess,numpy as np,re
F=json.load(open("roteiro/falas.json",encoding="utf-8")); F=F if isinstance(F,list) else F["falas"]
for f in F:
    p=subprocess.run(["ffmpeg","-v","error","-i",f"roteiro/vozes/{f['id']}.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    x=np.frombuffer(p,np.int16).astype(np.float32)/32768; e=[np.sqrt((x[k:k+800]**2).mean())>.012 for k in range(0,len(x),800)]
    s="".join("#" if v else "." for v in e).strip("."); g=len(re.findall(r"\.{6,}",s)); pt=len(re.findall(r"[.!?,:…]+(?= )",f["texto"])); d=len(s)*.05; n=len(f["texto"].split())
    if g>pt or d>.9+.5*n: print(f["id"],round(d,2),"pausas",g,"pontos",pt,"|",f["texto"],"|",s)
