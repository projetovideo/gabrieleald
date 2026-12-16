# Gera a trilha (assets/audio/musica.wav) e os efeitos (assets/audio/efeitos.wav) sintetizados aqui,
# sem material de terceiros. Uso: python3 sons.py eventos.json duracao
import json, sys, numpy as np, soundfile as sf
SR = 48000
rng = np.random.default_rng(7)
def env(n, a=0.005, r=0.1):
    t = np.arange(n)/SR; e = np.minimum(1, t/a) * np.exp(-t/r); return e
def lp(x, k):  # passa-baixa simples (média móvel exponencial)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += k*(v-acc); y[i] = acc
    return y
def whoosh(d=0.35):
    n=int(SR*d); x=rng.standard_normal(n); t=np.arange(n)/SR
    k=np.interp(t,[0,d*0.6,d],[0.02,0.25,0.05]); y=np.empty(n); acc=0
    for i in range(n): acc+=k[i]*(x[i]-acc); y[i]=acc
    return y*np.sin(np.pi*t/d)**2*0.9
def tic():
    n=int(SR*0.03); return rng.standard_normal(n)*env(n,0.0005,0.006)*0.5
def tipo(k=4):
    out=np.zeros(int(SR*0.06*k+0.05*SR))
    for j in range(k):
        s=tic(); i=int(SR*0.06*j); out[i:i+len(s)]+=s
    return out
def pop():
    n=int(SR*0.18); t=np.arange(n)/SR; f=180*np.exp(-t*18)+70
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.05)*0.8
def thud():
    n=int(SR*0.35); t=np.arange(n)/SR; f=90*np.exp(-t*8)+40
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.001,0.09) + rng.standard_normal(n)*env(n,0.0005,0.01)*0.3)*0.9
def ding():
    n=int(SR*1.2); t=np.arange(n)/SR
    return sum(np.sin(2*np.pi*f*t)*a for f,a in [(1320,1),(2640,.35),(3960,.15)])*env(n,0.002,0.35)*0.25
def boing():
    n=int(SR*0.6); t=np.arange(n)/SR; f=220+160*np.sin(2*np.pi*9*t)*np.exp(-t*4)+t*300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.003,0.25)*0.45
def tique():   # contador
    out=np.zeros(int(SR*0.5))
    for j in range(8):
        s=tic()*0.6; i=int(SR*0.06*j); out[i:i+len(s)]+=s
    return out
SFX={"whoosh":whoosh,"tipo":tipo,"pop":pop,"thud":thud,"ding":ding,"boing":boing,"contador":tique}
ev=json.load(open(sys.argv[1])); D=float(sys.argv[2])
fx=np.zeros(int(SR*(D+2)))
for e in ev:
    s=SFX[e["s"]](); i=int(SR*e["t"]); fx[i:i+len(s)]+=s*e.get("v",1)
fx=np.tanh(fx*0.9)*0.5
# trilha: pad em lá menor / fá / dó / sol, 4 compassos de 8 s, com pulso suave de semínima a 90 bpm
t=np.arange(int(SR*D))/SR
acordes=[[220,261.63,329.63],[174.61,220,261.63],[130.81,196,261.63],[196,246.94,293.66]]
mus=np.zeros_like(t)
for k,ac in enumerate(acordes*4):
    t0=k*6.0
    if t0>D: break
    m=(t>=t0)&(t<t0+7.5); tt=t[m]-t0
    e=np.minimum(1,tt/1.5)*np.minimum(1,np.maximum(0,(7.5-tt)/1.5))
    for f in ac:
        mus[m]+=e*(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt+0.5))*0.06
    b=ac[0]/2; mus[m]+=e*np.sin(2*np.pi*b*tt)*0.08
beat=60/90
for j in range(int(D/beat)):
    i=int(SR*j*beat); n=int(SR*0.12); s=np.sin(2*np.pi*55*np.arange(n)/SR)*env(n,0.003,0.04)*0.12
    mus[i:i+n]+=s[:len(mus[i:i+n])]
fade=np.minimum(1,np.minimum(t/1.0,(D-t)/2.0)); mus*=fade
mus=lp(mus,0.25)
sf.write("assets/audio/musica.wav",np.stack([mus,mus],1).astype(np.float32),SR)
sf.write("assets/audio/efeitos.wav",np.stack([fx,fx],1).astype(np.float32),SR)
print("ok")
import subprocess
for n, filtro in (("musica", "loudnorm=I=-16:TP=-1.5"), ("efeitos", "volume=6dB,alimiter=limit=0.9")):
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f"assets/audio/{n}.wav","-af",filtro,"-ar","48000","-c:a","libmp3lame","-b:a","192k",f"assets/audio/{n}.mp3"],check=True)
