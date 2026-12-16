// Recursos gratuitos que rodam no navegador: Radar, miniatura, vídeo, narração, publicação e resultados.
// Usa as variáveis e funções do index.html (S, DATA, esc, save, draw, go, mark, novo, titles).

var VIDEOS = {}, GERANDO = false;

function fmtNum(n) { return Number(n || 0).toLocaleString("pt-BR"); }

/* ---------- Etapa 1: Radar dinâmico ---------- */
var RLIST = null, RDET = {}, ABERTO = null, RLOAD = false, DLOAD = null;

function lista() { return DATA[S.nicho]; }

async function carregarLista() {
  RLOAD = true;
  try { var r = await fetch("/api/radar"); RLIST = await r.json(); }
  catch (e) { RLIST = { fonte: "erro", aviso: "Não foi possível consultar o Radar agora.", nichos: [], trends: [] }; }
  RLOAD = false;
  if (S.step === 0) draw();
}
async function carregarNicho(id) {
  DLOAD = id;
  try { var r = await fetch("/api/radar?nicho=" + encodeURIComponent(id)); RDET[id] = await r.json(); }
  catch (e) { RDET[id] = { fonte: "erro", aviso: "Não foi possível medir este nicho agora.", temas: [], trends: [], emAlta: [] }; }
  DLOAD = null;
  if (S.step === 0) draw();
}
function abrirNicho(id) { ABERTO = id || null; draw(); }
function tentarDeNovo(id) { delete RDET[id]; draw(); }
function pickTema(id, i) {
  var d = id === "g" ? RLIST : RDET[id], t = d.temas[i];
  S.nicho = (t.nicho || d.nicho).nome; S.topic = [t.titulo, t.procura, t.oferta, "dados reais"];
  S.script = ""; S.title = null; S.ia = null; usarTema();
}
function usarTema() { mark(0); window.scrollTo(0, 0); go(1); }
function pickTrend(lista, i, id) {
  var x = (id ? RDET[id].trends : RLIST.trends)[i];
  S.topic = [x.titulo, x.escala, 50, "em alta"]; S.script = ""; S.title = null; S.ia = null; usarTema();
}

function kfmt(n) {
  n = Number(n) || 0;
  if (n >= 1000000) return (n / 1000000).toFixed(1).replace(".", ",") + " milhões";
  if (n >= 1000) return (n / 1000).toFixed(n >= 10000 ? 0 : 1).replace(".", ",").replace(/,0$/, "") + " mil";
  return String(Math.round(n));
}
function nivelProcura(p) { return p >= 70 ? "alta" : p >= 50 ? "média" : "baixa"; }
function nivelOferta(o) { return o < 50 ? "baixa" : o < 75 ? "média" : "alta"; }
function faixa(p) { return p >= 70 ? ["muito alta", "var(--acc)"] : p >= 50 ? ["boa", "var(--hot)"] : ["disputada", "var(--mut)"]; }
function frase(t) {
  var s = "Procura " + nivelProcura(t.procura) + ": cerca de " + kfmt(t.vpd) + " views por dia nos vídeos mais vistos do tema. ";
  s += t.novos == null ? "Oferta não medida agora." : "Oferta " + nivelOferta(t.oferta) + ": " + kfmt(t.novos) + " vídeos novos em 30 dias.";
  return s;
}
function chips(arr, fn) {
  return '<div class="row">' + arr.map(function (x, i) {
    return '<button class="btn ghost" onclick="' + fn(i) + '">' + esc(x.titulo) + (x.trafego ? " · " + esc(x.trafego) : "") + "</button>";
  }).join("") + "</div>";
}
function linhasTemas(temas, id, comNicho) {
  return temas.map(function (t, i) {
    var f = faixa(t.pontuacao);
    return '<div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid var(--line)">' +
      '<span style="width:22px;color:var(--mut);padding-top:2px">' + (i + 1) + '</span>' +
      '<div style="flex:1;min-width:0"><div style="font-weight:600">' + esc(t.titulo) + (comNicho && t.nicho ? ' <span class="chip" style="background:var(--accs);color:var(--acc);font-weight:500">' + esc(t.nicho.nome) + "</span>" : "") +
      '</div><div class="mut" style="font-size:14px;margin-top:2px">' + esc(frase(t)) + '</div></div>' +
      '<div style="text-align:center;min-width:80px"><div style="font:700 26px \'Bricolage Grotesque\',sans-serif;color:' + f[1] + '">' + t.pontuacao + '</div><div style="font-size:12px;color:' + f[1] + '">' + f[0] + '</div></div>' +
      '<button class="btn ghost" style="align-self:center" onclick="pickTema(\'' + id + '\',' + i + ')">Usar tema</button></div>';
  }).join("");
}
function nichoAberto(n) {
  var d = RDET[n.id], h = '<div class="card">';
  if (!d) return h + '<p class="mut" style="margin:0">Medindo a procura e a oferta de vídeos de ' + esc(n.nome) + '… pode levar até 20 segundos.</p></div>';
  if (d.fonte !== "youtube" || !d.temas.length) {
    return h + '<p class="mut" style="margin:0 0 10px">' + esc(d.aviso || "Não encontrei temas neste nicho agora.") + '</p><button class="btn ghost" onclick="tentarDeNovo(\'' + n.id + '\')">Tentar de novo</button></div>';
  }
  h += '<strong>Top ' + d.temas.length + ' temas de ' + esc(n.nome) + '</strong>' + linhasTemas(d.temas, n.id, false);
  if (d.aviso) h += '<p class="mut" style="font-size:13px;margin:10px 0 0">' + esc(d.aviso) + '</p>';
  if (d.trends && d.trends.length) h += '<div style="margin-top:14px"><strong>Em alta no Google Trends ligado a ' + esc(n.nome) + '</strong><p class="mut" style="font-size:13px;margin:2px 0 8px">Buscas subindo agora no Brasil que combinam com as palavras do nicho.</p>' + chips(d.trends, function (i) { return "pickTrend(0," + i + ",'" + n.id + "')"; }) + "</div>";
  if (d.emAlta && d.emAlta.length) h += '<div style="margin-top:14px"><strong>Vídeos mais vistos agora neste nicho</strong><p class="mut" style="font-size:13px;margin:2px 0 4px">Só para inspiração: estude o ângulo, não copie.</p>' +
    d.emAlta.map(function (v) { return '<div class="opt"><span>' + esc(v.titulo) + '<br><small>' + esc(v.canal) + " · " + (Number(v.views) || 0).toLocaleString("pt-BR") + " views</small></span></div>"; }).join("") + "</div>";
  return h + "</div>";
}
function passo0() {
  var t = S.topic, h = "";
  if (t) h += '<div class="card" style="border-color:var(--acc)"><small>Tema escolhido</small><div><strong>' + esc(t[0]) + "</strong>" + (S.nicho ? ' <small>· ' + esc(S.nicho) + "</small>" : "") + "</div></div>";
  if (!RLIST) return h + '<div class="card">Consultando o YouTube e o Google Trends…</div>';
  if (RLIST.fonte !== "youtube") return h + passo0Demo();
  var n = ABERTO && RLIST.nichos.filter(function (x) { return x.id === ABERTO; })[0];
  h += '<div class="tip" style="margin-top:0"><strong>Como ler a pontuação de oportunidade (0 a 100)</strong><br>Ela sobe quando muita gente assiste ao tema e poucos vídeos novos disputam essa atenção. ' +
    '<span class="chip" style="background:var(--accs);color:var(--acc)">70 ou mais: muito alta</span> <span class="chip">50 a 69: boa</span> <span class="chip" style="background:var(--line);color:var(--mut)">abaixo de 50: disputada</span></div>' +
    '<div class="card"><label for="fn"><strong>Filtrar por nicho</strong></label><select id="fn" onchange="abrirNicho(this.value)"><option value="">Todos os nichos (melhores temas no geral)</option>' +
    RLIST.nichos.map(function (x) { return '<option value="' + esc(x.id) + '"' + (x.id === ABERTO ? " selected" : "") + ">" + esc(x.nome) + "</option>"; }).join("") +
    '</select><p style="margin:6px 0 0"><small>Os nichos são as categorias do YouTube no Brasil, do maior para o menor em procura. Atualizado em ' + new Date(RLIST.atualizado).toLocaleString("pt-BR") + "</small></p></div>";
  if (n) return h + nichoAberto(n);
  var T = RLIST.temas || [];
  if (!T.length) h += '<div class="card"><p class="mut" style="margin:0">' + esc(RLIST.aviso || "Não encontrei temas agora.") + " Escolha um nicho no filtro acima.</p></div>";
  else h += '<div class="card"><strong>Melhores temas no geral</strong><p class="mut" style="font-size:13px;margin:2px 0 0">Os temas mais assistidos de todos os nichos, ordenados pela pontuação: muita procura e pouca oferta de vídeos novos.</p>' +
    linhasTemas(T, "g", true) + (RLIST.aviso ? '<p class="mut" style="font-size:13px;margin:10px 0 0">' + esc(RLIST.aviso) + "</p>" : "") + "</div>";
  if (RLIST.trends && RLIST.trends.length) h += '<div class="card"><strong>Em alta no Google Trends (Brasil)</strong><p><small>Buscas gerais que estão subindo agora. A oferta de vídeos não é medida para elas.</small></p>' + chips(RLIST.trends, function (i) { return "pickTrend(0," + i + ")"; }) + "</div>";
  return h;
}
function passo0Demo() {
  var t = S.topic, L = lista(), h = "";
  h += '<div class="card"><label for="nc"><strong>Nicho</strong></label><select id="nc" onchange="setNicho(this.value)">' +
    Object.keys(DATA).map(function (n) { return "<option" + (n == S.nicho ? " selected" : "") + ">" + n + "</option>"; }).join("") +
    '</select><p><small>Dados de demonstração. ' + esc(RLIST.aviso || "") + "</small></p></div>";
  L.slice().map(function (d, i) { return { d: d, i: i }; }).sort(function (a, b) { return opp(b.d) - opp(a.d); }).forEach(function (o) {
    var d = o.d;
    h += '<div class="topic' + (t && t[0] == d[0] ? " sel" : "") + '" onclick="pick(' + o.i + ')" role="button" tabindex="0"><div><strong>' + esc(d[0]) +
      '</strong></div><div class="score">' + opp(d) + '</div><div class="meta"><div>Procura ' + d[1] + '<div class="bar"><i style="width:' + d[1] +
      '%"></i></div></div><div>Oferta de vídeos ' + d[2] + '<div class="bar o"><i style="width:' + d[2] + '%"></i></div></div><div><span class="chip">' + esc(d[3]) + "</span></div></div></div>";
  });
  if (RLIST.trends && RLIST.trends.length) h += '<div class="card"><strong>Em alta no Google Trends (Brasil)</strong><p><small>Buscas que estão subindo agora.</small></p>' + chips(RLIST.trends, function (i) { return "pickTrend(0," + i + ")"; }) + "</div>";
  return h;
}

