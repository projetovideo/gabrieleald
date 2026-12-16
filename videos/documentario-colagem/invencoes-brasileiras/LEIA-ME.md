# Invenções brasileiras que o mundo usa

This is a vertical video, 1080×1920 and about 1 min 38 s, for YouTube Shorts and Instagram Reels. It follows the skill `.claude/skills/estilo-documentario-colagem`.

It is made with [HyperFrames](https://hyperframes.heygen.com): HTML and GSAP rendered frame by frame.

## How it was made

1. **Script.** `roteiro/falas.json` has each line twice:
   - `legenda`: the text shown on screen.
   - `fala`: the text sent to the voice, spelled phonetically for foreign names (Ráit, Cartiê, Uókman…).
2. **Narration.**
   - The voice is local Kokoro, voice `pm_santa` in Brazilian Portuguese, at speed 1.12. It was made with `hyperframes tts`, one file per line.
   - `roteiro/montar_narracao.py` joins the lines with short pauses and transcribes them with Whisper `medium` to get the time of each word.
   - `roteiro/alinhar.py` aligns each caption word to the spoken word.
3. **Shots.**
   - `roteiro/montar.py` generates `index.html` and `compositions/*.html`.
   - Each element enters on the word it illustrates, as the style requires: cut 0.02–0.08 s before the word, card entrances in 0.25 s, objects in 0.4 s with blur, typewriter tags, 0.5 s counters, white line drawings, kinetic text in place of the caption at the punchlines.
   - The line drawings are in `roteiro/desenhos.py`.
4. **Sound.** `roteiro/sons.py` synthesizes the music bed and the effects (whoosh, typewriter, pop, stamp, catapult). There is no third-party audio.
5. **Images.** Public-domain archive photos from the Library of Congress and Wikimedia Commons, listed in `CREDITOS.md`. `roteiro/preparar_imagens.py` crops them and applies the sepia tone.

## Rebuilding

From this folder:

```bash
python3 roteiro/montar.py
```

```bash
npx hyperframes render --quality high -o renders/invencoes-brasileiras.mp4
```

## Facts checked in the script

- **Santos-Dumont and Cartier, 1904:** the "Santos" watch was made for him so he could check the time while flying. The script says it "helped popularize" the men's wristwatch; it does not claim it was the first.
- **14-bis, 1906:** flights at the Bagatelle field, in Paris. On 12 Nov 1906 it flew 220 m in front of the public and officials. It took off on its own wheels.
- **Wright brothers:**
  - Flyer (1903) took off from a wooden rail.
  - From 1904, at Huffman Prairie, they used a catapult with a falling weight (a derrick).
- **Landell de Moura:** voice transmission without wire in São Paulo, around 1900, about 8 km. He received US patents in 1904.
- **Andreas Pavel:** Stereobelt, 1972, in São Paulo. The Walkman came out in 1979. Sony reached an agreement with him and paid him in 2003.
- **Vital Brazil:** discovered that antivenom serum is specific to each kind of venom, at Instituto Butantan, around 1901.
- **Sérgio Ferreira:** found the bradykinin-potentiating factor (BPF) in jararaca venom. That work led to captopril, developed by Squibb (USA) and patented by Squibb.
