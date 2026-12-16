/* Estúdio Guiado: motor de cenas (todos os designs menos o documentário de colagem).
   O Claude devolve uma cena por frase (api/video.js, versão 3) e aqui cada quadro é desenhado num canvas:
   - fundo "foto": b-roll de arquivo em domínio público (Wikimedia, via /api/broll) em tela cheia, com câmera lenta e grão;
   - fundo "cartoon": personagem 2D desenhado em código, com expressão e boca que fala, sobre raios;
   - fundo "3d": cena low poly em three.js (personagem, colegas, objeto na mão, câmera selfie/close/plano/órbita).
   Por cima: microfone, ficha de lugar e ano, etiqueta de nome, título grande, HUD de selfie e legenda de 1 a 2 palavras.
   Usa de colagem.js: buscarFotos, relevantes, carregarFoto, capa, temposPalavras, codificarVideo, lim, easeQ.
   Usa de estudio-av.js: NARR, cnv, S, save. Usa de recursos.js: designAtual. */
var THREE_URL = "https://cdn.jsdelivr.net/npm/three@0.170.0/+esm";
var CENARIO = {
  floresta: { ceu: "#a9cdb0", chao: "#4f7d3c", a: "#2f5d2a", b: "#7aa35a", raio: "#cfe8c0" },
  cidade: { ceu: "#a6c8ea", chao: "#6f747c", a: "#d98c5f", b: "#8fa3c4", raio: "#e3efff" },
  casa: { ceu: "#f1e3cf", chao: "#b98a5e", a: "#e8cfa9", b: "#8c5a3c", raio: "#fff4e2" },
  cozinha: { ceu: "#f3efe6", chao: "#c9b8a3", a: "#ffffff", b: "#4fa3a5", raio: "#ffffff" },
  praia: { ceu: "#8fd3f0", chao: "#ead29a", a: "#2f9fc9", b: "#3f8f45", raio: "#d9f4ff" },
  espaco: { ceu: "#0d1030", chao: "#3a3550", a: "#7b5cff", b: "#ffb347", raio: "#2a2f6e" },
  neve: { ceu: "#cfe1f0", chao: "#f4f8fb", a: "#2f5d4a", b: "#ffffff", raio: "#ffffff" },
  deserto: { ceu: "#f3c98b", chao: "#d9a45f", a: "#4f8f4a", b: "#b9733f", raio: "#ffe7bf" },
  castelo: { ceu: "#9fb2c9", chao: "#7d8a6a", a: "#9c9a92", b: "#6d6a63", raio: "#dfe6f0" },
  escola: { ceu: "#e9f0d8", chao: "#c9a57a", a: "#2f5a3f", b: "#e8c06a", raio: "#fffbe8" },
  palco: { ceu: "#1b1030", chao: "#2a1d18", a: "#ff3d7f", b: "#ffd23d", raio: "#3a2160" },
};
function rnd(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
function corMix(h, k) { // clareia (k > 0) ou escurece (k < 0) uma cor hex
  var n = parseInt(h.slice(1), 16), r = n >> 16, g = n >> 8 & 255, b = n & 255, f = function (c) { return Math.round(k > 0 ? c + (255 - c) * k : c * (1 + k)); };
  return "rgb(" + f(r) + "," + f(g) + "," + f(b) + ")";
}

/* ---------- linha do tempo ---------- */
async function prepararCenas(plano, fr, W, H, aviso) {
  var cenas = plano.cenas, usadas = {}, creditos = [], dur = NARR.dur;
  aviso("Buscando b-roll de arquivo (domínio público) para as cenas…");
  var buscas = await Promise.all(cenas.map(function (c) {
    if (c.fundo !== "foto") return null;
    return buscarFotos(c.busca).then(function (a) { a = relevantes(a, c.busca); return a.length ? a : buscarFotos(c.busca2).then(function (b) { return relevantes(b, c.busca2); }); });
  }));
  aviso("Preparando as fotos e os personagens…");
  var L = [], porBusca = {}, ultFoto = null;
  for (var i = 0; i < cenas.length && i < fr.length; i++) {
    var c = Object.assign({}, cenas[i]), f = fr[i], pt = temposPalavras(f), foto = null;
    if (c.fundo === "foto") {
      var ch = c.enquadra + "|" + c.busca;
      if (porBusca[ch]) foto = porBusca[ch];
      var op = (buscas[i] || []).filter(function (x) { return !usadas[x.url]; });
      for (var k = 0; k < op.length && !foto; k++) {
        var img = await carregarFoto(op[k].url); if (!img) continue;
        usadas[op[k].url] = 1; foto = fotoTelaCheia(img, W, H, c.enquadra); porBusca[ch] = foto;
        creditos.push({ titulo: op[k].titulo, autor: op[k].autor, licenca: op[k].licenca, pagina: op[k].pagina });
      }
      if (!foto && ultFoto) foto = ultFoto; // sem foto boa: a anterior continua (melhor que uma foto errada)
      if (!foto) { c.fundo = "cartoon"; c.personagem = true; }
      else ultFoto = foto;
    }
    var t = i === 0 ? 0 : Math.max(f.ini - 0.06, (pt[c.palavra] || f.ini) - 0.06);
    L.push({ t: t, c: c, f: f, pt: pt, foto: foto, i: i });
  }
  L.forEach(function (s, j) { s.fim = j < L.length - 1 ? L[j + 1].t : dur + 0.5; s.micAntes = j > 0 && L[j - 1].c.microfone; });
  return { cenas: L, creditos: creditos, dur: dur, tem3d: L.some(function (s) { return s.c.fundo === "3d"; }) };
}
// foto em tela cheia, já com a cor da época (um pouco quente, contraste) e maior que a tela para a câmera andar
function fotoTelaCheia(img, W, H, enq) {
  var M = 1.18, w = Math.round(W * M), h = Math.round(H * M), cr = capa(img, w, h, enq === "retrato" ? 0.18 : 0.45);
  if (enq !== "retrato" && img.width / img.height > 1.25) { // paisagem larga: deixa sobrar largura para a panorâmica
    var r = h / img.height; w = Math.min(Math.round(img.width * r), Math.round(W * 2.2)); cr = capa(img, w, h, 0.45);
  }
  var c = cnv(w, h), x = c.getContext("2d");
  x.filter = "sepia(.22) saturate(.92) contrast(1.08) brightness(.97)";
  x.drawImage(img, cr[0], cr[1], cr[2], cr[3], 0, 0, w, h); x.filter = "none";
  return c;
}

/* ---------- personagem 2D (cartoon) ---------- */
function boneco2d(x, c, cx, cy, s, t, boca) {
  var pele = c.cor, roupa = c.roupa, tp = c.tipo, ln = Math.max(4, s * 0.035), bob = Math.sin(t * 3.2) * s * 0.012;
  x.save(); x.translate(cx, cy + bob); x.lineJoin = "round"; x.lineCap = "round"; x.strokeStyle = "#141414"; x.lineWidth = ln;
  function forma(f, cor) { x.fillStyle = cor; x.beginPath(); f(); x.fill(); x.stroke(); }
  // corpo e braços
  var bw = s * 0.62, bh = s * 0.62, by = s * 0.42;
  var braco = function (lado, ang) {
    x.save(); x.translate(lado * bw * 0.5, by + s * 0.06); x.rotate(ang);
    forma(function () { x.roundRect(-s * 0.07, 0, s * 0.14, s * 0.42, s * 0.06); }, roupa);
    forma(function () { x.arc(0, s * 0.46, s * 0.075, 0, 6.2832); }, pele); x.restore();
  };
  var aceno = c.acao === "acenar" ? -2.5 + Math.sin(t * 9) * 0.35 : c.acao === "apontar" ? -1.6 : c.acao === "pular" ? -2.6 : 0.25;
  braco(-1, -0.25); braco(1, -aceno);
  forma(function () { x.roundRect(-bw / 2, by, bw, bh, s * 0.1); }, roupa);
  if (c.objeto !== "nenhum") objeto2d(x, c.objeto, bw * 0.55, by + s * 0.42, s * 0.22, ln);
  // cabeça
  var hr = s * 0.36, quadrada = tp === "bloco" || tp === "robo" || tp === "dino";
  if (tp === "gato") { forma(function () { x.moveTo(-hr * 0.9, -hr * 0.5); x.lineTo(-hr * 0.7, -hr * 1.25); x.lineTo(-hr * 0.2, -hr * 0.85); x.closePath(); }, pele); forma(function () { x.moveTo(hr * 0.9, -hr * 0.5); x.lineTo(hr * 0.7, -hr * 1.25); x.lineTo(hr * 0.2, -hr * 0.85); x.closePath(); }, pele); }
  if (tp === "alien" || tp === "robo") { x.beginPath(); x.moveTo(0, -hr); x.lineTo(0, -hr * 1.45); x.stroke(); forma(function () { x.arc(0, -hr * 1.5, s * 0.04, 0, 6.2832); }, tp === "robo" ? "#ff4d4d" : "#b6ff5c"); }
  if (tp === "peludo") forma(function () { for (var a = 0; a < 6.28; a += 0.35) { var r = hr * (1.08 + (Math.round(a / 0.35) % 2) * 0.12); x.lineTo(Math.cos(a) * r, Math.sin(a) * r); } x.closePath(); }, pele);
  else if (quadrada) forma(function () { x.roundRect(-hr, -hr, hr * 2, hr * 2, hr * 0.22); }, pele);
  else if (tp === "alien") forma(function () { x.ellipse(0, 0, hr * 0.9, hr * 1.08, 0, 0, 6.2832); }, pele);
  else forma(function () { x.arc(0, 0, hr, 0, 6.2832); }, pele);
  if (tp === "dino") forma(function () { x.roundRect(-hr * 0.55, hr * 0.15, hr * 1.1, hr * 0.7, hr * 0.2); }, corMix(pele, -0.12));
  rosto2d(x, c.expressao, hr, ln, boca, tp);
  chapeu2d(x, c.chapeu, hr, ln, quadrada);
  x.restore();
}
function rosto2d(x, ex, r, ln, boca, tp) {
  var ey = -r * 0.12, ex1 = r * 0.36, er = r * (tp === "alien" ? 0.3 : 0.2), py = ex === "medo" || ex === "surpreso" ? -er * 0.15 : 0;
  [-1, 1].forEach(function (l) {
    x.fillStyle = tp === "alien" ? "#141414" : "#fff"; x.beginPath(); x.ellipse(l * ex1, ey, er, er * 1.15, 0, 0, 6.2832); x.fill(); x.stroke();
    if (tp !== "alien") { x.fillStyle = "#141414"; x.beginPath(); x.arc(l * ex1 + er * 0.15, ey + py, er * (ex === "medo" ? 0.35 : 0.5), 0, 6.2832); x.fill(); }
    else { x.fillStyle = "#fff"; x.beginPath(); x.arc(l * ex1 + er * 0.3, ey - er * 0.3, er * 0.25, 0, 6.2832); x.fill(); }
    // sobrancelha: ponta de dentro desce no bravo e sobe no triste e no medo
    var sy = ey - er * (ex === "surpreso" ? 1.9 : 1.5), d = ex === "bravo" ? er * 0.5 : ex === "triste" || ex === "medo" ? -er * 0.5 : 0;
    x.beginPath(); x.moveTo(l * (ex1 - er * 0.9), sy + d); x.lineTo(l * (ex1 + er * 1.0), sy - d * 0.4); x.stroke();
  });
  var my = r * 0.45, mw = r * 0.42;
  x.fillStyle = "#5a1a1a";
  if (boca > 0.05 || ex === "surpreso" || ex === "medo") {
    var ab = Math.max(boca, ex === "surpreso" ? 0.7 : ex === "medo" ? 0.45 : 0);
    x.beginPath(); x.ellipse(0, my, mw * (ex === "surpreso" ? 0.45 : 0.7), r * 0.05 + r * 0.22 * ab, 0, 0, 6.2832); x.fill(); x.stroke();
  } else if (ex === "feliz" || ex === "neutro") {
    x.beginPath(); x.arc(0, my - r * 0.18, mw, 0.35, Math.PI - 0.35); if (ex === "feliz") { x.closePath(); x.fill(); } x.stroke();
  } else if (ex === "triste") { x.beginPath(); x.arc(0, my + r * 0.25, mw * 0.8, Math.PI + 0.5, -0.5); x.stroke(); }
  else { x.beginPath(); x.moveTo(-mw * 0.7, my); x.lineTo(mw * 0.7, my); x.stroke(); }
  if (ex === "medo") { x.fillStyle = "#8fd3ff"; x.beginPath(); x.ellipse(r * 0.85, -r * 0.35, r * 0.07, r * 0.12, 0, 0, 6.2832); x.fill(); }
}
function chapeu2d(x, ch, r, ln, quad) {
  var top = -r * (quad ? 1 : 0.92);
  function f(cor, p) { x.fillStyle = cor; x.beginPath(); p(); x.fill(); x.stroke(); }
  if (ch === "coroa") f("#ffcf33", function () { x.moveTo(-r * 0.6, top + r * 0.1); x.lineTo(-r * 0.6, top - r * 0.45); x.lineTo(-r * 0.3, top - r * 0.2); x.lineTo(0, top - r * 0.55); x.lineTo(r * 0.3, top - r * 0.2); x.lineTo(r * 0.6, top - r * 0.45); x.lineTo(r * 0.6, top + r * 0.1); x.closePath(); });
  else if (ch === "bone") { f("#e8443a", function () { x.arc(0, top + r * 0.35, r * 0.82, Math.PI, 0); x.closePath(); }); f("#e8443a", function () { x.roundRect(0, top + r * 0.2, r * 1.1, r * 0.18, r * 0.08); }); }
  else if (ch === "capacete") f("#c9ced6", function () { x.arc(0, top + r * 0.45, r * 1.02, Math.PI, 0); x.closePath(); });
  else if (ch === "cartola") { f("#1d1d1d", function () { x.roundRect(-r * 0.5, top - r * 0.75, r, r * 0.85, 4); }); f("#1d1d1d", function () { x.roundRect(-r * 0.8, top + r * 0.02, r * 1.6, r * 0.15, 4); }); }
  else if (ch === "chef") { f("#ffffff", function () { x.roundRect(-r * 0.55, top - r * 0.35, r * 1.1, r * 0.5, 6); }); f("#ffffff", function () { x.arc(0, top - r * 0.55, r * 0.55, 0, 6.2832); }); }
  else if (ch === "lenco") f("#c0392b", function () { x.moveTo(-r * 0.95, top + r * 0.5); x.quadraticCurveTo(0, top - r * 0.5, r * 0.95, top + r * 0.5); x.closePath(); });
}
function objeto2d(x, o, cx, cy, s, ln) {
  x.save(); x.translate(cx, cy); x.lineWidth = ln;
  function f(cor, p) { x.fillStyle = cor; x.beginPath(); p(); x.fill(); x.stroke(); }
  if (o === "pizza") { f("#f2b84b", function () { x.moveTo(0, -s); x.lineTo(s * 0.8, s * 0.6); x.lineTo(-s * 0.8, s * 0.6); x.closePath(); }); x.fillStyle = "#d63a2f"; [[0, -0.2], [-0.3, 0.3], [0.3, 0.3]].forEach(function (p) { x.beginPath(); x.arc(p[0] * s, p[1] * s, s * 0.14, 0, 6.2832); x.fill(); }); }
  else if (o === "celular") f("#222", function () { x.roundRect(-s * 0.35, -s * 0.6, s * 0.7, s * 1.2, s * 0.12); });
  else if (o === "livro") f("#c0392b", function () { x.rect(-s * 0.6, -s * 0.45, s * 1.2, s * 0.9); });
  else if (o === "moeda" || o === "bola") f(o === "moeda" ? "#ffcf33" : "#f5f5f5", function () { x.arc(0, 0, s * 0.55, 0, 6.2832); });
  else if (o === "panela") { f("#8a929c", function () { x.roundRect(-s * 0.7, -s * 0.3, s * 1.4, s * 0.7, s * 0.1); }); x.beginPath(); x.moveTo(s * 0.7, -s * 0.15); x.lineTo(s * 1.2, -s * 0.15); x.stroke(); }
  else if (o === "bolo") { f("#f7a8c4", function () { x.roundRect(-s * 0.7, -s * 0.3, s * 1.4, s * 0.7, s * 0.1); }); f("#d6213a", function () { x.arc(0, -s * 0.45, s * 0.14, 0, 6.2832); }); }
  else if (o === "espada") { f("#d9dee5", function () { x.rect(-s * 0.08, -s * 1.3, s * 0.16, s * 1.2); }); f("#8a5a2b", function () { x.rect(-s * 0.35, -s * 0.12, s * 0.7, s * 0.16); }); }
  else if (o === "presente") { f("#3aa0ff", function () { x.rect(-s * 0.55, -s * 0.5, s * 1.1, s); }); x.strokeStyle = "#ffcf33"; x.beginPath(); x.moveTo(0, -s * 0.5); x.lineTo(0, s * 0.5); x.stroke(); }
  x.restore();
}
function fundoCartoon(x, W, H, cen, t) {
  var p = CENARIO[cen] || CENARIO.cidade, g = x.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, p.ceu); g.addColorStop(1, corMix(p.ceu, -0.25)); x.fillStyle = g; x.fillRect(0, 0, W, H);
  x.save(); x.translate(W / 2, H * 0.42); x.rotate(t * 0.12); x.fillStyle = p.raio; x.globalAlpha = 0.45;
  for (var k = 0; k < 14; k++) { x.beginPath(); x.moveTo(0, 0); x.arc(0, 0, H, k * 0.4488, k * 0.4488 + 0.2); x.closePath(); x.fill(); }
  x.restore();
  x.fillStyle = p.chao; x.fillRect(0, H * 0.82, W, H * 0.18);
}