/* ---------- Etapa 2: design do vídeo ---------- */
var DESIGNS = null;
async function carregarDesigns() {
  if (carregarDesigns.ok) return; carregarDesigns.ok = 1;
  try { var r = await fetch("designs.json"); DESIGNS = await r.json(); } catch (e) { DESIGNS = []; }
  draw();
}
// formato da tela do vídeo deste projeto: o da duração escolhida no Roteiro, senão o do design
function formatoVideo() { return Object.keys(S.formats || {}).filter(function (k) { return S.formats[k]; })[0] || (designAtual() || {}).formato || "9:16"; }
function setDur(v) {
  var d = designAtual(); S.dur = v; S.formats = {};
  S.formats[v === "curto" ? "9:16" : v === "longo" ? "16:9" : (d && d.formato) || "9:16"] = 1;
  save(); draw();
}
function designAtual() { return (DESIGNS || []).filter(function (d) { return d.id === S.design; })[0] || null; }
function escolherDesign(id) {
  S.design = id; if (S.thumb) S.thumb.pal = 0;
  if (id === "documentario-colagem" && S.dur === "longo") S.dur = "curto";   // a colagem só existe na vertical
  setDur(S.dur || "curto");
  var el = document.getElementById("dsel"); if (el) el.scrollIntoView({ block: "nearest" });
}
function passoDesign() {
  if (!DESIGNS) return '<div class="card">Carregando os designs…</div>';
  if (!DESIGNS.length) return '<div class="card">Não foi possível carregar os designs. Recarregue a página.</div>';
  var d = designAtual(), h = "";
  if (d) h += '<div class="card" id="dsel" style="border-color:var(--acc);display:flex;gap:14px;align-items:center"><img src="' + esc(d.capa) + '" alt="" style="width:72px;border-radius:8px"><div><small>Design escolhido</small><div><strong>' + esc(d.nome) + '</strong></div><small>' + esc(d.formato + " · " + d.duracao) + "</small></div></div>";
  var grupos = [];
  DESIGNS.forEach(function (x) { if (grupos.indexOf(x.grupo) < 0) grupos.push(x.grupo); });
  grupos.forEach(function (g) {
    h += '<h3 style="margin:18px 0 10px">' + esc(g) + '</h3><div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(200px,1fr))">';
    DESIGNS.filter(function (x) { return x.grupo === g; }).forEach(function (x) {
      var sel = x.id === S.design, alto = x.formato === "9:16";
      h += '<div class="card" role="button" tabindex="0" aria-pressed="' + sel + '" onclick="escolherDesign(\'' + x.id + '\')" onkeydown="if(event.key===\'Enter\')escolherDesign(\'' + x.id + '\')" style="cursor:pointer;margin:0;padding:10px;' + (sel ? "border:2px solid var(--acc);background:var(--accs)" : "") + '">' +
        '<img src="' + esc(x.capa) + '" alt="" loading="lazy" style="width:100%;aspect-ratio:' + (alto ? "9/12" : "16/10") + ';object-fit:cover;border-radius:8px;display:block;background:' + esc(x.paleta.bg) + '">' +
        '<div style="display:flex;gap:4px;margin:8px 0 4px">' + [x.paleta.bg, x.paleta.ac, x.paleta.fg].map(function (c) { return '<span style="width:16px;height:16px;border-radius:50%;border:1px solid var(--line);background:' + esc(c) + '"></span>'; }).join("") +
        '<small style="margin-left:auto">' + esc(x.formato + " · " + x.duracao) + '</small></div><strong>' + esc(x.nome) + '</strong><p class="mut" style="font-size:13px;margin:4px 0 0">' + esc(x.bom_para.length > 150 ? x.bom_para.slice(0, 147) + "…" : x.bom_para) + "</p>" +
        (x.amostra ? '<button class="btn ghost" style="margin-top:8px;padding:6px 12px;font-size:14px" onclick="event.stopPropagation();verAmostra(\'' + x.id + '\')">▶ Ver amostra</button>' : "") + "</div>";
    });
    h += "</div>";
  });
  return h;
}

