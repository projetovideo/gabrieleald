// Função da Vercel: o Claude dirige o vídeo frase por frase. No documentário de colagem: Para cada frase escolhe o visual
// (foto de arquivo buscada no Wikimedia Commons, desenho de linha branca, documento ou texto cinético)
// e os extras presos às palavras (ficha de ano, etiqueta datilografada, número, círculo, X).
// Nos outros designs (motor de cenas): fundo de b-roll, cartoon 2D ou cena 3D, personagem, microfone, fichas.
// O navegador monta quadro a quadro. Não desconta crédito: o crédito do vídeo é o do roteiro. Na Vercel, exige login.
const DESIGNS = require("../designs.json");
const { SUPABASE_URL, limpar, cabecalhos, tokenDe, erroClaude, viaApi, viaClaudeCode } = require("./_claude");

const SISTEMA = `Você é o diretor de arte de um "documentário de colagem" vertical (9:16): a história de um objeto ou fato
contada sobre um palco escuro de museu, com provas reais (fotos de arquivo, documentos) e desenhos de linha branca.
Cada mudança de imagem nasce numa palavra: a imagem mostra o substantivo que está sendo dito, na hora em que é dito.
Algo muda na tela a cada 1 a 1,5 segundo. Você recebe as frases da narração, na ordem, e devolve uma cena por frase.

Para cada frase:
1. "visual" (o que ocupa o centro):
   - "foto": foto de arquivo REAL, buscada no Wikimedia Commons. Use para pessoas reais, lugares, épocas, máquinas, eventos históricos.
     Em "busca" e "busca2" escreva termos em INGLÊS, curtos e concretos, como numa busca de acervo ("Alberto Santos-Dumont portrait",
     "Paris street 1900", "14-bis airplane 1906"). "busca2" é uma alternativa mais curta para o caso da primeira não achar nada, mas sobre o MESMO assunto (nunca troque por um assunto parecido: uma foto errada é pior que nenhuma). Comece pelo nome próprio ou pelo objeto; a foto só é aceita se o título dela tiver a maioria das palavras da busca.
     "moldura": "recorte" (OBJETO sem fundo, com contorno branco de adesivo: é o visual principal do estilo; use para o objeto-tema e para
     qualquer objeto concreto: relógio, ovo, lanterna, cafeteira, avião. Busca curta só com o nome do objeto em inglês, ex.: "wristwatch", "oil lantern").
     Com "recorte", preencha também "tracos" com o desenho de linha do mesmo objeto: ele entra se não houver recorte bom.
     "cartao" (foto antiga em preto e branco com borda branca, para pessoas em ação, lugares e eventos), "disco" (retrato de pessoa num disco bege)
     ou "faixa" (paisagem larga, de borda a borda, que se funde no fundo escuro).
   - "desenho": desenho de LINHA BRANCA que se desenha na tela. Use para o objeto-tema, objetos simples, ícones, conceitos.
     Em "tracos" escreva de 3 a 14 caminhos SVG (atributo d), num quadro de 400 por 400, só traço (sem preenchimento),
     com M, L, C, Q, A, Z. Desenho limpo e reconhecível, como um ícone de traço fino de museu, centralizado, ocupando uns 70% do quadro.
     Cada caminho é desenhado na ordem em que aparece.
   - "documento": papel creme com texto (patente, jornal, contrato, carta). Preencha "doc_titulo", "doc_linhas" (2 a 4 linhas curtas),
     "doc_destaque" (um trecho de uma das linhas, que recebe marca-texto amarelo) e "carimbo" (uma palavra em vermelho, ou vazio).
   - "texto": texto cinético grande no centro, no lugar da legenda, para as frases de virada, de efeito ou de pergunta.
     "texto_linha" é o começo da frase (branco) e "texto_destaque" são as 1 a 3 palavras finais (amarelo, serifa itálica).
   - "manter": continua o visual da frase anterior (o objeto fica enquanto entram etiquetas e fichas). Use para não trocar a imagem à toa.
   Varie: não faça 3 desenhos seguidos sem uma foto, um documento ou um texto. O gancho e o final mostram o mesmo objeto-tema como "foto" com moldura "recorte" (mesma busca nos dois, e "tracos" de reserva).
   Proporção boa num vídeo: metade fotos (recortes, cartões, discos, faixas), um quarto desenhos, o resto documento, texto e manter.
   "junto": true quando o visual novo deve entrar AO LADO do anterior em vez de substituí-lo (comparação: "um ovo branco … e um ovo de ouro";
   acúmulo: "ele e a esposa"). Use 1 a 3 vezes no vídeo; no resto, false.
   Quando uma frase usa "manter", o vídeo faz um close no mesmo visual: isso já é uma mudança, então "manter" é bom para 1 frase, raramente 2 seguidas.
2. "palavra": o número da palavra da frase (começa em 0) em que o visual entra. 0 na maioria das vezes.
3. "extras" (0 a 3 por frase, cada um na palavra que ele ilustra):
   - "ficha": canto superior esquerdo, "rotulo" pequeno (lugar ou contexto, ex.: "PARIS") e "texto" grande amarelo (ano ou número, ex.: "1904"). Use em toda data.
   - "etiqueta": etiqueta datilografada em caixa alta (até 24 caracteres) na palavra de um nome, termo ou apelido ("ALBERTO SANTOS-DUMONT", "MODELO SANTOS").
   - "numero": número grande que rola embaixo do visual; "texto" só com o número, "rotulo" com o que ele conta.
   - "circulo": círculo branco traçado à mão em volta do visual, para destacar.
   - "xis": um X vermelho riscando o visual, quando a frase nega algo ("não inventou").
Não invente fatos: use só o que está na frase. Nada de marcas registradas desenhadas.`;

