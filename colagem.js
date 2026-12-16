/* Estúdio Guiado: motor do "documentário de colagem" e codificador de vídeo quadro a quadro.
   O vídeo NÃO é gravado em tempo real: cada quadro é desenhado num canvas 1080×1920 e entregue ao
   VideoEncoder (WebCodecs); o áudio (narração + trilha sintetizada + efeitos) é mixado num
   OfflineAudioContext e codificado em AAC; o mp4-muxer junta tudo num MP4. Por isso não trava.
   Usa de estudio-av.js: NARR, easeOut, cnv, fundoMuseu, retica, pilula, circuloMao, etiquetaPapel, numeroPt, actx. */
var FPS = 30;
var MUXER_URL = "https://cdn.jsdelivr.net/npm/mp4-muxer@5.2.2/+esm";
var AMARELO = "#F8DC00";

function lim(v, a, b) { return Math.max(a, Math.min(b, v)); }
function easeQ(x) { x = lim(x, 0, 1); return 1 - Math.pow(1 - x, 4); }

/* ---------- tempo de cada palavra (estimado pelo tamanho, dentro do tempo medido da frase) ---------- */
function temposPalavras(f) {
  var w = f.texto.split(/\s+/).filter(Boolean), tot = w.reduce(function (a, p) { return a + p.length + 2; }, 0), t = f.ini, d = Math.max(0.3, f.fim - f.ini);
  return w.map(function (p) { var ini = t; t += (p.length + 2) / tot * d; return ini; });
}

/* ---------- b-roll: fotos de arquivo com licença livre (Wikimedia Commons, via /api/broll) ---------- */
async function buscarFotos(q, recorte) {
  if (!q) return [];
  try { var r = await fetch("/api/broll?q=" + encodeURIComponent(q) + (recorte ? "&tipo=recorte" : "")); var d = await r.json(); return d.fotos || []; } catch (e) { return []; }
}
// a foto só vale se o título dela tiver alguma palavra específica da busca (evita foto sem relação com a frase)
var GENERICAS = /^(portrait|photo|photograph|picture|image|old|antique|vintage|historic|historical|early|century|black|white|the|and|with|from|of|in|on|at|for|circa|view)$/;
var PROIBIDAS = /\b(apple|iwatch|smart ?watch|samsung|google|logo|icon|emoji|clip ?art|cartoon|vector|nike|coca|disney)\b/i;
function relevantes(fotos, q) {
  fotos = (fotos || []).filter(function (f) { return !PROIBIDAS.test(f.titulo + " " + f.pagina); });
  var chaves = String(q || "").toLowerCase().split(/[^a-z0-9à-ú-]+/).filter(function (w) { return w.length >= 3 && !/^[0-9]+$/.test(w) && !GENERICAS.test(w); });
  if (!chaves.length) return fotos;
  return fotos.map(function (f, n) { var t = String(f.titulo + " " + f.pagina).toLowerCase(); return { f: f, n: n, s: chaves.filter(function (k) { return t.indexOf(k) >= 0 || t.indexOf(k.replace(/-/g, " ")) >= 0 || t.indexOf(k.replace(/-/g, "_")) >= 0 || t.split(/[^a-z0-9]+/).some(function (w) { return w.length >= 5 && k.indexOf(w) >= 0; }); }).length }; })
    .filter(function (o) { return o.s >= Math.ceil(chaves.length / 2); }).sort(function (a, b) { return b.s - a.s || a.n - b.n; }).map(function (o) { return o.f; });
}
function carregarFoto(url) {
  return new Promise(function (ok) {
    var img = new Image(); img.crossOrigin = "anonymous";
    img.onload = function () { ok(img); }; img.onerror = function () { ok(null); };
    img.src = url;
  });
}
function sepia(img, w, h, forte, sx, sy, sw, sh) {
  var c = cnv(w, h), x = c.getContext("2d");
  x.filter = "grayscale(1) sepia(" + (forte * 0.3) + ") contrast(1.1) brightness(.98)";
  if (sw) x.drawImage(img, sx, sy, sw, sh, 0, 0, w, h); else x.drawImage(img, 0, 0, w, h);
  x.filter = "none"; retica(x, w, h, 0.07);
  return c;
}
function capa(img, w, h, foco) { // recorte "cover" (foco: 0 = topo, 0.5 = centro)
  var r = Math.max(w / img.width, h / img.height), sw = w / r, sh = h / r;
  return [(img.width - sw) / 2, (img.height - sh) * (foco == null ? 0.5 : foco), sw, sh];
}
function fotoCartao(img, W, H) {
  var mw = W * 0.88, mh = H * 0.46, r = Math.min(mw / img.width, mh / img.height), w = Math.round(img.width * r), h = Math.round(img.height * r);
  var b = Math.round(Math.max(w, h) * 0.035), p = Math.round(W * 0.05), c = cnv(w + b * 2 + p * 2, h + b * 2 + p * 2), x = c.getContext("2d");
  x.save(); x.shadowColor = "rgba(0,0,0,.6)"; x.shadowBlur = W * 0.035; x.shadowOffsetY = W * 0.018; x.fillStyle = "#f1eadb"; x.fillRect(p, p, w + b * 2, h + b * 2); x.restore();
  x.drawImage(sepia(img, w, h, 0.55), p + b, p + b);
  return { img: c, bw: w + b * 2, bh: h + b * 2 };
}
function fotoDisco(img, W) {
  var D = Math.round(W * 0.62), m = Math.round(W * 0.06), c = cnv(D + m * 2, D + m * 2), x = c.getContext("2d"), cx = c.width / 2;
  x.save(); x.shadowColor = "rgba(0,0,0,.55)"; x.shadowBlur = W * 0.03; x.shadowOffsetY = W * 0.015;
  x.fillStyle = "#d8c7a4"; x.beginPath(); x.arc(cx, cx, D / 2 + m * 0.75, 0, 6.2832); x.fill(); x.restore();
  var k = capa(img, D, D, 0.2), f = sepia(img, D, D, 0.6, k[0], k[1], k[2], k[3]);
  x.save(); x.beginPath(); x.arc(cx, cx, D / 2, 0, 6.2832); x.clip(); x.drawImage(f, cx - D / 2, cx - D / 2); x.restore();
  x.strokeStyle = "#f4efe3"; x.lineWidth = W * 0.012; x.beginPath(); x.arc(cx, cx, D / 2, 0, 6.2832); x.stroke();
  return { img: c, bw: D + m * 1.5, bh: D + m * 1.5 };
}
function fotoFaixa(img, W) {
  var w = W, h = Math.round(W * 0.78), k = capa(img, w, h, 0.4), f = sepia(img, w, h, 0.4, k[0], k[1], k[2], k[3]), x = f.getContext("2d");
  // bordas de cima e de baixo somem no fundo escuro
  var g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(0.1, "#000"); g.addColorStop(0.9, "#000"); g.addColorStop(1, "rgba(0,0,0,0)");
  x.globalCompositeOperation = "destination-in"; x.fillStyle = g; x.fillRect(0, 0, w, h);
  return { img: f, bw: w * 0.86, bh: h };
}

