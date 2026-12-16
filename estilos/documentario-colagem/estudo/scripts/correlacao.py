import json, sys, os, statistics as st
E, OUT = sys.argv[1], sys.argv[2]
S = json.load(open(E + "/sinais.json")); A = json.load(open(E + "/apresentador.json"))
titulos = {"Df44_BmB9JZ": "Ovos Fabergé", "Dfv0pTGPj54": "Roxo tírio", "DfkKWihtwpz": "Moka", "DfaMpcwhu2Z": "Camuflagem", "DfUhbUThlG5": "Pyrex"}
resumo = {}
os.makedirs(OUT + "/transcricoes", exist_ok=True); os.makedirs(OUT + "/analise", exist_ok=True)
for v in sorted(titulos):
    p = f"{E}/transcricoes/{v}.json"
    if not os.path.exists(p): continue
    W = json.load(open(p))["palavras"]; s = S[v]; dur = s["duracao"]
    ap = A[v]["trechos"]
    if v == "Dfv0pTGPj54": ap = [t for t in ap if not (t[0] == 0 and t[1] > 3) and t[0] < 158]  # bandeiras confundem o detector
    eh_ap = lambda t: any(a <= t < b for a, b in ap)
    # 1) transcrição palavra por palavra
    with open(f"{OUT}/transcricoes/{v}.md", "w") as f:
        f.write(f"# Transcrição palavra por palavra: {titulos[v]} ({v})\n\nCada linha: início–fim (s) e a palavra. Frases separadas por linha em branco.\n\n")
        for w in W:
            f.write(f"{w['s']:7.2f}–{w['e']:7.2f}  {w['w']}\n")
            if w["w"][-1:] in ".?!": f.write("\n")
    json.dump(W, open(f"{OUT}/transcricoes/{v}.json", "w"), ensure_ascii=False)
    # 2) cortes x palavras
    inicios = [w["s"] for w in W]
    inicio_frase = [W[0]["s"]] + [W[i]["s"] for i in range(1, len(W)) if W[i - 1]["w"][-1:] in ".?!,;:"]
    offs = []
    for c in s["cortes"]:
        n = min(inicios, key=lambda x: abs(x - c)); offs.append(round(c - n, 2))
    perto = sum(1 for o in offs if abs(o) <= 0.15) / len(offs)
    em_frase = sum(1 for c in s["cortes"] if min(abs(c - x) for x in inicio_frase) <= 0.2) / len(s["cortes"])
    pps = len(W) / dur * 60
    # 3) tabela plano a plano
    lim = [0] + s["cortes"] + [dur]
    linhas = []
    for a, b in zip(lim, lim[1:]):
        txt = " ".join(w["w"] for w in W if a - 0.05 <= w["s"] < b - 0.05)
        movs = [m for m in s["movimentos"] if m[0] < b and m[1] > a]
        tipo = "APRESENTADOR" if eh_ap((a + b) / 2) else "visual"
        linhas.append((a, b, tipo, txt, movs))
    with open(f"{OUT}/analise/{v}-planos.md", "w") as f:
        f.write(f"# Análise plano a plano: {titulos[v]} ({v})\n\n")
        f.write(f"Duração {dur:.1f} s · {len(W)} palavras ({pps:.0f} por minuto) · {s['n_cortes']} cortes · plano mediano {s['plano_mediano_s']} s · apresentador na tela {sum(b-a for a,b in ap)/dur:.0%} do tempo, em {len(ap)} aparições.\n\n")
        f.write(f"Cortes a até 0,15 s do início de uma palavra: {perto:.0%}. Cortes no início de frase ou oração (depois de . ? ! , ; :): {em_frase:.0%}. Deslocamento mediano corte − palavra: {st.median(offs):+.2f} s.\n\n")
        f.write("| Início | Fim | Dur. | Tipo | Fala no plano | Movimentos na tela (s) |\n|---|---|---|---|---|---|\n")
        for a, b, tipo, txt, movs in linhas:
            m = ", ".join(f"{max(x,a):.1f}–{min(y,b):.1f}" for x, y in movs)
            f.write(f"| {a:.2f} | {b:.2f} | {b-a:.1f} | {tipo} | {txt} | {m} |\n")
    resumo[v] = {"titulo": titulos[v], "dur": dur, "palavras": len(W), "ppm": round(pps), "cortes": s["n_cortes"], "plano_mediano": s["plano_mediano_s"],
                 "cortes_na_palavra": round(perto, 2), "cortes_em_frase": round(em_frase, 2), "desloc_mediano": st.median(offs),
                 "apresentador_frac": round(sum(b - a for a, b in ap) / dur, 2), "apresentador_n": len(ap),
                 "apresentador_dur_mediana": st.median([b - a for a, b in ap]), "mov_frac": s["frac_tempo_em_movimento"],
                 "primeiras_palavras": " ".join(w["w"] for w in W[:40]), "ultimas_palavras": " ".join(w["w"] for w in W[-30:])}
    print(v, {k: resumo[v][k] for k in ("ppm", "cortes_na_palavra", "cortes_em_frase", "desloc_mediano", "apresentador_frac", "apresentador_dur_mediana")})
json.dump(resumo, open(E + "/resumo.json", "w"), ensure_ascii=False, indent=1)
