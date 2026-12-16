# Narration voices

The videos use **Chatterbox** from Resemble AI, an open model under the MIT license, so commercial use is allowed. It runs on CPU with no account or API key. Every file it generates carries Resemble's inaudible watermark (Perth).

- **English:** the English model, which is the best one for English.
- **Portuguese, Spanish** and about 20 other languages: the multilingual model.
- **Kokoro** (`npx hyperframes tts`) stays as a fast option. Its best English voice is `af_heart`.

Samples are in `videos/amostras-voz/`. The user's favourites were 01 and 02 (Chatterbox) and 03 (Kokoro `af_heart`).

## Install

The environment's setup script runs this at the start of each session:

```bash
bash ferramentas/voz/instalar.sh
```

## Generate

```bash
/opt/vozenv/bin/python ferramentas/voz/narrar.py fala.txt fala.wav --lang en --estilo expressivo
```

Pass `--lang pt` or `--lang es` for Portuguese or Spanish. `--estilo padrao` gives a calmer read.

Generate one file per line of the script, as in `videos/<estilo>/<video>/roteiro/montar_narracao.py`. Short texts keep the intonation more stable.