// amostra em vídeo de um design (feita com o próprio motor do site), numa janela por cima da página
var CRED_AMOSTRAS = null;
async function verAmostra(id) {
  var x = (DESIGNS || []).filter(function (d) { return d.id === id; })[0]; if (!x || !x.amostra) return;
  if (!CRED_AMOSTRAS) { try { CRED_AMOSTRAS = await (await fetch("designs/amostras/creditos.json")).json(); } catch (e) { CRED_AMOSTRAS = {}; } }
  var cr = CRED_AMOSTRAS[id] || [], o = document.createElement("div");
  o.id = "amostra"; o.style.cssText = "position:fixed;inset:0;background:rgba(0,0,0,.7);z-index:30;display:grid;place-items:center;padding:16px";
  o.innerHTML = '<div class="card" role="dialog" aria-modal="true" aria-label="Amostra do design ' + esc(x.nome) + '" style="margin:0;max-width:380px;width:100%;max-height:100%;overflow:auto"><div class="row" style="justify-content:space-between;margin-bottom:8px"><strong>' + esc(x.nome) + '</strong><button class="btn ghost" style="padding:4px 12px" onclick="fecharAmostra()">Fechar</button></div>' +
    '<video src="' + esc(x.amostra) + '" controls autoplay playsinline style="width:100%;aspect-ratio:9/16;border-radius:10px;background:#000;display:block"></video>' +
    '<p class="mut" style="font-size:13px;margin:8px 0 0">Amostra feita pelo próprio motor do site, com voz pronta. No seu vídeo, o Claude escolhe as cenas para o seu roteiro.</p>' +
    (cr.length ? '<details style="font-size:13px;margin-top:6px"><summary class="mut">Fotos de arquivo (' + cr.length + ')</summary><ul class="mut" style="padding-left:18px;margin:4px 0 0">' + cr.map(function (k) { return '<li><a href="' + esc(k.pagina) + '" target="_blank" rel="noopener">' + esc(k.titulo) + "</a> (" + esc(k.licenca) + ")</li>"; }).join("") + "</ul></details>" : "") +
    '<button class="btn" style="margin-top:12px" onclick="fecharAmostra();escolherDesign(\'' + x.id + '\')">Usar este design</button></div>';
  o.onclick = function (e) { if (e.target === o) fecharAmostra(); };
  document.body.appendChild(o);
  document.addEventListener("keydown", fecharAmostra.esc = function (e) { if (e.key === "Escape") fecharAmostra(); });
}
function fecharAmostra() { var o = document.getElementById("amostra"); if (o) o.remove(); document.removeEventListener("keydown", fecharAmostra.esc); }

/* ---------- Etapa 3: briefing do roteiro (tema + design + dados) ---------- */
function briefing(t) {
  var d = designAtual(), pr = Number(t[1]), of = Number(t[2]), fonte = String(t[3] || ""), dados = [];
  if (fonte === "dados reais") {
    if (of <= 40) dados.push("Poucos vídeos novos disputam este tema (oferta " + of + "/100). Publique logo e capriche no título e na miniatura.");
    else if (of >= 70) dados.push("Há muitos vídeos novos sobre este tema (oferta " + of + "/100). O roteiro precisa de um ângulo próprio, por exemplo um público específico ou uma situação inesperada.");
    else dados.push("A concorrência é média (oferta " + of + "/100). Um gancho forte faz diferença.");
    if (pr >= 70) dados.push("A procura é alta (" + pr + "/100): muita gente assiste a este assunto todos os dias.");
    else if (pr < 50) dados.push("A procura é moderada (" + pr + "/100). O título precisa despertar curiosidade.");
  } else if (fonte === "em alta") dados.push("Este assunto está em alta no Google Trends. O interesse cai rápido: o ideal é publicar nos próximos dias.");
  var h = '<div class="card"><div style="display:flex;gap:14px;align-items:flex-start">' + (d ? '<img src="' + esc(d.capa) + '" alt="" style="width:84px;border-radius:8px;flex:none">' : "") +
    '<div style="flex:1;min-width:0"><small>Tema</small><h3>' + esc(t[0]) + '</h3><p class="mut" style="margin:2px 0 0">' + esc(S.nicho || "") + (d ? " · Design: " + esc(d.nome) + " (" + esc(d.formato + ", " + d.duracao + ", cerca de " + d.palavras + " palavras") + ")" : "") + "</p></div></div>";
  if (!d) h += '<p style="margin:12px 0 0"><strong>Escolha um design na etapa 2</strong> para o roteiro seguir a estrutura dele.</p>';
  else h += '<p style="margin:14px 0 4px"><strong>Como o roteiro vai ser montado</strong></p><ol style="margin:0;padding-left:20px">' + d.estrutura.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol>" +
    '<p class="mut" style="font-size:14px;margin:8px 0 0">Em todo design: o protagonista e o conflito já na primeira frase, uma pergunta que só se responde no fim, nada novo depois da metade, um pedido de comentário com uma palavra ligada ao tema e um final que emenda no começo.</p>';
  if (dados.length) h += '<p style="margin:12px 0 4px"><strong>O que os dados dizem</strong></p><ul style="margin:0">' + dados.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
  if (S.ia && S.ia.design && S.ia.design !== S.design) h += '<p class="chip" style="margin-top:12px">O roteiro abaixo foi escrito para outro design. Gere de novo para seguir o design atual.</p>';
  return h + "</div>";
}

