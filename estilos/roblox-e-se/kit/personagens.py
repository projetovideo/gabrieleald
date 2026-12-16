# Personagens em blocos, desenhados em SVG (estilo cartoon vetorial com contorno grosso).
# Elenco próprio do kit; não copia personagens de nenhum canal. Uso:
#   import personagens as P
#   svg = P.boneco("voce", uid="p1", expr="feliz")
# O SVG tem viewBox 0 0 240 340 (corpo inteiro) e grupos com classes para animar:
#   .corpo (sobe/desce), .cabeca, .braco-e / .braco-d (girar no ombro: svgOrigin "44 150" / "196 150"),
#   .ex-<nome> (expressões; só a ativa tem opacity 1), .perna-e / .perna-d.
# Para close de rosto use P.rosto(...) (viewBox 0 0 240 240, só a cabeça).

C = "#2B2340"          # contorno
SW = 6                 # espessura do contorno (no viewBox)

def _esc(hexcor, f):
    hexcor = hexcor.lstrip("#"); r, g, b = (int(hexcor[i:i+2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))

ELENCO = {
    # pele, camisa, calça, cabelo, tipo de cabelo, extras, estampa
    "voce":      dict(pele="#F6D2B0", camisa="#E8403A", calca="#C8302B", cabelo="#8A5A33", tipo="ondulado", extras=[], estampa="raio"),
    "mae":       dict(pele="#D9A57B", camisa="#B58CE8", calca="#9A72D6", cabelo="#5A3A24", tipo="coque", extras=["colar"], estampa=None),
    "pai":       dict(pele="#F0C49E", camisa="#3D7BE0", calca="#2C3E66", cabelo="#4A3020", tipo="curto", extras=["bigode"], estampa=None),
    "professora":dict(pele="#E8B88F", camisa="#2EBFA5", calca="#2A4A80", cabelo="#3B2618", tipo="coque", extras=["oculos"], estampa=None),
    "vovo":      dict(pele="#F3CBA8", camisa="#F28DB5", calca="#8E7CC3", cabelo="#D9D9E3", tipo="coque", extras=["oculos", "colar"], estampa=None),
    "noob":      dict(pele="#F5CD30", camisa="#1E6FD9", calca="#8BC34A", cabelo=None, tipo=None, extras=[], estampa=None, braco="#F5CD30"),
    "amigo1":    dict(pele="#8C5A3C", camisa="#3BBF5C", calca="#2C3E66", cabelo="#1E1410", tipo="espetado", extras=[], estampa=None),
    "amiga1":    dict(pele="#F6D2B0", camisa="#FF7AB8", calca="#5C6BC0", cabelo="#E0A030", tipo="rabo", extras=[], estampa=None),
    "amigo2":    dict(pele="#D9A57B", camisa="#FFC83D", calca="#37474F", cabelo="#2B1B12", tipo="curto", extras=[], estampa=None),
    "amiga2":    dict(pele="#8C5A3C", camisa="#8E6CFF", calca="#263238", cabelo="#1E1410", tipo="coque", extras=[], estampa=None),
    # ── elenco fixo do canal RewindKid (SKILL.md, "Elenco fixo do RewindKid")
    "rewind":    dict(pele="#F6D2B0", camisa="#19C2C2", calca="#24304A", cabelo="#1C1A26", tipo="espetado", extras=["fone"], estampa="rewind"),
    "inverted":  dict(pele="#E9D7F0", camisa="#D6239A", calca="#1C1A26", cabelo="#F4F2FA", tipo="espetado", extras=["capa"], estampa="ff"),
    "oops":      dict(pele="#D9A57B", camisa="#4CC35A", calca="#3B4A6B", cabelo="#6B4426", tipo="curto", extras=["oculos", "curativo"], estampa=None, oculos="#2B6CD9"),
    "glitch":    dict(pele="#F6D2B0", camisa="#7A3CFF", calca="#2BD9A0", cabelo="#39E07A", tipo="espetado", extras=["pixels"], estampa="pixels", braco="#FF8A1F"),
    "mom":       dict(pele="#E8B88F", camisa="#2E4A7A", calca="#1F2A44", cabelo="#3B2618", tipo="rabo", extras=["oculos"], estampa="gola", oculos="#2B2340"),
    "dad":       dict(pele="#F0C49E", camisa="#7FA37A", calca="#3A4256", cabelo="#5A3A24", tipo="curto", extras=["oculos_sol"], estampa=None),
    "granny":    dict(pele="#F3CBA8", camisa="#D98C5F", calca="#6B5B8E", cabelo="#DADAE6", tipo="coque", extras=["oculos"], estampa="botoes", oculos="#8E6CFF"),
    "mia":       dict(pele="#F6D2B0", camisa="#FFD45A", calca="#5C6BC0", cabelo="#FF7AB8", tipo="rabo", extras=["presilha"], estampa=None),
    # castigo do "loser becomes a NOOB": cores do noob, mas o cabelo e a estampa continuam dizendo quem é
    "rewind_noob":   dict(pele="#F5CD30", camisa="#1E6FD9", calca="#8BC34A", cabelo="#1C1A26", tipo="espetado", extras=[], estampa="rewind", braco="#F5CD30"),
    "inverted_noob": dict(pele="#F5CD30", camisa="#1E6FD9", calca="#8BC34A", cabelo="#F4F2FA", tipo="espetado", extras=[], estampa="ff", braco="#F5CD30"),
}

def _olhos(tipo, cx1=96, cx2=144, cy=84):
    o = []
    for cx in (cx1, cx2):
        if tipo == "normal":
            o.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#fff" stroke="{C}" stroke-width="4"/>'
                     f'<circle cx="{cx+1}" cy="{cy+1}" r="8.5" fill="{C}"/><circle cx="{cx+4}" cy="{cy-3}" r="3" fill="#fff"/>')
        elif tipo == "grande":
            o.append(f'<circle cx="{cx}" cy="{cy}" r="19" fill="#fff" stroke="{C}" stroke-width="4"/>'
                     f'<circle cx="{cx}" cy="{cy+2}" r="9" fill="{C}"/><circle cx="{cx+4}" cy="{cy-2}" r="3.2" fill="#fff"/>')
        elif tipo == "fechado":    # sorrindo de olhos fechados
            o.append(f'<path d="M{cx-12} {cy+3} Q {cx} {cy-11} {cx+12} {cy+3}" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>')
        elif tipo == "dormindo":
            o.append(f'<path d="M{cx-12} {cy} Q {cx} {cy+9} {cx+12} {cy}" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>')
        elif tipo == "estrela":
            pts = []
            import math
            for k in range(10):
                r = 15 if k % 2 == 0 else 6.5; a = -math.pi/2 + k*math.pi/5
                pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
            o.append(f'<polygon points="{" ".join(pts)}" fill="#FFD21F" stroke="{C}" stroke-width="3.5" stroke-linejoin="round"/>')
        elif tipo == "moeda":
            o.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="#FFD21F" stroke="{C}" stroke-width="4"/>'
                     f'<text x="{cx}" y="{cy+6}" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="17" fill="{C}">$</text>')
        elif tipo == "raiva":
            o.append(f'<circle cx="{cx}" cy="{cy+3}" r="11" fill="#fff" stroke="{C}" stroke-width="4"/><circle cx="{cx}" cy="{cy+4}" r="6" fill="{C}"/>')
        elif tipo == "espiral":
            o.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="#fff" stroke="{C}" stroke-width="4"/>'
                     f'<path d="M{cx} {cy} m-2 0 a2 2 0 1 1 4 0 a4 4 0 1 1 -8 0 a6 6 0 1 1 12 0 a8 8 0 1 1 -16 0" fill="none" stroke="{C}" stroke-width="2.5"/>')
    return "".join(o)