/* ---------- 3D (three.js) ---------- */
async function criar3d(W, H) {
  var T = await import(THREE_URL);
  var canvas = document.createElement("canvas"); canvas.width = W; canvas.height = H;
  var rd = new T.WebGLRenderer({ canvas: canvas, antialias: true, preserveDrawingBuffer: true });
  rd.setSize(W, H, false); rd.shadowMap.enabled = true; rd.shadowMap.type = T.PCFSoftShadowMap; rd.outputColorSpace = T.SRGBColorSpace;
  var mundos = {}, bonecos = {};
  function mat(cor, o) { return new T.MeshStandardMaterial(Object.assign({ color: cor, roughness: 0.8, flatShading: true }, o || {})); }
  function caixa(w, h, d, cor, o) { var m = new T.Mesh(new T.BoxGeometry(w, h, d), mat(cor, o)); m.castShadow = m.receiveShadow = true; return m; }
  function esfera(r, cor, o) { var m = new T.Mesh(new T.SphereGeometry(r, 16, 12), mat(cor, o)); m.castShadow = true; return m; }
  function cil(rt, rb, h, cor, n) { var m = new T.Mesh(new T.CylinderGeometry(rt, rb, h, n || 12), mat(cor)); m.castShadow = m.receiveShadow = true; return m; }
  function mundo(nome) {
    if (mundos[nome]) return mundos[nome];
    var p = CENARIO[nome] || CENARIO.cidade, cena = new T.Scene(), g = new T.Group();
    cena.background = new T.Color(p.ceu); cena.fog = new T.Fog(p.ceu, 9, nome === "espaco" ? 80 : 32);
    cena.add(new T.HemisphereLight(0xffffff, new T.Color(p.chao), nome === "espaco" || nome === "palco" ? 0.9 : 1.6));
    var sol = new T.DirectionalLight(0xfff1dc, nome === "palco" ? 1.2 : 2.4); sol.position.set(4, 9, 6); sol.castShadow = true;
    sol.shadow.mapSize.set(1024, 1024); Object.assign(sol.shadow.camera, { left: -8, right: 8, top: 8, bottom: -8 }); cena.add(sol);
    var chao = new T.Mesh(new T.PlaneGeometry(120, 120), mat(p.chao)); chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true; g.add(chao);
    for (var k = 0; k < 26; k++) {
      var a = rnd(k) * 6.283, r = 4 + rnd(k + 9) * 14, X = Math.cos(a) * r, Z = Math.sin(a) * r - 4, o;
      if (Math.abs(X) < 2.2 && Z > -3) continue; // deixa o centro livre para o personagem e a câmera
      if (nome === "floresta" || nome === "neve") { o = new T.Group(); o.add(cil(0.15, 0.2, 1.2, "#6b4a2b")); var copa = new T.Mesh(new T.ConeGeometry(0.9 + rnd(k) * 0.5, 2.6, 7), mat(nome === "neve" ? "#2f5d4a" : (k % 2 ? p.a : p.b))); copa.position.y = 2; copa.castShadow = true; o.add(copa); if (nome === "neve") { var tp = new T.Mesh(new T.ConeGeometry(0.45, 0.8, 7), mat("#ffffff")); tp.position.y = 3; o.add(tp); } o.position.y = 0.6; }
      else if (nome === "cidade" || nome === "castelo") { var hh = 2 + rnd(k + 3) * (nome === "cidade" ? 7 : 4); o = caixa(1.6 + rnd(k) * 1.5, hh, 1.6, nome === "castelo" ? (k % 2 ? p.a : p.b) : ["#d98c5f", "#8fa3c4", "#e6c27a", "#9cc49a", "#c98bb0"][k % 5]); o.position.y = hh / 2; }
      else if (nome === "deserto") { o = new T.Group(); var tr = cil(0.25, 0.3, 1.8, "#4f8f4a"); tr.position.y = 0.9; o.add(tr); var br = cil(0.15, 0.15, 0.8, "#4f8f4a"); br.position.set(0.35, 1.1, 0); o.add(br); }
      else if (nome === "praia") { if (k % 3) continue; o = new T.Group(); var tc = cil(0.12, 0.18, 3, "#9a7148"); tc.position.y = 1.5; o.add(tc); var fo = new T.Mesh(new T.ConeGeometry(1.4, 0.6, 6), mat("#3f8f45")); fo.position.y = 3.1; o.add(fo); }
      else if (nome === "espaco") { o = esfera(0.08, "#ffffff", { emissive: "#ffffff" }); o.position.y = 3 + rnd(k + 5) * 12; o.castShadow = false; }
      else continue;
      o.position.x = X; o.position.z = Z; g.add(o);
    }
    if (nome === "casa" || nome === "cozinha" || nome === "escola" || nome === "palco") {
      var parede = caixa(16, 7, 0.3, p.a); parede.position.set(0, 3.5, -3.2); g.add(parede);
      if (nome === "cozinha") { var bal = caixa(4, 1, 1, p.b); bal.position.set(0, 0.5, -1.6); g.add(bal); }
      if (nome === "escola") { var lousa = caixa(5, 2.2, 0.1, "#244a35"); lousa.position.set(0, 3, -3); g.add(lousa); }
      if (nome === "casa") { var jan = caixa(1.8, 1.6, 0.1, "#bfe3ff"); jan.position.set(-2.5, 3.2, -3); g.add(jan); var sofa = caixa(3, 0.9, 1, p.b); sofa.position.set(2.8, 0.45, -2.4); g.add(sofa); }
      if (nome === "palco") { [-3, 3].forEach(function (lx, n) { var sp = new T.SpotLight(n ? p.a : p.b, 60, 20, 0.5, 0.5); sp.position.set(lx, 7, 3); sp.target.position.set(0, 0, 0); cena.add(sp); cena.add(sp.target); }); }
    }
    if (nome === "praia") { var mar = new T.Mesh(new T.PlaneGeometry(120, 40), mat("#2f9fc9", { roughness: 0.3 })); mar.rotation.x = -Math.PI / 2; mar.position.set(0, 0.02, -26); g.add(mar); }
    if (nome === "espaco") { var pl = esfera(4, "#7b5cff"); pl.position.set(-8, 7, -22); g.add(pl); }
    if (nome === "floresta") { var fog = new T.Group(); for (var q = 0; q < 6; q++) { var pe = caixa(0.6, 0.15, 0.15, "#5b3a22"); pe.rotation.y = q; fog.add(pe); } var fl = new T.Mesh(new T.ConeGeometry(0.35, 0.7, 6), mat("#ff8a2a", { emissive: "#ff5a00", emissiveIntensity: 1.2 })); fl.position.y = 0.4; fog.add(fl); var luz = new T.PointLight(0xff8a3a, 6, 6); luz.position.y = 0.8; fog.add(luz); fog.position.set(1.8, 0, -1.2); g.add(fog); }
    cena.add(g);
    var B = new T.Group(); cena.add(B); // onde entram os personagens
    mundos[nome] = { cena: cena, B: B };
    return mundos[nome];
  }
  function boneco(c, n) {
    var ch = [c.tipo, c.cor, c.roupa, c.chapeu, c.objeto, n].join("|");
    if (bonecos[ch]) return bonecos[ch];
    var pele = c.cor, roupa = c.roupa, tp = c.tipo, g = new T.Group(), esc = tp === "peludo" ? 1.25 : tp === "gato" ? 0.8 : 1;
    if (n) { pele = "#" + new T.Color(pele).offsetHSL(n * 0.03, 0, n % 2 ? 0.12 : -0.1).getHexString(); roupa = "#" + new T.Color(roupa).offsetHSL(n * 0.13, 0, 0).getHexString(); }
    var pelo = tp === "peludo" ? pele : roupa;
    var corpo = caixa(0.8, 0.9, 0.45, pelo); corpo.position.y = 1.15; g.add(corpo);
    [-0.2, 0.2].forEach(function (lx) { var pe = caixa(0.32, 0.7, 0.35, tp === "peludo" ? pele : "#2d3142"); pe.position.set(lx, 0.35, 0); g.add(pe); });
    var bE = new T.Group(), bD = new T.Group(); bE.position.set(-0.52, 1.55, 0); bD.position.set(0.52, 1.55, 0);
    [bE, bD].forEach(function (b) { var m = caixa(0.24, 0.8, 0.26, pelo); m.position.y = -0.4; b.add(m); var mao = caixa(0.24, 0.2, 0.26, pele); mao.position.y = -0.85; b.add(mao); g.add(b); });
    var cab = new T.Group(); cab.position.y = 1.95; g.add(cab);
    var cub = tp === "bloco" || tp === "robo" || tp === "dino";
    var cabeca = cub ? caixa(0.78, 0.74, 0.72, pele, tp === "robo" ? { metalness: 0.6, roughness: 0.35 } : null) : esfera(0.44, pele); cabeca.position.y = 0.05;
    if (tp === "alien") cabeca.scale.set(0.95, 1.2, 0.95);
    cab.add(cabeca);
    if (tp === "dino") { var foc = caixa(0.6, 0.35, 0.5, pele); foc.position.set(0, -0.08, 0.45); cab.add(foc); var cauda = new T.Mesh(new T.ConeGeometry(0.3, 1.2, 6), mat(pele)); cauda.rotation.x = -1.2; cauda.position.set(0, 0.8, -0.6); g.add(cauda); }
    if (tp === "gato") [-0.25, 0.25].forEach(function (lx) { var o = new T.Mesh(new T.ConeGeometry(0.14, 0.3, 4), mat(pele)); o.position.set(lx, 0.48, 0); cab.add(o); });
    if (tp === "alien" || tp === "robo") { var an = cil(0.02, 0.02, 0.4, "#333"); an.position.y = 0.6; cab.add(an); var bo = esfera(0.07, tp === "robo" ? "#ff4d4d" : "#b6ff5c", { emissive: tp === "robo" ? "#ff2222" : "#88ff22" }); bo.position.y = 0.82; cab.add(bo); }
    if (tp === "peludo") for (var k = 0; k < 22; k++) { var a = rnd(k) * 6.28, b = (rnd(k + 3) - 0.5) * 2.2, tuf = esfera(0.13, corMix(pele, -0.12)); tuf.position.set(Math.sin(a) * Math.cos(b) * 0.44, 0.05 + Math.sin(b) * 0.4, Math.cos(a) * Math.cos(b) * 0.4 - (Math.cos(a) > 0.6 && Math.abs(b) < 0.7 ? 0.2 : 0)); cab.add(tuf); }
    var z = cub ? 0.37 : 0.4, olhoR = tp === "alien" ? 0.13 : 0.09, olhos = [];
    [-0.17, 0.17].forEach(function (lx) { var ol = esfera(olhoR, tp === "alien" ? "#111" : "#fff", { roughness: 0.3 }); ol.position.set(lx, 0.1, z); cab.add(ol); if (tp !== "alien") { var pu = esfera(olhoR * 0.55, "#111"); pu.position.set(lx, 0.1, z + olhoR * 0.7); cab.add(pu); olhos.push(pu); } });
    var boca = caixa(0.24, 0.08, 0.06, "#5a1a1a"); boca.position.set(0, -0.14, z + (tp === "dino" ? 0.35 : 0.01)); cab.add(boca);
    var sob = []; [-0.17, 0.17].forEach(function (lx) { var s = caixa(0.18, 0.04, 0.04, "#2a1a12"); s.position.set(lx, 0.27, z + 0.02); cab.add(s); sob.push(s); });
    var cy = cub ? 0.37 : 0.38;
    if (c.chapeu === "coroa") { var co = cil(0.3, 0.3, 0.22, "#ffcf33", 8); co.position.y = cy + 0.1; cab.add(co); }
    else if (c.chapeu === "cartola") { var ct = cil(0.26, 0.26, 0.45, "#1d1d1d"); ct.position.y = cy + 0.22; cab.add(ct); var ab = cil(0.42, 0.42, 0.04, "#1d1d1d"); ab.position.y = cy; cab.add(ab); }
    else if (c.chapeu === "chef") { var cf = cil(0.3, 0.26, 0.3, "#ffffff"); cf.position.y = cy + 0.12; cab.add(cf); var cp = esfera(0.34, "#ffffff"); cp.position.y = cy + 0.38; cab.add(cp); }
    else if (c.chapeu === "bone" || c.chapeu === "capacete") { var bn = new T.Mesh(new T.SphereGeometry(cub ? 0.5 : 0.47, 16, 8, 0, 6.29, 0, 1.4), mat(c.chapeu === "bone" ? "#e8443a" : "#c9ced6")); bn.position.y = cub ? 0.12 : 0.06; cab.add(bn); if (c.chapeu === "bone") { var ab2 = caixa(0.5, 0.04, 0.35, "#e8443a"); ab2.position.set(0, cy - 0.02, 0.4); cab.add(ab2); } }
    else if (c.chapeu === "lenco") { var le = new T.Mesh(new T.SphereGeometry(0.47, 16, 8, 0, 6.29, 0, 0.75), mat("#c0392b")); le.position.y = 0.06; cab.add(le); }
    var obj = objeto3d(c.objeto); if (obj) { obj.position.set(0, -0.95, 0.2); bD.add(obj); }
    g.scale.setScalar(esc);
    var r = { g: g, cab: cab, boca: boca, bE: bE, bD: bD, sob: sob, olhos: olhos };
    bonecos[ch] = r; return r;
  }
  function objeto3d(o) {
    if (!o || o === "nenhum") return null;
    var g = new T.Group();
    if (o === "pizza") { var p = cil(0.32, 0.32, 0.05, "#f2b84b", 16); g.add(p); for (var k = 0; k < 5; k++) { var pe = cil(0.05, 0.05, 0.02, "#c0392b"); pe.position.set(Math.cos(k * 1.3) * 0.18, 0.035, Math.sin(k * 1.3) * 0.18); g.add(pe); } g.rotation.x = 1.2; }
    else if (o === "panela") { g.add(cil(0.3, 0.26, 0.28, "#8a929c")); var cb = caixa(0.4, 0.05, 0.06, "#333"); cb.position.x = 0.45; g.add(cb); }
    else if (o === "celular") g.add(caixa(0.18, 0.34, 0.03, "#222"));
    else if (o === "livro") g.add(caixa(0.36, 0.46, 0.1, "#c0392b"));
    else if (o === "moeda") { var m = cil(0.2, 0.2, 0.04, "#ffcf33"); m.rotation.x = 1.57; g.add(m); }
    else if (o === "bola") g.add(esfera(0.25, "#f5f5f5"));
    else if (o === "bolo") { g.add(cil(0.3, 0.3, 0.25, "#f7a8c4")); var ce = esfera(0.06, "#d6213a"); ce.position.y = 0.17; g.add(ce); }
    else if (o === "espada") { var l = caixa(0.06, 0.9, 0.02, "#d9dee5", { metalness: 0.8, roughness: 0.2 }); l.position.y = 0.5; g.add(l); g.add(caixa(0.3, 0.06, 0.06, "#8a5a2b")); }
    else if (o === "presente") { g.add(caixa(0.4, 0.4, 0.4, "#3aa0ff")); g.add(caixa(0.42, 0.42, 0.08, "#ffcf33")); }
    return g;
  }
  var cam = new T.PerspectiveCamera(50, W / H, 0.05, 200), alvo = new T.Vector3(), bastao = cil(0.015, 0.015, 1, "#222");
  return function desenhar3d(x, s, t, u, falando) {
    var c = s.c, M = mundo(c.cenario);
    while (M.B.children.length) M.B.remove(M.B.children[0]);
    var gente = [];
    if (c.personagem !== false) gente.push(boneco(c, 0));
    for (var n = 1; n <= c.grupo; n++) { var o = boneco(c, n); o.g.position.set((n % 2 ? -1 : 1) * (1.15 + Math.floor((n - 1) / 2) * 0.8), 0, -1.4 - Math.floor((n - 1) / 2) * 0.9); o.g.rotation.y = (n % 2 ? 0.35 : -0.35); gente.push(o); }
    gente.forEach(function (b, n) {
      M.B.add(b.g); if (!n) { b.g.position.set(0, 0, 0); b.g.rotation.y = 0; }
      var fase = t * (c.acao === "correr" ? 9 : 3) + n * 1.7, ex = c.expressao;
      b.g.position.y = c.acao === "pular" && !n ? Math.abs(Math.sin(t * 5)) * 0.4 : Math.abs(Math.sin(fase)) * 0.03;
      b.cab.rotation.z = Math.sin(fase * 0.5) * 0.05; b.cab.rotation.x = ex === "triste" ? 0.25 : 0;
      b.boca.scale.set(ex === "surpreso" ? 0.7 : 1, !n && falando ? 1 + 1.6 * falando : ex === "surpreso" || ex === "medo" ? 2.2 : ex === "feliz" ? 1.4 : 1, 0.5);
      b.sob.forEach(function (sb, k) { sb.rotation.z = (k ? -1 : 1) * (ex === "bravo" ? -0.45 : ex === "triste" || ex === "medo" ? 0.4 : 0); sb.position.y = ex === "surpreso" ? 0.33 : 0.27; });
      var acao = n ? (t % 4 < 2 ? "acenar" : "falar") : c.acao;
      b.bE.rotation.set(0, 0, 0.15); b.bD.rotation.set(0, 0, -0.15);
      if (acao === "acenar") b.bD.rotation.z = 2.6 + Math.sin(t * 9 + n) * 0.35;
      else if (acao === "apontar") { b.bD.rotation.x = -1.4; }
      else if (acao === "correr") { b.bE.rotation.x = Math.sin(fase) * 0.9; b.bD.rotation.x = -Math.sin(fase) * 0.9; }
      else if (acao === "comer" || acao === "cozinhar") { b.bD.rotation.x = -1.0 - Math.abs(Math.sin(t * 4)) * 0.5; b.bE.rotation.x = -0.6; }
      else if (acao === "pular") { b.bE.rotation.z = 2.5; b.bD.rotation.z = -2.5; }
      else b.bD.rotation.x = -0.3 - Math.sin(t * 2) * 0.15;
    });
    // câmera
    var modo = c.camera, sh = function (k, f) { return Math.sin(t * f) * k + Math.sin(t * f * 2.3 + 1) * k * 0.5; };
    var esc = c.tipo === "peludo" ? 1.25 : c.tipo === "gato" ? 0.8 : 1, cabY = 2.0 * esc;
    if (modo === "selfie" && c.personagem !== false) {
      cam.fov = 84; cam.position.set(0.4 + sh(0.04, 1.3), cabY + 0.2 + sh(0.05, 1.7), 1.75 + u * 0.02); alvo.set(0.05, cabY - 0.35, 0);
      var heroi = gente[0]; heroi.bD.rotation.set(-1.35, 0, -0.25); heroi.bE.rotation.z = 0.15;
      M.B.add(bastao);
      var mao = new T.Vector3(0.62 * esc, 1.5 * esc, 0.75 * esc); bastao.position.copy(mao.clone().add(cam.position).multiplyScalar(0.5)); bastao.scale.y = mao.distanceTo(cam.position); bastao.lookAt(cam.position); bastao.rotateX(Math.PI / 2);
    } else if (modo === "close") { cam.fov = 40; cam.position.set(sh(0.02, 0.8), cabY - 0.05, 3.0 - u * 0.06); alvo.set(0, cabY - 0.05, 0); }
    else if (modo === "orbita") { var a = -0.6 + u * 0.25; cam.fov = 45; cam.position.set(Math.sin(a) * 5.5, 2.4, Math.cos(a) * 5.5); alvo.set(0, 1.2, 0); }
    else { cam.fov = 50; cam.position.set(0.5, 2.1, 8.4 - u * 0.15); alvo.set(0, 1.35, -0.4); }
    cam.aspect = W / H; cam.updateProjectionMatrix(); cam.lookAt(alvo);
    rd.render(M.cena, cam);
    x.drawImage(rd.domElement, 0, 0, W, H);
    if (modo === "selfie") lenteSelfie(x, W, H);
  };
}
function lenteSelfie(x, W, H) { // vinheta redonda de lente olho de peixe
  var g = x.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.45, W / 2, H / 2, Math.max(W, H) * 0.62);
  g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(0,0,0,.55)"); x.fillStyle = g; x.fillRect(0, 0, W, H);
}

