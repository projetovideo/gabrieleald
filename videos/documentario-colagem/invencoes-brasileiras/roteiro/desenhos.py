# Desenhos de linha branca (técnica "desenho de linha" do estilo). Cada traço com pathLength=1,
# para a animação de desenho (stroke-dashoffset 1 -> 0). viewBox sempre 0 0 400 400 salvo indicação.

L = 'class="ln" pathLength="1"'

def relogio_pulso():
    # relógio de caixa quadrada com parafusos no aro, pulseira de couro em cima e embaixo
    paraf = "".join(
        f'<circle {L} cx="{x}" cy="{y}" r="5"/>'
        for x, y in [(150, 132), (200, 124), (250, 132), (276, 200), (250, 268), (200, 276), (150, 268), (124, 200)])
    marcas = "".join(
        f'<line {L} x1="{200 + 52*c}" y1="{200 + 52*s}" x2="{200 + 62*c}" y2="{200 + 62*s}"/>'
        for c, s in [(1, 0), (0, 1), (-1, 0), (0, -1), (.71, .71), (-.71, .71), (.71, -.71), (-.71, -.71)])
    return f'''<svg viewBox="0 0 400 400">
<path {L} d="M160 108 L166 10 L234 10 L240 108"/>
<path {L} d="M160 292 L166 390 L234 390 L240 292"/>
<line {L} x1="172" y1="40" x2="228" y2="40"/><line {L} x1="172" y1="360" x2="228" y2="360"/>
<rect {L} x="108" y="108" width="184" height="184" rx="34"/>
<rect {L} x="132" y="132" width="136" height="136" rx="18"/>
{paraf}{marcas}
<line {L} x1="200" y1="200" x2="200" y2="152"/><line {L} x1="200" y1="200" x2="236" y2="214"/>
<path {L} d="M292 186 L306 186 L306 214 L292 214"/>
</svg>'''

def relogio_bolso():
    return f'''<svg viewBox="0 0 400 400">
<circle {L} cx="200" cy="230" r="120"/><circle {L} cx="200" cy="230" r="100"/>
<path {L} d="M186 110 L186 92 L214 92 L214 110"/><circle {L} cx="200" cy="78" r="14"/>
<path {L} d="M200 64 C 160 20, 90 40, 60 10"/>
<line {L} x1="200" y1="230" x2="200" y2="160"/><line {L} x1="200" y1="230" x2="250" y2="250"/>
<line {L} x1="200" y1="140" x2="200" y2="152"/><line {L} x1="290" y1="230" x2="278" y2="230"/>
<line {L} x1="200" y1="320" x2="200" y2="308"/><line {L} x1="110" y1="230" x2="122" y2="230"/>
</svg>'''

def xis():
    return f'''<svg viewBox="0 0 400 400"><path {L} d="M70 70 L330 330"/><path {L} d="M330 70 L70 330"/></svg>'''

def circulo():
    return f'''<svg viewBox="0 0 400 400"><path {L} d="M200 40 C 330 36, 380 140, 360 230 C 340 330, 220 372, 130 350 C 40 326, 20 210, 60 130 C 90 70, 170 44, 240 52"/></svg>'''

def seta():
    return f'''<svg viewBox="0 0 400 400"><path {L} d="M40 340 C 120 320, 250 260, 330 110"/><path {L} d="M282 128 L332 104 L338 160"/></svg>'''

def catapulta():
    # torre (derrick) com peso, corda passando pela roldana e indo até o trilho; viewBox 0 0 600 400
    return f'''<svg viewBox="0 0 600 400">
<path {L} d="M60 380 L120 60 L180 380"/><line {L} x1="80" y1="280" x2="160" y2="280"/><line {L} x1="98" y1="180" x2="142" y2="180"/>
<line {L} x1="72" y1="320" x2="152" y2="230"/><line {L} x1="168" y1="320" x2="88" y2="230"/>
<circle {L} cx="120" cy="60" r="12"/>
<rect {L} x="100" y="200" width="40" height="50"/><line {L} x1="120" y1="72" x2="120" y2="200"/>
<path {L} d="M132 62 L190 380 L590 380"/>
<line {L} x1="20" y1="388" x2="590" y2="388"/>
</svg>'''