/* ---------- Etapa 4: título e miniatura ---------- */
var PALETAS = [["#0b3d91", "#16c1a4", "#ffffff"], ["#111827", "#fbbf24", "#ffffff"], ["#7c1d1d", "#fb923c", "#ffffff"], ["#064e3b", "#a7f3d0", "#ffffff"]];
function paletas() { var d = designAtual(); return d ? [[d.paleta.bg, d.paleta.ac, d.paleta.fg]].concat(PALETAS) : PALETAS; }
function thumbTxt() {
  if (S.thumb && S.thumb.txt) return S.thumb.txt;
  if (S.ia && S.ia.miniatura && S.ia.miniatura.texto) return S.ia.miniatura.texto;
  var s = String(S.title || (S.topic && S.topic[0]) || "Seu vídeo"), solta = /^(em|de|do|da|dos|das|no|na|para|por|com|e|a|o|os|as|que|um|uma|ao|como)$/i;
  var i = s.indexOf(":");
  if (i < 0) { var w = s.trim().split(/\s+/).slice(0, 5); while (w.length > 2 && solta.test(w[w.length - 1])) w.pop(); return w.join(" "); }
  // título com gancho antes dos dois pontos: a miniatura usa o gancho e as duas primeiras palavras do tema
  var gancho = s.slice(0, i).trim(), tema = s.slice(i + 1).trim().split(/\s+/);
  while (tema.length && solta.test(tema[0])) tema.shift();
  var g = { "o que ninguém conta sobre": "Ninguém te conta", "faça isso hoje": "Faça isso hoje", "guia completo (sem enrolação)": "Guia sem enrolação" }[gancho.toLowerCase()] || gancho;
  var t = tema.slice(0, 2); if (t.length > 1 && solta.test(t[1])) t.pop();
  return (g + " " + t.join(" ")).trim();
}
function pickTitle(v) {
  S.title = v;
  save();
  var el = document.getElementById("tt2"); if (el) el.placeholder = thumbTxt();
  drawThumb();
}
function thumbSet(k, v) { S.thumb = Object.assign({ txt: "", pal: 0 }, S.thumb || {}); S.thumb[k] = v; save(); if (k === "pal") draw(); else drawThumb(); }
function thumbHtml() {
  var pal = (S.thumb && S.thumb.pal) || 0, d = designAtual();
  var f = formatoVideo(), dm = { "9:16": [1080, 1920], "1:1": [1080, 1080], "4:5": [1080, 1350] }[f] || [1280, 720], vert = dm[1] > dm[0];
  return '<div class="card"><strong>' + (vert ? "Capa do vídeo vertical (" : "Miniatura do YouTube (") + dm[0] + "×" + dm[1] + ')</strong><p class="mut" style="margin:4px 0 10px">' + (d ? "No estilo do design " + esc(d.nome) + ". " : "") +
    (vert ? "É o quadro que aparece na grade do canal e no Reels: texto grande no meio de cima, que se lê pequeno no celular." : "Aparece ao lado do título na busca e nas sugestões: texto curto e contraste alto, no máximo 4 a 5 palavras.") + '</p>' +
    '<canvas id="thc" width="' + dm[0] + '" height="' + dm[1] + '" style="width:100%;max-width:' + (vert ? 300 : 640) + 'px;border-radius:10px;border:1px solid var(--line);display:block"></canvas>' +
    '<div style="margin:12px 0 8px"><label for="tt2"><strong>Texto da miniatura</strong></label><input id="tt2" type="text" maxlength="40" value="' + esc((S.thumb && S.thumb.txt) || "") +
    '" placeholder="' + esc(thumbTxt()) + '" oninput="thumbSet(\'txt\',this.value)"></div><div class="row" style="margin-bottom:12px"><strong>Cores</strong>' +
    paletas().map(function (p, i) { return '<button class="btn ghost" aria-label="' + (d && i === 0 ? "Cores do design" : "Paleta " + (i + 1)) + '" onclick="thumbSet(\'pal\',' + i + ')" style="padding:6px;border-width:' + (i === pal ? 3 : 1) + 'px"><span style="display:inline-block;width:46px;height:22px;border-radius:4px;background:linear-gradient(90deg,' + p[0] + ' 50%,' + p[1] + ' 50%)"></span></button>'; }).join("") +
    '</div><button class="btn" onclick="baixarThumb()">Baixar miniatura (PNG)</button></div>';
}
function quebra(ctx, txt, maxW) {
  var pal = txt.split(/\s+/), linhas = [], at = "";
  pal.forEach(function (p) { var t = at ? at + " " + p : p; if (ctx.measureText(t).width > maxW && at) { linhas.push(at); at = p; } else at = t; });
  if (at) linhas.push(at);
  return linhas;
}
// Texto com uma palavra de destaque em outra cor (e, na colagem, em outra fonte). Acha o maior tamanho que cabe na caixa.
function textoRico(x, txt, alvo, caixa, o) {
  var pal = txt.split(/\s+/).filter(Boolean), sem = function (w) { return w.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, ""); };
  var hi = pal.map(function (w) { return !!alvo && sem(w) === sem(alvo); });
  if (hi.indexOf(true) < 0) hi[pal.length - 1] = true;
  var fonte = function (i, tam) { return hi[i] && o.fonteHi ? o.fonteHi.replace("T", tam) : o.fonte.replace("T", tam); };
  var tam, linhas;
  for (tam = o.max; tam > 40; tam -= 4) {
    linhas = [[]]; var larg = 0, esp = tam * 0.28;
    pal.forEach(function (w, i) {
      x.font = fonte(i, tam); var lw = x.measureText(w).width;
      if (linhas[linhas.length - 1].length && larg + esp + lw > caixa.w) { linhas.push([]); larg = 0; }
      larg += (linhas[linhas.length - 1].length ? esp : 0) + lw; linhas[linhas.length - 1].push([i, lw]);
    });
    if (linhas.every(function (l) { return l.reduce(function (s, p, k) { return s + p[1] + (k ? esp : 0); }, 0) <= caixa.w; }) && linhas.length * tam * 1.05 <= caixa.h) break;
  }
  var esp2 = tam * 0.28, y0 = caixa.y + caixa.h / 2 - (linhas.length - 1) * tam * 0.525;
  x.textBaseline = "middle"; x.textAlign = "left"; x.lineJoin = "round";
  linhas.forEach(function (l, li) {
    var lw = l.reduce(function (s, p, k) { return s + p[1] + (k ? esp2 : 0); }, 0), xx = o.centro ? caixa.x + (caixa.w - lw) / 2 : caixa.x, yy = y0 + li * tam * 1.05;
    l.forEach(function (p) {
      var w = pal[p[0]]; x.font = fonte(p[0], tam);
      if (o.sombra) { x.fillStyle = o.sombra; x.fillText(w, xx + tam * 0.06, yy + tam * 0.07); }
      if (o.contorno) { x.lineWidth = tam * o.contornoL; x.strokeStyle = o.contorno; x.strokeText(w, xx, yy); }
      x.fillStyle = hi[p[0]] ? o.corHi : o.cor; x.fillText(w, xx, yy);
      xx += p[1] + esp2;
    });
  });
}
// destaque claro o bastante para ler sobre a cena 3D (escura ou colorida)
function clarear(hex) { var n = parseInt(hex.slice(1), 16), c = [n >> 16, (n >> 8) & 255, n & 255].map(function (v) { return Math.round(v + (255 - v) * 0.45); }); return "rgb(" + c.join(",") + ")"; }
var CAPAS = {};
function imagemCapa(src) {   // não pode se chamar capa: colagem.js tem outra capa() e carrega depois
  if (!CAPAS[src]) { CAPAS[src] = new Image(); CAPAS[src].onload = drawThumb; CAPAS[src].src = src; }
  return CAPAS[src].complete && CAPAS[src].naturalWidth ? CAPAS[src] : null;
}
function cobrir(x, img, X, Y, W, H) {
  var k = Math.max(W / img.naturalWidth, H / img.naturalHeight), w = img.naturalWidth * k, h = img.naturalHeight * k;
  x.drawImage(img, X + (W - w) / 2, Y + (H - h) / 2, w, h);
}
function drawThumb() {
  var c = document.getElementById("thc"); if (!c) return;
  var x = c.getContext("2d"), W = c.width, H = c.height, ps = paletas(), p = ps[(S.thumb && S.thumb.pal) || 0] || ps[0], d = designAtual();
  var txt = thumbTxt(), alvo = S.ia && S.ia.miniatura && !(S.thumb && S.thumb.txt) ? S.ia.miniatura.destaque : "", estilo = d ? d.miniatura : "";
  var V = H > W, topo = { x: W * 0.07, y: H * 0.1, w: W * 0.86, h: H * 0.42 };   // na capa vertical o texto vai no alto, onde se lê pequeno
  x.save(); x.clearRect(0, 0, W, H);
  if (estilo === "raios") {
    // raios saindo do centro, como os quadros dos Shorts de personagem
    x.fillStyle = p[0]; x.fillRect(0, 0, W, H);
    x.fillStyle = "rgba(255,255,255,.16)";
    for (var r = 0; r < 18; r++) { var a0 = r / 18 * Math.PI * 2; x.beginPath(); x.moveTo(W / 2, H * 0.55); x.arc(W / 2, H * 0.55, W, a0, a0 + Math.PI / 18); x.fill(); }
    var g = x.createRadialGradient(W / 2, H / 2, H * 0.2, W / 2, H / 2, W * 0.7); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(0,0,0,.35)"); x.fillStyle = g; x.fillRect(0, 0, W, H);
    x.translate(W / 2, H / 2); x.rotate(-0.045); x.translate(-W / 2, -H / 2);
    textoRico(x, txt.toUpperCase(), alvo, V ? topo : { x: W * 0.06, y: H * 0.08, w: W * 0.88, h: H * 0.84 }, { fonte: "900 Tpx Montserrat, 'Arial Black', sans-serif", max: V ? 230 : 190, centro: true, cor: "#ffffff", corHi: p[1], contorno: "#111111", contornoL: 0.16, sombra: "#111111" });
  } else if (estilo === "colagem") {
    // palco escuro, recorte de papel com retícula e a palavra-chave em serifa itálica
    var g2 = x.createRadialGradient(W * 0.4, H * 0.45, 40, W * 0.4, H * 0.45, W * 0.75); g2.addColorStop(0, "#403630"); g2.addColorStop(1, p[0]); x.fillStyle = g2; x.fillRect(0, 0, W, H);
    var cw = V ? W * 0.3 : W * 0.15, ch = V ? H * 0.2 : H * 0.36;   // meia largura e meia altura do recorte de papel
    x.save(); x.translate(V ? W * 0.5 : W * 0.79, V ? H * 0.72 : H * 0.5); x.rotate(0.06);
    x.shadowColor = "rgba(0,0,0,.55)"; x.shadowBlur = 30; x.shadowOffsetY = 12; x.fillStyle = "#efe6d2"; x.fillRect(-cw, -ch, cw * 2, ch * 2); x.shadowColor = "transparent";
    x.fillStyle = p[1]; x.fillRect(-cw, ch * 0.55, cw * 2, ch * 0.2);
    x.fillStyle = "rgba(30,20,10,.35)";
    for (var yy = -ch * 0.92; yy < ch * 0.92; yy += 14) for (var xx = -cw * 0.9; xx < cw * 0.9; xx += 14) { var rr = 2 + 3 * Math.abs(Math.sin(xx * 0.01 + yy * 0.013)); x.beginPath(); x.arc(xx, yy, rr, 0, 6.283); x.fill(); }
    x.restore();
    textoRico(x, txt, alvo, V ? topo : { x: W * 0.06, y: H * 0.1, w: W * 0.54, h: H * 0.8 }, { fonte: "900 Tpx Montserrat, 'Arial Black', sans-serif", fonteHi: "italic 900 Tpx 'Playfair Display', Georgia, serif", max: V ? 200 : 150, centro: V, cor: "#ffffff", corHi: p[1] });
  } else if (estilo === "3d") {
    // a cena 3D do design ao fundo e o texto sobre uma faixa escura
    x.fillStyle = p[0]; x.fillRect(0, 0, W, H);
    var im = d && imagemCapa(d.capa); if (im) cobrir(x, im, 0, 0, W, H);
    var g3 = V ? x.createLinearGradient(0, 0, 0, H * 0.65) : x.createLinearGradient(0, 0, W * 0.75, 0); g3.addColorStop(0, "rgba(0,0,0,.82)"); g3.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g3; x.fillRect(0, 0, W, H);
    x.fillStyle = p[1]; if (V) x.fillRect(W * 0.3, H * 0.54, W * 0.4, H * 0.008); else x.fillRect(W * 0.05, H * 0.12, W * 0.012, H * 0.76);
    textoRico(x, txt.toUpperCase(), alvo, V ? topo : { x: W * 0.09, y: H * 0.1, w: W * 0.52, h: H * 0.8 }, { fonte: "900 Tpx Montserrat, 'Arial Black', sans-serif", max: V ? 200 : 150, centro: V, cor: "#ffffff", corHi: clarear(p[1]), sombra: "rgba(0,0,0,.6)" });
  } else {
    x.fillStyle = p[0]; x.fillRect(0, 0, W, H);
    // faixa diagonal: à direita na horizontal, embaixo na vertical
    var q = V ? [[0, H * 0.62], [W, H * 0.55], [W, H], [0, H]] : [[W * 0.72, 0], [W, 0], [W, H], [W * 0.58, H]];
    x.fillStyle = p[1]; x.beginPath(); q.forEach(function (pt, i) { x[i ? "lineTo" : "moveTo"](pt[0], pt[1]); }); x.closePath(); x.fill();
    if (!V) { x.fillStyle = "rgba(0,0,0,.18)"; x.beginPath(); x.moveTo(W * 0.66, 0); x.lineTo(W * 0.72, 0); x.lineTo(W * 0.58, H); x.lineTo(W * 0.52, H); x.closePath(); x.fill(); }
    textoRico(x, txt.toUpperCase(), alvo, V ? topo : { x: W * 0.05, y: H * 0.1, w: W * 0.5, h: H * 0.8 }, { fonte: "900 Tpx 'Arial Black', Impact, Arial, sans-serif", max: V ? 210 : 170, centro: V, cor: p[2], corHi: p[2], contorno: "rgba(0,0,0,.55)", contornoL: 0.09 });
  }
  x.restore();
}
function baixarThumb() {
  var c = document.getElementById("thc"); if (!c) return;
  c.toBlob(function (b) { var a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = "miniatura.png"; a.click(); }, "image/png");
}
function passo2() {
  var t = S.topic;
  if (!t) return '<div class="card">Escolha um tema na etapa 1.</div>';
  var vert = formatoVideo() !== "16:9" && formatoVideo() !== "1:1";
  var h = '<p class="chip" style="margin:0 0 10px">' + (vert ? "Vídeo vertical (Shorts, Reels, TikTok): título curto, que dá vontade de ver o fim" : "Vídeo horizontal do YouTube: título de busca, com a palavra principal no começo") + "</p>";
  h += S.ia && S.ia.titulos && S.ia.titulos.length ? '<p class="mut" style="margin:0 0 10px">Títulos escritos pelo Claude junto com o roteiro' + (S.ia.formato && S.ia.formato !== formatoVideo() ? ", mas para o outro formato: gere o roteiro de novo para ter títulos deste formato." : ".") + '</p>' : '<p class="mut" style="margin:0 0 10px">Gere o roteiro com o Claude na etapa 3 para ter títulos feitos para o tema e o design. Estes são modelos.</p>';
  titles(t).forEach(function (x) {
    h += '<label class="opt card" style="display:flex;margin-bottom:10px"><input type="radio" name="tt" ' + (S.title == x ? "checked" : "") + ' onchange="pickTitle(this.value)" value="' + esc(x) + '"><span>' + esc(x) + "</span></label>";
  });
  return h + thumbHtml();
}

