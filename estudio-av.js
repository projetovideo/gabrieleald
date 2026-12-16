/* Estúdio Guiado: etapa 5 (Áudio: narração) e etapa 6 (Vídeo: o Claude planeja e o navegador grava).
   A narração vem antes do vídeo porque cada cena dura o tempo da frase falada. */

var NARR = null;        // { blob, url, dur, frases: [{ texto, tela, parte, ini, fim }], fonte, voz, hash }
var NARR_CARREGADA = null;
var VIDEO_FINAL = null; // { url, blob, ext, size, hash }
var AUD = null;
function actx() { if (!AUD) AUD = new (window.AudioContext || window.webkitAudioContext)(); return AUD; }
function idProjeto() { if (!S.aid) { S.aid = Math.random().toString(36).slice(2, 10); save(); } return S.aid; }

/* ---------- O que fica guardado no navegador (narração e vídeo pesam demais para o localStorage) ---------- */
function idb() {
  return new Promise(function (ok, err) {
    var r = indexedDB.open("estudio-audio", 1);
    r.onupgradeneeded = function () { r.result.createObjectStore("arquivos"); };
    r.onsuccess = function () { ok(r.result); };
    r.onerror = function () { err(r.error); };
  });
}
async function idbPut(k, v) {
  try { var db = await idb(); await new Promise(function (ok, err) { var t = db.transaction("arquivos", "readwrite"); t.objectStore("arquivos").put(v, k); t.oncomplete = ok; t.onerror = function () { err(t.error); }; }); } catch (e) { console.warn(e); }
}
async function idbGet(k) {
  try { var db = await idb(); return await new Promise(function (ok) { var q = db.transaction("arquivos").objectStore("arquivos").get(k); q.onsuccess = function () { ok(q.result || null); }; q.onerror = function () { ok(null); }; }); } catch (e) { return null; }
}
// carrega a narração e o vídeo salvos deste projeto (uma vez por projeto)
async function carregarArquivos() {
  var id = idProjeto();
  if (NARR_CARREGADA === id) return;
  NARR_CARREGADA = id; NARR = null; VIDEO_FINAL = null;
  var n = await idbGet("narr:" + id), v = await idbGet("video:" + id);
  if (n && n.blob) { NARR = n; NARR.url = URL.createObjectURL(n.blob); }
  if (v && v.blob) { VIDEO_FINAL = v; VIDEO_FINAL.url = URL.createObjectURL(v.blob); }
  if (S.step >= 4) draw();
}
function esquecerArquivos() { NARR = null; VIDEO_FINAL = null; NARR_CARREGADA = null; }

