import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
for i in sys.argv[1:]:
    p=subprocess.run(["ffmpeg","-v","error","-i",f"roteiro/vozes/{i}.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    x=np.frombuffer(p,np.int16).astype(np.float32)/32768
    e=[f"{np.sqrt((x[k:k+1600]**2).mean())*100:.0f}" for k in range(0,len(x),1600)]
    print(i,round(len(x)/16000,2),[(q.word,round(float(q.start),2),round(float(q.end),2)) for s in m.transcribe(x,word_timestamps=True)[0] for q in s.words],"\n   energia/0,1s:"," ".join(e))
