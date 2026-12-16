"""Gera designs.json e as capas em designs/ (etapa "Design" do site).

Fontes:
- estilo Roblox "What if" e documentário de colagem: quadros dos nossos próprios vídeos;
- motions 3D: ficha.json e poster.jpg de cada item do atlas (renders feitos em código).

Rode da raiz do repositório: python3 ferramentas/gerar-designs.py
"""
import colorsys, glob, json, os, subprocess
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(RAIZ, "designs")
ATLAS = os.path.join(RAIZ, ".claude/skills/motion-3d-por-referencia/atlas")
os.makedirs(SAIDA, exist_ok=True)


def quadro(video, seg, nome):
    """Capa vertical a partir de um quadro de um render nosso (que não vai para o git)."""
    dest = os.path.join(SAIDA, nome)
    src = os.path.join(RAIZ, video)
    if os.path.exists(src):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(seg), "-i", src, "-frames:v", "1",
                        "-vf", "scale=360:-2", "-q:v", "4", dest], check=True)
    return "designs/" + nome


def paleta(img):
    """3 cores: fundo (mais comum), destaque (a mais saturada entre as comuns) e texto (claro ou escuro)."""
    q = img.convert("RGB").resize((96, 54)).quantize(8)
    pal = q.getpalette()
    cores = sorted(q.getcolors(), reverse=True)
    rgb = [tuple(pal[i * 3:i * 3 + 3]) for _, i in cores]
    sat = lambda c: max(c) - min(c)
    bg = rgb[0]
    dist = lambda c: sum(abs(a - b) for a, b in zip(c, bg))
    h, sv, v = colorsys.rgb_to_hsv(*[x / 255 for x in max(rgb[1:], key=lambda c: (sat(c) + 40) * dist(c))])
    # destaque vivo o bastante para ler na miniatura, mesmo em capa de tons pastéis
    ac = tuple(round(x * 255) for x in colorsys.hsv_to_rgb(h, max(sv, 0.65), min(max(v, 0.6), 0.9)))
    claro = sum(bg) / 3 > 140
    hexa = lambda c: "#%02x%02x%02x" % c
    return {"bg": hexa(bg), "ac": hexa(ac), "fg": "#14213d" if claro else "#ffffff"}



