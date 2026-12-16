# Gera narração com o Chatterbox (MIT), em inglês, português ou espanhol.
# Uso: /opt/vozenv/bin/python ferramentas/voz/narrar.py TEXTO.txt SAIDA.wav [--lang en|pt|es] [--estilo padrao|expressivo]
#   en usa o modelo inglês (o melhor para inglês); pt e es usam o modelo multilíngue.
#   padrao: exaggeration 0.5, cfg 0.5. expressivo: exaggeration 0.7, cfg 0.35 (mais drama, mais rápido).
#   --ref AUDIO.wav: voz de referência, só a sua própria voz ou a de quem autorizou.
import argparse, torch, torchaudio as ta
p = argparse.ArgumentParser()
p.add_argument("texto"); p.add_argument("saida")
p.add_argument("--lang", default="en"); p.add_argument("--estilo", default="padrao")
p.add_argument("--ref", default=None); p.add_argument("--seed", type=int, default=7)
a = p.parse_args()
torch.set_num_threads(4); torch.manual_seed(a.seed)
ex, cfg = {"padrao": (0.5, 0.5), "expressivo": (0.7, 0.35)}[a.estilo]
txt = open(a.texto).read().strip()
if a.lang == "en":
    from chatterbox.tts import ChatterboxTTS
    m = ChatterboxTTS.from_pretrained(device="cpu")
    w = m.generate(txt, audio_prompt_path=a.ref, exaggeration=ex, cfg_weight=cfg)
else:
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    w = m.generate(txt, language_id=a.lang, audio_prompt_path=a.ref, exaggeration=ex, cfg_weight=cfg)
ta.save(a.saida, w, m.sr); print("ok", a.saida)
