// Função da Vercel: Radar de oportunidades dinâmico.
//   GET /api/radar             -> nichos (categorias do YouTube no Brasil) e os melhores temas de todos os nichos juntos
//   GET /api/radar?nicho=<id>  -> top 10 temas do nicho, com procura, oferta e pontuação
// Google Trends: feed público de buscas em alta (sem chave), filtrado pelas palavras do nicho.
// YouTube: precisa de YOUTUBE_API_KEY. Os resultados ficam em cache na Vercel para poupar a cota gratuita
// (lista de nichos e visão geral: 12 horas, cerca de 1.500 unidades; detalhe de um nicho: 24 horas, custa cerca de 1.000 unidades).

const YT = "https://www.googleapis.com/youtube/v3";
const clamp = (n, a, b) => Math.max(a, Math.min(b, n));

const STOP = new Set("a o as os um uma uns umas de do da dos das no na nos nas em para por com sem sobre ao aos e ou que se como mais muito nao sim eu voce vc meu minha seu sua isso esse essa este esta ele ela eles elas foi ser ter tem la ja so mas ate pra pro".split(" "));
const BANIDAS = new Set("oficial video clipe completo episodio ao vivo hd 4k shorts short live trailer parte ep official lyrics audio".split(" "));

async function getJson(url) {
  const r = await fetch(url, { signal: AbortSignal.timeout(9000) });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) {
    const e = new Error((d.error && d.error.message) || "Falha na consulta.");
    e.reason = d.error && d.error.errors && d.error.errors[0] && d.error.errors[0].reason;
    throw e;
  }
  return d;
}

function norm(s) {
  return String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9\s]/g, " ").replace(/\s+/g, " ").trim();
}

function numero(txt) {
  const m = String(txt || "").toLowerCase().replace(/\s/g, "").match(/([\d.,]+)(mil|mi|k|m)?/);
  if (!m) return 0;
  let n = parseFloat(m[1].replace(/\./g, "").replace(",", ".")) || 0;
  if (m[2] === "k" || m[2] === "mil") n *= 1000;
  if (m[2] === "m" || m[2] === "mi") n *= 1000000;
  return n;
}

function destag(s) {
  return String(s || "").replace(/<!\[CDATA\[|\]\]>/g, "").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").trim();
}

// views por dia de um vídeo (mínimo de 1 dia de vida)
function vpd(v) {
  const dias = Math.max(1, (Date.now() - new Date((v.snippet && v.snippet.publishedAt) || Date.now()).getTime()) / 86400000);
  return (parseInt(v.statistics && v.statistics.viewCount, 10) || 0) / dias;
}

async function trends() {
  try {
    const r = await fetch("https://trends.google.com/trending/rss?geo=BR", { signal: AbortSignal.timeout(9000) });
    if (!r.ok) return [];
    const xml = await r.text();
    return [...xml.matchAll(/<item>([\s\S]*?)<\/item>/g)].slice(0, 25).map((m) => {
      const t = (m[1].match(/<title>([\s\S]*?)<\/title>/) || [])[1];
      const tr = (m[1].match(/<ht:approx_traffic>([\s\S]*?)<\/ht:approx_traffic>/) || [])[1];
      const n = numero(destag(tr));
      return { titulo: destag(t), trafego: destag(tr), escala: clamp(Math.round(15 * Math.log10(1 + n)), 30, 100) };
    }).filter((x) => x.titulo);
  } catch (e) {
    return [];
  }
}

async function categorias(key) {
  const d = await getJson(`${YT}/videoCategories?part=snippet&regionCode=BR&hl=pt_BR&key=${key}`);
  return (d.items || []).filter((c) => c.snippet && c.snippet.assignable).map((c) => ({ id: c.id, nome: c.snippet.title }));
}

async function populares(key, cat) {
  const d = await getJson(`${YT}/videos?part=snippet,statistics&chart=mostPopular&regionCode=BR&videoCategoryId=${cat}&maxResults=50&key=${key}`);
  return d.items || [];
}