/* ---------- sobreposições ---------- */
function contorno(x, txt, X, Y, cor, borda) { x.lineJoin = "round"; x.lineWidth = borda; x.strokeStyle = "#000"; x.strokeText(txt, X, Y); x.fillStyle = cor; x.fillText(txt, X, Y); }
function legendaCurta(x, s, t, W, H, ac) {
  var w = s.f.texto.split(/\s+/).filter(Boolean), pt = s.pt, bl = [], at = [];
  w.forEach(function (p, k) { at.push(k); if (at.length >= 2 || w.slice(at[0], k + 1).join(" ").length > 12 || /[.,!?;:…]$/.test(p)) { bl.push(at); at = []; } });
  if (at.length) bl.push(at);
  var b = null; bl.forEach(function (q) { if (t >= pt[q[0]] - 0.04) b = q; });
  if (!b || t > s.f.fim + 0.3) return;
  var tam = Math.round(Math.min(W, H * 0.5625) * 0.095), u = t - pt[b[0]], k = 1 + 0.18 * (1 - easeQ(u / 0.12));
  x.save(); x.translate(W / 2, H * 0.72); x.scale(k, k); x.font = "900 " + tam + "px Montserrat, Figtree, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle";
  var partes = b.map(function (n) { return { p: w[n].toUpperCase(), d: n === s.c.destaque }; }), larg = x.measureText(partes.map(function (q) { return q.p; }).join(" ")).width;
  if (larg > W * 0.86) { var enc = W * 0.86 / larg; tam = Math.floor(tam * enc); larg *= enc; x.font = "900 " + tam + "px Montserrat, Figtree, sans-serif"; }
  var X = -larg / 2;
  x.textAlign = "left";
  partes.forEach(function (q) { var ww = x.measureText(q.p + " ").width; contorno(x, q.p, X, 0, q.d ? ac : "#ffffff", tam * 0.2); X += ww; });
  x.restore();
}
function microfone(x, W, H, u, entra) {
  var k = entra ? easeQ(u / 0.35) : 1, s = Math.min(W, H * 0.5625), bx = W * 0.62 + (1 - k) * W * 0.6, by = H * 0.6 + Math.sin(u * 2.2) * s * 0.01;
  x.save(); x.translate(bx, by); x.rotate(-0.55);
  x.fillStyle = "#1c1c1c"; x.beginPath(); x.roundRect(-s * 0.035, s * 0.05, s * 0.07, s * 0.62, s * 0.03); x.fill();
  x.fillStyle = "#e8443a"; x.fillRect(-s * 0.05, s * 0.06, s * 0.1, s * 0.09);
  var g = x.createRadialGradient(-s * 0.03, -s * 0.03, s * 0.01, 0, 0, s * 0.09); g.addColorStop(0, "#d8dbe0"); g.addColorStop(1, "#5d636b");
  x.fillStyle = g; x.beginPath(); x.arc(0, 0, s * 0.085, 0, 6.2832); x.fill();
  x.strokeStyle = "rgba(0,0,0,.25)"; x.lineWidth = 2; for (var a = -0.07; a <= 0.07; a += 0.025) { x.beginPath(); x.moveTo(a * s, -s * 0.08); x.lineTo(a * s, s * 0.08); x.stroke(); }
  x.restore();
}
function fichaCanto(x, s, t, W, H, ac) {
  var c = s.c; if (!c.ficha_texto && !c.ficha_rotulo) return;
  var u = t - s.t, a = lim(u / 0.2, 0, 1) * lim((Math.min(s.fim, s.t + 5) - t) / 0.25, 0, 1); if (a <= 0) return;
  var m = Math.min(W, H * 0.5625), tx = W * 0.07, ty = H * 0.075;
  x.save(); x.globalAlpha = a; x.textAlign = "left"; x.textBaseline = "alphabetic";
  x.font = "700 " + Math.round(m * 0.034) + "px Figtree, sans-serif"; contorno(x, c.ficha_rotulo, tx, ty + m * 0.04, "#ffffff", m * 0.008);
  var fs = m * 0.1; x.font = "900 " + Math.round(fs) + "px Montserrat, sans-serif";
  var lw = x.measureText(c.ficha_texto || "").width; if (lw > W - 2 * tx) { fs *= (W - 2 * tx) / lw; x.font = "900 " + Math.round(fs) + "px Montserrat, sans-serif"; }   // "MILHÕES DE ANOS" cabe na largura
  contorno(x, c.ficha_texto, tx, ty + m * 0.045 + fs, ac, m * 0.016);
  x.restore();
}
function etiquetaNome(x, s, t, W, H, ac) {
  var c = s.c; if (!c.etiqueta) return;
  var u = t - s.t, k = easeQ((u - 0.15) / 0.3); if (k <= 0) return;
  var m = Math.min(W, H * 0.5625), tam = Math.round(m * 0.042), y = H * 0.83;
  x.save(); x.font = "800 " + tam + "px Figtree, sans-serif"; var w = x.measureText(c.etiqueta).width + tam * 1.4;
  x.translate(-(1 - k) * (w + W * 0.06), 0);
  x.fillStyle = ac; x.fillRect(W * 0.06, y - tam * 0.95, tam * 0.35, tam * 1.9);
  x.fillStyle = "rgba(255,255,255,.95)"; x.fillRect(W * 0.06 + tam * 0.35, y - tam * 0.95, w, tam * 1.9);
  x.fillStyle = "#141414"; x.textBaseline = "middle"; x.fillText(c.etiqueta, W * 0.06 + tam * 1.05, y + tam * 0.05);
  x.restore();
}
function tituloGrande(x, s, t, W, H, ac) {
  var c = s.c; if (!c.texto_tela) return;
  var u = t - s.t; if (u > 1.6) return;
  var m = Math.min(W, H * 0.5625), k = u < 0.18 ? 0.6 + 0.6 * easeQ(u / 0.18) : 1.2 - 0.2 * easeQ((u - 0.18) / 0.3), a = lim((1.6 - u) / 0.25, 0, 1);
  x.save(); x.globalAlpha = a; x.translate(W / 2, H * 0.3); x.rotate(-0.05); x.scale(k, k);
  var fs = m * 0.15; x.font = "900 " + Math.round(fs) + "px Montserrat, sans-serif";
  var lw = x.measureText(c.texto_tela).width * 1.2; if (lw > W * 0.9) { fs *= W * 0.9 / lw; x.font = "900 " + Math.round(fs) + "px Montserrat, sans-serif"; }   // frase longa: diminui para caber no maior zoom (1,2×)
  x.textAlign = "center"; x.textBaseline = "middle";
  x.fillStyle = "#000"; x.fillText(c.texto_tela, m * 0.012, m * 0.014); contorno(x, c.texto_tela, 0, 0, ac, m * 0.025);
  x.restore();
}
function hudSelfie(x, t, W, H) {
  var m = Math.min(W, H * 0.5625), s = Math.floor(t), txt = "REC " + ("0" + Math.floor(s / 60)).slice(-2) + ":" + ("0" + s % 60).slice(-2);
  x.save(); x.font = "700 " + Math.round(m * 0.035) + "px Figtree, sans-serif"; x.textBaseline = "middle"; x.textAlign = "left";
  if (Math.floor(t * 2) % 2 === 0) { x.fillStyle = "#ff3b30"; x.beginPath(); x.arc(W - m * 0.3, H * 0.06, m * 0.016, 0, 6.2832); x.fill(); }
  contorno(x, txt, W - m * 0.27, H * 0.06, "#fff", m * 0.006);
  x.strokeStyle = "rgba(255,255,255,.8)"; x.lineWidth = m * 0.006; var e = m * 0.07, p = m * 0.05;
  [[p, p, 1, 1], [W - p, p, -1, 1], [p, H - p, 1, -1], [W - p, H - p, -1, -1]].forEach(function (q) { x.beginPath(); x.moveTo(q[0], q[1] + q[3] * e); x.lineTo(q[0], q[1]); x.lineTo(q[0] + q[2] * e, q[1]); x.stroke(); });
  x.restore();
}
function graoFilme(W, H) { var c = cnv(256, 256), x = c.getContext("2d"), d = x.createImageData(256, 256); for (var i = 0; i < d.data.length; i += 4) { var v = Math.random() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 18; } x.putImageData(d, 0, 0); return c; }

