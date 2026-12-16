import numpy as np, librosa, glob, torch, os
from chatterbox.models.voice_encoder import VoiceEncoder
from huggingface_hub import hf_hub_download
ve=VoiceEncoder(); ve.load_state_dict(torch.load(hf_hub_download("ResembleAI/chatterbox","ve.pt"),map_location="cpu")); ve.eval()
E=np.load("rbx/emb.npy"); c=E.mean(0); c/=np.linalg.norm(c)
fs=sorted(glob.glob("cmp/k_*.wav"))+["vozes/chatterbox_padrao.wav","vozes/chatterbox_expressivo.wav"]+sorted(glob.glob("cmp/cb_*.wav"))
ws=[librosa.load(f,sr=16000)[0] for f in fs]
X=ve.embeds_from_wavs(ws,sample_rate=16000,as_spk=False); X=X/np.linalg.norm(X,axis=1,keepdims=True)
# referência: similaridade média de uma frase da referência com o centróide, para escala
print("ref->centróide média", round(float((E@c).mean()),3))
for f,s in sorted(zip(fs,X@c),key=lambda z:-z[1]): print(f"{s:.3f} {os.path.basename(f)}")