def _boca(tipo):
    if tipo == "sorriso":
        return f'<path d="M100 112 Q 120 128 140 112" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
    if tipo == "aberta":        # rindo, boca aberta com língua
        return (f'<path d="M96 106 Q 120 140 144 106 Z" fill="#7A1F2B" stroke="{C}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M108 122 Q 120 132 132 122 Q 124 116 108 122 Z" fill="#FF7A8A"/>')
    if tipo == "o":             # espanto
        return f'<ellipse cx="120" cy="118" rx="10" ry="13" fill="#7A1F2B" stroke="{C}" stroke-width="5"/>'
    if tipo == "grito":
        return (f'<path d="M98 104 Q 120 98 142 104 Q 146 138 120 142 Q 94 138 98 104 Z" fill="#7A1F2B" stroke="{C}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M106 130 Q 120 124 134 130 Q 128 140 112 138 Z" fill="#FF7A8A"/>')
    if tipo == "triste":
        return f'<path d="M102 124 Q 120 110 138 124" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
    if tipo == "debochado":
        return f'<path d="M100 116 Q 124 126 142 108" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
    if tipo == "reta":
        return f'<line x1="104" y1="118" x2="136" y2="118" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
    if tipo == "dentes":        # raiva, dentes cerrados
        return (f'<rect x="98" y="106" width="44" height="20" rx="6" fill="#fff" stroke="{C}" stroke-width="5"/>'
                f'<line x1="98" y1="116" x2="142" y2="116" stroke="{C}" stroke-width="3"/>')
    return ""

