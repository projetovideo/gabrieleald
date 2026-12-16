# corta a repetição no fim da l106 ("Very dark. Very dark.")
from faster_whisper import WhisperModel
import subprocess,shutil,numpy as np,os
A="roteiro/cand/l106-antes.wav"
if not os.path.exists(A): shutil.copy("roteiro/vozes/l106.wav",A)
p=subprocess.run(["ffmpeg","-v","error","-i",A,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(p,np.int16).astype(np.float32)/32768
w=[(q.word,round(float(q.start),2),round(float(q.end),2)) for s in WhisperModel("small.en",device="cpu",compute_type="int8").transcribe(x,word_timestamps=True)[0] for q in s.words]; print(w)
if len(w)>8:
    c=(w[7][2]+w[8][1])/2; print("corte",c)
    subprocess.run(["ffmpeg","-v","error","-y","-i",A,"-t",str(c),"-af",f"afade=t=out:st={c-.06:.2f}:d=0.06","roteiro/vozes/l106.wav"],check=True)