// objeto sem fundo: o PNG precisa ter fundo transparente e não ser só um traço escuro (sumiria no fundo)
function recorteBom(img) {
  var n = 96, c = cnv(n, n), x = c.getContext("2d"); x.drawImage(img, 0, 0, n, n);
  var d; try { d = x.getImageData(0, 0, n, n).data; } catch (e) { return false; }
  var transp = 0, opaco = 0, lum = 0, cantos = 0;
  for (var i = 0; i < n * n; i++) { var a = d[i * 4 + 3]; if (a < 20) transp++; else if (a > 200) { opaco++; lum += (d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11) / 255; } }
  [0, n - 1, n * (n - 1), n * n - 1].forEach(function (k) { cantos += d[k * 4 + 3]; });
  return transp / (n * n) > 0.2 && opaco / (n * n) > 0.15 && lum / Math.max(1, opaco) > 0.2 && cantos < 160;
}
function aparaTransparente(img) {
  var c = cnv(img.width, img.height), x = c.getContext("2d"); x.drawImage(img, 0, 0);
  var d = x.getImageData(0, 0, c.width, c.height).data, x0 = c.width, y0 = c.height, x1 = 0, y1 = 0;
  for (var y = 0; y < c.height; y += 2) for (var xx = 0; xx < c.width; xx += 2) if (d[(y * c.width + xx) * 4 + 3] > 24) { if (xx < x0) x0 = xx; if (xx > x1) x1 = xx; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  if (x1 <= x0 || y1 <= y0) return c;
  var o = cnv(x1 - x0 + 2, y1 - y0 + 2); o.getContext("2d").drawImage(c, x0, y0, o.width, o.height, 0, 0, o.width, o.height);
  return o;
}
function fotoRecorte(img, W, H) {
  img = aparaTransparente(img);
  var mw = W * 0.78, mh = H * 0.44, r = Math.min(mw / img.width, mh / img.height), w = Math.round(img.width * r), h = Math.round(img.height * r);
  var p = Math.round(W * 0.05), c = cnv(w + p * 2, h + p * 2), x = c.getContext("2d");
  var sil = cnv(w, h), sx = sil.getContext("2d"); sx.drawImage(img, 0, 0, w, h); sx.globalCompositeOperation = "source-in"; sx.fillStyle = "#f2ede2"; sx.fillRect(0, 0, w, h);
  var borda = cnv(w + p * 2, h + p * 2), bx = borda.getContext("2d"), rr = Math.max(5, W * 0.009);
  for (var a = 0; a < 20; a++) bx.drawImage(sil, p + Math.cos(a / 20 * 6.2832) * rr, p + Math.sin(a / 20 * 6.2832) * rr);
  x.save(); x.shadowColor = "rgba(0,0,0,.6)"; x.shadowBlur = W * 0.04; x.shadowOffsetY = W * 0.02; x.drawImage(borda, 0, 0); x.restore();
  var f = cnv(w, h), fx = f.getContext("2d"); fx.filter = "contrast(1.05) saturate(.9)"; fx.drawImage(img, 0, 0, w, h); fx.filter = "none";
  x.drawImage(f, p, p);
  return { img: c, bw: w + rr * 2, bh: h + rr * 2 };
}

/* ---------- desenho de linha branca, traçado progressivamente ---------- */
var SVGNS = "http://www.w3.org/2000/svg", MEDIDOR = null;
function prepararDesenho(tracos) {
  if (!MEDIDOR) { MEDIDOR = document.createElementNS(SVGNS, "svg"); MEDIDOR.setAttribute("width", "0"); MEDIDOR.setAttribute("height", "0"); MEDIDOR.style.position = "absolute"; document.body.appendChild(MEDIDOR); }
  var ps = [];
  tracos.forEach(function (d) {
    var el = document.createElementNS(SVGNS, "path"); el.setAttribute("d", d); MEDIDOR.appendChild(el);
    var len = 0; try { len = el.getTotalLength(); } catch (e) { len = 0; }
    MEDIDOR.removeChild(el);
    if (len > 1 && isFinite(len)) ps.push({ p: new Path2D(d), len: len });
  });
  if (!ps.length) return null;
  var tot = ps.reduce(function (a, b) { return a + b.len; }, 0), acc = 0;
  ps.forEach(function (q) { q.ini = acc / tot; acc += q.len; q.fim = acc / tot; });
  return { paths: ps, tot: tot };
}

/* ---------- documento: papel creme com marca-texto e carimbo ---------- */
function quebraLinha(x, txt, larg) {
  var out = [], at = "";
  String(txt).split(/\s+/).forEach(function (p) { var t = at ? at + " " + p : p; if (x.measureText(t).width > larg && at) { out.push(at); at = p; } else at = t; });
  if (at) out.push(at); return out;
}
function prepararDocumento(c, W) {
  var w = Math.round(W * 0.84), h = Math.round(W * 0.66), cv = cnv(w, h), x = cv.getContext("2d");
  x.fillStyle = "#eee4ca"; x.fillRect(0, 0, w, h);
  var g = x.createRadialGradient(w / 2, h / 2, h * 0.2, w / 2, h / 2, w * 0.75); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(90,60,20,.28)"); x.fillStyle = g; x.fillRect(0, 0, w, h);
  retica(x, w, h, 0.035);
  var m = w * 0.08, y = h * 0.15;
  x.fillStyle = "#2a2118"; x.textAlign = "center"; x.textBaseline = "middle";
  x.font = "700 " + Math.round(w * 0.062) + "px Georgia, 'Times New Roman', serif"; x.fillText((c.doc_titulo || "").toUpperCase(), w / 2, y);
  x.fillRect(m, y + w * 0.05, w - m * 2, 2);
  x.textAlign = "left"; var tam = Math.round(w * 0.045); x.font = "700 " + tam + "px 'Courier Prime', 'Courier New', monospace";
  var linhas = []; (c.doc_linhas || []).forEach(function (l) { linhas = linhas.concat(quebraLinha(x, l, w - m * 2)); });
  linhas = linhas.slice(0, 6);
  var hl = null, dest = String(c.doc_destaque || "").toLowerCase();
  linhas.forEach(function (l, i) {
    var yy = y + w * 0.13 + i * tam * 1.75; x.fillStyle = "#2a2118"; x.fillText(l, m, yy);
    var k = dest ? l.toLowerCase().indexOf(dest) : -1;
    if (k < 0 && dest && !hl) { var pal = dest.split(" ")[0]; if (pal.length > 3 && l.toLowerCase().indexOf(pal) >= 0) { k = l.toLowerCase().indexOf(pal); dest = l.slice(k).toLowerCase(); } }
    if (k >= 0 && !hl) { var x0 = m + x.measureText(l.slice(0, k)).width, ww = x.measureText(l.slice(k, k + dest.length)).width; hl = { x: x0 - 4, y: yy - tam * 0.62, w: ww + 8, h: tam * 1.24 }; }
  });
  // texto do marca-texto redesenhado por cima depois (multiply), então guardamos uma cópia
  return { img: cv, hl: hl, carimbo: c.carimbo, bw: w, bh: h, w: w, h: h };
}

/* ---------- monta a linha do tempo a partir do plano do Claude ---------- */
async function prepararColagem(plano, fr, W, H, aviso) {
  var cenas = plano.cenas, usadas = {}, creditos = [], recursos = [];
  aviso("Buscando fotos de arquivo (domínio público) para as cenas…");
  var buscas = await Promise.all(cenas.map(function (c) {
    if (c.visual !== "foto") return null;
    if (c.moldura === "recorte") return buscarFotos(c.busca, true).then(function (a) { a = relevantes(a, c.busca); return a.length ? a : buscarFotos(c.busca2, true).then(function (b) { return relevantes(b, c.busca2); }); });
    return buscarFotos(c.busca).then(function (a) { a = relevantes(a, c.busca); return a.length ? a : buscarFotos(c.busca2).then(function (b) { return relevantes(b, c.busca2); }); });
  }));
  aviso("Preparando as fotos, os desenhos e os documentos…");
  var porBusca = {};
  for (var i = 0; i < cenas.length; i++) {
    var c = cenas[i], r = null, chave = c.visual === "foto" ? c.moldura + "|" + c.busca : "";
    if (chave && porBusca[chave]) { recursos.push(porBusca[chave]); continue; }
    if (c.visual === "foto" && buscas[i]) {
      var op = buscas[i].filter(function (f) { return !usadas[f.url]; });
      for (var k = 0; k < op.length && !r; k++) {
        var img = await carregarFoto(op[k].url);
        if (!img) continue;
        if (c.moldura === "recorte" && !recorteBom(img)) continue;
        usadas[op[k].url] = 1;
        var mold = c.moldura === "recorte" ? fotoRecorte(img, W, H) : c.moldura === "disco" ? fotoDisco(img, W) : c.moldura === "faixa" ? fotoFaixa(img, W) : fotoCartao(img, W, H);
        r = { tipo: ["recorte", "disco", "faixa"].indexOf(c.moldura) >= 0 ? c.moldura : "cartao", img: mold.img, bw: mold.bw, bh: mold.bh, rot: c.moldura === "recorte" ? 0 : ((i * 37) % 9 - 4) * Math.PI / 180 };
        creditos.push({ titulo: op[k].titulo, autor: op[k].autor, licenca: op[k].licenca, pagina: op[k].pagina });
      }
    }
    if (!r && c.visual === "foto" && c.moldura === "recorte") {
      var dr = prepararDesenho(c.tracos || []);
      if (dr) r = { tipo: "desenho", d: dr, bw: W * 0.74, bh: W * 0.74 };
    }
    if (r) {} else if (c.visual === "desenho") {
      var d = prepararDesenho(c.tracos || []);
      if (d) r = { tipo: "desenho", d: d, bw: W * 0.74, bh: W * 0.74 };
    } else if (c.visual === "documento" && (c.doc_titulo || (c.doc_linhas || []).length)) {
      var doc = prepararDocumento(c, W); r = { tipo: "documento", doc: doc, img: doc.img, bw: doc.w, bh: doc.h, rot: -0.035 };
    }
    if (r && chave && r.tipo !== "desenho") porBusca[chave] = r;
    recursos.push(r);
  }
  // linha do tempo
  var vis = [], textos = [], extras = [], cortes = [], dur = NARR.dur;
  cenas.forEach(function (c, i) {
    var f = fr[i]; if (!f) return;
    var pt = temposPalavras(f), fimFrase = i < fr.length - 1 ? fr[i + 1].ini - 0.05 : dur;
    var tv = i === 0 ? 0 : Math.max(f.ini - 0.06, (pt[c.palavra] || f.ini) - 0.06);
    if (c.visual === "texto" || (i === 0 && !recursos[i] && c.visual !== "manter")) {
      textos.push({ t: i === 0 ? 0 : f.ini - 0.05, fim: fimFrase, c: c, f: f, pt: pt, i: i });
    } else if (recursos[i]) vis.push({ t: tv, i: i, r: recursos[i], c: c });
    else if (i > 0) cortes.push(f.ini - 0.05); // a imagem continua: muda o enquadramento na frase (close / volta)
    (c.extras || []).forEach(function (e) { extras.push({ t: i === 0 && e.palavra === 0 ? 0.15 : (pt[e.palavra] || f.ini) - 0.05, e: e, i: i }); });
  });
  if (!vis.length && !textos.length) throw new Error("O plano não trouxe nenhuma cena utilizável. Peça cenas novas ao Claude.");
  vis.forEach(function (v, j) {
    v.dir = [1, -1, 2][j % 3];
    // pilha de cartões: o cartão anterior fica embaixo
    v.pilha = j > 0 && v.r.tipo === "cartao" && vis[j - 1].r.tipo === "cartao";
    v.t0 = v.pilha ? vis[j - 1].t0 : v.t; // o push-in da pilha não reinicia
    // lado a lado: o visual anterior fica à esquerda e o novo entra à direita (comparação, acúmulo)
    v.junto = !!(v.c.junto && j > 0 && !v.pilha && v.r.tipo !== "faixa" && vis[j - 1].r.tipo !== "faixa");
    var fim = j < vis.length - 1 ? vis[j + 1].t : dur + 1;
    v.cortes = v.junto ? [] : cortes.filter(function (c) { return c > v.t + 0.5 && c < fim; });
  });
  function proxVisual(t) { for (var j = 0; j < vis.length; j++) if (vis[j].t > t + 0.01) return vis[j].t; return dur + 1; }
  extras.sort(function (a, b) { return a.t - b.t; });
  extras.forEach(function (x, n) {
    var tp = x.e.tipo, prox = extras.slice(n + 1).filter(function (y) { return y.e.tipo === tp; })[0], tProx = prox ? prox.t : dur + 1;
    if (tp === "ficha") x.fim = Math.min(tProx, x.t + 6);
    else if (tp === "etiqueta") x.fim = Math.min(tProx, proxVisual(x.t), x.t + 3.6);
    else if (tp === "numero") x.fim = Math.min(tProx, proxVisual(x.t), x.t + 3.4);
    else x.fim = Math.min(proxVisual(x.t), x.t + 3.5);
    if (x.fim - x.t < 0.6) x.fim = x.t + 0.6;
  });
  return { vis: vis, textos: textos, extras: extras, creditos: creditos, dur: dur };
}

/* ---------- desenho de um quadro ---------- */
function desenharVisual(x, v, u, W, CY, sai) {
  // u = segundos desde a entrada; sai = 0..1 (saída)
  var r = v.r, a = 1, dx = 0, dy = 0, rot = r.rot || 0, s = 1;
  if (r.tipo === "cartao") {
    var k = easeQ(u / 0.25); rot += (1 - k) * 0.14; s = 1.1 - 0.1 * k; a = lim(u / 0.1, 0, 1);
  } else if (r.tipo === "recorte") {
    var kr = easeQ(u / 0.35); s = 0.9 + 0.1 * kr; a = lim(u / 0.12, 0, 1);
  } else if (r.tipo === "disco") {
    var k2 = easeQ(u / 0.32); s = 0.82 + 0.18 * k2; a = lim(u / 0.15, 0, 1);
  } else if (r.tipo === "documento") {
    var k3 = easeQ(u / 0.4); dy = (1 - k3) * W * 1.2; rot += (1 - k3) * 0.08;
  } else if (r.tipo === "faixa") {
    a = 1;
  } else if (r.tipo === "desenho") {
    a = lim(u / 0.2, 0, 1);
  }
  if (sai) { var ks = easeQ(sai); dx = (v.dir === -1 ? 1 : -1) * W * 1.1 * ks; a *= 1 - ks * 0.6; }
  x.save(); x.globalAlpha = a; x.translate(W / 2 + dx, CY + dy); if (rot) x.rotate(rot); if (s !== 1) x.scale(s, s);
  if (r.tipo === "desenho") {
    var esc = r.bw / 400, p = lim(u / Math.max(0.9, Math.min(2, r.d.tot / 900)), 0, 1);
    x.translate(-r.bw / 2, -r.bh / 2); x.scale(esc, esc);
    x.lineCap = "round"; x.lineJoin = "round"; x.strokeStyle = "#ffffff"; x.lineWidth = 3.2;
    x.shadowColor = "rgba(255,255,255,.35)"; x.shadowBlur = 10;
    r.d.paths.forEach(function (q) {
      if (p <= q.ini) return;
      var pp = q.fim <= p ? 1 : (p - q.ini) / Math.max(0.0001, q.fim - q.ini);
      if (pp < 1) { x.setLineDash([q.len * pp, q.len + 10]); x.lineDashOffset = 0; } else x.setLineDash([]);
      x.stroke(q.p);
    });
    x.setLineDash([]);
  } else if (r.tipo === "faixa") {
    var kf = easeQ(u / 0.35), ww = r.img.width * kf;
    x.beginPath(); x.rect(-ww / 2, -r.img.height / 2, ww, r.img.height); x.clip();
    x.drawImage(r.img, -r.img.width / 2, -r.img.height / 2);
  } else {
    x.drawImage(r.img, -r.img.width / 2, -r.img.height / 2);
    if (r.tipo === "documento") {
      var d = r.doc, ox = -d.w / 2, oy = -d.h / 2;
      if (d.hl) { // marca-texto passando da esquerda para a direita
        var kh = lim((u - 0.55) / 0.45, 0, 1);
        if (kh > 0) { x.save(); x.globalCompositeOperation = "multiply"; x.fillStyle = "rgba(248,220,0,.85)"; x.fillRect(ox + d.hl.x, oy + d.hl.y, d.hl.w * easeOut(kh), d.hl.h); x.restore(); }
      }
      if (d.carimbo && u > 1.15) { // carimbo batendo
        var kc = easeQ((u - 1.15) / 0.14), sc = 1.7 - 0.7 * kc, tam = Math.round(d.w * 0.075);
        x.save(); x.translate(d.w * 0.24, d.h * 0.3); x.rotate(-0.21); x.scale(sc, sc); x.globalAlpha = 0.85 * kc;
        x.font = "700 " + tam + "px 'Courier Prime', 'Courier New', monospace"; x.textAlign = "center"; x.textBaseline = "middle";
        var tw = x.measureText(d.carimbo).width + tam; x.strokeStyle = "#b3261e"; x.lineWidth = tam * 0.12; x.strokeRect(-tw / 2, -tam * 0.8, tw, tam * 1.6);
        x.fillStyle = "#b3261e"; x.fillText(d.carimbo, 0, tam * 0.05); x.restore();
      }
    }
  }
  x.restore();
}
function rastroEntrada(x, v, u, W, CY) {
  // entrada deslizando de fora do quadro, com rastro de desfoque (sem quique)
  if (v.r.tipo !== "disco" && v.r.tipo !== "recorte") return false;
  var dur = 0.4; if (u >= dur) return false;
  var off = function (uu) { var k = easeQ(uu / dur); return v.dir === 2 ? [0, (1 - k) * W * 1.1] : [v.dir * (1 - k) * W * 1.1, 0]; };
  [0.09, 0.05, 0].forEach(function (back, n) {
    var o = off(Math.max(0, u - back)); x.save(); x.globalAlpha = n === 2 ? 1 : 0.22; x.translate(o[0], o[1]); desenharVisual(x, v, n === 2 ? u : Math.max(0, u - back), W, CY, 0); x.restore();
  });
  return true;
}
function numeroRolando(txt, k) {
  var m = /^(\d[\d.,]*)(.*)$/.exec(String(txt || "").trim()); if (!m) return txt;
  var alvo = numeroPt(m[1]); if (alvo === null) return txt;
  if (/^\d{4}$/.test(m[1]) && alvo >= 1000 && alvo <= 2100) return String(Math.round(alvo - 30 * (1 - k))) + m[2];
  var casas = /,\d/.test(m[1]) ? 1 : 0;
  return (alvo * k).toLocaleString("pt-BR", { minimumFractionDigits: casas, maximumFractionDigits: casas }) + m[2];
}
function desenharExtra(x, X, t, W, H, CY, caixa, pilhaEtq) {
  var e = X.e, u = t - X.t, saida = lim((X.fim - t) / 0.2, 0, 1), a = lim(u / 0.15, 0, 1) * saida;
  if (a <= 0) return;
  x.save(); x.globalAlpha = a;
  if (e.tipo === "ficha") {
    var dx = (1 - easeQ(u / 0.3)) * -W * 0.05;
    x.textAlign = "left"; x.textBaseline = "top"; x.shadowColor = "rgba(0,0,0,.6)"; x.shadowBlur = 12;
    if (e.rotulo) { x.fillStyle = "rgba(255,255,255,.88)"; x.font = "700 " + Math.round(W * 0.032) + "px Figtree, Arial, sans-serif"; x.fillText(e.rotulo, W * 0.07 + dx, H * 0.06); }
    x.fillStyle = AMARELO; x.font = "800 " + Math.round(W * 0.1) + "px Figtree, Arial, sans-serif"; x.fillText(numeroRolando(e.texto, easeOut(u / 0.5)), W * 0.065 + dx, H * 0.06 + (e.rotulo ? W * 0.045 : 0));
  } else if (e.tipo === "etiqueta") {
    var k = easeQ(u / 0.25), aj = easeQ((u - 0.25) / 0.12), tam = Math.round(W * 0.04);
    var txt = (e.texto || "").toUpperCase(), cx = W * 0.56 + (1 - k) * W * 0.7, cy = Math.min(H * 0.6, CY + caixa.h / 2 + W * 0.02) + pilhaEtq * tam * 2.4;
    etiquetaPapel(x, txt, cx, cy, tam, -0.12 * (1 - k) - 0.04 + 0.02 * aj);
  } else if (e.tipo === "numero") {
    var cy2 = Math.min(H * 0.56, CY + caixa.h / 2 - W * 0.02);
    x.textAlign = "center"; x.textBaseline = "middle"; x.shadowColor = "rgba(0,0,0,.75)"; x.shadowBlur = 24;
    x.fillStyle = "#ffffff"; x.font = "800 " + Math.round(W * 0.15) + "px Figtree, Arial, sans-serif"; x.fillText(numeroRolando(e.texto, easeOut(u / 0.55)), W / 2, cy2);
    if (e.rotulo) { x.font = "700 " + Math.round(W * 0.036) + "px Figtree, Arial, sans-serif"; x.fillStyle = "rgba(255,255,255,.9)"; x.fillText(e.rotulo, W / 2, cy2 + W * 0.1); }
  }
  x.restore();
}
function desenharMarca(x, X, t, W, CY, caixa) { // círculo e X ficam presos ao visual (dentro do push-in)
  var e = X.e, u = t - X.t, a = lim((X.fim - t) / 0.2, 0, 1); if (u < 0 || a <= 0) return;
  x.save(); x.globalAlpha = a;
  if (e.tipo === "circulo") circuloMao(x, W / 2, CY, caixa.w * 0.56, caixa.h * 0.56, easeOut(u / 0.7));
  else if (e.tipo === "xis") {
    var p = easeOut(u / 0.3), r = Math.min(caixa.w, caixa.h) * 0.42;
    x.strokeStyle = "#d62b20"; x.lineWidth = W * 0.022; x.lineCap = "round"; x.shadowColor = "rgba(0,0,0,.5)"; x.shadowBlur = 10;
    var l1 = lim(p * 2, 0, 1), l2 = lim(p * 2 - 1, 0, 1);
    x.beginPath(); x.moveTo(W / 2 - r, CY - r); x.lineTo(W / 2 - r + 2 * r * l1, CY - r + 2 * r * l1); x.stroke();
    if (l2 > 0) { x.beginPath(); x.moveTo(W / 2 + r, CY - r); x.lineTo(W / 2 + r - 2 * r * l2, CY - r + 2 * r * l2); x.stroke(); }
  }
  x.restore();
}
function desenharTextoCinetico(x, T, t, W, H) {
  var u = t - T.t, c = T.c, linha = c.texto_linha || T.f.texto, dest = c.texto_destaque || "";
  var pl = linha.split(/\s+/).filter(Boolean), pd = dest ? dest.split(/\s+/).filter(Boolean) : [], n = pl.length + pd.length, m = T.pt.length;
  function tempo(k) { return T.i === 0 && k === 0 ? 0 : (T.pt[Math.min(m - 1, Math.floor(k * m / Math.max(1, n)))] || T.f.ini) - 0.05; }
  x.save(); x.globalAlpha = lim(u / 0.15, 0, 1) * lim((T.fim + 0.15 - t) / 0.15, 0, 1);
  x.fillStyle = "rgba(14,10,8,.86)"; x.fillRect(0, 0, W, H);
  var tam = Math.round(W * 0.07); x.font = "700 " + tam + "px Figtree, Arial, sans-serif"; x.textBaseline = "middle"; x.textAlign = "left";
  var linhas = quebraLinha(x, linha, W * 0.84), alt = linhas.length * tam * 1.22 + (pd.length ? W * 0.15 : 0), y = H * 0.52 - alt / 2 + tam * 0.6, idx = 0;
  x.shadowColor = "rgba(0,0,0,.6)"; x.shadowBlur = 16;
  linhas.forEach(function (l) {
    var ws = l.split(" "), larg = x.measureText(l).width, xx = (W - larg) / 2;
    ws.forEach(function (p) { var k = lim((t - tempo(idx++)) / 0.12, 0, 1); x.fillStyle = "rgba(255,255,255," + (0.28 + 0.72 * k) + ")"; x.fillText(p, xx, y); xx += x.measureText(p + " ").width; });
    y += tam * 1.22;
  });
  if (pd.length) {
    var td = tempo(idx), kd = easeQ((t - td) / 0.25);
    if (t >= td) {
      var tam2 = Math.round(W * 0.13); x.font = "italic 400 " + tam2 + "px 'Instrument Serif', 'Playfair Display', Georgia, serif"; x.textAlign = "center";
      x.save(); x.translate(W / 2, y + tam2 * 0.35); x.scale(1.08 - 0.08 * kd, 1.08 - 0.08 * kd); x.globalAlpha *= kd; x.shadowColor = "rgba(248,220,0,.35)"; x.shadowBlur = 24; x.fillStyle = AMARELO; x.fillText(dest, 0, 0); x.restore();
    }
  }
  x.restore();
}
function blocosFrase(f) {
  var w = f.texto.split(/\s+/).filter(Boolean), pt = temposPalavras(f), bl = [], at = [], ini = 0;
  w.forEach(function (p, k) {
    if (!at.length) ini = pt[k];
    at.push(p);
    if (at.length >= 4 || at.join(" ").length > 18 || /[.,!?;:…]$/.test(p)) { bl.push({ txt: at.join(" "), ini: ini }); at = []; }
  });
  if (at.length) bl.push({ txt: at.join(" "), ini: ini });
  return bl;
}

function enquadramento(v, t) { // 1 → 1,28 → 1 … a cada frase que mantém a imagem
  var n = 0, ult = 0; v.cortes.forEach(function (c) { if (c <= t) { n++; ult = c; } });
  if (!n) return 1;
  var de = (n - 1) % 2 ? 1.28 : 1, para = n % 2 ? 1.28 : 1;
  return de + (para - de) * easeQ((t - ult) / 0.32);
}
function perguntaTopo(x, txt, W, H, t, fim) {
  if (!txt || t > fim) return;
  var a = lim(t / 0.2, 0, 1) * lim((fim - t) / 0.25, 0, 1), tam = Math.round(W * 0.048);
  x.save(); x.globalAlpha = a; x.font = "700 " + tam + "px Figtree, Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle";
  var ls = quebraLinha(x, txt, W * 0.78).slice(0, 3), larg = Math.max.apply(null, ls.map(function (l) { return x.measureText(l).width; })) + tam * 1.4, alt = ls.length * tam * 1.25 + tam * 0.9;
  x.fillStyle = "rgba(12,9,7,.72)"; x.beginPath(); x.roundRect((W - larg) / 2, H * 0.045, larg, alt, tam * 0.35); x.fill();
  x.fillStyle = "#ffffff"; ls.forEach(function (l, i) { x.fillText(l, W / 2, H * 0.045 + tam * 1.05 + i * tam * 1.25); });
  x.restore();
}
function criarDesenhoColagem(L, fr, W, H) {
  var fundo = fundoMuseu(W, H), CY = H * 0.35, titulo = String(S.title || "").trim(), fimTitulo = Math.min(4.5, fr[1] ? fr[1].fim : 4.5);
  var vinheta = cnv(W, H), vx = vinheta.getContext("2d"), g = vx.createRadialGradient(W / 2, H * 0.42, H * 0.25, W / 2, H * 0.45, H * 0.75);
  g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(0,0,0,.55)"); vx.fillStyle = g; vx.fillRect(0, 0, W, H);
  var blocos = fr.map(blocosFrase);
  return function (x, t) {
    x.drawImage(fundo, 0, 0);
    var j = -1; for (var n = 0; n < L.vis.length; n++) if (L.vis[n].t <= t) j = n;
    var caixa = { w: W * 0.6, h: W * 0.6 };
    if (j >= 0) {
      var v = L.vis[j], u = t - v.t, z = (1 + Math.min(0.14, 0.03 * (t - v.t0))) * enquadramento(v, t);
      caixa = { w: v.r.bw, h: v.r.bh };
      x.save(); x.translate(W / 2, CY); x.scale(z, z); x.translate(-W / 2, -CY);
      if (v.pilha) { // cartões anteriores continuam embaixo, deslocados
        var pil = []; for (var q = j - 1; q >= 0 && pil.length < 2; q--) { pil.push(L.vis[q]); if (!L.vis[q].pilha) break; }
        pil.reverse().forEach(function (pv, n2) { x.save(); x.translate((n2 % 2 ? 1 : -1) * W * 0.045, H * 0.008 * (n2 + 1)); desenharVisual(x, pv, 9, W, CY, 0); x.restore(); });
      } else if (j > 0 && u < 0.4 && !v.junto) {
        var ant = L.vis[j - 1]; x.save(); var za = 1 + Math.min(0.14, 0.03 * (v.t - ant.t0)); x.translate(W / 2, CY); x.scale(za / z, za / z); x.translate(-W / 2, -CY); desenharVisual(x, ant, 9, W, CY, u / 0.4); x.restore();
      }
      if (v.junto) {
        var kj = easeQ(u / 0.4), antj = L.vis[j - 1];
        x.save(); x.translate(W / 2 - W * 0.235 * kj, CY); x.scale(1 - 0.4 * kj, 1 - 0.4 * kj); x.translate(-W / 2, -CY); desenharVisual(x, antj, 9, W, CY, 0); x.restore();
        x.save(); x.translate(W / 2 + W * 0.235, CY); x.scale(0.6, 0.6); x.translate(-W / 2, -CY);
        if (!rastroEntrada(x, v, u, W, CY)) desenharVisual(x, v, u, W, CY, 0);
        x.restore();
        caixa = { w: W * 0.9, h: Math.max(v.r.bh, antj.r.bh) * 0.6 };
      } else if (!rastroEntrada(x, v, u, W, CY)) desenharVisual(x, v, u, W, CY, 0);
      L.extras.forEach(function (X) { if ((X.e.tipo === "circulo" || X.e.tipo === "xis") && t >= X.t && t < X.fim) desenharMarca(x, X, t, W, CY, caixa); });
      x.restore();
    }
    var T = null; L.textos.forEach(function (tx) { if (t >= tx.t && t < tx.fim + 0.15) T = tx; });
    x.drawImage(vinheta, 0, 0);
    var nEtq = 0;
    L.extras.forEach(function (X) {
      if (t < X.t || t >= X.fim || X.e.tipo === "circulo" || X.e.tipo === "xis") return;
      if (T && X.e.tipo !== "ficha") return;
      desenharExtra(x, X, t, W, H, CY, caixa, X.e.tipo === "etiqueta" ? nEtq++ : 0);
    });
    if (T) desenharTextoCinetico(x, T, t, W, H);
    else perguntaTopo(x, titulo, W, H, t, fimTitulo);
    if (!T) {
      var i = 0; while (i < fr.length - 1 && t >= fr[i + 1].ini - 0.02) i++;
      var f = fr[i];
      if (t >= f.ini - 0.05 && (t < f.fim + 0.25 || i === fr.length - 1)) {
        var b = blocos[i].filter(function (bb) { return t >= bb.ini - 0.03; }).pop() || blocos[i][0];
        if (b) pilula(x, b.txt, W / 2, H * 0.68, Math.round(W * 0.05));
      }
    }
  };
}

/* ---------- som: narração + trilha suave sintetizada + efeitos (tudo gerado aqui, sem áudio de terceiros) ---------- */
function efeitosDaColagem(L) {
  var ev = [];
  L.vis.forEach(function (v) {
    var tp = v.r.tipo;
    if (tp === "cartao") { ev.push(["whoosh", v.t - 0.08, 0.45]); ev.push(["thud", v.t + 0.2, 0.25]); }
    else if (tp === "disco" || tp === "recorte") { ev.push(["whoosh", v.t - 0.1, 0.25]); ev.push(["pop", v.t + 0.05, 0.6]); }
    else if (tp === "documento") { ev.push(["whoosh", v.t - 0.08, 0.45]); if (v.r.doc.carimbo) ev.push(["thud", v.t + 1.2, 0.7]); }
    else ev.push(["whoosh", v.t - 0.08, tp === "desenho" ? 0.3 : 0.45]);
  });
  L.vis.forEach(function (v) { v.cortes.forEach(function (c) { ev.push(["whoosh", c - 0.05, 0.18]); }); });
  L.textos.forEach(function (T) { if (T.t > 0.1) ev.push(["whoosh", T.t - 0.08, 0.25]); });
  L.extras.forEach(function (X) {
    var tp = X.e.tipo, num = /^\d/.test(String(X.e.texto || "").trim());
    if (tp === "etiqueta") ev.push(["tipo", X.t + 0.05, 0.5]);
    else if (tp === "ficha" || tp === "numero") ev.push([num ? "contador" : "pop", X.t, 0.45]);
    else if (tp === "xis") ev.push(["thud", X.t, 0.6]);
    else if (tp === "circulo") ev.push(["whoosh", X.t, 0.15]);
  });
  var ult = L.vis[L.vis.length - 1]; if (ult && L.dur - ult.t < 10) ev.push(["ding", ult.t + 0.3, 0.35]);
  ev.sort(function (a, b) { return a[1] - b[1]; });
  var out = [], ultT = -1; ev.forEach(function (e) { if (e[1] - ultT >= 0.1 && e[1] >= 0) { out.push(e); ultT = e[1]; } });
  return out;
}
function ruidoBuffer(ctx, seg) {
  var n = Math.round(ctx.sampleRate * seg), b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0), s = 12345;
  for (var i = 0; i < n; i++) { s = (s * 1103515245 + 12345) & 0x7fffffff; d[i] = s / 0x3fffffff - 1; }
  return b;
}
function sfx(ctx, saida, ruido, tipo, T, vol) {
  function env(g, t0, pico, a, d) { g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(pico, t0 + a); g.gain.exponentialRampToValueAtTime(0.0001, t0 + a + d); }
  function osc(f0, f1, t0, d, pico, forma) {
    var o = ctx.createOscillator(), g = ctx.createGain(); o.type = forma || "sine"; o.frequency.setValueAtTime(f0, t0); if (f1) o.frequency.exponentialRampToValueAtTime(f1, t0 + d);
    env(g, t0, pico, 0.005, d); o.connect(g); g.connect(saida); o.start(t0); o.stop(t0 + d + 0.05);
  }
  function chiado(t0, d, pico, filtro, f0, f1, q) {
    var s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = ruido;
    f.type = filtro; f.Q.value = q || 1; f.frequency.setValueAtTime(f0, t0); if (f1) f.frequency.exponentialRampToValueAtTime(f1, t0 + d);
    g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(pico, t0 + d * 0.45); g.gain.exponentialRampToValueAtTime(0.0001, t0 + d);
    s.connect(f); f.connect(g); g.connect(saida); s.start(t0, (T * 7.3) % 1.5); s.stop(t0 + d + 0.02);
  }
  if (tipo === "whoosh") chiado(T, 0.42, 0.5 * vol, "bandpass", 500, 2600, 0.9);
  else if (tipo === "pop") osc(190, 70, T, 0.18, 0.6 * vol);
  else if (tipo === "thud") { osc(95, 40, T, 0.28, 0.9 * vol); chiado(T, 0.06, 0.25 * vol, "lowpass", 900, 0, 0.7); }
  else if (tipo === "tipo") { for (var k = 0; k < 6; k++) chiado(T + k * 0.06, 0.03, 0.35 * vol * (0.8 + (k % 3) * 0.1), "highpass", 2200 + k * 150, 0, 0.8); }
  else if (tipo === "contador") { for (var c = 0; c < 8; c++) osc(2200, 0, T + c * 0.06, 0.02, 0.12 * vol, "square"); }
  else if (tipo === "ding") { [[1320, 0.22], [2640, 0.09], [3960, 0.05]].forEach(function (p) { osc(p[0], 0, T, 1.3, p[1] * vol); }); }
}
function trilha(ctx, saida, dur) {
  var acordes = [[220, 261.63, 329.63], [174.61, 220, 261.63], [261.63, 329.63, 392], [196, 246.94, 293.66]];
  var lp = ctx.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 1300; lp.connect(saida);
  for (var k = 0; k * 6 < dur + 1; k++) {
    var t0 = k * 6, ac = acordes[k % 4], fim = t0 + 7.5;
    ac.concat([ac[0] / 2]).forEach(function (f, n) {
      [["sine", 0], ["triangle", 4]].forEach(function (o) {
        var os = ctx.createOscillator(), g = ctx.createGain(), pico = n === 3 ? 0.07 : 0.03;
        os.type = o[0]; os.frequency.value = f; os.detune.value = o[1];
        g.gain.setValueAtTime(0, t0); g.gain.linearRampToValueAtTime(pico, t0 + 1.5); g.gain.setValueAtTime(pico, t0 + 6); g.gain.linearRampToValueAtTime(0, fim);
        os.connect(g); g.connect(lp); os.start(t0); os.stop(fim + 0.05);
      });
    });
  }
  for (var b = 0.6; b < dur - 1; b += 60 / 90) { // pulso grave a 90 bpm
    var o2 = ctx.createOscillator(), g2 = ctx.createGain(); o2.frequency.setValueAtTime(58, b); o2.frequency.exponentialRampToValueAtTime(45, b + 0.25);
    g2.gain.setValueAtTime(0.0001, b); g2.gain.exponentialRampToValueAtTime(0.09, b + 0.01); g2.gain.exponentialRampToValueAtTime(0.0001, b + 0.3);
    o2.connect(g2); g2.connect(saida); o2.start(b); o2.stop(b + 0.35);
  }
}
async function mixarAudio(dur, sr, efeitos, comTrilha) {
  var ctx = new OfflineAudioContext(2, Math.ceil(dur * sr), sr);
  var master = ctx.createDynamicsCompressor(); master.threshold.value = -8; master.ratio.value = 4; master.connect(ctx.destination);
  var narr = await actx().decodeAudioData(await NARR.blob.arrayBuffer());
  var fn = ctx.createBufferSource(), gn = ctx.createGain(); fn.buffer = narr; gn.gain.value = 1; fn.connect(gn); gn.connect(master); fn.start(0);
  if (comTrilha) {
    var gm = ctx.createGain(); gm.gain.setValueAtTime(0, 0); gm.gain.linearRampToValueAtTime(0.32, 0.8); gm.gain.setValueAtTime(0.32, Math.max(0.9, dur - 2)); gm.gain.linearRampToValueAtTime(0, dur);
    gm.connect(master); trilha(ctx, gm, dur);
    var gs = ctx.createGain(); gs.gain.value = 0.55; gs.connect(master);
    var ruido = ruidoBuffer(ctx, 2);
    (efeitos || []).forEach(function (e) { if (e[1] < dur - 0.1) sfx(ctx, gs, ruido, e[0], Math.max(0, e[1]), e[2]); });
  }
  return ctx.startRendering();
}