# expressão = (olhos, boca, extras de rosto)
EXPR = {
    "normal":    ("normal", "sorriso", ""),
    "feliz":     ("normal", "aberta", ""),
    "gargalhada":("fechado", "aberta", ""),
    "espanto":   ("grande", "o", ""),
    "susto":     ("grande", "o", "suor"),
    "grito":     ("grande", "grito", ""),
    "chorando":  ("fechado", "grito", "lagrimas"),
    "triste":    ("normal", "triste", "suor"),
    "raiva":     ("raiva", "dentes", "veia"),
    "confiante": ("fechado1", "debochado", ""),
    "estrela":   ("estrela", "aberta", ""),
    "moeda":     ("moeda", "aberta", ""),
    "dormindo":  ("dormindo", "o", "zzz"),
    "tonto":     ("espiral", "o", ""),
    "serio":     ("normal", "reta", ""),
}

def _rosto_extra(tipo):
    if tipo == "lagrimas":
        return (f'<path d="M84 96 Q 60 140 40 200" fill="none" stroke="#6EC8FF" stroke-width="12" stroke-linecap="round" opacity=".95"/>'
                f'<path d="M156 96 Q 180 140 200 200" fill="none" stroke="#6EC8FF" stroke-width="12" stroke-linecap="round" opacity=".95"/>')
    if tipo == "suor":
        return f'<path d="M168 52 q 8 14 0 22 q -8 -8 0 -22 Z" fill="#6EC8FF" stroke="{C}" stroke-width="3"/>'
    if tipo == "veia":
        return (f'<g transform="translate(160 44)" stroke="#E8403A" stroke-width="5" stroke-linecap="round" fill="none">'
                f'<path d="M-10 -2 q 6 0 8 -8"/><path d="M2 -10 q 0 6 8 8"/><path d="M10 2 q -6 0 -8 8"/><path d="M-2 10 q 0 -6 -8 -8"/></g>')
    if tipo == "zzz":
        return (f'<text x="176" y="40" font-family="Fredoka" font-weight="700" font-size="26" fill="#fff" stroke="{C}" stroke-width="3" paint-order="stroke">Z</text>'
                f'<text x="196" y="18" font-family="Fredoka" font-weight="700" font-size="20" fill="#fff" stroke="{C}" stroke-width="3" paint-order="stroke">z</text>')
    return ""