designs = [
    {
        "id": "roblox-e-se",
        "nome": "E se… (cartoon em blocos)",
        "grupo": "Shorts com personagens",
        "formato": "9:16",
        "duracao": "50–58 s",
        "capa": quadro("videos/roblox-e-se/batalha-mia/renders/batalha-mia.mp4", 1, "roblox-e-se.jpg"),
        "descricao": "Personagens de blocos em cartoon, close de rosto grande, legenda de 1 a 2 palavras colorida, 'DIA N' escrito à mão e REWIND no fim.",
        "bom_para": "Histórias curtas 'E se…' com escalada absurda, games, escola, família e qualquer tema que vire uma situação com personagem.",
        "paleta": {"bg": "#e83fb0", "ac": "#ffd60a", "fg": "#ffffff"},
        "miniatura": "raios",
        "palavras": "110–150",
        "estrutura": [
            "GANCHO (0–2 s): pergunta 'E se…?' com o protagonista e o objeto do tema já na tela",
            "CONFLITO (2–8 s): 2 ou 3 falas curtas em diálogo",
            "DIA 1 a DIA 4: uma ação absurda por dia, cada uma maior que a anterior, quase sempre com um número",
            "DIA 5: a reviravolta, o trecho mais longo (15–20 s)",
            "DESFECHO: a piada que fecha a história",
            "CTA: 'Comenta [UMA PALAVRA] se você também…'",
            "LOOP: última fala que leva ao começo (sem repetir a abertura) e REWIND até o primeiro quadro",
        ],
        "receita": "Narrador em 2ª pessoa ('você'), frases de 1 a 8 palavras, uma só voz que faz todos os personagens. Cada fala ganha um plano; marque a palavra da legenda que fica colorida. Castigos sempre de jogo, nada de violência real. Sem pedido de inscrição.",
        "direcao": "Cartoon de personagens em blocos. Use fundo 'cartoon' (close de rosto, expressão forte) na maioria das falas e fundo '3d' com tipo 'bloco' e câmera 'close' ou 'plano' nas ações grandes; tipo 'bloco' em todos os personagens, cores vivas, um personagem por fala. 'texto_tela' = 'DIA 1', 'DIA 2'… na primeira frase de cada dia. 'destaque' em toda frase (a palavra-chave). Expressão muda a cada fala (medo, bravo, surpreso). Nada de foto.",
    },
    {
        "id": "documentario-colagem",
        "nome": "Documentário de colagem",
        "grupo": "Explicativo",
        "formato": "9:16",
        "duracao": "2–3 min",
        "capa": quadro("videos/documentario-colagem/fatos-oceano/renders/fatos-oceano.mp4", 1, "documentario-colagem.jpg"),
        "descricao": "Palco escuro, recortes de imagens antigas em domínio público, ícones de traço e legenda amarela em pílula escura.",
        "bom_para": "A história de um objeto, invenção, lugar ou fato: o que é, de onde veio e por que importa.",
        "paleta": {"bg": "#191411", "ac": "#f8dc00", "fg": "#ffffff"},
        "miniatura": "colagem",
        "palavras": "450–600",
        "estrutura": [
            "GANCHO: 'Olha esse [objeto].' e um paradoxo que dá vontade de saber mais",
            "VINHETA: nome da série em 1 linha",
            "PONTE: por que isso importa hoje",
            "ORIGEM: de onde veio, com datas e lugares",
            "VIRADA: o momento que mudou tudo",
            "ESCALADA: como se espalhou e o que virou",
            "FECHAMENTO: volta ao objeto do gancho com um novo olhar, sem pedido de inscrição",
        ],
        "receita": "Frases curtas, uma ideia por frase, cerca de 200 palavras por minuto. Cada frase descreve entre colchetes a imagem de arquivo ou o ícone que aparece. Nada de dado que não possa ser conferido: marque [CONFERIR] ao lado.",
    },
    # Estilos estudados em Shorts feitos por IA (estilos/shorts-ia/estudo/analise.md). Capas: quadros do motor de cenas do site.
    {
        "id": "pov-epoca",
        "nome": "Você acorda em… (POV de época)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "60–80 s",
        "capa": "designs/pov-epoca.jpg",
        "descricao": "B-roll de época em tela cheia (pinturas e fotos antigas em domínio público) com câmera lenta, ficha de lugar e ano, legenda branca de 1 a 2 palavras. Você vive um dia inteiro em outra época.",
        "bom_para": "História, curiosidades de época, 'como era a vida em…', profissões antigas, cidades, guerras e epidemias contadas sem sangue.",
        "paleta": {"bg": "#1c1a17", "ac": "#e8b04a", "fg": "#ffffff"},
        "miniatura": "colagem",
        "palavras": "130–170",
        "estrutura": [
            "GANCHO (0–3 s): 'Você acorda em [lugar], [ano].' com a ficha de lugar e ano na tela",
            "MANHÃ: 2 a 3 frases do que você vê, cheira e come ao acordar",
            "TRABALHO: o seu ofício na época e quanto ganha, com um número",
            "PERIGO: a ameaça comum da época (doença, imposto, guarda, fome), dita sem sangue",
            "NOITE: como o dia termina, de onde vem a luz, onde você dorme",
            "VIRADA: o detalhe que ninguém imagina sobre a época",
            "FECHO: 'Você aguentaria um dia?' sobre a imagem do gancho; a última frase leva de volta ao começo sem repetir a abertura",
        ],
        "receita": "Narração em 2ª pessoa no presente ('você acorda', 'você sente'), frases de 6 a 12 palavras, um plano de 4 a 6 s por frase, do geral para o detalhe, do dia para a noite. Cada frase diz entre colchetes a imagem de época que aparece (lugar, pessoas, objeto). Datas e números verificáveis; marque [CONFERIR] quando não tiver certeza. Sem pedido de inscrição.",
        "direcao": "B-roll de época. Use fundo 'foto' em quase todas as frases, com buscas de pinturas e fotos antigas da época e do lugar ('medieval peasants painting', 'Paris 1890 street'); 'enquadra' 'retrato' quando a frase fala de uma pessoa; alterne 'movimento'. 'ficha_rotulo' e 'ficha_texto' com lugar e ano na 1ª frase e em toda data. 'texto_tela' só no gancho ou em 1 virada. 'destaque' na palavra-chave. Sem personagem, sem microfone.",
    },
    {
        "id": "entrevista-impossivel",
        "nome": "Entrevista impossível (microfone no passado)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "55–70 s",
        "capa": "designs/entrevista-impossivel.jpg",
        "descricao": "Um repórter de microfone entrevista gente de outra época, de outro planeta ou bichos. Um bloco de ~8 s por entrevistado: pergunta curta e resposta com piada. Microfone entrando pela lateral e nome do entrevistado no canto.",
        "bom_para": "Humor educativo: profissões de outras épocas, animais, objetos que falam, planetas, personagens de um tema contando a dor de cada um.",
        "paleta": {"bg": "#2b2118", "ac": "#ffcf33", "fg": "#ffffff"},
        "miniatura": "raios",
        "palavras": "120–150",
        "estrutura": [
            "GANCHO (0–2 s): a primeira pergunta já no primeiro quadro, sem apresentação",
            "7 a 8 ENTREVISTADOS: um por bloco de ~8 s; pergunta do repórter (até 8 palavras) e resposta em 2 tempos (queixa comum + detalhe da época que vira piada)",
            "ESCALADA: do ofício mais comum ao mais absurdo",
            "FECHO: a última resposta é a melhor piada; sem CTA, para o loop voltar à 1ª pergunta",
        ],
        "receita": "Duas vozes no texto: marque 'REPÓRTER:' e o papel do entrevistado ('FERREIRO:'). Perguntas curtas e simples ('Como vai o trabalho?'); respostas de 1 a 2 frases, secas, com o humor no fim. Fatos da época corretos; nada de violência real nem sangue; piadas que crianças possam ouvir.",
        "direcao": "Entrevista de rua. Toda frase tem 'microfone': true. Pergunta do repórter: fundo 'foto' 'paisagem' da rua ou lugar da época. Resposta: fundo 'foto' 'retrato' com a busca de uma pintura ou foto antiga de alguém desse ofício e época ('Tudor portrait man', 'medieval baker painting') e 'etiqueta' com o papel ('PADEIRO, 1540'). Para entrevistados que não existem em foto (bicho falante, alienígena, objeto), use fundo '3d' com 'camera' 'close' e o personagem do tipo certo. 'destaque' na palavra da piada.",
    },
    {
        "id": "vlog-criatura",
        "nome": "Vlog de criatura (selfie 3D)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "50–70 s",
        "capa": "designs/vlog-criatura.jpg",
        "descricao": "Uma criatura (monstro peludo, robô, alienígena, dinossauro, gato) apresenta o próprio canal segurando a câmera num bastão de selfie, em 3D low poly com lente olho de peixe. Faz uma tarefa banal com dicas de tutorial e termina em festa.",
        "bom_para": "Tutoriais com humor (receita, arrumação, treino, ciência caseira), um dia na vida de uma criatura, bastidores de um lugar estranho.",
        "paleta": {"bg": "#2f4a2a", "ac": "#ff5a36", "fg": "#ffffff"},
        "miniatura": "3d",
        "palavras": "100–140",
        "estrutura": [
            "BORDÃO (0–2 s): 'Bem-vindos de volta ao [nome do programa]!' com a criatura já em selfie",
            "MOTIVO: por que vai fazer a tarefa hoje (um motivo pessoal absurdo)",
            "3 PASSOS: cada passo com uma dica dita com seriedade ('Dica rápida: não queime.')",
            "PROVA: o resultado e um exagero ('a melhor da floresta')",
            "CHEGAM OS OUTROS: os amigos aparecem e vira festa",
            "FECHO: 'Obrigado por assistir!' com o grupo todo na selfie",
        ],
        "receita": "Primeira pessoa, a própria criatura fala, tom de vlogueiro animado. Frases de 4 a 10 palavras, um passo por bloco de ~8 s. Diga entre colchetes onde a criatura está e o que segura. Nada de comida ou ato perigoso de verdade; nada de marca.",
        "direcao": "Vlog em 3D. Use fundo '3d' em todas as frases, o MESMO personagem (tipo, cor, roupa fixos), 'camera' 'selfie' na maioria, 'plano' quando a tarefa precisa aparecer inteira e 'close' na reação. 'objeto' com o que ele usa no passo (pizza, panela, bolo…). 'grupo' 0 até os amigos chegarem; depois 2 a 4. Cenário coerente com a história. Expressão feliz, com surpreso ou medo nos imprevistos. 'texto_tela' 'PASSO 1', 'PASSO 2'… nos passos.",
    },
    {
        "id": "evolucao-linha-tempo",
        "nome": "A evolução de… (linha do tempo)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "45–65 s",
        "capa": "designs/evolucao-linha-tempo.jpg",
        "descricao": "Um objeto, lugar ou costume atravessando os anos: uma foto real por época em tela cheia, o ano grande no canto subindo a cada frase e uma mudança por era. Termina no hoje e numa virada.",
        "bom_para": "Tecnologia (telefone, carro, computador), cidades, moda, esportes, escola, comida, profissões: qualquer coisa que mudou ao longo dos anos.",
        "paleta": {"bg": "#101826", "ac": "#38c6f4", "fg": "#ffffff"},
        "miniatura": "colagem",
        "palavras": "100–140",
        "estrutura": [
            "GANCHO (0–3 s): 'Em [ano], [objeto] era assim.' com a foto mais antiga e o ano no canto",
            "5 a 7 ERAS: uma frase por época, sempre com o ano, a mudança e um detalhe curioso (preço, peso, tamanho, quem usava)",
            "HOJE: como é agora, com um contraste com o gancho",
            "VIRADA: o que voltou do passado ou o que vem a seguir",
            "FECHO: uma frase que leva de volta ao ano do gancho, sem repetir a abertura",
        ],
        "receita": "Narração em 3ª pessoa, no presente histórico, frases de 6 a 12 palavras. Toda era começa com o ano ('Em 1983, …'). Um número concreto por era quando houver (peso, preço, tamanho). Diga entre colchetes a foto real da época. Datas verificáveis; marque [CONFERIR] quando não tiver certeza. Sem pedido de inscrição.",
        "direcao": "Linha do tempo com b-roll. Use fundo 'foto' em todas as frases, com a busca do objeto NAQUELA época ('Bell telephone 1876', 'rotary dial telephone 1960'); 'enquadra' 'retrato' quando o objeto é pequeno. 'ficha_rotulo' com o nome do objeto em caixa alta e 'ficha_texto' com o ano em TODA frase que tem ano (o ano sobe ao longo do vídeo). 'movimento' 'aproxima' nos objetos e 'esquerda'/'direita' nas ruas. 'texto_tela' só na virada. 'destaque' no ano ou no número. Sem personagem.",
    },
    {
        "id": "explica-60s",
        "nome": "Explicado em 60 s (como funciona?)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "40–60 s",
        "capa": "designs/explica-60s.jpg",
        "descricao": "Um personagem faz a pergunta que todo mundo já teve; a narração responde em 3 passos numerados, com uma foto real em cada passo e o 'PASSO 1, 2, 3' grande na tela. Fecha com o 'aha' e um detalhe extra.",
        "bom_para": "Ciência do dia a dia, corpo humano, tecnologia, natureza, economia simples: 'por que o céu é azul', 'como o avião voa', 'como funciona o Pix'.",
        "paleta": {"bg": "#0f1f3a", "ac": "#ffd23f", "fg": "#ffffff"},
        "miniatura": "raios",
        "palavras": "100–140",
        "estrutura": [
            "PERGUNTA (0–3 s): a dúvida em uma frase, com o personagem curioso",
            "PASSO 1: o ingrediente básico, explicado com uma comparação do dia a dia",
            "PASSO 2: o que acontece com ele",
            "PASSO 3: por que o resultado é o que a gente vê",
            "AHA: a resposta em uma frase curta",
            "BÔNUS: um detalhe que surpreende e deixa uma nova pergunta no ar, que leva de volta ao começo",
        ],
        "receita": "Narração em 2ª pessoa ('sabe quando você…'), tom de amigo que explica, frases de 6 a 12 palavras, uma comparação concreta por passo (copo de água, bolinha, fila). Nada de jargão sem explicar. Ciência correta; marque [CONFERIR] quando não tiver certeza. Sem pedido de inscrição.",
        "direcao": "Explicador. 1ª frase e frase do AHA: fundo 'cartoon' (ou '3d' 'close') com o MESMO personagem humano curioso, expressão 'surpreso' na pergunta e 'feliz' no aha. Passos: fundo 'foto' com a coisa real em ação ('prism light spectrum', 'airplane wing'), 'texto_tela' 'PASSO 1', 'PASSO 2', 'PASSO 3' na 1ª frase de cada passo. 'ficha_rotulo'/'ficha_texto' para números ('VELOCIDADE', '900 KM/H'). 'destaque' na palavra que explica.",
    },
    {
        "id": "mito-ou-verdade",
        "nome": "Mito ou verdade? (quiz)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "45–60 s",
        "capa": "designs/mito-ou-verdade.jpg",
        "descricao": "Quiz rápido: uma afirmação famosa na tela, um segundo para o público pensar e a resposta em letras grandes ('MITO!' ou 'VERDADE!'), com a prova numa foto real. 3 a 4 rodadas, da mais fácil para a mais surpreendente.",
        "bom_para": "Crenças populares sobre corpo, animais, natureza, comida, história e tecnologia; ótimo para comentários ('eu sabia!').",
        "paleta": {"bg": "#24123a", "ac": "#ff4f7b", "fg": "#ffffff"},
        "miniatura": "raios",
        "palavras": "100–140",
        "estrutura": [
            "RODADA 1 (0–3 s): 'Mito ou verdade: [afirmação]?' já no primeiro quadro",
            "RESPOSTA 1: 'Mito!' ou 'Verdade!' + a prova em uma frase com um número",
            "RODADAS 2 e 3: a mesma forma, cada uma mais surpreendente",
            "RODADA FINAL: a que quase todo mundo erra",
            "FECHO: 'Quantas você acertou?' e uma frase que puxa a próxima rodada (que é a primeira)",
        ],
        "receita": "Frases curtas. A afirmação é dita como o povo diz ('raio não cai duas vezes no mesmo lugar'). A resposta começa sempre com 'Mito!' ou 'Verdade!' e traz uma prova verificável com número. Equilibre mitos e verdades. Marque [CONFERIR] quando não tiver certeza. Peça comentário com o placar ('Comenta quantas você acertou').",
        "direcao": "Quiz. Frase da afirmação: fundo 'cartoon' com o MESMO personagem humano, expressão 'surpreso', 'texto_tela' 'MITO OU VERDADE?'. Frase da resposta: fundo 'foto' com a prova real ('Empire State Building lightning', 'goldfish'), 'texto_tela' 'MITO!' ou 'VERDADE!' e 'destaque' no número. 'ficha_rotulo' 'RODADA' e 'ficha_texto' '1', '2', '3' nas afirmações. Expressão 'feliz' no fecho.",
    },
    {
        "id": "e-se-ciencia",
        "nome": "E se…? (ciência minuto a minuto)",
        "grupo": "Shorts estilo IA",
        "formato": "9:16",
        "duracao": "50–70 s",
        "capa": "designs/e-se-ciencia.jpg",
        "descricao": "Uma hipótese impossível ('E se a Lua sumisse?') contada como uma linha do tempo de consequências: '1 segundo depois', '1 dia depois', '1 milhão de anos depois', com fotos reais do espaço e da natureza, cenas 3D e o tempo grande no canto.",
        "bom_para": "Astronomia, planeta Terra, corpo humano, animais, física: 'e se a Terra parasse', 'e se você não dormisse', 'e se as abelhas sumissem'.",
        "paleta": {"bg": "#070b1f", "ac": "#7cf29a", "fg": "#ffffff"},
        "miniatura": "3d",
        "palavras": "110–150",
        "estrutura": [
            "HIPÓTESE (0–3 s): 'E se [coisa impossível] agora?' com a imagem da coisa",
            "SEGUNDOS DEPOIS: a primeira consequência que dá para ver",
            "DIAS DEPOIS: a consequência no dia a dia das pessoas",
            "ANOS DEPOIS: a consequência no planeta",
            "MUITO DEPOIS: a consequência que ninguém imagina",
            "FECHO: a frase que mostra por que isso importa hoje e deixa a hipótese no ar, levando de volta ao começo",
        ],
        "receita": "Narração em 2ª pessoa e no presente ('você olha para cima…'), frases de 6 a 12 palavras, cada bloco começa com o tempo ('Um dia depois, …'). Ciência de consenso, sem catástrofe sangrenta; diga 'os cientistas acham que' quando for previsão. Marque [CONFERIR] quando não tiver certeza. Sem pedido de inscrição.",
        "direcao": "Linha do tempo científica. Fundo 'foto' com imagens reais (NASA e fotos de natureza: 'full moon', 'Earth from space', 'ocean tide') na maioria das frases; fundo '3d' com cenário 'espaco', 'neve', 'praia' ou 'deserto' e um personagem humano com expressão 'surpreso' ou 'medo' quando a frase fala de você. 'ficha_rotulo' 'DEPOIS DE' e 'ficha_texto' com o tempo ('1 SEG', '1 DIA', '1 MI ANOS') em todo bloco. 'texto_tela' na hipótese. 'destaque' no tempo.",
    },
]