const EXTRA = {
  type: "object",
  properties: {
    tipo: { type: "string", enum: ["ficha", "etiqueta", "numero", "circulo", "xis"] },
    texto: { type: "string" },
    rotulo: { type: "string" },
    palavra: { type: "integer" },
  },
  required: ["tipo", "texto", "rotulo", "palavra"],
  additionalProperties: false,
};
const CENA = {
  type: "object",
  properties: {
    visual: { type: "string", enum: ["foto", "desenho", "documento", "texto", "manter"] },
    palavra: { type: "integer" },
    busca: { type: "string" },
    busca2: { type: "string" },
    moldura: { type: "string", enum: ["recorte", "cartao", "disco", "faixa"] },
    junto: { type: "boolean" },
    tracos: { type: "array", items: { type: "string" } },
    doc_titulo: { type: "string" },
    doc_linhas: { type: "array", items: { type: "string" } },
    doc_destaque: { type: "string" },
    carimbo: { type: "string" },
    texto_linha: { type: "string" },
    texto_destaque: { type: "string" },
    extras: { type: "array", items: EXTRA },
  },
  required: ["visual", "palavra", "junto", "busca", "busca2", "moldura", "tracos", "doc_titulo", "doc_linhas", "doc_destaque", "carimbo", "texto_linha", "texto_destaque", "extras"],
  additionalProperties: false,
};
const FORMATO = { type: "object", properties: { cenas: { type: "array", items: CENA } }, required: ["cenas"], additionalProperties: false };
const VISUAIS = CENA.properties.visual.enum, MOLDURAS = CENA.properties.moldura.enum, EXTRAS = EXTRA.properties.tipo.enum;