def _expressoes(ativa, sobrancelha=True):
    out = []
    for nome, (olhos, boca, extra) in EXPR.items():
        if olhos == "fechado1":   # um olho fechado (piscadinha/confiante)
            ol = _olhos("fechado", 96, 96) + _olhos("normal", 144, 144)
            ol = _olhos("fechado")[:_olhos("fechado").index("/>") + 2] + \
                 f'<circle cx="144" cy="84" r="14" fill="#fff" stroke="{C}" stroke-width="4"/><circle cx="145" cy="85" r="8.5" fill="{C}"/><circle cx="148" cy="81" r="3" fill="#fff"/>'
        else:
            ol = _olhos(olhos)
        sob = ""
        if sobrancelha and nome in ("raiva",):
            sob = f'<path d="M80 62 L 110 72" stroke="{C}" stroke-width="6" stroke-linecap="round"/><path d="M160 62 L 130 72" stroke="{C}" stroke-width="6" stroke-linecap="round"/>'
        elif sobrancelha and nome in ("espanto", "grito", "triste"):
            sob = f'<path d="M82 58 Q 96 50 108 58" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/><path d="M132 58 Q 144 50 158 58" fill="none" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
        elif sobrancelha and nome in ("confiante", "serio"):
            sob = f'<path d="M82 64 L 108 62" stroke="{C}" stroke-width="5" stroke-linecap="round"/><path d="M132 58 L 158 64" stroke="{C}" stroke-width="5" stroke-linecap="round"/>'
        bochecha = ""
        if nome in ("feliz", "gargalhada", "estrela", "confiante"):
            bochecha = '<ellipse cx="80" cy="108" rx="10" ry="6" fill="#FF8FA3" opacity=".55"/><ellipse cx="160" cy="108" rx="10" ry="6" fill="#FF8FA3" opacity=".55"/>'
        op = 1 if nome == ativa else 0
        out.append(f'<g class="ex ex-{nome}" opacity="{op}">{bochecha}{sob}{ol}{_boca(boca)}{_rosto_extra(extra)}</g>')
    return "".join(out)

