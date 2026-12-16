#!/usr/bin/env bash
# Instala o Chatterbox (Resemble AI, licença MIT) num ambiente Python 3.11 em /opt/vozenv
# e baixa os pesos dos modelos inglês e multilíngue (português, espanhol e outros).
set -e
if [ ! -x /opt/vozenv/bin/python ]; then
  UV=$(command -v uv || echo /root/.local/bin/uv)
  "$UV" venv -q -p /usr/bin/python3.11 /opt/vozenv
  VIRTUAL_ENV=/opt/vozenv "$UV" pip install -q torch==2.6.0 torchaudio==2.6.0
  VIRTUAL_ENV=/opt/vozenv "$UV" pip install -q chatterbox-tts "setuptools<81"
fi
# Kokoro (Apache 2.0): as vozes do elenco do RewindKid. Precisa do espeak-ng e do modelo de inglês do spaCy.
command -v espeak-ng >/dev/null || (apt-get update -q && apt-get install -y -q espeak-ng)
UV=$(command -v uv || echo /root/.local/bin/uv)
"$UV" pip install -q --python /opt/vozenv/bin/python "kokoro>=0.9.4" soundfile speechmos onnxruntime \
  "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"
/opt/vozenv/bin/python - <<'PY'
from chatterbox.tts import ChatterboxTTS
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
ChatterboxTTS.from_pretrained(device="cpu"); ChatterboxMultilingualTTS.from_pretrained(device="cpu")
from kokoro import KPipeline
KPipeline(lang_code="a"); KPipeline(lang_code="b")
print("vozes prontas")
PY
