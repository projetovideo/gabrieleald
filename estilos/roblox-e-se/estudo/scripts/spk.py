import json, numpy as np, librosa
from chatterbox.models.voice_encoder import VoiceEncoder
ve = VoiceEncoder(); 
from huggingface_hub import hf_hub_download
import torch
ve.load_state_dict(torch.load(hf_hub_download("ResembleAI/chatterbox","ve.pt"), map_location="cpu")); ve.eval()
vids=["UfceXJ1bMp8","DDU3CQE9BBU","Nu4hDVaHdow","3rk0Kc16L4k","vHrdtKED6uA"]
items=[]
for v in vids:
    y,_=librosa.load(f"voz_{v}.wav",sr=16000)
    w=json.load(open(f"transcr/{v}.json"))["palavras"]; fr=[]
    for x in w:
        fr.append(x)
        if x["w"][-1:] in ".!?":
            a,b=fr[0]["s"],fr[-1]["e"]
            if b-a>=0.9: items.append((v,a,b," ".join(z["w"] for z in fr),y[int(a*16000):int(b*16000)]))
            fr=[]
E=ve.embeds_from_wavs([it[4] for it in items], sample_rate=16000, as_spk=False)
E=E/np.linalg.norm(E,axis=1,keepdims=True)
from sklearn.cluster import AgglomerativeClustering
for k in (2,3,4):
    lab=AgglomerativeClustering(n_clusters=k,metric="cosine",linkage="average").fit_predict(E)
    print("k",k,np.bincount(lab))
lab=AgglomerativeClustering(n_clusters=3,metric="cosine",linkage="average").fit_predict(E)
for it,l in zip(items,lab): print(l, it[0][:4], f"{it[1]:5.1f}", it[3])
S=E@E.T; print("similaridade média", round(float(S[np.triu_indices(len(E),1)].mean()),3))
np.save("emb.npy",E)