/* ---------- codificação quadro a quadro (WebCodecs + mp4-muxer) ---------- */
function podeCodificar() { return !!(window.VideoEncoder && window.AudioEncoder && window.VideoFrame && window.OfflineAudioContext); }
async function escolherVideo(W, H) {
  var cods = ["avc1.640028", "avc1.4d0028", "avc1.42e028", "avc1.640033"];
  for (var i = 0; i < cods.length; i++) {
    var cfg = { codec: cods[i], width: W, height: H, bitrate: 9000000, framerate: FPS, avc: { format: "avc" } };
    try { var s = await VideoEncoder.isConfigSupported(cfg); if (s.supported) return cfg; } catch (e) {}
  }
  return null;
}
async function escolherAudio() {
  var ops = [{ codec: "mp4a.40.2", sampleRate: 44100, numberOfChannels: 2, bitrate: 160000, m: "aac" }, { codec: "opus", sampleRate: 48000, numberOfChannels: 2, bitrate: 160000, m: "opus" }];
  for (var i = 0; i < ops.length; i++) { try { var s = await AudioEncoder.isConfigSupported({ codec: ops[i].codec, sampleRate: ops[i].sampleRate, numberOfChannels: 2, bitrate: ops[i].bitrate }); if (s.supported) return ops[i]; } catch (e) {} }
  return null;
}
// desenhar(x, t) desenha o quadro do instante t; efeitos/trilha só na colagem
async function codificarVideo(W, H, desenhar, dur, efeitos, comTrilha, aoAndar) {
  var W0 = W, vcfg = await escolherVideo(W, H);
  if (!vcfg && W > 720) { W = 720; H = Math.round(H * 720 / 1080); vcfg = await escolherVideo(W, H); }
  var acfg = await escolherAudio();
  if (!vcfg || !acfg) throw new Error("Este navegador não codifica vídeo MP4. Use o Chrome ou o Edge atualizados no computador.");
  var mod = await import(MUXER_URL);
  var muxer = new mod.Muxer({ target: new mod.ArrayBufferTarget(), video: { codec: "avc", width: vcfg.width, height: vcfg.height, frameRate: FPS }, audio: { codec: acfg.m, numberOfChannels: 2, sampleRate: acfg.sampleRate }, fastStart: "in-memory", firstTimestampBehavior: "offset" });
  var erro = null;
  aoAndar("Mixando a narração, a trilha e os efeitos…");
  var buf = await mixarAudio(dur, acfg.sampleRate, efeitos, comTrilha);
  var aenc = new AudioEncoder({ output: function (c, m) { muxer.addAudioChunk(c, m); }, error: function (e) { erro = e; } });
  aenc.configure({ codec: acfg.codec, sampleRate: acfg.sampleRate, numberOfChannels: 2, bitrate: acfg.bitrate });
  var L0 = buf.getChannelData(0), R0 = buf.getChannelData(1), BL = 4096;
  for (var p = 0; p < buf.length; p += BL) {
    var n = Math.min(BL, buf.length - p), dados = new Float32Array(n * 2); dados.set(L0.subarray(p, p + n), 0); dados.set(R0.subarray(p, p + n), n);
    var ad = new AudioData({ format: "f32-planar", sampleRate: acfg.sampleRate, numberOfFrames: n, numberOfChannels: 2, timestamp: Math.round(p / acfg.sampleRate * 1e6), data: dados });
    aenc.encode(ad); ad.close();
  }
  await aenc.flush(); aenc.close();
  var venc = new VideoEncoder({ output: function (c, m) { muxer.addVideoChunk(c, m); }, error: function (e) { erro = e; } });
  venc.configure(vcfg);
  var c = cnv(vcfg.width, vcfg.height), x = c.getContext("2d", { alpha: false }), N = Math.ceil(dur * FPS), escala = vcfg.width / W0;
  for (var q = 0; q < N; q++) {
    if (erro) throw erro;
    x.setTransform(escala, 0, 0, escala, 0, 0);
    desenhar(x, q / FPS);
    var fr = new VideoFrame(c, { timestamp: Math.round(q * 1e6 / FPS), duration: Math.round(1e6 / FPS) });
    venc.encode(fr, { keyFrame: q % (FPS * 2) === 0 }); fr.close();
    while (venc.encodeQueueSize > 6) await new Promise(function (ok) { if (venc.addEventListener) venc.addEventListener("dequeue", ok, { once: true }); setTimeout(ok, 50); });
    if (q % 15 === 0) { aoAndar("Montando o vídeo quadro a quadro: " + Math.round(q / N * 100) + "%"); await new Promise(function (ok) { setTimeout(ok, 0); }); }
  }
  await venc.flush(); venc.close();
  if (erro) throw erro;
  muxer.finalize();
  var blob = new Blob([muxer.target.buffer], { type: "video/mp4" });
  return { blob: blob, ext: "mp4", size: blob.size, w: vcfg.width, h: vcfg.height };
}
// ponto de entrada da colagem: plano do Claude → MP4
async function renderizarColagem(plano, aviso) {
  var W = 1080, H = 1920, fr = NARR.frases;
  var L = await prepararColagem(plano, fr, W, H, aviso);
  S.creditos = L.creditos; save();
  var desenhar = criarDesenhoColagem(L, fr, W, H);
  return codificarVideo(W, H, desenhar, NARR.dur, efeitosDaColagem(L), true, aviso);
}