def _cabelo(tipo, cor):
    if not tipo: return ""
    s = _esc(cor, 0.8)
    if tipo == "ondulado":
        return (f'<path d="M56 64 Q 52 18 120 16 Q 190 16 184 64 Q 176 48 160 52 Q 150 40 136 50 Q 122 38 108 50 Q 94 40 82 52 Q 66 46 56 64 Z" '
                f'fill="{cor}" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M86 30 Q 110 22 130 28" fill="none" stroke="{_esc(cor,1.3)}" stroke-width="5" stroke-linecap="round"/>')
    if tipo == "curto":
        return (f'<path d="M58 70 Q 56 20 120 18 Q 184 20 182 70 L 172 50 Q 120 40 68 50 Z" fill="{cor}" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if tipo == "coque":
        return (f'<circle cx="120" cy="10" r="24" fill="{cor}" stroke="{C}" stroke-width="{SW}"/>'
                f'<path d="M58 66 Q 58 22 120 22 Q 182 22 182 66 Q 150 44 120 46 Q 90 44 58 66 Z" fill="{cor}" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if tipo == "espetado":
        return (f'<path d="M58 62 L 64 20 L 82 38 L 92 8 L 108 32 L 122 4 L 134 32 L 150 10 L 158 38 L 178 22 L 182 62 Q 120 44 58 62 Z" '
                f'fill="{cor}" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>')
    if tipo == "rabo":
        return (f'<path d="M180 50 Q 214 60 206 120 Q 190 100 178 80 Z" fill="{cor}" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M58 70 Q 56 20 120 18 Q 184 20 182 70 Q 150 40 120 44 Q 86 40 58 70 Z" fill="{cor}" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>')
    return ""

def _extras_rosto(extras, cor_oculos="#E8403A"):
    out = ""
    if "curativo" in extras:
        out += (f'<g transform="rotate(-20 150 46)"><rect x="132" y="40" width="38" height="13" rx="5" fill="#F7D9B8" stroke="{C}" stroke-width="3"/>'
                f'<rect x="146" y="40" width="10" height="13" fill="#EAC39A"/></g>')
    if "oculos_sol" in extras:   # óculos escuros levantados na testa
        out += (f'<rect x="74" y="30" width="40" height="20" rx="8" fill="#1C1A26" stroke="{C}" stroke-width="4"/>'
                f'<rect x="126" y="30" width="40" height="20" rx="8" fill="#1C1A26" stroke="{C}" stroke-width="4"/>'
                f'<line x1="114" y1="38" x2="126" y2="38" stroke="{C}" stroke-width="4"/>')
    if "presilha" in extras:     # presilha de estrela no cabelo
        out += f'<polygon points="166,22 171,34 184,34 174,42 178,55 166,47 154,55 158,42 148,34 161,34" fill="#FFD21F" stroke="{C}" stroke-width="3" stroke-linejoin="round"/>'
    if "pixels" in extras:       # "falhas" de pixel no rosto
        out += ('<rect x="62" y="96" width="12" height="12" fill="#FF3B8D" opacity=".85"/><rect x="74" y="108" width="8" height="8" fill="#36C8FF" opacity=".85"/>'
                '<rect x="166" y="56" width="10" height="10" fill="#FFD21F" opacity=".85"/>')
    if "bigode" in extras:
        out += f'<path d="M96 104 Q 108 96 120 104 Q 132 96 144 104 Q 140 116 120 108 Q 100 116 96 104 Z" fill="#3A2416" stroke="{C}" stroke-width="3"/>'
    if "oculos" in extras:
        out += (f'<rect x="76" y="68" width="40" height="32" rx="9" fill="rgba(255,255,255,.15)" stroke="{cor_oculos}" stroke-width="6"/>'
                f'<rect x="124" y="68" width="40" height="32" rx="9" fill="rgba(255,255,255,.15)" stroke="{cor_oculos}" stroke-width="6"/>'
                f'<line x1="116" y1="80" x2="124" y2="80" stroke="{cor_oculos}" stroke-width="6"/>')
    return out

def _cabeca(p, uid, expr, chapeu=""):
    pele = p["pele"]
    return (f'<g class="cabeca">'
            f'<rect x="58" y="24" width="124" height="120" rx="30" fill="{pele}" stroke="{C}" stroke-width="{SW}"/>'
            f'<path d="M70 120 Q 120 150 170 120 L 170 128 Q 170 140 152 140 L 88 140 Q 70 140 70 128 Z" fill="{_esc(pele,0.88)}"/>'
            f'<rect x="58" y="24" width="124" height="120" rx="30" fill="none" stroke="{C}" stroke-width="{SW}"/>'
            f'{_cabelo(p["tipo"], p["cabelo"]) if p["cabelo"] else ""}'
            f'{_expressoes(expr)}{_extras_rosto(p["extras"], p.get("oculos", "#E8403A"))}{chapeu}</g>')

def _estampa(tipo):
    if tipo == "raio":
        return f'<path d="M126 158 L 102 196 L 120 196 L 112 226 L 140 184 L 122 184 L 132 158 Z" fill="#fff" stroke="{C}" stroke-width="3.5" stroke-linejoin="round"/>'
    if tipo == "rewind":   # ◄◄, a marca do canal
        return (f'<path d="M120 172 L 96 188 L 120 204 Z M146 172 L 122 188 L 146 204 Z" fill="#fff" stroke="{C}" stroke-width="3.5" stroke-linejoin="round"/>')
    if tipo == "ff":       # ►► do Inverted Rewind
        return (f'<path d="M94 172 L 118 188 L 94 204 Z M120 172 L 144 188 L 120 204 Z" fill="#1C1A26" stroke="#F4F2FA" stroke-width="3.5" stroke-linejoin="round"/>')
    if tipo == "pixels":
        return ('<rect x="78" y="160" width="20" height="20" fill="#FF3B8D"/><rect x="98" y="180" width="20" height="20" fill="#36C8FF"/>'
                '<rect x="128" y="166" width="20" height="20" fill="#FFD21F"/><rect x="110" y="206" width="20" height="20" fill="#39E07A"/>')
    if tipo == "gola":     # blusa social: gola branca
        return f'<path d="M96 142 L 120 168 L 144 142 L 134 140 L 120 156 L 106 140 Z" fill="#fff" stroke="{C}" stroke-width="3"/>'
    if tipo == "botoes":   # cardigã aberto com botões
        return (f'<line x1="120" y1="146" x2="120" y2="240" stroke="{C}" stroke-width="4"/>'
                + "".join(f'<circle cx="130" cy="{y}" r="5" fill="#FFE2B8" stroke="{C}" stroke-width="2.5"/>' for y in (170, 196, 222)))
    return ""

def _pescoco(extras):
    """Acessórios sobre o tronco: fone no pescoço."""
    if "fone" not in extras: return ""
    return (f'<path d="M84 150 Q 120 186 156 150" fill="none" stroke="#F4F2FA" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="70" y="138" width="24" height="30" rx="9" fill="#F4F2FA" stroke="{C}" stroke-width="4"/>'
            f'<rect x="146" y="138" width="24" height="30" rx="9" fill="#F4F2FA" stroke="{C}" stroke-width="4"/>')

def _capa(extras, corpo_inteiro):
    if "capa" not in extras: return ""
    if corpo_inteiro:
        return (f'<path d="M66 146 Q 40 250 34 320 L 120 300 L 206 320 Q 200 250 174 146 Z" fill="#2A0F2E" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M70 150 Q 50 240 46 306 L 120 290 Z" fill="#7A1050" opacity=".9"/>')
    return (f'<path d="M40 150 Q 30 210 26 262 L 214 262 Q 210 210 200 150 Z" fill="#2A0F2E" stroke="{C}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M80 136 L 60 112 L 96 140 Z M160 136 L 180 112 L 144 140 Z" fill="#7A1050" stroke="{C}" stroke-width="4" stroke-linejoin="round"/>')

CHAPEUS = {
    "headset": (f'<g><path d="M60 70 Q 60 6 120 6 Q 180 6 180 70" fill="none" stroke="#1C1A26" stroke-width="12"/>'
                f'<rect x="44" y="58" width="28" height="44" rx="10" fill="#E8403A" stroke="{C}" stroke-width="4"/>'
                f'<rect x="168" y="58" width="28" height="44" rx="10" fill="#E8403A" stroke="{C}" stroke-width="4"/>'
                f'<path d="M58 98 Q 60 124 92 124" fill="none" stroke="#1C1A26" stroke-width="5"/><circle cx="94" cy="124" r="6" fill="#1C1A26"/></g>'),
    "coroa": f'<g><path d="M78 30 L 82 -8 L 102 14 L 120 -16 L 138 14 L 158 -8 L 162 30 Z" fill="#FFD21F" stroke="{C}" stroke-width="5" stroke-linejoin="round"/>'
             f'<circle cx="120" cy="12" r="7" fill="#E8403A" stroke="{C}" stroke-width="3"/></g>',
    "faixa": f'<rect x="58" y="44" width="124" height="14" fill="#fff" stroke="{C}" stroke-width="4"/><rect x="58" y="49" width="124" height="4" fill="#E8403A"/>',
    "bone": f'<path d="M58 54 Q 60 14 120 14 Q 180 14 182 54 Z" fill="#3D7BE0" stroke="{C}" stroke-width="5"/><path d="M150 50 L 212 56 Q 214 66 182 64 Z" fill="#2C5FB8" stroke="{C}" stroke-width="5"/>',
    "aureola": f'<ellipse cx="120" cy="-6" rx="46" ry="12" fill="none" stroke="#FFD21F" stroke-width="9"/>',
}

def boneco(quem, uid, expr="normal", chapeu=None, segura=None):
    """Corpo inteiro. segura: 'tablet' | 'celular' | None (objeto nas mãos)."""
    p = ELENCO[quem]
    cam, calca, pele = p["camisa"], p["calca"], p["pele"]
    ch = CHAPEUS.get(chapeu, "")
    colar = f'<path d="M92 142 Q 120 170 148 142" fill="none" stroke="#F4F0FF" stroke-width="6" stroke-dasharray="2 8" stroke-linecap="round"/>' if "colar" in p["extras"] else ""
    obj = ""
    if segura == "tablet":
        obj = (f'<g class="objeto"><rect x="70" y="190" width="100" height="70" rx="10" fill="#3B3F58" stroke="{C}" stroke-width="5"/>'
               f'<circle cx="120" cy="225" r="14" fill="#FFD21F" stroke="{C}" stroke-width="3"/>'
               f'<path d="M122 214 L 114 228 L 121 228 L 117 238 L 127 222 L 120 222 Z" fill="#E8403A"/></g>')
    elif segura == "celular":
        obj = (f'<g class="objeto"><rect x="98" y="186" width="44" height="76" rx="8" fill="#3B3F58" stroke="{C}" stroke-width="5"/>'
               f'<rect x="104" y="194" width="32" height="58" rx="4" fill="#7CC8FF"/></g>')
    cb = p.get("braco", cam)
    braco = lambda x, cls, so: (
        f'<g class="{cls}" data-svg-origin="{so}">'
        f'<rect x="{x}" y="146" width="44" height="104" rx="12" fill="{cb}" stroke="{C}" stroke-width="{SW}"/>'
        f'<rect x="{x}" y="222" width="44" height="28" rx="10" fill="{pele}" stroke="{C}" stroke-width="{SW}"/></g>')
    return (f'<svg viewBox="-20 -30 280 380" class="boneco b-{quem}" id="{uid}">'
            f'<ellipse cx="120" cy="336" rx="86" ry="11" fill="rgba(0,0,0,.18)"/>'
            f'<g class="corpo">{_capa(p["extras"], True)}'
            f'<g class="perna-e"><rect x="72" y="236" width="46" height="96" rx="10" fill="{calca}" stroke="{C}" stroke-width="{SW}"/>'
            f'<rect x="72" y="312" width="46" height="20" rx="8" fill="{_esc(calca,0.6)}" stroke="{C}" stroke-width="{SW}"/></g>'
            f'<g class="perna-d"><rect x="122" y="236" width="46" height="96" rx="10" fill="{calca}" stroke="{C}" stroke-width="{SW}"/>'
            f'<rect x="122" y="312" width="46" height="20" rx="8" fill="{_esc(calca,0.6)}" stroke="{C}" stroke-width="{SW}"/></g>'
            f'<rect x="62" y="140" width="116" height="104" rx="16" fill="{cam}" stroke="{C}" stroke-width="{SW}"/>'
            f'<rect x="150" y="146" width="24" height="94" rx="10" fill="{_esc(cam,0.85)}"/>'
            f'<rect x="62" y="140" width="116" height="104" rx="16" fill="none" stroke="{C}" stroke-width="{SW}"/>'
            f'{_estampa(p["estampa"])}{colar}{_pescoco(p["extras"])}'
            f'{braco(16, "braco-e", "40 152")}{braco(180, "braco-d", "200 152")}'
            f'{_cabeca(p, uid, expr, ch)}{obj}'
            f'</g></svg>')

def rosto(quem, uid, expr="normal", chapeu=None, segura=None):
    """Close: cabeça, ombros e braços (viewBox 10 -30 220 260). segura: 'tablet' | 'celular' | None.
    O tronco tem sombra lateral, estampa e braços dos lados, para o close não virar um retângulo vazio."""
    p = ELENCO[quem]
    ch = CHAPEUS.get(chapeu, "")
    cam, pele = p["camisa"], p["pele"]; cb = p.get("braco", cam)
    colar = (f'<path d="M92 150 Q 120 176 148 150" fill="none" stroke="#F4F0FF" stroke-width="6" stroke-dasharray="2 8" stroke-linecap="round"/>'
             if "colar" in p["extras"] else "")
    tronco = (f'<rect x="48" y="140" width="144" height="124" rx="22" fill="{cam}" stroke="{C}" stroke-width="{SW}"/>'
              f'<rect x="160" y="148" width="26" height="112" rx="10" fill="{_esc(cam, 0.85)}"/>'
              f'<path d="M96 142 L 120 162 L 144 142" fill="none" stroke="{_esc(cam, 0.7)}" stroke-width="5" stroke-linecap="round"/>'
              f'{_estampa(p["estampa"]) if p["estampa"] else ""}{colar}{_pescoco(p["extras"])}')
    if segura in ("tablet", "celular"):
        # braços dobrados para a frente, mãos segurando o aparelho embaixo
        bracos = (f'<g class="braco-e"><path d="M52 150 Q 18 190 62 238" fill="none" stroke="{C}" stroke-width="{SW+40}" stroke-linecap="round"/>'
                  f'<path d="M52 150 Q 18 190 62 238" fill="none" stroke="{cb}" stroke-width="40" stroke-linecap="round"/></g>'
                  f'<g class="braco-d"><path d="M188 150 Q 222 190 178 238" fill="none" stroke="{C}" stroke-width="{SW+40}" stroke-linecap="round"/>'
                  f'<path d="M188 150 Q 222 190 178 238" fill="none" stroke="{cb}" stroke-width="40" stroke-linecap="round"/></g>')
        if segura == "tablet":
            obj = (f'<g class="objeto"><rect x="58" y="206" width="124" height="64" rx="10" fill="#3B3F58" stroke="{C}" stroke-width="5"/>'
                   f'<rect x="66" y="212" width="108" height="52" rx="5" fill="#7CC8FF"/>'
                   f'<circle cx="120" cy="238" r="13" fill="#FFD21F" stroke="{C}" stroke-width="3"/>'
                   f'<path d="M122 228 L 114 241 L 121 241 L 117 250 L 127 235 L 120 235 Z" fill="#E8403A"/></g>')
        else:
            obj = (f'<g class="objeto"><rect x="98" y="200" width="44" height="70" rx="8" fill="#3B3F58" stroke="{C}" stroke-width="5"/>'
                   f'<rect x="104" y="207" width="32" height="54" rx="4" fill="#7CC8FF"/></g>')
        maos = (f'<rect x="50" y="222" width="30" height="28" rx="10" fill="{pele}" stroke="{C}" stroke-width="{SW}"/>'
                f'<rect x="160" y="222" width="30" height="28" rx="10" fill="{pele}" stroke="{C}" stroke-width="{SW}"/>')
        frente = obj + maos
    else:
        bracos = (f'<g class="braco-e"><rect x="12" y="146" width="40" height="120" rx="12" fill="{cb}" stroke="{C}" stroke-width="{SW}"/></g>'
                  f'<g class="braco-d"><rect x="188" y="146" width="40" height="120" rx="12" fill="{cb}" stroke="{C}" stroke-width="{SW}"/></g>')
        frente = ""
    return (f'<svg viewBox="10 -30 220 260" class="rosto r-{quem}" id="{uid}">'
            f'{_capa(p["extras"], False)}{bracos}{tronco}'
            f'{_cabeca(p, uid, expr, ch)}{frente}</svg>')
