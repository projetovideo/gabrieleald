// Função da Vercel: o Claude escreve roteiro, títulos e texto da miniatura no design escolhido,
// para um usuário logado, e desconta 1 crédito só se der certo.
// Variável de ambiente na Vercel (nunca no código):
//   ANTHROPIC_API_KEY  chave criada no Claude Console
// Os dados abaixo do Supabase são públicos por desenho (a segurança vem do login e do RLS).

const Anthropic = require("@anthropic-ai/sdk");
const DESIGNS = require("../designs.json");
const { viaClaudeCode } = require("./_claude");

const MODEL = "claude-opus-5-5";
const SUPABASE_URL = process.env.SUPABASE_URL || "https://heajmqffdwvhmjgptadq.supabase.co";
const SUPABASE_KEY = process.env.SUPABASE_KEY || "sb_publishable_CE9f6P9aAHkh6cUMQS57Dw_C8V3nCG7";

// O que aprendemos fazendo os vídeos do canal: vale para qualquer design.
const SISTEMA = `Você é roteirista de vídeos virais para YouTube, Shorts, Reels e TikTok, em português do Brasil.
Escreve para ser narrado em voz alta e montado em cenas, no design visual que o criador escolheu.

Regras que fazem a pessoa assistir até o fim (medidas nos nossos vídeos):
1. A primeira frase já mostra o protagonista (pessoa, personagem ou objeto) e o conflito ou a promessa. Nada de "Olá, pessoal" nem apresentação.
2. Abra uma pergunta no começo e só responda no fim. Cada bloco aumenta a aposta.
3. Nenhum personagem ou assunto novo depois da metade: a segunda metade paga o que a primeira prometeu. Foi aí que o público largou o nosso vídeo.
4. Uma virada perto do fim que muda o sentido do que veio antes.
5. Peça um comentário ligado ao tema, com uma palavra só ("Comenta PIZZA se…"). Nunca peça inscrição no meio do vídeo.
6. Loop: o Short recomeça sozinho, então a última frase NUNCA repete a primeira. Ela termina de um jeito que a primeira frase pareça a continuação (uma frase que fica no ar, um "e então…" ou uma pergunta que a abertura responde). Ex.: fim "E amanhã, quando o sino tocar…" → começo "Você acorda em Londres, 1890." No vídeo longo horizontal não há loop: feche retomando algo plantado no começo.
7. Frases curtas, uma ideia por frase, palavras do dia a dia.
8. Não invente números, datas, nomes nem citações. Se um dado for necessário e você não tiver certeza, escreva [CONFERIR] ao lado.
9. Conteúdo seguro para todas as idades.

Formato do roteiro:
- Cada parte começa numa linha própria com "## NOME DA PARTE (tempo aproximado)".
- Embaixo, uma frase de narração por linha, exatamente como será falada.
- Depois de cada frase, entre colchetes, o que aparece na tela naquele momento, no estilo do design.

Títulos: até 60 caracteres, com curiosidade e a palavra principal do tema no começo, sem caixa alta inteira e sem prometer o que o vídeo não entrega.
Miniatura: 2 a 5 palavras que completam o título sem repeti-lo, e uma dessas palavras para destacar em cor.`;

const FORMATO = {
  type: "object",
  properties: {
    roteiro: { type: "string" },
    titulos: { type: "array", items: { type: "string" } },
    miniatura: {
      type: "object",
      properties: { texto: { type: "string" }, destaque: { type: "string" } },
      required: ["texto", "destaque"],
      additionalProperties: false,
    },
  },
  required: ["roteiro", "titulos", "miniatura"],
  additionalProperties: false,
};

function limpar(v, max) {
  return String(v || "").replace(/\s+/g, " ").trim().slice(0, max);
}

function cabecalhos(token) {
  return { apikey: SUPABASE_KEY, authorization: "Bearer " + token, "content-type": "application/json" };
}

