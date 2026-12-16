import re, sys, json, os, statistics as st
E = sys.argv[1]; FPS = 2997/125
def ler(p, chave):
    t, out = None, []
    for l in open(p):
        m = re.search(r"pts_time:([\d.]+)", l)
        if m: t = float(m.group(1)); continue
        m = re.search(chave + r"=([\d.]+)", l)
        if m and t is not None: out.append((t, float(m.group(1))))
    return out
res = {}
for v in sorted({f.split('-')[0] for f in os.listdir(E + '/sinais')}):
    diff = ler(f"{E}/sinais/{v}-diff.txt", "YAVG"); sc = ler(f"{E}/sinais/{v}-scene.txt", "scene_score")
    cortes = [round(t, 2) for t, s in sc if s > 0.30]
    # movimento: diferença média entre quadros > limiar, ignorando o quadro do corte
    cs = set(round(c * FPS) for c in cortes)
    mov = []; ini = None
    for i, (t, d) in enumerate(diff):
        ativo = d > 1.2 and round(t * FPS) not in cs
        if ativo and ini is None: ini = t
        if not ativo and ini is not None:
            if t - ini >= 0.08: mov.append((round(ini, 2), round(t, 2)))
            ini = None
    # junta trechos separados por < 0.15 s
    junt = []
    for a, b in mov:
        if junt and a - junt[-1][1] < 0.15: junt[-1] = (junt[-1][0], b)
        else: junt.append((a, b))
    dur = diff[-1][0]
    planos = [round(b - a, 2) for a, b in zip([0] + cortes, cortes + [dur])]
    res[v] = {"duracao": round(dur, 2), "cortes": cortes, "n_cortes": len(cortes),
              "plano_medio_s": round(st.mean(planos), 2), "plano_mediano_s": round(st.median(planos), 2),
              "movimentos": junt, "mov_duracao_mediana": round(st.median([b - a for a, b in junt]), 2) if junt else 0,
              "frac_tempo_em_movimento": round(sum(b - a for a, b in junt) / dur, 2)}
    print(v, {k: res[v][k] for k in ("duracao", "n_cortes", "plano_medio_s", "plano_mediano_s", "mov_duracao_mediana", "frac_tempo_em_movimento")}, "n_mov", len(junt))
json.dump(res, open(E + "/sinais.json", "w"), indent=1)