def aviao():
    # biplano simples visto de lado; viewBox 0 0 400 200
    return f'''<svg viewBox="0 0 400 200">
<line {L} x1="60" y1="70" x2="340" y2="70"/><line {L} x1="60" y1="130" x2="340" y2="130"/>
<line {L} x1="110" y1="70" x2="110" y2="130"/><line {L} x1="200" y1="70" x2="200" y2="130"/><line {L} x1="290" y1="70" x2="290" y2="130"/>
<path {L} d="M340 100 L390 100"/><rect {L} x="370" y="86" width="16" height="28"/>
<path {L} d="M60 100 L10 100"/><rect {L} x="8" y="80" width="10" height="40"/>
<line {L} x1="150" y1="130" x2="150" y2="160"/><line {L} x1="250" y1="130" x2="250" y2="160"/><line {L} x1="140" y1="160" x2="260" y2="160"/>
</svg>'''

def geladeira():
    return f'''<svg viewBox="0 0 400 400">
<rect {L} x="130" y="40" width="140" height="320" rx="14"/><line {L} x1="130" y1="150" x2="270" y2="150"/>
<line {L} x1="250" y1="80" x2="250" y2="120"/><line {L} x1="250" y1="180" x2="250" y2="250"/>
<line {L} x1="150" y1="360" x2="150" y2="378"/><line {L} x1="250" y1="360" x2="250" y2="378"/>
</svg>'''

def rastro():
    return f'''<svg viewBox="0 0 400 400"><line {L} x1="20" y1="140" x2="160" y2="140"/><line {L} x1="0" y1="200" x2="170" y2="200"/><line {L} x1="30" y1="260" x2="160" y2="260"/></svg>'''

def ondas():
    # duas torres com ondas de rádio entre elas; viewBox 0 0 700 400
    arcos = "".join(f'<path {L} d="M{150+r} {200-r*0.9} Q {150+r*1.5} 200, {150+r} {200+r*0.9}"/>' for r in (40, 80, 120))
    arcos += "".join(f'<path {L} d="M{550-r} {200-r*0.9} Q {550-r*1.5} 200, {550-r} {200+r*0.9}"/>' for r in (40, 80, 120))
    return f'''<svg viewBox="0 0 700 400">
<path {L} d="M110 380 L150 120 L190 380"/><line {L} x1="124" y1="300" x2="176" y2="300"/><circle {L} cx="150" cy="110" r="10"/>
<path {L} d="M510 380 L550 120 L590 380"/><line {L} x1="524" y1="300" x2="576" y2="300"/><circle {L} cx="550" cy="110" r="10"/>
{arcos}
</svg>'''

def fita():
    return f'''<svg viewBox="0 0 400 300">
<rect {L} x="30" y="40" width="340" height="220" rx="16"/><rect {L} x="80" y="80" width="240" height="90" rx="10"/>
<circle {L} cx="140" cy="125" r="28"/><circle {L} cx="260" cy="125" r="28"/>
<circle {L} cx="140" cy="125" r="10"/><circle {L} cx="260" cy="125" r="10"/>
<path {L} d="M100 260 L120 205 L280 205 L300 260"/>
</svg>'''

def fone():
    return f'''<svg viewBox="0 0 400 400">
<path {L} d="M80 250 C 70 120, 150 60, 200 60 C 250 60, 330 120, 320 250"/>
<rect {L} x="60" y="230" width="50" height="100" rx="20"/><rect {L} x="290" y="230" width="50" height="100" rx="20"/>
<path {L} d="M315 330 C 320 380, 240 390, 200 395"/>
</svg>'''