/* ---------- Desenho das cenas de texto (designs sem animação própria) ---------- */
var TEMPLATES = {
  "Moderno": { bg: "#14213d", fg: "#ffffff", ac: "#35c4b0", w: 700 },
  "Minimalista": { bg: "#ffffff", fg: "#14213d", ac: "#0b8f7e", w: 500 },
  "Impacto (texto grande)": { bg: "#ffd60a", fg: "#111111", ac: "#111111", w: 900 },
};
function tplAtual() {
  var d = designAtual();
  if (S.tpl === "Design" && d) return { bg: d.paleta.bg, fg: d.paleta.fg, ac: d.paleta.ac, w: 900 };
  return TEMPLATES[S.tpl] || TEMPLATES["Moderno"];
}
function limpaRoteiro() {
  // tira as cenas [entre colchetes], os títulos de parte (## …) e a linha "Tema:" do modelo
  return String(S.script || "").replace(/\[[^\]]*\]/g, "").split(/\n+/).filter(function (l) { return !/^\s*(##|Tema:)/.test(l); }).map(function (l) {
    return l.replace(/^\s*(GANCHO[^:\n]*:?|DESENVOLVIMENTO:?|FECHAMENTO:?|\d+[.)]\s*)/i, "").trim();
  }).filter(function (l) { return l.length > 3; });
}
function cenasDoRoteiro() {
  var frases = [];
  limpaRoteiro().forEach(function (l) { l.split(/(?<=[.!?])\s+/).forEach(function (f) { if (f.trim()) frases.push(f.trim()); }); });
  var blocos = [], at = "";
  frases.forEach(function (f) { if (at && (at + " " + f).length > 110) { blocos.push(at); at = f; } else at = at ? at + " " + f : f; });
  if (at) blocos.push(at);
  var corpo = blocos.slice(0, 40);
  return [S.title || (S.topic && S.topic[0]) || "Seu vídeo"].concat(corpo, ["Gostou? Veja o próximo vídeo da série."]);
}
function duracoes(cenas) {
  // tempo de leitura: cerca de 2,5 palavras por segundo, mínimo de 4 s por cena
  return cenas.map(function (c) {
    if (window.__SCENE_MS) return window.__SCENE_MS;
    var n = String(c).split(/\s+/).filter(Boolean).length;
    return Math.max(4000, Math.round(n / 2.5 * 1000) + 1200);
  });
}
function ajusta(x, txt, maxW, maxH, ini, peso) {
  var tam = ini, linhas;
  for (; tam > 18; tam -= 2) {
    x.font = peso + " " + tam + "px Arial, sans-serif";
    linhas = quebra(x, txt, maxW);
    if (linhas.every(function (l) { return x.measureText(l).width <= maxW; }) && linhas.length * tam * 1.25 <= maxH) break;
  }
  return { tam: tam, linhas: linhas };
}
/* ---------- Boneco de traços (stick figure) ---------- */
function escolhePose(txt, i, n) {
  if (i === 0 || i === n - 1) return i === 0 ? "acenar" : "festa";
  if (/\?/.test(txt)) return "pensar";
  if (/\b(app|apps|aplicativo|aplicativos|celular|baixe|instale|baixar)\b/i.test(txt)) return "celular";
  if (/!/.test(txt)) return "festa";
  return ["apontar", "andar"][i % 2];
}
function boneco(x, cx, base, h, pose, t, cor, ac, bg, flip) {
  var PI = Math.PI, sn = Math.sin(t * 5), L = h * 0.42, T = h * 0.30, r = h * 0.1, ua = h * 0.19, fa = h * 0.19;
  var legs = [0, 0], A = [PI / 2 - 0.35, PI / 2 - 0.2, PI / 2 + 0.35, PI / 2 + 0.2], bob = Math.sin(t * 2.2) * h * 0.008, jump = 0, dx = 0, tilt = 0;
  if (pose === "andar") { legs = [0.5 * sn, -0.5 * sn]; A = [PI / 2 - 0.5 * sn, PI / 2 - 0.5 * sn + 0.3, PI / 2 + 0.5 * sn, PI / 2 + 0.5 * sn + 0.3]; bob = Math.abs(sn) * h * 0.02; dx = Math.sin(t * 1.3) * h * 0.25; }
  if (pose === "acenar") { A = [-0.5, -1.3 + Math.sin(t * 8) * 0.5, PI / 2 + 0.35, PI / 2 + 0.2]; }
  if (pose === "apontar") { var pu = Math.sin(t * 4) * 0.06; A = [-0.15 + pu, -0.1 + pu, PI / 2 + 0.35, PI / 2 + 0.2]; legs = [0.1, -0.1]; }
  if (pose === "celular") { A = [0.9, -0.5, 0.9, -0.5]; legs = [0.08, -0.08]; }
  if (pose === "pensar") { A = [1.2, -1.75, PI / 2 + 0.35, PI / 2 + 0.2]; legs = [0.1, -0.1]; tilt = Math.sin(t * 2) * 0.08; }
  if (pose === "festa") { jump = Math.abs(Math.sin(t * 5)) * h * 0.12; A = [-1.0, -1.0 - Math.sin(t * 10) * 0.2, -PI + 1.0, -PI + 1.0 + Math.sin(t * 10) * 0.2]; legs = [0.3, -0.3]; }
  x.save();
  x.fillStyle = "rgba(0,0,0,.12)"; x.beginPath(); x.ellipse(cx + dx, base + 2, h * 0.28, h * 0.035, 0, 0, 2 * PI); x.fill();
  x.translate(cx + dx, base); if (flip) x.scale(-1, 1);
  x.lineCap = "round"; x.lineJoin = "round"; x.strokeStyle = cor; x.fillStyle = cor; x.lineWidth = Math.max(4, h * 0.035);
  var hipY = -L - jump - bob, shY = hipY - T, hy = shY - r * 1.35, seg = function (x1, y1, x2, y2) { x.beginPath(); x.moveTo(x1, y1); x.lineTo(x2, y2); x.stroke(); };
  legs.forEach(function (a) { seg(0, hipY, Math.sin(a) * L, hipY + Math.cos(a) * L); });
  seg(0, hipY, 0, shY);
  var maos = [];
  [[A[0], A[1]], [A[2], A[3]]].forEach(function (p) {
    var ex = Math.cos(p[0]) * ua, ey = shY + Math.sin(p[0]) * ua, hx = ex + Math.cos(p[1]) * fa, hyy = ey + Math.sin(p[1]) * fa;
    seg(0, shY, ex, ey); seg(ex, ey, hx, hyy); maos.push([hx, hyy]);
  });
  x.save(); x.translate(0, hy); x.rotate(tilt);
  x.fillStyle = bg; x.beginPath(); x.arc(0, 0, r, 0, 2 * PI); x.fill(); x.stroke();
  x.fillStyle = cor; x.beginPath(); x.arc(r * 0.3, -r * 0.2, r * 0.1, 0, 2 * PI); x.arc(r * 0.7, -r * 0.2, r * 0.1, 0, 2 * PI); x.fill();
  x.lineWidth = Math.max(2, h * 0.018); x.beginPath(); x.arc(r * 0.5, r * 0.15, r * 0.3, 0.15 * PI, 0.85 * PI); x.stroke();
  x.restore();
  if (pose === "celular") {
    var m = maos[0], pw = h * 0.09, ph = h * 0.15;
    x.fillStyle = ac; x.lineWidth = Math.max(3, h * 0.025); x.fillRect(m[0] - pw / 2, m[1] - ph * 0.7, pw, ph); x.strokeRect(m[0] - pw / 2, m[1] - ph * 0.7, pw, ph);
    for (var k = 0; k < 3; k++) {
      var ph2 = (t * 0.6 + k / 3) % 1; x.globalAlpha = 1 - ph2; x.fillStyle = ac;
      x.fillRect(m[0] + (k - 1) * h * 0.1 - h * 0.025, m[1] - ph * 0.7 - ph2 * h * 0.4, h * 0.05, h * 0.05);
    }
    x.globalAlpha = 1;
  }
  if (pose === "pensar") {
    x.save(); x.translate(r * 0.4, hy - r * 2); if (flip) x.scale(-1, 1);
    x.font = "700 " + Math.round(h * 0.2) + "px Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillStyle = ac; x.fillText("?", 0, Math.sin(t * 3) * h * 0.01); x.restore();
  }
  if (pose === "festa") {
    for (var q = 0; q < 14; q++) {
      var f = (t * 0.8 + q * 0.37) % 1, px = (((q * 53) % 100) / 100 - 0.5) * h * 1.5, py = -h * 1.15 + f * h * 1.25;
      x.globalAlpha = 1 - f * 0.6; x.fillStyle = q % 2 ? ac : cor; x.fillRect(px, py, h * 0.035, h * 0.035);
    }
    x.globalAlpha = 1;
  }
  x.restore();
}
function cena(x, W, H, txt, p, total, idx, n, ts) {
  var T = tplAtual(), land = W > H * 1.2, t = ts || 0;
  x.globalAlpha = 1; x.fillStyle = T.bg; x.fillRect(0, 0, W, H);
  // círculos suaves ao fundo, em movimento lento
  x.fillStyle = T.ac;
  for (var c = 0; c < 6; c++) {
    x.globalAlpha = 0.09; x.beginPath();
    x.arc(W * (((c * 37 + 11) % 100) / 100) + Math.sin(t * 0.5 + c) * W * 0.02, H * (((c * 53 + 7) % 100) / 100) + Math.cos(t * 0.4 + c) * H * 0.02, Math.min(W, H) * (0.06 + (c % 3) * 0.04), 0, 6.2832); x.fill();
  }
  x.globalAlpha = 1; x.fillStyle = T.ac; x.fillRect(0, 0, W * 0.025, H);
  var a = Math.min(1, p * 4), f, y0, xt = W * 0.1;
  if (land) { f = ajusta(x, txt, W * 0.5, H * 0.66, W * 0.07, T.w); y0 = H / 2 - (f.linhas.length - 1) * f.tam * 0.625; }
  else { f = ajusta(x, txt, W * 0.8, H * 0.4, W * 0.075, T.w); y0 = H * 0.3 - (f.linhas.length - 1) * f.tam * 0.625; }
  x.globalAlpha = a; x.fillStyle = T.fg; x.textAlign = "left"; x.textBaseline = "middle";
  y0 += (1 - a) * 20;
  f.linhas.forEach(function (l, i) { x.fillText(l, xt, y0 + i * f.tam * 1.25); });
  x.globalAlpha = 1;
  var pose = escolhePose(txt, idx || 0, n || 1);
  if (land) { var h = H * 0.56; x.strokeStyle = T.ac; x.lineWidth = 4; x.beginPath(); x.moveTo(W * 0.62, H * 0.9); x.lineTo(W * 0.98, H * 0.9); x.stroke(); boneco(x, W * 0.8, H * 0.9, h, pose, t, T.fg, T.ac, T.bg, true); }
  else { var h2 = H * (W / H > 0.9 ? 0.34 : 0.33); x.strokeStyle = T.ac; x.lineWidth = 4; x.beginPath(); x.moveTo(W * 0.15, H * 0.94); x.lineTo(W * 0.85, H * 0.94); x.stroke(); boneco(x, W * 0.5, H * 0.94, h2, pose, t, T.fg, T.ac, T.bg, false); }
  x.fillStyle = T.ac; x.fillRect(0, H - 10, W * total, 10);
}
/* ---------- Etapa 7: pacote de publicação ---------- */
function descricao() {
  var c = cenasDoRoteiro().slice(1, -1).slice(0, 2).join(" ");
  var cr = (S.rendered && S.creditos || []).map(function (k) { return "- " + k.titulo + " (" + k.autor + ", " + k.licenca + ", Wikimedia Commons)"; });
  return (c ? c + "\n\n" : "") + "Gostou? Se inscreva no canal e ative o sininho para não perder os próximos vídeos." + (cr.length ? "\n\nImagens de arquivo:\n" + cr.join("\n") : "");
}
function hashtags() {
  var p = String((S.topic && S.topic[0]) || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9\s]/g, "").split(/\s+/).filter(function (w) { return w.length > 4; }).slice(0, 4);
  return p.map(function (w) { return "#" + w; }).concat(["#shorts"]).join(" ");
}
function copiar(id, bt) {
  var el = document.getElementById(id); if (!el) return;
  var ok = function () { bt.textContent = "Copiado"; setTimeout(function () { bt.textContent = "Copiar"; }, 1500); };
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(el.value).then(ok, function () { el.select(); document.execCommand("copy"); ok(); });
  else { el.select(); document.execCommand("copy"); ok(); }
}
function bloco(id, rot, val, linhas) {
  return '<div style="margin-bottom:12px"><div class="row" style="justify-content:space-between"><strong>' + rot + '</strong><button class="btn ghost" onclick="copiar(\'' + id + '\',this)">Copiar</button></div><textarea id="' + id + '" readonly style="min-height:' + linhas * 24 + 'px">' + esc(val) + "</textarea></div>";
}
function marcarPublicado() { S.link = (document.getElementById("lk").value || "").trim(); mark(6); save(); go(7); }
function passo5() {
  carregarArquivos();
  return (VIDEO_FINAL ? '<div class="card"><strong>Seu vídeo</strong>' + playerFinal(300) + "</div>" : "") + '<div class="card"><strong>Pacote de publicação</strong><p class="mut" style="margin:4px 0 12px">Copie e cole no YouTube Studio ou na rede onde for publicar.</p>' +
    bloco("pk_t", "Título", S.title || (S.topic && S.topic[0]) || "", 2) + bloco("pk_d", "Descrição", descricao(), 5) + bloco("pk_h", "Hashtags", hashtags(), 1) + "</div>" +
    '<div class="card"><strong>Onde publicar</strong>' + ["YouTube", "TikTok", "Instagram", "Facebook"].map(function (p) {
      return '<label class="opt"><input type="checkbox" ' + (S.plat[p] ? "checked" : "") + " onchange=\"S.plat['" + p + "']=this.checked?1:0;save()\"> " + p + "</label>";
    }).join("") + '</div><div class="card"><strong>Checklist de qualidade</strong>' +
    ["A música e as imagens têm licença de uso comercial", "Os fatos foram conferidos", "O vídeo traz algo próprio, não é repetido de outro", "O título corresponde ao que o vídeo entrega"].map(function (c) { return '<label class="opt"><input type="checkbox"> ' + c + "</label>"; }).join("") +
    '</div><div class="card"><strong>Link do vídeo publicado</strong><p class="mut" style="margin:4px 0 10px">A publicação automática no YouTube depende de uma aprovação do Google, que ainda vamos pedir. Por enquanto, publique pelo YouTube Studio e cole o link aqui.</p><input id="lk" type="text" placeholder="https://www.youtube.com/watch?v=..." value="' + esc(S.link || "") + '"></div>' +
    '<button class="btn" onclick="marcarPublicado()">Marcar como publicado</button>';
}