// Extrai expressões que se repetem nos títulos e nas etiquetas dos vídeos mais vistos
function extrairTemas(items) {
  const mapa = new Map();
  items.forEach((it) => {
    const v = vpd(it), canal = it.snippet && it.snippet.channelId;
    const vistos = new Map();
    const add = (texto, tag) => {
      const k = norm(texto);
      const pal = k.split(" ");
      if (pal.length < 2 || pal.length > 6 || k.length < 8) return;
      if ((STOP.has(pal[0]) && pal[0] !== "como") || STOP.has(pal[pal.length - 1])) return;
      if (pal.some((p) => BANIDAS.has(p))) return;
      if (!vistos.has(k)) vistos.set(k, { texto: texto.trim().toLowerCase(), tag });
    };
    ((it.snippet && it.snippet.tags) || []).forEach((t) => add(t, true));
    const pal = String((it.snippet && it.snippet.title) || "").split(/\s+/).map((w) => w.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, "")).filter(Boolean);
    for (const n of [2, 3]) for (let i = 0; i + n <= pal.length; i++) add(pal.slice(i, i + n).join(" "), false);
    vistos.forEach((info, k) => {
      let e = mapa.get(k);
      if (!e) { e = { texto: info.texto, soma: 0, n: 0, canais: new Set(), tag: false }; mapa.set(k, e); }
      e.soma += v; e.n++; e.canais.add(canal); if (info.tag) e.tag = true;
    });
  });
  const todos = [...mapa.entries()].map(([k, e]) => ({ k, texto: e.texto, vpd: e.soma / e.n, n: e.n, canais: e.canais.size, tag: e.tag }));
  const escolher = (cands) => {
    const out = [];
    cands.sort((a, b) => b.vpd * Math.log2(1 + b.n) - a.vpd * Math.log2(1 + a.n));
    // descarta o trecho curto quando uma expressão mais completa aparece nos mesmos vídeos
    const topo = cands.slice(0, 300);
    cands = topo.filter((c) => !topo.some((d) => d !== c && d.k.length > c.k.length && d.k.includes(c.k) && d.n >= c.n));
    for (const c of cands) {
      if (out.some((o) => o.k.includes(c.k) || c.k.includes(o.k))) continue;
      out.push(c);
      if (out.length >= 10) break;
    }
    return out;
  };
  let sel = escolher(todos.filter((c) => c.n >= 2 && c.canais >= 2));
  if (sel.length < 10) {
    const jaTem = new Set(sel.map((s) => s.k));
    const resto = escolher(todos.filter((c) => c.tag && !jaTem.has(c.k) && !(c.n >= 2 && c.canais >= 2)));
    resto.forEach((c) => { if (sel.length < 10 && !sel.some((o) => o.k.includes(c.k) || c.k.includes(o.k))) sel.push(c); });
  }
  return sel;
}

async function listaNichos(key) {
  const cats = await categorias(key);
  const res = await Promise.allSettled(cats.map(async (c) => {
    const it = await populares(key, c.id);
    if (it.length < 5) throw new Error("poucos vídeos");
    return { id: c.id, nome: c.nome, total: it.reduce((s, v) => s + vpd(v), 0), itens: it };
  }));
  const nichos = res.filter((r) => r.status === "fulfilled").map((r) => r.value).sort((a, b) => b.total - a.total);
  const max = nichos.length ? nichos[0].total : 1;
  return nichos.map((n) => ({ id: n.id, nome: n.nome, procura: Math.round(n.total), pct: Math.max(3, Math.round((n.total / max) * 100)), itens: n.itens }));
}

// Mede a oferta (vídeos novos em 30 dias) de cada candidato e calcula a pontuação. Cada busca custa 100 unidades.
async function medir(key, cands) {
  const desde = new Date(Date.now() - 30 * 86400000).toISOString();
  const medidas = await Promise.allSettled(cands.map((c) =>
    getJson(`${YT}/search?part=id&type=video&q=${encodeURIComponent(c.texto)}&regionCode=BR&relevanceLanguage=pt&publishedAfter=${desde}&maxResults=1&key=${key}`)
  ));
  let semOferta = 0, cota = false;
  const temas = cands.map((c, i) => {
    const m = medidas[i];
    const procura = clamp(Math.round(20 * Math.log10(1 + c.vpd)), 0, 100);
    let oferta = 50, novos = null;
    if (m.status === "fulfilled") {
      novos = (m.value.pageInfo && m.value.pageInfo.totalResults) || 0;
      oferta = clamp(Math.round(14 * Math.log10(1 + novos)), 0, 100);
    } else {
      semOferta++;
      if (m.reason && (m.reason.reason === "quotaExceeded" || m.reason.reason === "rateLimitExceeded")) cota = true;
    }
    return { titulo: c.texto.charAt(0).toUpperCase() + c.texto.slice(1), procura, oferta, pontuacao: Math.round(0.6 * procura + 0.4 * (100 - oferta)), vpd: Math.round(c.vpd), novos, nicho: c.nicho };
  }).sort((a, b) => b.pontuacao - a.pontuacao);
  return { temas, semOferta, cota };
}