// caminhos SVG: só os comandos de desenho e números
function limpaTracos(a) {
  return (Array.isArray(a) ? a : []).map((d) => String(d || "").replace(/[^MLHVCSQTAZmlhvcsqtaz0-9.,\-\s]/g, "").trim().slice(0, 1200)).filter((d) => /^[Mm]/.test(d)).slice(0, 16);
}
function montar(out, frases) {
  const cenas = Array.isArray(out && out.cenas) ? out.cenas : [];
  if (!cenas.length) return null;
  return frases.map((f, i) => {
    const c = cenas[i] || {}, nPal = f.texto.split(/\s+/).length;
    let visual = VISUAIS.includes(c.visual) ? c.visual : "manter";
    const tracos = limpaTracos(c.tracos);
    if (visual === "desenho" && !tracos.length) visual = "manter";
    const junto = c.junto === true && i > 0 && visual !== "texto" && visual !== "manter";
    if (visual === "foto" && !limpar(c.busca, 80)) visual = "manter";
    if (i === 0 && visual === "manter") visual = "texto";
    return {
      visual, junto, palavra: Math.max(0, Math.min(nPal - 1, Number(c.palavra) | 0)),
      busca: limpar(c.busca, 80), busca2: limpar(c.busca2, 80), moldura: MOLDURAS.includes(c.moldura) ? c.moldura : "cartao", tracos,
      doc_titulo: limpar(c.doc_titulo, 40), doc_linhas: (Array.isArray(c.doc_linhas) ? c.doc_linhas : []).map((l) => limpar(l, 44)).filter(Boolean).slice(0, 4),
      doc_destaque: limpar(c.doc_destaque, 44), carimbo: limpar(c.carimbo, 14).toUpperCase(),
      texto_linha: limpar(c.texto_linha, 60) || (visual === "texto" ? f.texto : ""), texto_destaque: limpar(c.texto_destaque, 30),
      extras: (Array.isArray(c.extras) ? c.extras : []).filter((e) => e && EXTRAS.includes(e.tipo)).slice(0, 3).map((e) => ({
        tipo: e.tipo, texto: limpar(e.texto, 26), rotulo: limpar(e.rotulo, 26).toUpperCase(), palavra: Math.max(0, Math.min(nPal - 1, Number(e.palavra) | 0)),
      })),
    };
  });
}


/* ---------- motor de cenas (todos os outros designs): b-roll, personagem 2D e cena 3D ---------- */
const CENARIOS = ["floresta", "cidade", "casa", "cozinha", "praia", "espaco", "neve", "deserto", "castelo", "escola", "palco"];
const TIPOS = ["humano", "bloco", "peludo", "robo", "alien", "dino", "gato"];
const CHAPEUS = ["nenhum", "bone", "coroa", "capacete", "cartola", "lenco", "chef"];
const EXPRESSOES = ["neutro", "feliz", "medo", "bravo", "surpreso", "triste"];
const ACOES = ["falar", "acenar", "apontar", "comer", "correr", "pular", "cozinhar"];
const OBJETOS = ["nenhum", "pizza", "panela", "celular", "livro", "moeda", "bola", "bolo", "espada", "presente"];
const CAMERAS = ["selfie", "close", "plano", "orbita"];
const MOVIMENTOS = ["aproxima", "afasta", "esquerda", "direita"];

const SISTEMA_CENAS = `Você é o diretor de um Short vertical feito em código no navegador. Você recebe as frases da narração, na ordem,
e devolve uma cena por frase. Cada cena tem um FUNDO e, se fizer sentido, um PERSONAGEM e sobreposições.

FUNDO ("fundo"):
- "foto": b-roll real de arquivo em domínio público (Wikimedia Commons), em tela cheia com movimento lento de câmera.
  Use para lugares, épocas, multidões, pinturas de época, objetos reais, natureza. Em "busca" e "busca2" escreva termos
  em INGLÊS, curtos e concretos, como numa busca de acervo ("medieval market painting", "Victorian London street 1890",
  "Tudor portrait woman"). "busca2" é uma busca mais curta sobre o MESMO assunto. "enquadra": "paisagem" (lugar) ou
  "retrato" (uma pessoa de frente: a foto é cortada no rosto). "movimento": "aproxima", "afasta", "esquerda" ou "direita".
- "3d": cena 3D low poly em código, no "cenario" escolhido, com o personagem 3D e a "camera":
  "selfie" (o personagem segura a câmera num bastão, lente olho de peixe, balança: estilo vlog), "close" (rosto grande),
  "plano" (corpo inteiro no cenário) ou "orbita" (a câmera gira em volta).
- "cartoon": fundo chapado colorido do "cenario", com raios, e o personagem 2D desenhado em cartoon em close.
O PERSONAGEM ("personagem": true/false) usa "tipo", "cor" (pele ou pelo, em hex), "roupa" (hex), "chapeu", "expressao",
"acao" e "objeto" (o que segura). Em fundo "foto", o personagem não aparece (use a foto de um retrato para mostrar gente).
"grupo" (0 a 4): quantos colegas parecidos aparecem atrás do personagem (3D), para festa, multidão, plateia.
SOBREPOSIÇÕES (strings vazias quando não usar):
- "microfone": true quando a frase é uma pergunta de entrevista ou a resposta de um entrevistado (o microfone entra pela lateral).
- "etiqueta": nome ou papel de quem aparece ("FERREIRO, 1530"), em caixa alta, até 26 caracteres, no canto de baixo.
- "ficha_rotulo" e "ficha_texto": lugar pequeno e ano ou número grande no canto de cima ("LONDRES" / "1888"). Use em toda data.
- "texto_tela": título grande no centro, 1 a 3 palavras ("DIA 3", "PASSO 2", "1347"), só nas viradas e capítulos.
- "destaque": o número da palavra da frase (começa em 0) que aparece colorida na legenda; -1 para nenhuma.
- "palavra": o número da palavra em que a cena entra (0 na maioria).
Regra de ouro: a imagem mostra o que está sendo dito, na hora em que é dito. Não troque de personagem sem motivo:
mantenha "tipo", "cor" e "roupa" do mesmo personagem iguais em todas as cenas. Nada de marcas, logos, pessoas reais
desenhadas como personagem, violência real ou sangue. Siga a DIREÇÃO DO DESIGN abaixo.`;