// duracao: "curto" (Short vertical), "longo" (YouTube horizontal, 8–10 min) ou "completo" (a duração e o formato do design)
function pedido(tema, nicho, d, dados, duracao) {
  const linhas = [
    `Tema: ${tema}`,
    `Nicho: ${nicho || "geral"}`,
  ];
  if (dados.fonte === "dados reais") linhas.push(`Dados do radar: procura ${dados.procura}/100, oferta de vídeos novos ${dados.oferta}/100 (quanto menor, menos concorrência).`);
  if (dados.fonte === "em alta") linhas.push("O tema está em alta no Google Trends agora: trate como assunto do momento.");
  const formato = duracao === "curto" ? "9:16" : duracao === "longo" ? "16:9" : d.formato;
  linhas.push(
    "",
    duracao === "curto"
      ? `Design escolhido: ${d.nome} (${d.grupo}). VÍDEO CURTO VERTICAL (9:16) para Shorts, Reels e TikTok: de 35 a 60 segundos, entre 90 e 150 palavras de narração no total (vale mais do que a duração do design). Mantenha as partes, com 1 ou 2 frases curtas em cada; pule a VINHETA se não couber.`
      : duracao === "longo"
      ? `Design escolhido: ${d.nome} (${d.grupo}). VÍDEO LONGO HORIZONTAL (16:9) para o YouTube: de 8 a 10 minutos, entre 1.100 e 1.400 palavras de narração no total (vale mais do que a duração do design). Use as partes do design como esqueleto, mas organize o miolo como uma ESCADA de 6 a 9 degraus numerados (níveis, dias, etapas ou casos), cada um maior que o anterior, com uma mini-pergunta aberta no fim de cada degrau que é respondida no começo do seguinte. A cada 60 a 90 segundos, uma virada ou revelação. Retome no fim algo plantado no começo. Os ## podem se repetir por degrau (ex.: "## DEGRAU 3 (2:40)").`
      : `Design escolhido: ${d.nome} (${d.grupo}), formato ${d.formato}, duração ${d.duracao}, cerca de ${d.palavras} palavras de narração.`,
    `Visual do design: ${d.descricao}`,
    `Receita do design: ${d.receita}`,
    "Estrutura do design (use estas partes como os ## do roteiro):",
    ...d.estrutura.map((p) => "- " + p),
    "",
    formato === "9:16"
      ? "Títulos para Short: até 50 caracteres, uma situação ou pergunta que dá vontade de ver o fim, pode terminar com 1 emoji; sem hashtags no título. Miniatura (capa vertical 9:16, vista pequena no celular): 2 a 4 palavras grandes, uma delas para destacar."
      : "Títulos para vídeo horizontal do YouTube: de 45 a 70 caracteres, com a palavra que as pessoas buscam no começo, um número ou escala quando fizer sentido (ex.: \"do nível 1 ao 100\", \"em 7 dias\") e uma promessa clara; sem emoji. Miniatura (16:9, 1280×720, vista ao lado do título): 2 a 4 palavras que completam o título sem repeti-lo, uma delas para destacar.",
    "",
    "Escreva o roteiro deste tema neste design, 5 opções de título e o texto da miniatura.",
  );
  return linhas.join("\n");
}

