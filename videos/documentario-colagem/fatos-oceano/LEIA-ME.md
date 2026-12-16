# Fatos sobre o oceano que ninguém explica

This is a vertical video, 1080×1920 and 1 min 35 s, for YouTube Shorts and Instagram Reels. It follows the skill `.claude/skills/estilo-documentario-colagem` and is made with [HyperFrames](https://hyperframes.heygen.com).

It is built the same way as `../invencoes-brasileiras`:

- `roteiro/falas.json` holds the script, with a caption text and a phonetic voice text per line.
- `roteiro/montar_narracao.py` and `roteiro/alinhar.py` make the narration and the word times.
- `roteiro/montar.py` generates the scenes.
- `roteiro/sons.py` makes the music and effects.

The images are listed in `CREDITOS.md`.

## Rebuilding

From this folder:

```bash
python3 roteiro/montar.py && python3 roteiro/sons.py roteiro/eventos_som.json 95.1
```

```bash
npx hyperframes render --quality high -o renders/fatos-oceano.mp4
```

## Facts checked in the script

- **Mapping:** the Seabed 2030 project reports about a quarter (≈26%) of the seafloor mapped in high resolution. Mars has a complete global map.
- **Milky seas:** satellites recorded a glowing patch of about 100,000 km² south of Java in 2019 (Miller et al., 2021). It is attributed to bioluminescent bacteria. Why they light up together is not known.
- **Upsweep:** recorded by NOAA hydrophones in the Pacific from 1991. It is seasonal, and its source is still not confirmed; volcanic activity is suspected.
- **Bloop:** recorded in 1997. NOAA later matched it to icequakes, ice cracking off Antarctica.
- **Draupner wave:** 1 Jan 1995, in the North Sea. The platform measured a wave of 25.6 m among waves with a significant height of about 12 m.
- **Dark oxygen:** reported by Sweetman et al. (2024, Nature Geoscience) in the Clarion-Clipperton zone, at about 4,000 m. The proposed cause is electrolysis by polymetallic nodules. The result is contested and the debate is open.