def frasco():
    return f'''<svg viewBox="0 0 400 400">
<path {L} d="M170 40 L230 40 L230 70 L220 70 L220 130 L280 330 C 290 370, 110 370, 120 330 L180 130 L180 70 L170 70 Z"/>
<path {L} d="M140 270 L260 270"/><line {L} x1="200" y1="292" x2="200" y2="340"/><line {L} x1="176" y1="316" x2="224" y2="316"/>
</svg>'''

def globo():
    return f'''<svg viewBox="0 0 400 400">
<circle {L} cx="200" cy="200" r="150"/><ellipse {L} cx="200" cy="200" rx="70" ry="150"/><line {L} x1="200" y1="50" x2="200" y2="350"/>
<line {L} x1="50" y1="200" x2="350" y2="200"/><path {L} d="M70 130 Q 200 160, 330 130"/><path {L} d="M70 270 Q 200 240, 330 270"/>
</svg>'''

def molecula():
    # esqueleto simplificado do captopril: anel de 5 (prolina) com COOH, C=O, cadeia com metil e SH; viewBox 0 0 600 400
    return f'''<svg viewBox="0 0 600 400">
<path {L} d="M260 230 L300 290 L270 350 L200 350 L180 280 Z"/>
<path {L} d="M180 280 L120 250"/><path {L} d="M120 250 L120 190"/><path {L} d="M132 250 L132 196"/>
<path {L} d="M260 230 L330 200"/><path {L} d="M330 200 L330 140"/><path {L} d="M342 202 L342 146"/>
<path {L} d="M330 200 L400 230"/><path {L} d="M400 230 L400 300"/><path {L} d="M400 230 L470 200"/><path {L} d="M470 200 L530 230"/>
</svg>'''

def pilula():
    return f'''<svg viewBox="0 0 400 200"><rect {L} x="40" y="50" width="320" height="100" rx="50"/><line {L} x1="200" y1="50" x2="200" y2="150"/></svg>'''

def cobra():
    return f'''<svg viewBox="0 0 400 400"><path {L} d="M40 330 C 120 380, 200 300, 160 240 C 120 180, 220 120, 290 170 C 330 200, 360 150, 340 110"/>
<path {L} d="M340 110 L360 80"/><path {L} d="M340 110 L370 104"/></svg>'''

def pulso():
    # braço com o relógio de caixa quadrada (para o fechamento); viewBox 0 0 600 400
    return f'''<svg viewBox="0 0 600 400">
<path {L} d="M0 150 C 160 140, 330 140, 420 150 C 470 156, 520 170, 560 200"/>
<path {L} d="M0 260 C 160 268, 330 262, 420 252 C 470 246, 520 234, 560 210"/>
<rect {L} x="250" y="120" width="160" height="160" rx="28"/><rect {L} x="272" y="142" width="116" height="116" rx="14"/>
<line {L} x1="330" y1="200" x2="330" y2="160"/><line {L} x1="330" y1="200" x2="360" y2="212"/>
<path {L} d="M250 150 L210 146 L210 254 L250 250"/><path {L} d="M410 150 L450 154 L450 246 L410 250"/>
</svg>'''

def walkman():
    # tocador de fita portátil visto de frente; viewBox 0 0 400 400
    return f'''<svg viewBox="0 0 400 400">
<rect {L} x="90" y="70" width="220" height="300" rx="18"/>
<rect {L} x="120" y="130" width="160" height="110" rx="8"/>
<circle {L} cx="165" cy="185" r="20"/><circle {L} cx="235" cy="185" r="20"/>
<rect {L} x="110" y="40" width="40" height="30"/><rect {L} x="160" y="40" width="40" height="30"/><rect {L} x="210" y="40" width="40" height="30"/>
<line {L} x1="130" y1="280" x2="270" y2="280"/><line {L} x1="130" y1="310" x2="230" y2="310"/>
<circle {L} cx="290" cy="345" r="8"/>
</svg>'''