/* ---------- Frases da narração a partir do roteiro ---------- */
function frasesDoRoteiro() {
  var out = [], parte = 0;
  String(S.script || "").split(/\n/).forEach(function (l) {
    l = l.trim();
    if (!l || /^Tema:/.test(l)) return;
    if (/^##/.test(l)) { parte++; return; }
    var telas = [];
    var txt = l.replace(/\[([^\]]*)\]/g, function (_, t) { t = t.trim(); if (t && !/^CONFERIR$/i.test(t)) telas.push(t); return " "; })
      .replace(/^\s*[-–—•]\s*/, "").replace(/\s+/g, " ").trim();
    if (txt.replace(/[^0-9A-Za-zÀ-ÿ]/g, "").length < 2) {
      if (telas.length && out.length) out[out.length - 1].tela = (out[out.length - 1].tela + " " + telas.join(" ")).trim();
      return;
    }
    var ss = txt.match(/[^.!?…]+[.!?…]+["”»)]*|[^.!?…]+$/g) || [txt];
    ss.forEach(function (s) { s = s.trim(); if (s.replace(/[^0-9A-Za-zÀ-ÿ]/g, "").length) out.push({ texto: s, tela: "", parte: parte }); });
    if (telas.length && out.length) out[out.length - 1].tela = telas.join(" ");
  });
  return out.slice(0, 40);
}
function hashTexto(s) { var h = 0; s = String(s); for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return String(h); }
function hashRoteiro() { return hashTexto(frasesDoRoteiro().map(function (f) { return f.texto; }).join("|")); }

/* ---------- Áudio: utilitários ---------- */
function aparar(dados, sr, folga) {
  // corta o silêncio do começo e do fim (folga em segundos)
  var lim = 0.012, a = 0, b = dados.length - 1;
  while (a < b && Math.abs(dados[a]) < lim) a++;
  while (b > a && Math.abs(dados[b]) < lim) b--;
  var f = Math.round((folga || 0.03) * sr);
  return dados.subarray(Math.max(0, a - f), Math.min(dados.length, b + f));
}
function mono(buf) {
  if (buf.numberOfChannels === 1) return buf.getChannelData(0);
  var a = buf.getChannelData(0), b = buf.getChannelData(1), m = new Float32Array(a.length);
  for (var i = 0; i < a.length; i++) m[i] = (a[i] + b[i]) / 2;
  return m;
}
function wav(dados, sr) {
  var v = new DataView(new ArrayBuffer(44 + dados.length * 2));
  function s(o, t) { for (var i = 0; i < t.length; i++) v.setUint8(o + i, t.charCodeAt(i)); }
  s(0, "RIFF"); v.setUint32(4, 36 + dados.length * 2, true); s(8, "WAVE"); s(12, "fmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
  v.setUint32(24, sr, true); v.setUint32(28, sr * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, "data"); v.setUint32(40, dados.length * 2, true);
  for (var i = 0; i < dados.length; i++) { var x = Math.max(-1, Math.min(1, dados[i])); v.setInt16(44 + i * 2, x < 0 ? x * 0x8000 : x * 0x7fff, true); }
  return new Blob([v], { type: "audio/wav" });
}
function normaliza(dados) {
  var p = 0; for (var i = 0; i < dados.length; i++) p = Math.max(p, Math.abs(dados[i]));
  if (p > 0.01) { var g = Math.min(4, 0.89 / p); for (var j = 0; j < dados.length; j++) dados[j] *= g; }
  return dados;
}
async function guardarNarracao(n) {
  if (NARR && NARR.url) URL.revokeObjectURL(NARR.url);
  NARR = n; NARR.url = URL.createObjectURL(n.blob); NARR.hash = hashRoteiro();
  await idbPut("narr:" + idProjeto(), { blob: n.blob, dur: n.dur, frases: n.frases, fonte: n.fonte, voz: n.voz, hash: NARR.hash });
  S.narrOk = 1; save();
}

/* ---------- Vozes prontas: Piper (CC0), geradas no navegador, sem custo ---------- */
var VOZES = [
  { id: "pt_BR-faber-medium", nome: "Faber" },
  { id: "pt_BR-cadu-medium", nome: "Cadu" },
  { id: "pt_BR-jeff-medium", nome: "Jeff" },
];
var PIPER = null, PIPER_VOZ = null, PIPER_SES = null, ONNX_VERSAO = "1.27.0";
async function sessaoVoz(id, aoBaixar) {
  if (!PIPER) {
    PIPER = await import("https://cdn.jsdelivr.net/npm/@mintplex-labs/piper-tts-web@1.0.5/+esm");
    // Cadu e Jeff não estão no espelho padrão da biblioteca: o caminho sobe até o repositório oficial das vozes Piper
    var raiz = "../../../../rhasspy/piper-voices/resolve/main/pt/pt_BR/";
    PIPER.PATH_MAP["pt_BR-cadu-medium"] = raiz + "cadu/medium/pt_BR-cadu-medium.onnx";
    PIPER.PATH_MAP["pt_BR-jeff-medium"] = raiz + "jeff/medium/pt_BR-jeff-medium.onnx";
  }
  if (PIPER_SES && PIPER_VOZ === id) return PIPER_SES;
  PIPER.TtsSession._instance = null; // a biblioteca reaproveita a sessão e não troca o modelo sozinha
  PIPER_SES = new PIPER.TtsSession({
    voiceId: id,
    progress: function (p) { if (aoBaixar && /\.onnx$/.test(p.url) && p.total) aoBaixar(Math.round(p.loaded / p.total * 100)); },
    wasmPaths: { onnxWasm: "https://cdn.jsdelivr.net/npm/onnxruntime-web@" + ONNX_VERSAO + "/dist/", piperData: PIPER.WASM_BASE + ".data", piperWasm: PIPER.WASM_BASE + ".wasm" },
  });
  await PIPER_SES.waitReady;
  PIPER_VOZ = id;
  return PIPER_SES;
}
function avisoAudio(t) { var m = document.getElementById("amsg"); if (m) m.textContent = t; }
var OCUPADO = false;
async function ouvirAmostra(id) {
  if (OCUPADO) return;
  OCUPADO = true;
  try {
    avisoAudio("Carregando a voz " + id.split("-")[1] + "… na primeira vez ela é baixada (cerca de 60 MB) e fica guardada no navegador.");
    var ses = await sessaoVoz(id, function (p) { avisoAudio("Baixando a voz: " + p + "%"); });
    var f = frasesDoRoteiro()[0];
    var b = await ses.predict(f ? f.texto : "Olá! Esta é uma amostra da minha voz.");
    new Audio(URL.createObjectURL(b)).play();
    avisoAudio("Tocando a amostra.");
  } catch (e) { console.error(e); avisoAudio("Não foi possível carregar a voz: " + (e.message || e) + ". Confira a internet e tente de novo."); }
  OCUPADO = false;
}
async function gerarNarracao() {
  if (OCUPADO) return;
  var fr = frasesDoRoteiro();
  if (!fr.length) { aviso("Escreva ou gere o roteiro na etapa 3."); return; }
  OCUPADO = true; var bt = document.getElementById("bnarr"); if (bt) bt.disabled = true;
  try {
    var id = S.voz && S.voz.id || VOZES[0].id;
    avisoAudio("Carregando a voz…");
    var ses = await sessaoVoz(id, function (p) { avisoAudio("Baixando a voz: " + p + "% (só na primeira vez)."); });
    var ctx = actx(), pedacos = [], sr = ctx.sampleRate;
    for (var i = 0; i < fr.length; i++) {
      avisoAudio("Narrando a frase " + (i + 1) + " de " + fr.length + "…");
      var b = await ses.predict(fr[i].texto);
      var buf = await ctx.decodeAudioData(await b.arrayBuffer());
      pedacos.push(aparar(mono(buf), buf.sampleRate, 0.02));
    }
    // junta as frases: pausa curta entre frases e um pouco maior quando muda a parte do roteiro
    var t = 0.25, tot = Math.round(t * sr), tempos = [];
    pedacos.forEach(function (p, i) {
      var pausa = i < pedacos.length - 1 ? (fr[i + 1].parte !== fr[i].parte ? 0.38 : 0.16) : 0.6;
      tempos.push([t, t + p.length / sr]);
      t += p.length / sr + pausa; tot += p.length + Math.round(pausa * sr);
    });
    var tudo = new Float32Array(tot), o = Math.round(0.25 * sr);
    pedacos.forEach(function (p, i) { tudo.set(p, o); o += p.length + Math.round((i < pedacos.length - 1 ? (fr[i + 1].parte !== fr[i].parte ? 0.38 : 0.16) : 0.6) * sr); });
    normaliza(tudo);
    await guardarNarracao({ blob: wav(tudo, sr), dur: tot / sr, fonte: "pronta", voz: id.split("-")[1], frases: fr.map(function (f, i) { return Object.assign({}, f, { ini: tempos[i][0], fim: tempos[i][1] }); }) });
    avisoAudio("Narração pronta: " + Math.round(tot / sr) + " segundos.");
    draw();
  } catch (e) { console.error(e); avisoAudio("Não foi possível narrar: " + (e.message || e) + "."); }
  OCUPADO = false; if (bt) bt.disabled = false;
}

/* ---------- A voz da própria pessoa: arquivo enviado ou gravado no navegador ---------- */
// Sem o tempo de cada palavra, estima o começo de cada frase pelo tamanho do texto e encosta a estimativa na pausa mais próxima da gravação.
function temposPorPausas(dados, sr, fr) {
  var jan = Math.round(sr * 0.02), env = [];
  for (var i = 0; i + jan <= dados.length; i += jan) { var s = 0; for (var k = i; k < i + jan; k++) s += dados[k] * dados[k]; env.push(Math.sqrt(s / jan)); }
  var ord = env.slice().sort(function (a, b) { return a - b; }), lim = Math.max(0.008, ord[Math.floor(ord.length * 0.2)] * 2.5);
  var pausas = [], ini = -1;
  env.forEach(function (v, j) {
    if (v < lim) { if (ini < 0) ini = j; }
    else { if (ini >= 0 && j - ini >= 9) pausas.push({ a: ini * 0.02, b: j * 0.02, m: (ini + j) / 2 * 0.02 }); ini = -1; }
  });
  var dur = dados.length / sr, pesos = fr.map(function (f) { return f.texto.length + 6; }), soma = pesos.reduce(function (a, b) { return a + b; }, 0);
  var cortes = [0], acc = 0, usado = -1;
  for (var q = 0; q < fr.length - 1; q++) {
    acc += pesos[q]; var est = acc / soma * dur, melhor = null;
    pausas.forEach(function (p, n) { if (n > usado && Math.abs(p.m - est) < 1.5 && p.m > cortes[cortes.length - 1] + 0.4 && (!melhor || Math.abs(p.m - est) < Math.abs(melhor.p.m - est))) melhor = { p: p, n: n }; });
    if (melhor) { usado = melhor.n; cortes.push(melhor.p.b - 0.05); } else cortes.push(Math.max(est, cortes[cortes.length - 1] + 0.4));
  }
  return fr.map(function (f, i) { return Object.assign({}, f, { ini: cortes[i], fim: i < fr.length - 1 ? cortes[i + 1] : dur }); });
}
async function usarVozPropria(blob, origem) {
  var fr = frasesDoRoteiro();
  if (!fr.length) { aviso("Escreva ou gere o roteiro na etapa 3."); return; }
  if (!blob || !blob.size) return;
  if (blob.size > 60 * 1048576) { aviso("O arquivo passa de 60 MB. Envie um áudio menor (MP3 ou M4A)."); return; }
  try {
    avisoAudio("Lendo o áudio…");
    var ctx = actx(), buf = await ctx.decodeAudioData(await blob.arrayBuffer()), sr = buf.sampleRate;
    var d = normaliza(Float32Array.from(aparar(mono(buf), sr, 0.15)));
    var tudo = new Float32Array(d.length + Math.round(0.6 * sr)); tudo.set(d, 0);
    if (tudo.length / sr < 3) { avisoAudio("O áudio ficou curto demais. Grave a narração do roteiro inteiro."); return; }
    await guardarNarracao({ blob: wav(tudo, sr), dur: tudo.length / sr, fonte: "propria", voz: origem, frases: temposPorPausas(tudo, sr, fr) });
    avisoAudio("Sua narração está pronta: " + Math.round(tudo.length / sr) + " segundos.");
    draw();
  } catch (e) { console.error(e); avisoAudio("Não consegui ler este arquivo. Use MP3, M4A, WAV ou OGG."); }
}
var GRAV = null;
async function gravarVoz() {
  if (GRAV) { GRAV.stop(); return; }
  try {
    var st = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
    var partes = [], r = new MediaRecorder(st);
    r.ondataavailable = function (e) { if (e.data.size) partes.push(e.data); };
    r.onstop = function () { st.getTracks().forEach(function (t) { t.stop(); }); GRAV = null; usarVozPropria(new Blob(partes, { type: r.mimeType }), "gravada"); };
    r.start(); GRAV = r;
    var b = document.getElementById("bgrav"); if (b) b.textContent = "Parar gravação";
    var tp = document.getElementById("tele"); if (tp) tp.style.display = "block";
    avisoAudio("Gravando… leia o roteiro com calma, com uma pausa curta entre as frases.");
  } catch (e) { avisoAudio("Não consegui usar o microfone. Permita o acesso ao microfone no navegador ou envie um arquivo de áudio."); }
}
function escolherVoz(id) { S.voz = { id: id }; save(); draw(); }

function passoAudio() {
  carregarArquivos();
  var fr = frasesDoRoteiro(), atual = S.voz && S.voz.id || VOZES[0].id;
  if (!fr.length) return '<div class="card">Escreva ou gere o roteiro na etapa 3 antes da narração.</div>';
  var palavras = fr.map(function (f) { return f.texto; }).join(" ").split(/\s+/).length;
  var h = '<div class="card"><strong>Voz pronta</strong><p class="mut" style="margin:4px 0 12px">Vozes em português do Brasil, geradas no seu navegador, de graça e com licença livre (CC0). Na primeira vez cada voz é baixada e fica guardada.</p><div class="grid">';
  VOZES.forEach(function (v) {
    var sel = v.id === atual;
    h += '<div class="card" style="margin:0;' + (sel ? "border:2px solid var(--acc);background:var(--accs)" : "") + '"><label class="row" style="gap:8px;cursor:pointer"><input type="radio" name="voz" ' + (sel ? "checked" : "") + ' onchange="escolherVoz(\'' + v.id + '\')" style="accent-color:var(--acc)"><strong>' + esc(v.nome) + '</strong></label><button class="btn ghost" style="margin-top:10px" onclick="ouvirAmostra(\'' + v.id + '\')">Ouvir amostra</button></div>';
  });
  h += '</div><div class="row" style="margin-top:14px"><button class="btn" id="bnarr" onclick="gerarNarracao()">Narrar o roteiro com esta voz</button><small>' + fr.length + " frases, cerca de " + palavras + " palavras.</small></div></div>";
  h += '<div class="card"><strong>Sua própria voz</strong><p class="mut" style="margin:4px 0 12px">Envie a narração gravada no celular ou grave aqui. Leia o roteiro na ordem, com uma pausa curta entre as frases: é pelas pausas que as cenas acompanham a sua fala.</p>' +
    '<div class="row"><label class="btn ghost" style="cursor:pointer">Enviar arquivo de áudio<input type="file" accept="audio/*" style="display:none" onchange="usarVozPropria(this.files[0],\'enviada\')"></label><button class="btn ghost" id="bgrav" onclick="gravarVoz()">' + (GRAV ? "Parar gravação" : "Gravar pelo microfone") + "</button></div>" +
    '<div id="tele" class="card" style="display:' + (GRAV ? "block" : "none") + ';margin:12px 0 0;max-height:220px;overflow:auto;font-size:18px;line-height:1.6">' + fr.map(function (f) { return esc(f.texto); }).join("<br>") + "</div></div>";
  h += '<p id="amsg" class="mut" role="status" style="min-height:24px"></p>';
  if (NARR) {
    var velho = NARR.hash !== hashRoteiro();
    h += '<div class="card" style="border-color:var(--acc)"><strong>Narração do vídeo</strong><p class="mut" style="margin:4px 0 8px">' + (NARR.fonte === "pronta" ? "Voz pronta: " + esc(NARR.voz) : "Sua voz (" + esc(NARR.voz) + ")") + " · " + Math.round(NARR.dur) + " segundos · " + NARR.frases.length + " cenas</p>" +
      '<audio controls src="' + NARR.url + '" style="width:100%"></audio>' +
      (velho ? '<p class="chip" style="margin-top:10px">O roteiro mudou depois desta narração. Narre de novo para o vídeo acompanhar o texto novo.</p>' : "") + "</div>";
  }
  h += '<div class="card"><strong>Música</strong><p class="mut" style="margin:4px 0 0">O vídeo sai só com a narração. Música precisa de licença comercial: se quiser, junte uma faixa da Biblioteca de áudio do YouTube no editor, mantendo o volume baixo.</p></div>';
  return h;
}
function narracaoValida() { return !!(NARR && NARR.frases && NARR.frases.length && NARR.hash === hashRoteiro()); }

/* ---------- Vídeo: o Claude planeja as cenas; colagem.js monta quadro a quadro ---------- */
var GRAVANDO = false;
function avisoVideo(t) { var m = document.getElementById("vmsg"); if (m) m.textContent = t; }
function easeOut(x) { x = Math.max(0, Math.min(1, x)); return 1 - Math.pow(1 - x, 3); }
function cnv(w, h) { var c = document.createElement("canvas"); c.width = w; c.height = h; return c; }

// fundo "museu": marrom quase preto, foco de luz no centro-alto, vinheta e grão de papel
function fundoMuseu(W, H) {
  var c = cnv(W, H), x = c.getContext("2d");
  x.fillStyle = "#191411"; x.fillRect(0, 0, W, H);
  var g = x.createRadialGradient(W / 2, H * 0.36, 0, W / 2, H * 0.4, H * 0.62);
  g.addColorStop(0, "#4a3e35"); g.addColorStop(0.45, "#2f2721"); g.addColorStop(1, "#140f0c");
  x.fillStyle = g; x.fillRect(0, 0, W, H);
  var img = x.getImageData(0, 0, W, H), d = img.data;
  for (var i = 0; i < d.length; i += 4) { var n = (Math.random() - 0.5) * 14; d[i] += n; d[i + 1] += n; d[i + 2] += n; }
  x.putImageData(img, 0, 0);
  return c;
}
function retica(x, w, h, alfa) {
  // pontos de meio-tom por cima do desenho, para parecer recorte impresso
  x.save(); x.globalCompositeOperation = "source-atop"; x.fillStyle = "rgba(20,14,10," + alfa + ")";
  for (var y = 0; y < h; y += 7) for (var xx = (y / 7) % 2 ? 3.5 : 0; xx < w; xx += 7) { x.beginPath(); x.arc(xx, y, 1.3, 0, 6.2832); x.fill(); }
  x.restore();
}
function numeroPt(s) { var n = Number(String(s).replace(/\./g, "").replace(",", ".")); return isFinite(n) ? n : null; }
function blocosLegenda(f) {
  // legenda em blocos de até 4 palavras, trocados no ritmo da fala
  var w = f.texto.split(/\s+/).filter(Boolean), bl = [], at = [];
  w.forEach(function (p) { at.push(p); if (at.length >= 4 || at.join(" ").length > 20 || /[.,!?;:…]$/.test(p) && at.length >= 2) { bl.push(at.join(" ")); at = []; } });
  if (at.length) bl.push(at.join(" "));
  var tot = bl.reduce(function (a, b) { return a + b.length + 2; }, 0), t = f.ini, d = Math.max(0.3, f.fim - f.ini);
  return bl.map(function (b) { var ini = t; t += (b.length + 2) / tot * d; return { txt: b, ini: ini, fim: t }; });
}
function pilula(x, txt, cx, cy, tam) {
  x.font = "800 " + tam + "px Figtree, Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle";
  var w = x.measureText(txt).width + tam * 0.6, h = tam * 1.45;
  x.fillStyle = "rgba(22,17,12,.88)"; x.beginPath(); x.roundRect(cx - w / 2, cy - h / 2, w, h, tam * 0.16); x.fill();
  x.fillStyle = "#F8DC00"; x.fillText(txt, cx, cy + tam * 0.04);
}
function circuloMao(x, cx, cy, rx, ry, p) {
  if (p <= 0) return;
  x.save(); x.strokeStyle = "rgba(255,255,255,.92)"; x.lineWidth = Math.max(3, rx * 0.025); x.lineCap = "round"; x.beginPath();
  var fim = p * 6.2832 * 1.08;
  for (var a = 0; a <= fim; a += 0.05) { var k = 1 + Math.sin(a * 3) * 0.025 + a * 0.012; var X = cx + Math.cos(a - 1.9) * rx * k, Y = cy + Math.sin(a - 1.9) * ry * k; if (a === 0) x.moveTo(X, Y); else x.lineTo(X, Y); }
  x.stroke(); x.restore();
}
function etiquetaPapel(x, txt, cx, cy, tam, rot) {
  x.save(); x.translate(cx, cy); x.rotate(rot); x.font = "700 " + tam + "px 'Courier Prime', 'Courier New', monospace"; x.textAlign = "center"; x.textBaseline = "middle";
  var w = x.measureText(txt).width + tam * 1.2, h = tam * 1.8;
  x.shadowColor = "rgba(0,0,0,.5)"; x.shadowBlur = tam * 0.5; x.shadowOffsetY = tam * 0.2; x.fillStyle = "#f3ecd9"; x.fillRect(-w / 2, -h / 2, w, h);
  x.shadowColor = "transparent"; x.fillStyle = "#1b1712"; x.fillText(txt, 0, tam * 0.06); x.restore();
}
// cena de texto simples, para os outros designs (usa o desenho que já existia)
function desenharSimples(x, W, H, t, fr, dur) {
  var i = 0; while (i < fr.length - 1 && t >= fr[i + 1].ini) i++;
  var ini = i === 0 ? 0 : fr[i].ini, fim = i < fr.length - 1 ? fr[i + 1].ini : dur;
  cena(x, W, H, fr[i].texto, (t - ini) / Math.max(0.5, fim - ini), t / dur, i, fr.length, t - ini);
}
function tipoGravacao() {
  var tipos = ["video/mp4;codecs=avc1.42E01F,mp4a.40.2", "video/mp4", "video/webm;codecs=vp9,opus", "video/webm;codecs=vp8,opus", "video/webm"];
  return tipos.filter(function (t) { return window.MediaRecorder && MediaRecorder.isTypeSupported(t); })[0] || "";
}
async function gravarComNarracao(W, H, desenhar, aoAndar) {
  var ctx = actx(); if (ctx.state === "suspended") await ctx.resume();
  var buf = await ctx.decodeAudioData(await NARR.blob.arrayBuffer()), dur = buf.duration;
  var c = cnv(W, H), x = c.getContext("2d");
  var destino = ctx.createMediaStreamDestination(), fonte = ctx.createBufferSource(); fonte.buffer = buf; fonte.connect(destino);
  var stream = new MediaStream(c.captureStream(30).getVideoTracks().concat(destino.stream.getAudioTracks()));
  var tipo = tipoGravacao(), rec = new MediaRecorder(stream, tipo ? { mimeType: tipo, videoBitsPerSecond: 6000000, audioBitsPerSecond: 160000 } : {}), partes = [];
  return new Promise(function (ok, err) {
    rec.ondataavailable = function (e) { if (e.data && e.data.size) partes.push(e.data); };
    rec.onerror = function (e) { err(e.error || new Error("Falha ao gravar.")); };
    rec.onstop = function () { var mime = (rec.mimeType || tipo || "video/webm").split(";")[0], b = new Blob(partes, { type: mime }); ok({ blob: b, ext: /mp4/.test(mime) ? "mp4" : "webm", size: b.size }); };
    desenhar(x, 0, dur);
    rec.start(500);
    var t0 = ctx.currentTime + 0.12; fonte.start(t0);
    var iv = setInterval(function () {
      var t = ctx.currentTime - t0;
      if (t >= dur) { clearInterval(iv); desenhar(x, dur, dur); setTimeout(function () { rec.stop(); }, 300); return; }
      desenhar(x, Math.max(0, t), dur);
      if (aoAndar) aoAndar(Math.round(Math.max(0, t) / dur * 100));
    }, 1000 / 30);
  });
}
async function pedirPlano() {
  if (!SB) throw new Error("Entre na sua conta para gerar o vídeo.");
  var ses = await SB.auth.getSession(); if (!ses.data.session) throw new Error("Sua sessão expirou. Entre de novo.");
  // a API dirige até 40 frases por pedido: o vídeo longo vai em trechos, na ordem
  var fr = NARR.frases.map(function (f) { return { texto: f.texto, tela: f.tela }; }), B = 40, cenas = [], versao = 1, n = Math.ceil(fr.length / B);
  for (var k = 0; k < n; k++) {
    if (n > 1) avisoVideo("O Claude está dirigindo as cenas: trecho " + (k + 1) + " de " + n + "… cada trecho leva de 1 a 3 minutos.");
    var r = await fetch("/api/video", { method: "POST", headers: { "content-type": "application/json", authorization: "Bearer " + ses.data.session.access_token },
      body: JSON.stringify({ tema: S.topic && S.topic[0], titulo: S.title, design: S.design, formato: formatoVideo(), parte: n > 1 ? (k + 1) + " de " + n : "", frases: fr.slice(k * B, (k + 1) * B) }) });
    var d = await r.json().catch(function () { return {}; });
    if (!r.ok || !d.cenas) throw new Error(d.erro || "Erro ao planejar o vídeo.");
    cenas = cenas.concat(d.cenas); versao = d.versao || 1;
  }
  return { cenas: cenas, hash: NARR.hash, design: S.design, versao: versao };
}
async function criarVideo(novoPlano) {
  if (GRAVANDO) return;
  if (!narracaoValida()) { aviso("Faça a narração na etapa Áudio antes do vídeo."); return; }
  var offline = podeCodificar();
  if (!offline && (!window.MediaRecorder || !HTMLCanvasElement.prototype.captureStream)) { aviso("Este navegador não cria vídeo. Use o Chrome ou o Edge no computador."); return; }
  GRAVANDO = true; draw();
  try {
    var colagem = S.design === "documentario-colagem", v;
    if (document.fonts) await Promise.all(["800 40px Figtree", "700 40px Figtree", "600 40px Figtree", "700 40px 'Courier Prime'", "italic 400 40px 'Instrument Serif'", "italic 900 40px 'Playfair Display'"].map(function (f) { return document.fonts.load(f); })).catch(function () {});
    if (colagem) {
      if (!offline) throw new Error("o vídeo de colagem precisa do Chrome ou do Edge atualizados no computador");
      if (novoPlano || !S.plano || S.plano.hash !== NARR.hash || S.plano.design !== S.design || S.plano.versao !== 2) {
        avisoVideo("O Claude está dirigindo as cenas (fotos de arquivo, desenhos, fichas e etiquetas)… leva de 1 a 3 minutos.");
        S.plano = await pedirPlano(); save();
      }
      v = await renderizarColagem(S.plano, avisoVideo);
    } else if (offline) {
      if (novoPlano || !S.plano || S.plano.hash !== NARR.hash || S.plano.design !== S.design || S.plano.versao !== 3) {
        avisoVideo("O Claude está dirigindo as cenas (b-roll, personagens 2D e 3D, microfone, fichas)… leva de 1 a 3 minutos.");
        S.plano = await pedirPlano(); save();
      }
      v = await renderizarCenas(S.plano, avisoVideo);
    } else {
      var f = formatoVideo();
      var dim = { "16:9": [1280, 720], "9:16": [720, 1280], "1:1": [900, 900], "4:5": [864, 1080] }[f] || [720, 1280], W = dim[0], H = dim[1];
      var desenhar = function (x, t) { desenharSimples(x, W, H, t, NARR.frases, NARR.dur); };
      if (offline) v = await codificarVideo(W, H, desenhar, NARR.dur, [], false, avisoVideo);
      else {
        avisoVideo("Gravando o vídeo com a narração… mantenha esta aba aberta e visível.");
        v = await gravarComNarracao(W, H, function (x, t, dur) { desenhar(x, t); }, function (p) { avisoVideo("Gravando: " + p + "%. Mantenha esta aba aberta e visível."); });
        v.w = W; v.h = H;
      }
    }
    if (VIDEO_FINAL && VIDEO_FINAL.url) URL.revokeObjectURL(VIDEO_FINAL.url);
    VIDEO_FINAL = { blob: v.blob, ext: v.ext, size: v.size, hash: NARR.hash, url: URL.createObjectURL(v.blob), w: v.w, h: v.h };
    await idbPut("video:" + idProjeto(), { blob: v.blob, ext: v.ext, size: v.size, hash: NARR.hash, w: v.w, h: v.h });
    S.rendered = 1; save();
  } catch (e) { console.error(e); GRAVANDO = false; draw(); avisoVideo("Não foi possível criar o vídeo: " + (e.message || "erro desconhecido") + "."); return; }
  GRAVANDO = false; draw();
}
function playerFinal(largura) {
  if (!VIDEO_FINAL) return "";
  var vert = (VIDEO_FINAL.h || 1280) > (VIDEO_FINAL.w || 720);
  return '<video controls playsinline src="' + VIDEO_FINAL.url + '" style="width:100%;max-width:' + (vert ? largura || 320 : 640) + 'px;display:block;margin:10px 0;border-radius:12px;background:#000"></video>' +
    '<a class="btn" href="' + VIDEO_FINAL.url + '" download="' + esc(((S.title || (S.topic && S.topic[0]) || "video").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]+/g, "-").slice(0, 50)) || "video") + "." + VIDEO_FINAL.ext + '">Baixar vídeo (' + (VIDEO_FINAL.size / 1048576).toFixed(1) + " MB, " + VIDEO_FINAL.ext.toUpperCase() + ")</a>";
}
function creditosHtml() {
  var c = S.creditos || []; if (!c.length) return "";
  return '<details style="margin-top:8px"><summary class="mut">Imagens de arquivo usadas (' + c.length + ")</summary><ul class=\"mut\" style=\"margin:6px 0 0;padding-left:18px\">" +
    c.map(function (k) { return '<li><a href="' + esc(k.pagina) + '" target="_blank" rel="noopener">' + esc(k.titulo) + "</a>, " + esc(k.autor) + " (" + esc(k.licenca) + ")</li>"; }).join("") + "</ul><small class=\"mut\">Os créditos já vão na descrição da etapa Publicar.</small></details>";
}
function passoVideo() {
  carregarArquivos();
  var d = designAtual(), colagem = S.design === "documentario-colagem", h = "";
  if (!narracaoValida()) return '<div class="card">Faça a narração na etapa Áudio primeiro: o tempo de cada cena segue a voz.</div>';
  h += '<div class="card"><strong>' + (colagem ? "O Claude monta o vídeo de colagem" : "O Claude monta o vídeo no design " + esc(d ? d.nome : "")) + "</strong>" +
    (colagem ? '<p class="mut" style="margin:4px 0 0">O Claude dirige as ' + NARR.frases.length + ' frases da narração: em cada uma escolhe uma foto de arquivo real (domínio público, do Wikimedia Commons), um desenho de linha branca, um documento ou um texto de efeito, e prende fichas de ano, etiquetas e números às palavras. O seu navegador monta quadro a quadro em 1080×1920, com trilha e efeitos sonoros, sem travar.</p>'
      : '<p class="mut" style="margin:4px 0 0">O Claude dirige as ' + NARR.frases.length + ' frases da narração: em cada uma escolhe o fundo (b-roll de arquivo real em domínio público, personagem 2D em cartoon ou cena 3D com câmera selfie, close, plano ou órbita), o personagem, a expressão e o que ele segura, e prende microfone, ficha de lugar e ano, nome e títulos às palavras. O seu navegador monta quadro a quadro, com trilha e efeitos.</p>') +
    '<p class="mut" style="margin:8px 0 0">Vídeo de ' + Math.round(NARR.dur) + " segundos. A montagem leva de 1 a 3 minutos e pode continuar em outra aba.</p></div>";
  h += '<div class="row"><button class="btn" id="bvid" onclick="criarVideo(false)"' + (GRAVANDO ? " disabled" : "") + ">" + (VIDEO_FINAL ? "Montar de novo" : "Criar vídeo com o Claude") + "</button>" +
    (S.plano && VIDEO_FINAL ? '<button class="btn ghost" onclick="criarVideo(true)"' + (GRAVANDO ? " disabled" : "") + ">Pedir cenas novas ao Claude</button>" : "") + "</div>";
  h += '<p id="vmsg" class="mut" role="status" style="min-height:24px;margin-top:10px"></p>';
  if (VIDEO_FINAL) {
    h += '<div class="card"><strong>Seu vídeo</strong>' + (VIDEO_FINAL.hash !== NARR.hash ? '<p class="chip" style="margin-top:8px">A narração mudou depois deste vídeo. Grave de novo.</p>' : "") + playerFinal(320) + creditosHtml() + "</div>";
  } else if (S.rendered) h += '<div class="card"><small>O vídeo deste projeto foi feito em outro navegador. Grave de novo para vê-lo aqui.</small></div>';
  return h;
}