for pasta in sorted(glob.glob(os.path.join(ATLAS, "[0-9][0-9]-*"))):
    f = json.load(open(os.path.join(pasta, "ficha.json"), encoding="utf-8"))
    slug = os.path.basename(pasta)
    capa = os.path.join(SAIDA, slug + ".jpg")
    img = Image.open(os.path.join(pasta, "poster.jpg"))
    img.convert("RGB").resize((480, round(480 * img.height / img.width))).save(capa, quality=78)
    designs.append({
        "id": slug,
        "nome": f["nome"],
        "grupo": "Motion 3D",
        "formato": "16:9" if f["formato"].startswith("1920") else "1:1",
        "duracao": "30–60 s",
        "capa": "designs/" + slug + ".jpg",
        "descricao": f["descricao"],
        "bom_para": f["bom_para"],
        "paleta": paleta(img),
        "miniatura": "3d",
        "palavras": "90–160",
        "estrutura": [
            "GANCHO (0–3 s): a cena 3D já em movimento com a pergunta ou promessa do tema",
            "3 a 5 BLOCOS: cada bloco é uma cena do motion (" + f["tipo"].lower() + ") que revela uma parte do tema",
            "VIRADA: o detalhe que surpreende",
            "CTA: pergunta para comentar ligada ao tema",
            "LOOP: a última cena volta ao enquadramento da primeira",
        ],
        "receita": "Motion 3D em código no estilo '" + f["estilo"] + "'. Como o modelo funciona: " + f["mostrado_aqui"] + " Adapte essa lógica de cena ao tema: diga entre colchetes o que a câmera mostra em cada frase.",
        "direcao": "Motion 3D no estilo '" + f["estilo"] + "'. Use fundo '3d' em quase todas as frases, câmera 'orbita' ou 'plano', um personagem simples do tipo 'humano' com as mesmas cores em todas as cenas, cenário que combine com o tema; fundo 'foto' só para provar um fato real. 'texto_tela' nos capítulos.",
    })

# amostra em vídeo (ferramentas/amostra-design.html), quando existir
for d in designs:
    if os.path.exists(os.path.join(RAIZ, "designs", "amostras", d["id"] + ".mp4")): d["amostra"] = "designs/amostras/" + d["id"] + ".mp4"
with open(os.path.join(RAIZ, "designs.json"), "w", encoding="utf-8") as fp:
    json.dump(designs, fp, ensure_ascii=False, indent=1)
print(len(designs), "designs")