// Visão geral: os 3 temas de maior procura de cada nicho entram na disputa; mede a oferta dos 15 de maior procura.
// shortcut: 15 buscas (cerca de 1.500 unidades) a cada 12 horas; para medir mais temas, aumente GERAL_N ou peça mais cota ao Google.
const GERAL_N = 15;
async function temasGerais(key, nichos) {
  const cands = [];
  nichos.forEach((n) => extrairTemas(n.itens).slice(0, 3).forEach((c) => cands.push(Object.assign(c, { nicho: { id: n.id, nome: n.nome } }))));
  const vistos = new Set();
  const top = cands.sort((a, b) => b.vpd - a.vpd).filter((c) => !vistos.has(c.k) && vistos.add(c.k)).slice(0, GERAL_N);
  return medir(key, top);
}

async function detalheNicho(key, id) {
  const [cats, itens] = await Promise.all([categorias(key), populares(key, id)]);
  const cat = cats.find((c) => c.id === id);
  if (!cat) throw Object.assign(new Error("Nicho desconhecido."), { status: 400 });
  const { temas, semOferta, cota } = await medir(key, extrairTemas(itens));

  const palavras = new Set();
  [cat.nome, ...temas.map((t) => t.titulo)].forEach((s) => norm(s).split(" ").forEach((p) => { if (p.length >= 5 && !STOP.has(p)) palavras.add(p); }));
  const tr = (await trends()).filter((t) => norm(t.titulo).split(" ").some((p) => palavras.has(p))).slice(0, 8);
  const emAlta = itens.slice().sort((a, b) => vpd(b) - vpd(a)).slice(0, 5).map((v) => ({
    titulo: v.snippet && v.snippet.title, canal: v.snippet && v.snippet.channelTitle, views: parseInt(v.statistics && v.statistics.viewCount, 10) || 0,
  }));
  return { nicho: cat, temas, trends: tr, emAlta, semOferta, cota };
}

module.exports = async function handler(req, res) {
  const key = process.env.YOUTUBE_API_KEY;
  const q = (req.query && req.query.nicho) ? String(req.query.nicho) : "";
  if (q && !/^\d{1,3}$/.test(q)) return res.status(400).json({ erro: "Nicho desconhecido." });

  if (!key) {
    res.setHeader("Cache-Control", "public, s-maxage=300");
    return res.status(200).json({ fonte: "sem_youtube", trends: await trends(), nichos: [], temas: [], aviso: "Falta ligar a chave do YouTube na Vercel (YOUTUBE_API_KEY)." });
  }

  try {
    if (!q) {
      const [nichos, tr] = await Promise.all([listaNichos(key), trends()]);
      if (!nichos.length) throw new Error("nenhum nicho encontrado");
      const g = await temasGerais(key, nichos);
      const completo = !g.cota && g.semOferta === 0;
      res.setHeader("Cache-Control", completo ? "public, s-maxage=43200, stale-while-revalidate=86400" : "public, s-maxage=300");
      return res.status(200).json({
        fonte: "youtube", atualizado: new Date().toISOString(), nichos: nichos.map(({ itens, ...n }) => n), temas: g.temas, trends: tr.slice(0, 12),
        aviso: g.cota ? "A cota diária gratuita do YouTube acabou. A oferta de vídeos não foi medida para alguns temas." : g.semOferta ? "A oferta de vídeos não foi medida para alguns temas agora." : "",
      });
    }
    const d = await detalheNicho(key, q);
    const completo = !d.cota && d.semOferta === 0;
    res.setHeader("Cache-Control", completo ? "public, s-maxage=86400, stale-while-revalidate=86400" : "public, s-maxage=120");
    return res.status(200).json({
      fonte: "youtube", atualizado: new Date().toISOString(), nicho: d.nicho, temas: d.temas, trends: d.trends, emAlta: d.emAlta,
      aviso: d.cota ? "A cota diária gratuita do YouTube acabou. A oferta de vídeos não foi medida para alguns temas." : d.semOferta ? "A oferta de vídeos não foi medida para alguns temas agora." : "",
    });
  } catch (e) {
    if (e.status === 400) return res.status(400).json({ erro: e.message });
    res.setHeader("Cache-Control", "public, s-maxage=120");
    const cota = e.reason === "quotaExceeded" || e.reason === "rateLimitExceeded";
    const aviso = cota ? "A cota diária gratuita do YouTube acabou. Volta amanhã." : "Não foi possível consultar o YouTube agora (" + (e.message || "erro") + ").";
    return res.status(200).json({ fonte: "erro", trends: [], nichos: [], temas: [], aviso });
  }
};