/* ---------- Etapa 8: resultados registrados à mão ---------- */
function resSet(k, v) { S.res = S.res || {}; S.res[k] = v === "" ? null : parseFloat(String(v).replace(",", ".")); save(); var l = document.getElementById("leit"); if (l) l.innerHTML = leituraHtml(); }
function leituraHtml() {
  var r = S.res || {}, d = [];
  if (r.ctr != null) d.push(r.ctr < 4 ? "O clique está baixo (menos de 4%). Teste outro título e outra miniatura." : r.ctr >= 8 ? "Ótimo clique (8% ou mais). Guarde este estilo de título e miniatura." : "Clique razoável. Dá para melhorar com um título mais curioso.");
  if (r.ret != null) d.push(r.ret < 35 ? "A retenção está baixa (menos de 35%). Reescreva a abertura: o gancho precisa prometer algo logo nos primeiros 15 segundos." : r.ret >= 50 ? "Boa retenção (50% ou mais). O roteiro prende. Faça uma série com o mesmo tema." : "Retenção média. Corte trechos longos e troque a imagem com mais frequência.");
  if (r.views != null && r.subs != null && r.views > 0) d.push("A cada mil visualizações, você ganhou " + Math.round(r.subs / r.views * 1000) + " inscritos.");
  return d.length ? "<strong>O que os números indicam</strong><ul>" + d.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : '<span class="mut">Preencha os números acima para ver uma leitura simples.</span>';
}
function passo6() {
  var r = S.res || {};
  function campo(k, rot, suf) { return '<div class="card"><label for="r_' + k + '"><strong>' + rot + '</strong></label><input id="r_' + k + '" type="text" inputmode="decimal" value="' + (r[k] == null ? "" : r[k]) + '" oninput="resSet(\'' + k + '\',this.value)"><small>' + suf + "</small></div>"; }
  return '<p class="mut">Veja os números no YouTube Studio, depois que o vídeo tiver alguns dias, e digite aqui. Eles ficam salvos neste projeto.</p><div class="grid">' +
    campo("views", "Visualizações", "total") + campo("ctr", "Cliques (CTR)", "em %") + campo("ret", "Retenção média", "em %") + campo("subs", "Inscritos ganhos", "total") +
    '</div><div class="card" id="leit">' + leituraHtml() + '</div><button class="btn" onclick="novo()">Criar novo vídeo</button>';
}

/* ---------- Depois de desenhar a tela ---------- */
function posDraw() {
  if (S.step === 0) {
    if (!RLIST && !RLOAD) carregarLista();
    else if (RLIST && ABERTO && !RDET[ABERTO] && DLOAD !== ABERTO) carregarNicho(ABERTO);
  }
  if ((S.step >= 1 && S.step <= 5 || S.design) && !DESIGNS) carregarDesigns();
  if (S.step === 3) { drawThumb(); if (document.fonts) Promise.all(["900 40px Montserrat", "italic 900 40px 'Playfair Display'"].map(function (f) { return document.fonts.load(f); })).then(drawThumb, function () {}); }
}