function erroClaude(e) {
  const s = e && e.status;
  if (s === 401 || s === 403) return [503, "A chave do Claude na Vercel não foi aceita. Confira a ANTHROPIC_API_KEY e faça o Redeploy."];
  if (s === 400 && /credit|billing/i.test(String(e.message))) return [503, "A conta do Claude Console está sem saldo."];
  if (s === 429) return [503, "Muitos pedidos ao Claude agora. Tente em um minuto."];
  if (s === 529 || s >= 500) return [503, "O Claude está ocupado agora. Tente de novo em instantes."];
  return [502, "Não foi possível falar com o Claude agora. Tente de novo."];
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ erro: "Use o método POST." });
  }

  const auth = String(req.headers.authorization || "");
  const token = auth.startsWith("Bearer ") ? auth.slice(7).trim() : "";
  if (!token) return res.status(401).json({ erro: "Entre na sua conta para gerar roteiros." });

  const body = typeof req.body === "string" ? safeParse(req.body) : req.body || {};
  const tema = limpar(body.tema, 200);
  const nicho = limpar(body.nicho, 80);
  const d = DESIGNS.find((x) => x.id === body.design);
  const bruto = body.dados || {};
  const duracao = ["curto", "longo", "completo"].includes(body.duracao) ? body.duracao : "curto";
  const dados = { fonte: limpar(bruto.fonte, 20), procura: Number(bruto.procura) | 0, oferta: Number(bruto.oferta) | 0 };
  if (!tema) return res.status(400).json({ erro: "Informe o tema." });
  if (!d) return res.status(400).json({ erro: "Escolha um design na etapa 2." });

  // Modo de teste (só no computador): devolve um exemplo sem chamar o Claude e sem gastar crédito.
  if (process.env.ROTEIRO_TESTE === "1") return res.status(200).json(exemplo(tema, d));

  // Só no computador: usa o Claude Code instalado e logado com a sua assinatura, sem chave da API e sem gastar crédito do site.
  if (process.env.ROTEIRO_VIA === "claude-code") {
    try {
      const r = montar(await viaClaudeCode(SISTEMA, FORMATO, pedido(tema, nicho, d, dados, duracao)));
      if (!r) return res.status(502).json({ erro: "O Claude Code não devolveu o roteiro. Tente de novo." });
      return res.status(200).json(Object.assign(r, { design: d.id, creditos: null }));
    } catch (e) {
      return res.status(502).json({ erro: e.message });
    }
  }

  if (!process.env.ANTHROPIC_API_KEY) {
    return res.status(503).json({ erro: "O servidor ainda não está configurado: falta a chave do Claude (ANTHROPIC_API_KEY) na Vercel." });
  }

  try {
    // 1. Quem é o usuário? (o Supabase valida o token)
    const u = await fetch(SUPABASE_URL + "/auth/v1/user", { headers: cabecalhos(token) });
    if (!u.ok) return res.status(401).json({ erro: "Sua sessão expirou. Entre de novo." });

    // 2. Tem crédito?
    const p = await fetch(SUPABASE_URL + "/rest/v1/profiles?select=creditos", { headers: cabecalhos(token) });
    const perfis = p.ok ? await p.json() : [];
    if (!Array.isArray(perfis) || perfis.length === 0) {
      return res.status(500).json({ erro: "Não encontrei o seu perfil. Avise o administrador." });
    }
    if (!(perfis[0].creditos > 0)) {
      return res.status(402).json({ erro: "Seus créditos acabaram." });
    }

    // 3. Gera roteiro, títulos e miniatura
    let msg;
    try {
      const client = new Anthropic();
      msg = await client.beta.messages.stream({
        model: MODEL,
        max_tokens: duracao === "longo" ? 32000 : 16000,
        betas: ["server-side-fallback-2026-07-01"],
        fallbacks: "default",
        output_config: { effort: "medium", format: { type: "json_schema", schema: FORMATO } },
        system: SISTEMA,
        messages: [{ role: "user", content: pedido(tema, nicho, d, dados, duracao) }],
      }).finalMessage();
    } catch (e) {
      const [st, txt] = erroClaude(e);
      return res.status(st).json({ erro: txt });
    }
    if (msg.stop_reason === "refusal") {
      return res.status(422).json({ erro: "O Claude não quis escrever sobre este tema. Escolha outro tema ou reescreva o texto à mão. Nenhum crédito foi usado." });
    }
    if (msg.stop_reason === "max_tokens") {
      return res.status(502).json({ erro: "O roteiro ficou longo demais e foi cortado. Tente de novo. Nenhum crédito foi usado." });
    }
    const r = montar(safeParse(msg.content.filter((b) => b.type === "text").map((b) => b.text).join("")));
    if (!r) return res.status(502).json({ erro: "O Claude não devolveu o roteiro. Tente de novo. Nenhum crédito foi usado." });

    // 4. Só cobra o crédito depois que o roteiro foi gerado com sucesso
    let creditos = null;
    const c = await fetch(SUPABASE_URL + "/rest/v1/rpc/consumir_credito", {
      method: "POST",
      headers: cabecalhos(token),
      body: "{}",
    });
    if (c.ok) creditos = await c.json();

    return res.status(200).json(Object.assign(r, { design: d.id, creditos }));
  } catch (e) {
    return res.status(502).json({ erro: "Não foi possível concluir agora. Tente de novo." });
  }
};

// Confere e limpa o que o Claude devolveu: roteiro, até 5 títulos e o texto da miniatura.
function montar(out) {
  const roteiro = String((out && out.roteiro) || "").trim();
  if (!roteiro) return null;
  const titulos = (Array.isArray(out.titulos) ? out.titulos : []).map((t) => limpar(t, 100)).filter(Boolean).slice(0, 5);
  const mini = out.miniatura || {};
  return { roteiro, titulos, miniatura: { texto: limpar(mini.texto, 40), destaque: limpar(mini.destaque, 20) } };
}

function exemplo(tema, d) {
  const partes = d.estrutura.map((p) => {
    const i = p.indexOf(":");
    const nome = i > 0 ? p.slice(0, i) : p;
    return `## ${nome}\n[MODO DE TESTE] Narração de exemplo sobre ${tema}.\n[cena: ${i > 0 ? p.slice(i + 1).trim() : "cena do design"}]`;
  });
  return {
    roteiro: partes.join("\n\n"),
    titulos: [`${tema}: o que ninguém te contou`, `E se ${tema.toLowerCase()} desse errado?`, `${tema} em ${d.duracao}`, `Testei ${tema.toLowerCase()} e olha no que deu`, `O lado oculto de ${tema.toLowerCase()}`].map((t) => t.slice(0, 100)),
    miniatura: { texto: "Ninguém esperava isso", destaque: "isso" },
    design: d.id,
    creditos: null,
    teste: true,
  };
}

function safeParse(s) {
  try {
    return JSON.parse(s);
  } catch (e) {
    return {};
  }
}