const CENA_V3 = {
  type: "object",
  properties: {
    fundo: { type: "string", enum: ["foto", "3d", "cartoon"] },
    palavra: { type: "integer" },
    busca: { type: "string" },
    busca2: { type: "string" },
    enquadra: { type: "string", enum: ["paisagem", "retrato"] },
    movimento: { type: "string", enum: MOVIMENTOS },
    cenario: { type: "string", enum: CENARIOS },
    camera: { type: "string", enum: CAMERAS },
    personagem: { type: "boolean" },
    tipo: { type: "string", enum: TIPOS },
    cor: { type: "string" },
    roupa: { type: "string" },
    chapeu: { type: "string", enum: CHAPEUS },
    expressao: { type: "string", enum: EXPRESSOES },
    acao: { type: "string", enum: ACOES },
    objeto: { type: "string", enum: OBJETOS },
    grupo: { type: "integer" },
    microfone: { type: "boolean" },
    etiqueta: { type: "string" },
    ficha_rotulo: { type: "string" },
    ficha_texto: { type: "string" },
    texto_tela: { type: "string" },
    destaque: { type: "integer" },
  },
  required: ["fundo", "palavra", "busca", "busca2", "enquadra", "movimento", "cenario", "camera", "personagem", "tipo", "cor", "roupa", "chapeu", "expressao", "acao", "objeto", "grupo", "microfone", "etiqueta", "ficha_rotulo", "ficha_texto", "texto_tela", "destaque"],
  additionalProperties: false,
};
const FORMATO_V3 = { type: "object", properties: { cenas: { type: "array", items: CENA_V3 } }, required: ["cenas"], additionalProperties: false };
const um = (v, lista, pad) => (lista.includes(v) ? v : pad);
const hex = (v, pad) => (/^#[0-9a-fA-F]{6}$/.test(String(v || "")) ? String(v) : pad);

function montarCenas(out, frases) {
  const cenas = Array.isArray(out && out.cenas) ? out.cenas : [];
  if (!cenas.length) return null;
  let ant = null;
  return frases.map((f, i) => {
    const c = cenas[i] || ant || {}, nPal = f.texto.split(/\s+/).length;
    let fundo = um(c.fundo, ["foto", "3d", "cartoon"], "cartoon");
    if (fundo === "foto" && !limpar(c.busca, 80)) fundo = "cartoon";
    const r = {
      fundo, palavra: Math.max(0, Math.min(nPal - 1, Number(c.palavra) | 0)),
      busca: limpar(c.busca, 80), busca2: limpar(c.busca2, 80), enquadra: um(c.enquadra, ["paisagem", "retrato"], "paisagem"),
      movimento: um(c.movimento, MOVIMENTOS, MOVIMENTOS[i % 4]), cenario: um(c.cenario, CENARIOS, "cidade"), camera: um(c.camera, CAMERAS, "close"),
      personagem: fundo !== "foto" && c.personagem !== false, tipo: um(c.tipo, TIPOS, "humano"), cor: hex(c.cor, "#f2c9a0"), roupa: hex(c.roupa, "#3a6fd8"),
      chapeu: um(c.chapeu, CHAPEUS, "nenhum"), expressao: um(c.expressao, EXPRESSOES, "neutro"), acao: um(c.acao, ACOES, "falar"), objeto: um(c.objeto, OBJETOS, "nenhum"),
      grupo: Math.max(0, Math.min(4, Number(c.grupo) | 0)), microfone: c.microfone === true,
      etiqueta: limpar(c.etiqueta, 26).toUpperCase(), ficha_rotulo: limpar(c.ficha_rotulo, 20).toUpperCase(), ficha_texto: limpar(c.ficha_texto, 12),
      texto_tela: limpar(c.texto_tela, 24).toUpperCase(), destaque: Math.max(-1, Math.min(nPal - 1, Number.isInteger(c.destaque) ? c.destaque : -1)),
    };
    ant = c;
    return r;
  });
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ erro: "Use o método POST." });
  }
  const token = tokenDe(req);
  if (!token) return res.status(401).json({ erro: "Entre na sua conta para gerar o vídeo." });

  const body = typeof req.body === "string" ? JSON.parse(req.body || "{}") : req.body || {};
  const d = DESIGNS.find((x) => x.id === body.design);
  const frases = (Array.isArray(body.frases) ? body.frases : []).slice(0, 40).map((f) => ({ texto: limpar(f && f.texto, 300), tela: limpar(f && f.tela, 300) })).filter((f) => f.texto);
  if (!d) return res.status(400).json({ erro: "Escolha um design na etapa 2." });
  if (!frases.length) return res.status(400).json({ erro: "Falta a narração: volte à etapa Áudio." });

  const motorCenas = d.id !== "documentario-colagem";
  const sistema = motorCenas ? SISTEMA_CENAS + "\n\nDIREÇÃO DO DESIGN \"" + d.nome + "\": " + (d.direcao || d.descricao) : SISTEMA;
  const formato = motorCenas ? FORMATO_V3 : FORMATO;
  const pedido = [
    `Tema: ${limpar(body.tema, 200)}`,
    `Título: ${limpar(body.titulo, 120)}`,
    `Formato da tela: ${body.formato === "16:9" ? "16:9 horizontal (vídeo longo do YouTube): enquadre personagens e textos no centro largo, legendas embaixo" : body.formato === "1:1" ? "1:1 quadrado" : "9:16 vertical"}.`,
    ...(body.parte ? [`Este é o trecho ${limpar(body.parte, 20)} de um vídeo maior: mantenha o mesmo estilo e varie os fundos em relação ao começo.`] : []),
    "",
    `Frases da narração (${frases.length} cenas). Cada palavra vem numerada [n] para você indicar onde cada coisa entra. Entre chaves, o que o roteiro sugeriu para a tela:`,
    ...frases.map((f, i) => `${i}. ${f.texto.split(/\s+/).map((p, k) => `[${k}]${p}`).join(" ")}${f.tela ? `  {${f.tela}}` : ""}`),
    "",
    `Devolva exatamente ${frases.length} cenas, na mesma ordem.`,
  ].join("\n");

  try {
    let out;
    if (process.env.ROTEIRO_VIA === "claude-code") {
      out = await viaClaudeCode(sistema, formato, pedido);
    } else {
      if (!process.env.ANTHROPIC_API_KEY) return res.status(503).json({ erro: "O servidor ainda não está configurado: falta a chave do Claude (ANTHROPIC_API_KEY) na Vercel." });
      const u = await fetch(SUPABASE_URL + "/auth/v1/user", { headers: cabecalhos(token) });
      if (!u.ok) return res.status(401).json({ erro: "Sua sessão expirou. Entre de novo." });
      let r;
      try { r = await viaApi(sistema, formato, pedido, 32000); }
      catch (e) { const [st, txt] = erroClaude(e); return res.status(st).json({ erro: txt }); }
      if (r.recusa) return res.status(422).json({ erro: "O Claude não quis montar este vídeo. Tente com outro roteiro." });
      if (r.cortado) return res.status(502).json({ erro: "O plano do vídeo ficou longo demais. Encurte o roteiro e tente de novo." });
      out = r.dados;
    }
    const cenas = motorCenas ? montarCenas(out, frases) : montar(out, frases);
    if (!cenas) return res.status(502).json({ erro: "O Claude não devolveu as cenas. Tente de novo." });
    return res.status(200).json({ cenas, versao: motorCenas ? 3 : 2 });
  } catch (e) {
    return res.status(502).json({ erro: e.message || "Não foi possível concluir agora. Tente de novo." });
  }
};