/* ---------- quadro ---------- */
function criarDesenhoCenas(L, W, H, d3, ac) {
  var grao = graoFilme(), vin = cnv(W, H), vx = vin.getContext("2d"), g = vx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.35, W / 2, H / 2, Math.max(W, H) * 0.7);
  g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, "rgba(0,0,0,.5)"); vx.fillStyle = g; vx.fillRect(0, 0, W, H);
  return function (x, t) {
    var s = L.cenas[0]; L.cenas.forEach(function (q) { if (q.t <= t) s = q; });
    var c = s.c, u = Math.max(0, t - s.t), d = Math.max(1, s.fim - s.t);
    var f = s.f, falando = 0;
    if (t >= f.ini && t <= f.fim) { var fase = (t - f.ini) * 11; falando = 0.25 + 0.75 * Math.abs(Math.sin(fase)) * (0.6 + 0.4 * Math.sin(fase * 0.37)); }
    if (c.fundo === "foto" && s.foto) {
      var fo = s.foto, p = lim(u / d, 0, 1), base = Math.max(W / fo.width, H / fo.height), z = base * (c.movimento === "afasta" ? 1.12 - 0.1 * p : c.movimento === "aproxima" ? 1.02 + 0.1 * p : 1.04);
      var fw = fo.width * z, fh = fo.height * z, sobra = fw - W, px = c.movimento === "esquerda" ? -sobra * (0.65 - 0.3 * p) : c.movimento === "direita" ? -sobra * (0.35 + 0.3 * p) : -sobra / 2;
      x.drawImage(fo, px, -(fh - H) * (c.enquadra === "retrato" ? 0.25 : 0.5), fw, fh);
      x.save(); x.globalCompositeOperation = "overlay"; x.fillStyle = x.createPattern(grao, "repeat"); x.translate((t * 977) % 256, (t * 613) % 256); x.fillRect(-256, -256, W + 512, H + 512); x.restore();
      x.drawImage(vin, 0, 0);
    } else if (c.fundo === "3d" && d3) {
      d3(x, s, t, u, falando);
    } else {
      fundoCartoon(x, W, H, c.cenario, t);
      var m = Math.min(W, H * 0.5625), zoom = 1 + Math.min(0.08, u * 0.02);
      boneco2d(x, c, W / 2, H * 0.5, m * 0.95 * zoom, t, falando);
    }
    if (c.microfone) microfone(x, W, H, u, !s.micAntes);
    if (c.fundo === "3d" && c.camera === "selfie") hudSelfie(x, t, W, H);
    // corte com piscar curto (só quando muda o fundo), como nos Shorts de IA
    if (s.i > 0 && u < 0.08) { x.fillStyle = "rgba(255,255,255," + (0.35 * (1 - u / 0.08)) + ")"; x.fillRect(0, 0, W, H); }
    fichaCanto(x, s, t, W, H, ac);
    etiquetaNome(x, s, t, W, H, ac);
    tituloGrande(x, s, t, W, H, ac);
    legendaCurta(x, s, t, W, H, ac);
  };
}
function efeitosDasCenas(L) {
  var ev = [];
  L.cenas.forEach(function (s, j) {
    if (j > 0) ev.push(["whoosh", s.t - 0.08, s.c.fundo === "foto" ? 0.3 : 0.45]);
    if (s.c.texto_tela) ev.push(["thud", s.t + 0.02, 0.7]);
    if (s.c.etiqueta) ev.push(["tipo", s.t + 0.2, 0.45]);
    if (s.c.ficha_texto) ev.push([/^\d/.test(s.c.ficha_texto) ? "contador" : "pop", s.t + 0.05, 0.4]);
    if (s.c.microfone && !s.micAntes) ev.push(["pop", s.t + 0.25, 0.5]);
  });
  ev.push(["ding", Math.max(0, L.dur - 1.2), 0.3]);
  ev.sort(function (a, b) { return a[1] - b[1]; });
  var out = [], ult = -1; ev.forEach(function (e) { if (e[1] - ult >= 0.1 && e[1] >= 0) { out.push(e); ult = e[1]; } });
  return out;
}
function dimensoesDoDesign() {
  var f = formatoVideo();
  return { "16:9": [1920, 1080], "9:16": [1080, 1920], "1:1": [1080, 1080], "4:5": [1080, 1350] }[f] || [1080, 1920];
}
// ponto de entrada: plano do Claude (versão 3) → MP4
async function renderizarCenas(plano, aviso) {
  var dm = dimensoesDoDesign(), W = dm[0], H = dm[1], fr = NARR.frases, ac = ((designAtual() || {}).paleta || {}).ac || "#ffd60a";
  var L = await prepararCenas(plano, fr, W, H, aviso);
  S.creditos = L.creditos; save();
  var d3 = null;
  if (L.tem3d) { aviso("Carregando o 3D…"); d3 = await criar3d(W, H); }
  return codificarVideo(W, H, criarDesenhoCenas(L, W, H, d3, ac), NARR.dur, efeitosDasCenas(L), true, aviso);
}
