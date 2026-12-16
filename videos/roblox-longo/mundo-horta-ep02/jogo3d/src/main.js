// Cenas "dentro do jogo" do episódio 2 (o mundo virou um jogo de horta). Uma página, várias cenas: ?cena=NOME.
// Mesmo método do protótipo: blocos com contorno escuro, rosto 2D só na frente, céu em degradê, interface 2D por cima.
// Tudo é função pura de t (renderAt(t) dá o mesmo quadro em qualquer ordem).
import * as THREE from 'three';
import { cl, mix, ss, seg, outBack, outCubic, inOut, baque, mulberry32 } from './lib/tempo.js';
import { criarCamera, aplicarCamera, naTela, cameraDeTexto } from './lib/camera.js';
import { M, canvasTex } from './lib/formas.js';
import { criarPipeline } from './lib/pos.js';
import { carregarFontes, criarTexto } from './lib/texto.js';
import { pecasQueFaltam } from './lib/pecas.js';
import { DS } from './ds.js';
import { montarLuz } from './luz.js';

const qs = new URLSearchParams(location.search);
const W = Number(qs.get('w') || 1920), H = Number(qs.get('h') || 1080), FPS = Number(qs.get('fps') || 30);
const RASCUNHO = qs.get('q') === 'rascunho', ALFA = qs.has('alfa');
const S = Math.min(W / 1920, H / 1080);
const CENA = qs.get('cena') || 'horta';
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

const DURS = { horta: 9, cidade: 8, dourada: 7.5, tempestade: 9, cresce: 7, escalada: 10, flor: 7 };
const DUR = DURS[CENA];
const CEUS = { dia: ['#3E9BFF', '#9FD6FF', '#EAF7FF'], tempestade: ['#1E2238', '#353C5C', '#56607E'], alto: ['#2F7DF2', '#86C3FF', '#F4FAFF'] };
const ceuCor = CENA === 'tempestade' ? CEUS.tempestade : CENA === 'escalada' ? CEUS.alto : CEUS.dia;

// ---------------------------------------------------------------- base
const renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
const scene = new THREE.Scene();
const alvoLuz = CENA === 'escalada' ? [0, 9, 0] : [0, 1, 0];
const LUZ = montarLuz(scene, renderer, { alvo: alvoLuz, meia: CENA === 'cidade' ? 60 : CENA === 'escalada' || CENA === 'cresce' ? 24 : 14 });
if (CENA === 'tempestade') { LUZ.chave.intensity = 0.9; LUZ.contra.intensity = 0.7; scene.environmentIntensity = 0.45; }
scene.fog = new THREE.Fog(new THREE.Color(ceuCor[2]), CENA === 'cidade' ? 90 : 40, CENA === 'cidade' ? 220 : 150);
const camera = criarCamera(W, H, { longe: 600 });

const ceuTex = canvasTex(16, 512, (g, w, h) => {
  const d = g.createLinearGradient(0, 0, 0, h);
  d.addColorStop(0, ceuCor[0]); d.addColorStop(0.42, ceuCor[1]); d.addColorStop(0.5, ceuCor[2]); d.addColorStop(1, ceuCor[2]);
  g.fillStyle = d; g.fillRect(0, 0, w, h);
}, { repetir: false });
const domo = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 16), new THREE.MeshBasicMaterial({ map: ceuTex, side: THREE.BackSide, fog: false }));
scene.add(domo);
const halo = canvasTex(256, 256, (g, w) => {
  const d = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
  d.addColorStop(0, 'rgba(255,255,240,1)'); d.addColorStop(0.12, 'rgba(255,250,220,1)'); d.addColorStop(0.2, 'rgba(255,240,200,.5)'); d.addColorStop(1, 'rgba(255,230,190,0)');
  g.fillStyle = d; g.fillRect(0, 0, w, w);
}, { repetir: false });
const sol = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
sol.position.set(-120, 70, -260); sol.scale.setScalar(70); if (CENA !== 'tempestade') scene.add(sol);
const nuvemTex = canvasTex(128, 64, (g) => { g.fillStyle = '#fff'; [[40, 40, 22], [64, 30, 26], [88, 40, 20]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); }); g.fillRect(40, 40, 48, 20); }, { repetir: false });
const nuvens = [];
{ const r = mulberry32(7), escuro = CENA === 'tempestade';
  for (let i = 0; i < (escuro ? 40 : 26); i++) {
    const a = r() * 6.28, d = 160 + r() * 120, n = new THREE.Sprite(new THREE.SpriteMaterial({ map: nuvemTex, fog: false, transparent: true, color: escuro ? '#5A6080' : '#fff' }));
    n.position.set(Math.cos(a) * d, (escuro ? 40 : 30) + r() * 60, Math.sin(a) * d); n.scale.set(escuro ? 60 : 30, escuro ? 26 : 15, 1); scene.add(n);
  } }

// contorno de desenho: casca invertida um pouco maior
const tinta = new THREE.MeshBasicMaterial({ color: DS.contorno, side: THREE.BackSide, fog: false });
function comContorno(mesh, esp = 0.04) {
  const g = new THREE.Group(); g.add(mesh);
  const c = new THREE.Mesh(mesh.geometry, tinta);
  mesh.geometry.computeBoundingBox(); const b = mesh.geometry.boundingBox, sz = new THREE.Vector3(); b.getSize(sz);
  c.scale.set(1 + 2 * esp / Math.max(sz.x, 1e-3), 1 + 2 * esp / Math.max(sz.y, 1e-3), 1 + 2 * esp / Math.max(sz.z, 1e-3));
  c.position.copy(mesh.position); c.rotation.copy(mesh.rotation);
  g.add(c); mesh.castShadow = true; mesh.receiveShadow = true; return g;
}
const fosco = cor => M(cor, { r: 0.75 });
function caixa(w, h, d, mat, x = 0, y = 0, z = 0, esp = 0.05) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), typeof mat === 'string' ? fosco(mat) : mat); m.position.set(x, y, z); return comContorno(m, esp); }

// chão de grama
const gramaTex = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = '#62C24A'; g.fillRect(0, 0, w, h); const r = mulberry32(4);
  for (let i = 0; i < 260; i++) { g.fillStyle = r() < 0.5 ? '#55B23F' : '#74D158'; g.fillRect(r() * w, r() * h, 3 + r() * 6, 3 + r() * 6); }
});
gramaTex.repeat.set(60, 60);
const chao = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshStandardMaterial({ map: gramaTex, roughness: 0.95, color: CENA === 'tempestade' ? '#8C9AA8' : '#ffffff' }));
chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true;
if (CENA !== 'escalada') scene.add(chao);

// ---------------------------------------------------------------- peças do mundo
const terraTex = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#7A4E2D'; g.fillRect(0, 0, w, h); for (let y = 8; y < h; y += 32) { g.fillStyle = '#5E3A20'; g.fillRect(0, y, w, 12); } });
const terraMat = new THREE.MeshStandardMaterial({ map: terraTex, roughness: 0.95 });
function canteiro(x, z, w = 3, d = 3) {
  const g = new THREE.Group(); g.position.set(x, 0, z);
  g.add(caixa(w, 0.3, d, terraMat, 0, 0.15, 0, 0.04));
  const bm = '#C98A4B';
  g.add(caixa(w + 0.3, 0.4, 0.16, bm, 0, 0.2, d / 2 + 0.08, 0.03), caixa(w + 0.3, 0.4, 0.16, bm, 0, 0.2, -d / 2 - 0.08, 0.03),
        caixa(0.16, 0.4, d, bm, w / 2 + 0.08, 0.2, 0, 0.03), caixa(0.16, 0.4, d, bm, -w / 2 - 0.08, 0.2, 0, 0.03));
  scene.add(g); return g;
}
const VERDE = '#3FB34A', VERDE2 = '#2E9A3C';
const ouro = M('#FFC81F', { r: 0.3, m: 0.5, e: '#FF9A00', ei: 0.55 });
const choque = M('#7FF3FF', { r: 0.4, e: '#29D9FF', ei: 0.9 });
// planta em blocos; tipo: tomate · melancia · abacaxi · cenoura · macieira · feijao. Devolve o grupo (cresce por escala)
function planta(tipo, x, z, esc = 1, dourada = false) {
  const g = new THREE.Group(); g.position.set(x, 0.3, z); const p = new THREE.Group(); g.add(p); p.scale.setScalar(esc);
  const fruta = [];
  if (tipo === 'tomate') {
    p.add(caixa(0.14, 1.3, 0.14, VERDE2, 0, 0.65, 0, 0.02));
    [[-0.32, 0.9], [0.3, 1.15], [0, 1.45], [0.32, 0.6]].forEach(([a, y], i) => { const f = caixa(0.36, 0.36, 0.36, dourada && i === 2 ? ouro : '#F2453D', a, y, i % 2 ? 0.12 : -0.1, 0.03); fruta.push(f); p.add(f); p.add(caixa(0.5, 0.12, 0.3, VERDE, a * 0.5, y + 0.18, 0, 0.02)); });
  } else if (tipo === 'melancia') {
    const mt = canvasTex(64, 64, (c, w, h) => { c.fillStyle = '#3FA34A'; c.fillRect(0, 0, w, h); c.fillStyle = '#21702E'; for (let i = 0; i < w; i += 16) c.fillRect(i, 0, 7, h); });
    const f = caixa(1.2, 0.8, 0.85, new THREE.MeshStandardMaterial({ map: mt, roughness: 0.7 }), 0, 0.4, 0, 0.04); fruta.push(f); p.add(f);
    p.add(caixa(0.5, 0.08, 0.4, VERDE, -0.6, 0.06, 0.4, 0.02));
  } else if (tipo === 'abacaxi') {
    const at = canvasTex(64, 64, (c, w, h) => { c.fillStyle = '#F4C430'; c.fillRect(0, 0, w, h); c.strokeStyle = '#B4801A'; c.lineWidth = 4; for (let i = -64; i < 128; i += 16) { c.beginPath(); c.moveTo(i, 0); c.lineTo(i + 64, 64); c.moveTo(i + 64, 0); c.lineTo(i, 64); c.stroke(); } });
    const f = caixa(0.8, 1.4, 0.8, new THREE.MeshStandardMaterial({ map: at, roughness: 0.7 }), 0, 0.7, 0, 0.04); fruta.push(f); p.add(f);
    for (let i = 0; i < 5; i++) { const k = new THREE.Mesh(new THREE.ConeGeometry(0.18, 0.9, 4), fosco(VERDE)); k.position.set((i - 2) * 0.12, 1.75, (i % 2) * 0.1); k.rotation.z = (i - 2) * 0.3; p.add(comContorno(k, 0.02)); }
  } else if (tipo === 'cenoura') {
    const c = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.6, 4), dourada ? ouro : fosco('#FF8A1F')); c.rotation.x = Math.PI; c.rotation.y = Math.PI / 4; c.position.y = 0.45; const f = comContorno(c, 0.03); fruta.push(f); p.add(f);
    for (let i = 0; i < 4; i++) p.add(caixa(0.14, 0.9, 0.14, VERDE, (i - 1.5) * 0.14, 1.65, 0, 0.02).rotateZ((i - 1.5) * 0.35));
  } else if (tipo === 'macieira') {
    p.add(caixa(0.5, 2.2, 0.5, '#8A5A33', 0, 1.1, 0, 0.04));
    p.add(caixa(2.6, 1.5, 2.4, VERDE, 0, 2.8, 0, 0.05), caixa(1.8, 0.9, 1.8, '#4FC458', 0, 3.8, 0, 0.05));
    [[-0.9, 2.2, 1.25], [0.8, 2.5, 1.25], [1.35, 3.0, 0.4], [-1.35, 2.9, -0.3]].forEach(([a, y, zz]) => p.add(caixa(0.36, 0.36, 0.36, '#E8403A', a, y, zz, 0.03)));
  } else if (tipo === 'girassol') {
    p.add(caixa(0.12, 0.5, 0.12, VERDE2, 0, 0.25, 0, 0.02), caixa(0.4, 0.08, 0.2, VERDE, 0.15, 0.25, 0, 0.02));
    const f = caixa(0.3, 0.3, 0.1, '#FFD21F', 0, 0.6, 0, 0.02); fruta.push(f); p.add(f);
  }
  scene.add(g); return { g, p, fruta, esc };
}
// casinha de blocos
const janelaTex = canvasTex(64, 64, (c, w, h) => { c.fillStyle = '#FFF1C2'; c.fillRect(0, 0, w, h); c.fillStyle = '#9FDBFF'; c.fillRect(8, 8, 20, 20); c.fillRect(36, 8, 20, 20); c.fillRect(8, 36, 20, 20); c.fillRect(36, 36, 20, 20); });
function casa(x, z, cor = '#F4E3C3', telhado = '#E8604C', esc = 1, rot = 0) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; g.scale.setScalar(esc);
  g.add(caixa(5, 3.2, 4.4, cor, 0, 1.6, 0, 0.06));
  const t = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 3.6, 2.2, 4, 1), fosco(telhado)); t.rotation.y = Math.PI / 4; t.position.y = 4.3; t.scale.set(1, 1, 0.9); g.add(comContorno(t, 0.06));
  g.add(caixa(1, 1.8, 0.1, '#8A5A33', 0, 0.9, 2.22, 0.03));
  [-1.6, 1.6].forEach(a => g.add(caixa(1.1, 1.1, 0.08, new THREE.MeshStandardMaterial({ map: janelaTex, roughness: 0.6 }), a, 1.9, 2.23, 0.03)));
  scene.add(g); return g;
}
function cerca(x0, x1, z) { for (let x = x0; x <= x1; x += 0.8) scene.add(caixa(0.16, 0.9, 0.12, '#FFFFFF', x, 0.45, z, 0.02)); scene.add(caixa(x1 - x0, 0.14, 0.08, '#FFFFFF', (x0 + x1) / 2, 0.65, z + 0.08, 0.02)); }
function arvore(x, z, s = 1) { scene.add(caixa(0.6 * s, 2.4 * s, 0.6 * s, '#8A5A33', x, 1.2 * s, z, 0.04), caixa(2.6 * s, 2.2 * s, 2.6 * s, '#3FB34A', x, 3.4 * s, z, 0.05)); }

// ---------------------------------------------------------------- personagens de blocos
const rostoTex = (pele, expr, oculos = false) => canvasTex(256, 256, (g) => {
  g.fillStyle = pele; g.fillRect(0, 0, 256, 256);
  g.lineWidth = 9; g.strokeStyle = DS.contorno; g.lineCap = 'round';
  const olho = (x, r = 40) => { g.fillStyle = '#fff'; g.beginPath(); g.arc(x, 110, r, 0, 6.3); g.fill(); g.stroke(); g.fillStyle = DS.contorno; g.beginPath(); g.arc(x + 4, 116, r * 0.4, 0, 6.3); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 9, 109, 5, 0, 6.3); g.fill(); };
  if (expr === 'festa') { [88, 168].forEach(x => { g.beginPath(); g.arc(x, 118, 24, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }); }
  else if (expr === 'espanto') { olho(88, 48); olho(168, 48); }
  else { olho(88); olho(168); }
  if (expr === 'raiva') { g.lineWidth = 12; g.beginPath(); g.moveTo(50, 58); g.lineTo(112, 80); g.moveTo(206, 58); g.lineTo(144, 80); g.stroke(); g.lineWidth = 9; }
  if (oculos) { g.strokeStyle = '#2B2340'; g.lineWidth = 7; g.beginPath(); g.arc(88, 110, 50, 0, 6.3); g.moveTo(218, 110); g.arc(168, 110, 50, 0, 6.3); g.moveTo(138, 110); g.lineTo(118, 110); g.stroke(); g.lineWidth = 9; }
  g.fillStyle = '#7A1E2B'; g.beginPath();
  if (expr === 'foco' || expr === 'raiva') { g.moveTo(98, 186); g.lineTo(158, 186); g.lineWidth = 10; g.stroke(); }
  else if (expr === 'espanto') { g.ellipse(128, 192, 22, 28, 0, 0, 6.3); g.fill(); g.stroke(); }
  else { g.moveTo(84, 168); g.quadraticCurveTo(128, 236, 172, 168); g.closePath(); g.fill(); g.lineWidth = 8; g.stroke(); g.fillStyle = '#FF8FA0'; g.beginPath(); g.ellipse(128, 200, 22, 10, 0, 0, 6.3); g.fill(); }
  g.fillStyle = 'rgba(255,120,140,.35)'; g.beginPath(); g.arc(46, 162, 18, 0, 6.3); g.arc(210, 162, 18, 0, 6.3); g.fill();
}, { repetir: false });
const ELENCO = {
  rewind: { pele: '#F6D2B0', camisa: '#19C2C2', calca: '#24304A', cabelo: '#1C1A26', tipo: 'espetado', nome: 'Rewind_Kid', simbolo: '◄◄' },
  inverted: { pele: '#E9D7F0', camisa: '#D6239A', calca: '#1C1A26', cabelo: '#F4F2FA', tipo: 'espetado', capa: '#7A1458', nome: 'Inverted_Rewind', simbolo: '►►' },
  oops: { pele: '#D9A57B', camisa: '#4CC35A', calca: '#3B4A6B', cabelo: '#6B4426', tipo: 'curto', oculos: true, nome: 'Oops' },
  mia: { pele: '#F6D2B0', camisa: '#FFD45A', calca: '#5C6BC0', cabelo: '#FF7AB8', tipo: 'rabo', nome: 'Mia' },
  granny: { pele: '#F3CBA8', camisa: '#D98C5F', calca: '#6B5B8E', cabelo: '#DADAE6', tipo: 'coque', oculos: true, nome: 'Granny' },
};
function peitoTex(cor, simbolo) {
  return canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = cor; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(w * 0.78, 0, w * 0.22, h);
    if (simbolo) { g.fillStyle = '#fff'; g.strokeStyle = DS.contorno; g.lineWidth = 8; g.lineJoin = 'round'; const dir = simbolo === '►►' ? -1 : 1;
      [150, 96].forEach(x => { const xx = dir > 0 ? x : 256 - x; g.beginPath(); g.moveTo(xx, 96); g.lineTo(xx - 50 * dir, 128); g.lineTo(xx, 160); g.closePath(); g.fill(); g.stroke(); }); }
    g.fillStyle = '#fff'; g.beginPath(); g.moveTo(80, 0); g.lineTo(128, 40); g.lineTo(176, 0); g.fill();
  }, { repetir: false });
}
function parte(w, h, d, mat) { const geo = new THREE.BoxGeometry(w, h, d); geo.translate(0, -h / 2, 0); const m = new THREE.Mesh(geo, typeof mat === 'string' ? fosco(mat) : mat); return comContorno(m, 0.05); }
const PERS = [];
function boneco(quem, esc = 1) {
  const E = ELENCO[quem], b = { quem, E, g: new THREE.Group() }; b.g.scale.setScalar(esc); scene.add(b.g);
  const corpo = new THREE.Group(); b.g.add(corpo); b.corpo = corpo;
  // a face com desenho tem material próprio (M() guarda um material por cor)
  const frente = (cor, mapa) => { const m = fosco(cor).clone(); m.map = mapa; return m; };
  const lisoC = fosco(E.camisa);
  b.tronco = parte(0.9, 0.85, 0.48, [lisoC, lisoC, lisoC, lisoC, frente(E.camisa, peitoTex(E.camisa, E.simbolo)), lisoC]); b.tronco.position.y = 1.7; corpo.add(b.tronco);
  b.pE = parte(0.42, 0.85, 0.46, E.calca); b.pE.position.set(-0.22, 0.85, 0); corpo.add(b.pE);
  b.pD = parte(0.42, 0.85, 0.46, E.calca); b.pD.position.set(0.22, 0.85, 0); corpo.add(b.pD);
  const braco = lado => { const g = new THREE.Group(); g.position.set(lado * 0.66, 1.66, 0); g.add(parte(0.4, 0.62, 0.44, E.camisa)); const mao = parte(0.38, 0.22, 0.42, E.pele); mao.position.y = -0.62; g.add(mao); corpo.add(g); return g; };
  b.bE = braco(-1); b.bD = braco(1);
  b.cab = new THREE.Group(); b.cab.position.y = 1.72; corpo.add(b.cab);
  b.rostos = Object.fromEntries(['foco', 'feliz', 'festa', 'espanto', 'raiva'].map(e => [e, rostoTex(E.pele, e, E.oculos)]));
  const lisoP = fosco(E.pele); b.matRosto = frente(E.pele, b.rostos.feliz);
  const cabeca = new THREE.Mesh(new THREE.BoxGeometry(0.78, 0.74, 0.74), [lisoP, lisoP, lisoP, lisoP, b.matRosto, lisoP]); cabeca.position.y = 0.42; b.cab.add(comContorno(cabeca, 0.05));
  const hc = E.cabelo;
  b.cab.add(caixa(0.84, 0.2, 0.8, hc, 0, 0.8, 0, 0.03), caixa(0.84, 0.5, 0.12, hc, 0, 0.58, -0.38, 0.03));
  if (E.tipo === 'espetado') for (let i = 0; i < 7; i++) { const sp = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.48, 4), fosco(hc)); sp.position.set(-0.36 + i * 0.12, 0.98, (i % 2 ? 0.12 : -0.14)); sp.rotation.z = (i - 3) * -0.14; b.cab.add(comContorno(sp, 0.025)); }
  if (E.tipo === 'rabo') b.cab.add(caixa(0.26, 0.6, 0.26, hc, 0, 0.5, -0.52, 0.03));
  if (E.tipo === 'coque') b.cab.add(caixa(0.4, 0.34, 0.4, hc, 0, 1.02, -0.1, 0.03));
  if (quem === 'rewind') { const fone = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.05, 8, 24, Math.PI), fosco('#F4F2FA')); fone.rotation.x = Math.PI / 2; fone.rotation.z = Math.PI; fone.position.set(0, 0.02, 0.02); b.cab.add(fone); }
  if (E.capa) { b.capa = caixa(0.9, 1.2, 0.06, E.capa, 0, 1.15, -0.3, 0.02); corpo.add(b.capa); }
  PERS.push(b); return b;
}
// pose: ângulos em radianos (braços: positivo = para cima e para fora); rosto por nome
function pose(b, { x = 0, y = 0, z = 0, rumo = 0, bE = 0.15, bD = 0.15, pE = 0, pD = 0, rosto = 'feliz', sq = 0, inclina = 0, t = 0 }) {
  b.g.position.set(x, y, z); b.g.rotation.y = rumo;
  b.corpo.scale.set(1 + sq * 0.5, 1 - sq, 1 + sq * 0.5); b.corpo.rotation.x = inclina;
  b.bE.rotation.z = -bE; b.bD.rotation.z = bD; b.pE.rotation.x = pE; b.pD.rotation.x = pD;
  b.cab.rotation.z = Math.sin(t * 1.7 + x) * 0.03;
  if (b.capa) b.capa.rotation.x = -0.25 - Math.abs(Math.sin(t * 9)) * 0.15;
  const m = b.rostos[rosto]; if (b.matRosto.map !== m) { b.matRosto.map = m; b.matRosto.needsUpdate = true; }
}
const corre = (t, v = 11) => ({ pE: Math.sin(t * v) * 0.8, pD: -Math.sin(t * v) * 0.8, bE: 0.15 - Math.sin(t * v) * 0.0, bD: 0.15, inclina: 0.18 });
const correBracos = (t, v = 11) => ({ ...corre(t, v) });
const respira = t => Math.sin(t * 3.2) * 0.06;
const festa = (t, t0) => { const f = Math.sin((t - t0) * 11) * 0.3; return { bE: 2.35 + f, bD: 2.35 + f, y: Math.abs(Math.sin((t - t0) * 5.5)) * 0.35, rosto: 'festa' }; };
function arco(a, b, k, alt) { return [mix(a[0], b[0], k), mix(a[1], b[1], k) + alt * 4 * k * (1 - k), mix(a[2], b[2], k)]; }
const pop = (t, t0, d = 0.35) => outBack(seg(t, t0, d), 2.2);

// ---------------------------------------------------------------- interface 2D
const ui = criarTexto('Luckiest Guy', S, '#fff');
function txt(ctx, s, x, y, o = {}) { ctx.save(); ctx.lineJoin = 'round'; ctx.strokeStyle = o.borda || DS.contorno; ctx.lineWidth = (o.lw ?? 8) * S; ctx.font = `${o.peso || 400} ${(o.tam || 40) * S}px "${o.familia || 'Luckiest Guy'}"`; ctx.textAlign = o.alinha || 'center'; ctx.textBaseline = 'middle'; ctx.globalAlpha = o.alfa ?? 1; if (o.lw !== 0) ctx.strokeText(s, x, y); ctx.fillStyle = o.cor || '#fff'; ctx.fillText(s, x, y); ctx.restore(); }
function painel(ctx, rot, valor, { cor = '#1E2A5A', icone = '🪙' } = {}) {
  ctx.save(); const bx = W - 420 * S, by = 36 * S;
  ctx.fillStyle = cor; ctx.strokeStyle = '#fff'; ctx.lineWidth = 6 * S; ctx.beginPath(); ctx.roundRect(bx, by, 380 * S, 96 * S, 20 * S); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#FFD21F'; ctx.strokeStyle = '#8A5A00'; ctx.lineWidth = 5 * S; ctx.beginPath(); ctx.arc(bx + 54 * S, by + 48 * S, 28 * S, 0, 6.3); ctx.fill(); ctx.stroke(); ctx.restore();
  txt(ctx, valor, bx + 230 * S, by + 54 * S, { tam: 54, lw: 0, cor: '#fff' });
  if (rot) txt(ctx, rot, bx + 230 * S, by + 124 * S, { tam: 26, lw: 6, familia: 'Fredoka', peso: 700 });
}
function faixa(ctx, s, k, { y = 170, cor = '#FFD21F', borda = '#5B2A0A', tam = 120 } = {}) { if (k <= 0) return; ctx.save(); ctx.translate(W / 2, y * S); ctx.scale(k, k); ctx.rotate(-0.04); txt(ctx, s, 0, 0, { tam, lw: 20, cor, borda }); ctx.restore(); }
function sobeTexto(ctx, s, p, t, t0, cor = '#FFD21F') { const k = seg(t, t0, 1.1); if (k <= 0 || k >= 1) return; const q = naTela(camera, W, H, p); txt(ctx, s, q.x, q.y - k * 120 * S, { tam: 52, lw: 9, cor, alfa: 1 - ss(k, 0.7, 1) }); }
function brilhos(ctx, cx, cy, t, t0, n = 14, raio = 260, semente = 5) {
  const r = mulberry32(semente);
  for (let i = 0; i < n; i++) {
    const a = r() * 6.28, d = (100 + r() * raio) * S * outCubic(seg(t, t0, 0.8)), x = cx + Math.cos(a) * d, y = cy + Math.sin(a) * d, s = (10 + r() * 18) * S * (1 - seg(t, t0 + 0.4, 1.4));
    if (s <= 0 || t < t0) continue; ctx.fillStyle = i % 3 ? '#FFF6C8' : '#FFD21F'; ctx.beginPath();
    ctx.moveTo(x, y - s); ctx.quadraticCurveTo(x, y, x + s, y); ctx.quadraticCurveTo(x, y, x, y + s); ctx.quadraticCurveTo(x, y, x - s, y); ctx.quadraticCurveTo(x, y, x, y - s); ctx.fill();
  }
}
function nomes(ctx) { for (const b of PERS) { if (!b.g.visible || b.semNome) continue; const p = naTela(camera, W, H, [b.g.position.x, b.g.position.y + 3.0 * b.g.scale.x, b.g.position.z]); if (p.x > -50 && p.x < W + 50) txt(ctx, b.E.nome, p.x, p.y, { familia: 'Fredoka', peso: 700, tam: 28, lw: 7 }); } }
function brilhoSol(ctx) { if (CENA === 'tempestade') return; const ps = naTela(camera, W, H, [sol.position.x, sol.position.y, sol.position.z]); const gr = ctx.createRadialGradient(ps.x, ps.y, 0, ps.x, ps.y, 460 * S); gr.addColorStop(0, 'rgba(255,248,225,.3)'); gr.addColorStop(1, 'rgba(255,240,210,0)'); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; }
const fmt = n => Math.round(n).toLocaleString('en-US');

// ---------------------------------------------------------------- as cenas
let estadoCena = () => {}, sobreCena = () => {};
const camPadrao = (t, a) => aplicarCamera(camera, W, H, a);

if (CENA === 'horta') {
  // quintal: 3 canteiros, casa ao fundo, cerca; as plantas brotam uma a uma e a cenoura gigante sai no fim
  casa(0, -12, '#F4E3C3', '#E8604C', 1.3); cerca(-14, 14, -7); arvore(-11, -9); arvore(11, -10, 1.2);
  [-3.6, 0, 3.6].forEach(x => canteiro(x, 0, 3, 3));
  const PLS = [['tomate', -4.3, -0.7, 1.0], ['melancia', -2.9, 0.7, 1.5], ['abacaxi', 0.7, -0.8, 2.0], ['tomate', -0.8, 0.7, 2.5], ['melancia', 4.3, -0.7, 3.0], ['abacaxi', 2.9, 0.8, 3.5]]
    .map(([tp, x, z, t0]) => ({ ...planta(tp, x, z, 0.8), t0 }));
  const giga = { ...planta('cenoura', 0, 4.2, 2.6), t0: 5.1 };
  const kid = boneco('rewind');
  estadoCena = t => {
    PLS.forEach(p => { const k = pop(t, p.t0); p.p.scale.setScalar(p.esc * Math.max(k, 0.001)); p.g.visible = t >= p.t0; });
    const kg = pop(t, giga.t0, 0.5); giga.p.scale.setScalar(giga.esc * Math.max(kg, 0.001)); giga.g.visible = t >= giga.t0; giga.g.position.y = 0.3 + baque(t, giga.t0 + 0.5, 0.2, 3, 6);
    const hop = PLS.reduce((s, p) => s + Math.max(0, Math.sin(Math.PI * seg(t, p.t0, 0.35))) * 0.25, 0);
    const susto = ss(t, 5.2, 5.4), fe = t > 6.1;
    pose(kid, { x: mix(-1.4, -3.4, susto), y: hop + (fe ? festa(t, 6.1).y : 0), z: 3.6, rumo: mix(0.6, 0.9, susto), t,
      ...(fe ? festa(t, 6.1) : { bE: susto > 0.5 ? 2.0 : 0.15 + respira(t), bD: susto > 0.5 ? 2.0 : 0.15 - respira(t), rosto: susto > 0.5 ? 'espanto' : 'feliz' }) });
    camPadrao(t, { az: mix(28, -6, inOut(t / DUR)), el: mix(20, 13, t / DUR), dist: mix(15, 12.5, inOut(t / DUR)), alvo: [0, mix(1.0, 2.2, ss(t, 5, 6)), 1.4], fov: 42 });
  };
  sobreCena = (ctx, t) => {
    const moedas = PLS.reduce((s, p) => s + (t > p.t0 ? 50 : 0), 0) + (t > giga.t0 + 0.3 ? 5000 * outCubic(seg(t, giga.t0 + 0.3, 0.8)) : 0);
    painel(ctx, null, fmt(moedas));
    PLS.forEach(p => sobeTexto(ctx, '+50', [p.g.position.x, 2.2, p.g.position.z], t, p.t0 + 0.1));
    sobeTexto(ctx, '+5,000', [0, 7, 4.2], t, giga.t0 + 0.4, '#7CFF6B');
    if (t > giga.t0) { const q = naTela(camera, W, H, [0, 4, 4.2]); brilhos(ctx, q.x, q.y, t, giga.t0 + 0.2, 18, 300); }
    faixa(ctx, 'GIANT CARROT!', outBack(seg(t, giga.t0 + 0.6, 0.45), 1.8));
  };
}

if (CENA === 'cidade') {
  // a cidade inteira em canteiros, vista de drone
  const r = mulberry32(21), N = 9, P = 9;
  const asfalto = fosco('#6E7385');
  for (let i = 0; i <= N; i++) { const c = (i - N / 2) * P; scene.add(caixa(1.6, 0.05, N * P + 2, asfalto, c, 0.03, 0, 0.0), caixa(N * P + 2, 0.05, 1.6, asfalto, 0, 0.03, c, 0.0)); }
  const tipos = ['tomate', 'melancia', 'abacaxi', 'cenoura', 'macieira'];
  const vivos = [];
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const x = (i - N / 2 + 0.5) * P, z = (j - N / 2 + 0.5) * P, s = r();
    if (s < 0.22) { casa(x, z, ['#F4E3C3', '#CFE8FF', '#FFD6E0', '#E2F5C8'][i % 4], ['#E8604C', '#5B6BE0', '#3FA34A'][j % 3], 0.75, (r() - 0.5) * 0.4); continue; }
    canteiro(x, z, 6.4, 6.4);
    for (let k = 0; k < 4; k++) { const tp = tipos[(r() * tipos.length) | 0], e = tp === 'macieira' ? 0.6 : 1.1 + r() * 0.6; vivos.push({ ...planta(tp, x + (k % 2 - 0.5) * 3, z + ((k >> 1) - 0.5) * 3, e), f: r() * 6 }); }
  }
  const kids = [['rewind', 0, 4.5], ['mia', 2, 4], ['oops', -2.5, 5]].map(([q, x, z]) => ({ b: boneco(q, 1.4), x, z }));
  estadoCena = t => {
    vivos.forEach(v => v.p.scale.setScalar(v.esc * (1 + Math.sin(t * 2.2 + v.f) * 0.04)));
    kids.forEach(({ b, x, z }, i) => pose(b, { x: x + 0.5, y: Math.abs(Math.sin(t * 6 + i)) * 0.4, z, rumo: 0.4, t, ...festa(t, i * 0.2) }));
    kids.forEach(({ b }) => { b.semNome = t < 4; });
    camPadrao(t, { az: mix(18, 48, inOut(t / DUR)), el: mix(58, 34, inOut(t / DUR)), dist: mix(95, 40, inOut(t / DUR)), alvo: [0, 0, mix(0, 4, t / DUR)], fov: 40 });
  };
  sobreCena = (ctx, t) => { painel(ctx, 'PLOTS IN TOWN', fmt(Math.min(1, outCubic(seg(t, 0.3, 4))) * 1000000)); };
}

if (CENA === 'dourada') {
  // macieira com a maçã dourada; o Rewind chega correndo, pula e pega; o Inverted chega tarde
  casa(-9, -10, '#FFD6E0', '#5B6BE0', 1.0, 0.3); cerca(-12, 12, -6); arvore(9, -8, 1.1);
  const arv = planta('macieira', 0, -1.2, 1.4);
  const maca = caixa(0.6, 0.6, 0.6, ouro, 0, 0, 0, 0.04); scene.add(maca);
  const hl = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, blending: THREE.AdditiveBlending, depthWrite: false, color: '#FFD27A' })); scene.add(hl);
  const kid = boneco('rewind'), inv = boneco('inverted');
  const T = { para: 1.6, pulo: 2.9, pega: 3.35, pousa: 3.8, inv: 4.3 };
  const galho = [0.3, 2.7, 1.9];
  estadoCena = t => {
    const kx = mix(-9, -0.4, outCubic(seg(t, 0, T.para))), noAr = t > T.pulo && t < T.pousa;
    const ky = noAr ? 2.4 * Math.sin(Math.PI * seg(t, T.pulo, T.pousa - T.pulo)) : 0;
    const susto = t > T.para && t < T.pulo - 0.25, fe = t > T.pousa;
    pose(kid, { x: kx, y: ky + (fe ? festa(t, T.pousa).y : 0), z: 1.4, rumo: t < T.para ? Math.PI / 2 : 0.25, t, sq: baque(t, T.pousa, 0.15, 4, 9),
      ...(t < T.para ? { ...corre(t), rosto: 'foco' } : noAr ? { bE: 0.4, bD: 2.9, rosto: 'foco' } : fe ? festa(t, T.pousa) : { bE: susto ? 1.9 : 0.2, bD: susto ? 1.9 : 0.2, rosto: susto ? 'espanto' : 'foco' }) });
    // maçã: no galho, pulsando; depois na mão erguida do Rewind
    const naMao = t > T.pega;
    const mp = naMao ? [kid.g.position.x + 0.9, kid.g.position.y + 3.4, kid.g.position.z + 0.1] : galho;
    maca.position.set(...mp); maca.rotation.y = t * 1.5; const pul = 1 + Math.sin(t * 6) * 0.06; maca.scale.setScalar(pul);
    hl.position.set(mp[0], mp[1], mp[2] + 0.3); hl.scale.setScalar(4.5 * pul);
    const ix = mix(12, 3.2, outCubic(seg(t, T.inv, 1.2)));
    inv.g.visible = t > T.inv - 0.01;
    pose(inv, { x: ix, z: 1.8, rumo: t < T.inv + 1.2 ? -Math.PI / 2 : -0.4, t, ...(t < T.inv + 1.2 ? { ...corre(t), rosto: 'foco' } : { bE: 0.1, bD: 0.1, rosto: 'raiva' }) });
    arv.p.rotation.z = baque(t, T.pega, 0.04, 5, 6);
    camPadrao(t, { az: mix(-14, 12, inOut(t / DUR)), el: mix(12, 16, t / DUR), dist: mix(15, 11.5, inOut(t / DUR)), alvo: [mix(-2, 0.6, ss(t, 0, 2)), 2.2, 0.4], fov: 40 });
  };
  sobreCena = (ctx, t) => {
    const q = naTela(camera, W, H, maca.position.toArray()); brilhos(ctx, q.x, q.y, t, T.pega, 20, 320, 9);
    if (t < T.pega) brilhos(ctx, q.x, q.y, t, Math.floor(t / 1.2) * 1.2, 6, 120, 3 + Math.floor(t / 1.2));
    faixa(ctx, 'GOLDEN!', outBack(seg(t, T.pega + 0.1, 0.4), 1.8));
    painel(ctx, null, fmt(1000000 * outCubic(seg(t, T.pega + 0.3, 1.0))));
  };
}

if (CENA === 'tempestade') {
  // tempestade: chuva, raios nos canteiros, plantas viram elétricas; o Oops pede para ser atingido
  casa(-10, -13, '#CFE8FF', '#5B6BE0', 1.1); cerca(-14, 14, -7);
  [-4.5, 0, 4.5].forEach(x => canteiro(x, -1, 3.6, 3.6));
  const alvos = [['tomate', -4.5, -1, 1.6], ['melancia', 4.5, -1, 3.7], ['abacaxi', 0, -1, 6.0]].map(([tp, x, z, t0]) => ({ ...planta(tp, x, z, 1.2), t0 }));
  [['cenoura', -5.4, 0], ['tomate', 3.6, -0.2], ['melancia', 1, -1.9]].forEach(([tp, x, z]) => planta(tp, x, z, 0.9));
  alvos.forEach(a => { a.mats = []; a.fruta.forEach(f => f.traverse(o => { if (o.isMesh && o.material !== tinta) a.mats.push([o, o.material]); })); });
  const oops = boneco('oops'), kid = boneco('rewind');
  // chuva: traços finos instanciados, posição função de t
  const N = 900, gota = new THREE.InstancedMesh(new THREE.BoxGeometry(0.03, 0.9, 0.03), new THREE.MeshBasicMaterial({ color: '#BFD8FF', transparent: true, opacity: 0.55 }), N); scene.add(gota);
  const rr = mulberry32(5), base = Array.from({ length: N }, () => [(rr() - 0.5) * 50, rr() * 20, (rr() - 0.5) * 30 + 2]);
  const m4 = new THREE.Matrix4();
  // raio: zigue-zague de caixas brilhantes
  const raioMat = new THREE.MeshBasicMaterial({ color: '#FFFBD0', fog: false });
  const raios = alvos.map((a, i) => { const g = new THREE.Group(); const r = mulberry32(30 + i); let x = a.g.position.x, y = 30; while (y > 1.5) { const nx = x + (r() - 0.5) * 2.2, ny = y - 2.5 - r() * 1.5; const len = Math.hypot(nx - x, ny - y); const m = new THREE.Mesh(new THREE.BoxGeometry(0.25, len, 0.25), raioMat); m.position.set((x + nx) / 2, (y + ny) / 2, a.g.position.z); m.rotation.z = Math.atan2(-(nx - x), ny - y) + Math.PI; g.add(m); x = nx; y = ny; } scene.add(g); return g; });
  const luzRaio = new THREE.PointLight('#DDEBFF', 0, 40); luzRaio.position.set(0, 8, 2); scene.add(luzRaio);
  estadoCena = t => {
    for (let i = 0; i < N; i++) { const [x, y, z] = base[i]; m4.makeTranslation(x + 0.0, ((y - t * 26) % 20 + 20) % 20, z); gota.setMatrixAt(i, m4); } gota.instanceMatrix.needsUpdate = true;
    let flash = 0;
    alvos.forEach((a, i) => {
      const on = t >= a.t0 && t < a.t0 + 0.22; raios[i].visible = on;
      flash = Math.max(flash, t >= a.t0 ? Math.exp(-(t - a.t0) * 6) : 0);
      const ch = t >= a.t0; a.mats.forEach(([o, m]) => { o.material = ch ? choque : m; });
      a.p.scale.setScalar(a.esc * (1 + (ch ? baque(t, a.t0, 0.25, 4, 5) + Math.sin(t * 30) * 0.015 : 0)));
    });
    luzRaio.intensity = flash * 400;
    pose(oops, { x: 1.6, y: Math.abs(Math.sin(t * 5)) * 0.3, z: 3.2, rumo: -0.2, t, ...festa(t, 0), rosto: t > 6.0 && t < 7 ? 'espanto' : 'festa' });
    pose(kid, { x: -2.2, z: 3.6, rumo: 0.5, t, bE: 1.6 + Math.sin(t * 2) * 0.1, bD: 0.2, rosto: 'espanto' });
    camPadrao(t, { az: mix(-8, 14, inOut(t / DUR)), el: mix(14, 9, t / DUR), dist: mix(16, 13, inOut(t / DUR)), alvo: [0, 1.8, 0.8], fov: 44 });
    window.__flash = flash;
  };
  sobreCena = (ctx, t) => {
    const f = window.__flash || 0; if (f > 0.01) { ctx.fillStyle = `rgba(230,240,255,${0.55 * f})`; ctx.fillRect(0, 0, W, H); }
    // faixa do evento
    ctx.save(); ctx.fillStyle = 'rgba(30,34,60,.85)'; ctx.strokeStyle = '#7FF3FF'; ctx.lineWidth = 5 * S; ctx.beginPath(); ctx.roundRect(W / 2 - 400 * S, 30 * S, 800 * S, 100 * S, 22 * S); ctx.fill(); ctx.stroke(); ctx.restore();
    txt(ctx, '⚡ THUNDERSTORM ⚡', W / 2, 84 * S, { tam: 60, lw: 0, cor: '#7FF3FF' });
    alvos.forEach(a => { sobeTexto(ctx, 'SHOCKED!', [a.g.position.x, 3.2, a.g.position.z], t, a.t0 + 0.1, '#7FF3FF'); });
  };
}

if (CENA === 'cresce') {
  // o raio cai no canteiro dourado e o pé de feijão sobe levando a casa da Granny
  casa(-12, -6, '#F4E3C3', '#E8604C', 1.0, 0.4); arvore(10, -8, 1.2); cerca(-16, 16, 6);
  const cant = canteiro(0, 0, 3.4, 3.4); cant.children[0].children[0].material = ouro;
  const lar = casa(0, 0, '#FFD6E0', '#B04A8A', 0.9);
  const caule = new THREE.Group(); scene.add(caule);
  const ALT = 70, NS = 28, segs = [];
  for (let i = 0; i < NS; i++) { const s = caixa(1.6, ALT / NS + 0.05, 1.6, i % 2 ? VERDE : VERDE2, 0, 0, 0, 0.05); s.rotation.y = i * 0.35; caule.add(s); segs.push(s);
    if (i % 2 === 0) { const f = caixa(3.2, 0.18, 1.6, '#4FC458', (i % 4 ? 2 : -2), 0, 0, 0.04); f.rotation.y = i * 0.7; caule.add(f); segs.push(f); f.userData.folha = true; } }
  const kid = boneco('rewind'), mia = boneco('mia');
  const T0 = 1.2;
  estadoCena = t => {
    const H_ = ALT * outCubic(seg(t, T0, 4.2));
    let k = 0; for (const s of segs) { const yy = (s.userData.folha ? (k - 1) : k) * (ALT / NS) + ALT / NS / 2; if (!s.userData.folha) k++; s.position.y = Math.min(yy, H_) - 0.2; s.visible = yy < H_ + 0.5 && H_ > 0.1;
      s.position.x = Math.sin(yy * 0.12) * 1.2 + (s.userData.folha ? s.position.x * 0 : 0); }
    lar.position.y = Math.max(0, H_ - 0.2); lar.rotation.z = Math.sin(t * 2.3) * 0.05 * ss(t, T0, T0 + 1); lar.position.x = Math.sin(H_ * 0.12) * 1.2;
    const fe = t > T0 + 0.2;
    pose(kid, { x: -3.5, z: 8, rumo: Math.PI - 0.3, t, bE: fe ? 2.0 : 0.2, bD: fe ? 2.0 : 0.2, rosto: fe ? 'espanto' : 'feliz' }); kid.g.rotation.y = Math.PI * 0.85;
    pose(mia, { x: -1.6, z: 8.6, rumo: Math.PI + 0.2, t, bE: fe ? 2.2 : 0.2, bD: fe ? 2.2 : 0.2, rosto: fe ? 'espanto' : 'feliz' });
    const sobe = ss(t, T0, T0 + 4.6);
    camPadrao(t, { az: mix(-20, -10, sobe), el: mix(6, 14, sobe), dist: mix(26, 70, sobe), alvo: [0, Math.max(4, H_ * 0.82), 0], fov: 46 });
    window.__flash = t >= T0 - 0.2 ? Math.exp(-(t - T0 + 0.2) * 5) : 0;
  };
  sobreCena = (ctx, t) => { const f = window.__flash || 0; if (f > 0.01) { ctx.fillStyle = `rgba(255,255,240,${0.7 * f})`; ctx.fillRect(0, 0, W, H); } faixa(ctx, 'GIANT BEAN!', outBack(seg(t, T0 + 0.5, 0.4), 1.8), { cor: '#7CFF6B', borda: '#0F4A1A' }); };
}

if (CENA === 'escalada') {
  // escalada do pé de feijão: folhas em espiral, o Rewind pula de folha em folha; o Inverted sobe do outro lado
  const ALT = 40, caule = new THREE.Group(); scene.add(caule);
  for (let i = 0; i < 26; i++) { const s = caixa(2.0, 1.7, 2.0, i % 2 ? VERDE : VERDE2, Math.sin(i * 0.2) * 0.3, i * 1.6, 0, 0.05); s.rotation.y = i * 0.35; caule.add(s); }
  const NF = 12, R0 = 3.2, folhas = [];
  for (let i = 0; i < NF; i++) { const a = i * 1.15, y = 1 + i * 2.4; const f = caixa(3.0, 0.22, 2.0, '#4FC458', Math.sin(a) * R0, y, Math.cos(a) * R0, 0.05); f.rotation.y = a; scene.add(f); folhas.push([Math.sin(a) * R0, y + 0.11, Math.cos(a) * R0, a]); }
  for (let i = 0; i < 10; i++) { const a = i * 1.15 + Math.PI, y = 2.2 + i * 2.4; const f = caixa(2.6, 0.2, 1.8, '#56CF5E', Math.sin(a) * R0, y, Math.cos(a) * R0, 0.05); f.rotation.y = a; scene.add(f); }
  // nuvens perto (passam pela câmera)
  for (let i = 0; i < 30; i++) { const r = mulberry32(80 + i), n = new THREE.Sprite(new THREE.SpriteMaterial({ map: nuvemTex, transparent: true, opacity: 0.9, fog: false })); const a = r() * 6.28, d = 9 + r() * 25; n.position.set(Math.cos(a) * d, r() * 34, Math.sin(a) * d); n.scale.set(9, 4.5, 1); scene.add(n); }
  const kid = boneco('rewind'), inv = boneco('inverted');
  const P0 = 0.4, PER = 1.05;      // um pulo a cada 1,05 s
  const posKid = (t, off = 0, lado = 0) => {
    const k = (t - P0 - off) / PER, i = cl(Math.floor(k), -1, NF - 2), f = k - Math.floor(k);
    const fa = i < 0 ? folhas[0] : folhas[i], fb = folhas[Math.min(i + 1, NF - 1)];
    const ra = (q) => [Math.sin(q[3] + lado) * R0, q[1] + (lado ? 1.2 : 0), Math.cos(q[3] + lado) * R0];
    if (i < 0) return { p: ra(folhas[0]), noAr: false, rumo: folhas[0][3] };
    const voo = ss(f, 0.25, 0.95), A = ra(fa), B = ra(fb);
    return { p: arco(A, B, voo, 1.6), noAr: voo > 0 && voo < 1, rumo: Math.atan2(B[0] - A[0], B[2] - A[2]), ag: f < 0.25 ? Math.sin(Math.PI * f / 0.25) : 0, pouso: voo >= 1 ? baque(f, 0.95, 0.18, 4, 9) : 0 };
  };
  estadoCena = t => {
    const a = posKid(t), b = posKid(t, 0.45, Math.PI);
    pose(kid, { x: a.p[0], y: a.p[1], z: a.p[2], rumo: a.rumo, t, sq: (a.ag || 0) * 0.12 + Math.abs(a.pouso || 0), ...(a.noAr ? { bE: 1.85, bD: 1.85, pE: 0.5, pD: -0.35, rosto: 'foco' } : { bE: 0.2, bD: 0.2, rosto: 'foco' }) });
    pose(inv, { x: b.p[0], y: b.p[1], z: b.p[2], rumo: b.rumo, t, ...(b.noAr ? { bE: 1.85, bD: 1.85, pE: 0.5, pD: -0.35, rosto: 'raiva' } : { bE: 0.2, bD: 0.2, rosto: 'raiva' }) });
    const ang = Math.atan2(a.p[0], a.p[2]) * 180 / Math.PI;
    camPadrao(t, { az: ang + 50, el: 12, dist: 15, alvo: [0, a.p[1] + 1.5, 0], fov: 46 });
  };
  sobreCena = (ctx, t) => {
    const n = cl(Math.floor((t - P0) / PER) + 1, 1, NF);
    painel(ctx, null, `LEAF ${n * 2}`, {});
    // linhas de vento
    const r = mulberry32(Math.floor(t * 8)); ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 4 * S; ctx.lineCap = 'round';
    for (let i = 0; i < 7; i++) { const y = r() * H, x = r() * W; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 260 * S, y - 20 * S); ctx.stroke(); }
  };
}

if (CENA === 'flor') {
  // o girassol de verdade no canteiro do jogo: o contador não anda e o jogo trava
  casa(0, -12, '#F4E3C3', '#E8604C', 1.3); cerca(-14, 14, -7); arvore(-11, -9);
  canteiro(0, 0, 3, 3);
  const gs = planta('girassol', 0, 0, 1.6);
  const kid = boneco('rewind'), gr = boneco('granny');
  estadoCena = t => {
    gs.p.rotation.z = Math.sin(t * 2) * 0.05;
    pose(kid, { x: -2.2, z: 2.6, rumo: 0.7, t, bE: 0.2 + respira(t), bD: 0.2 - respira(t), rosto: t > 4.6 ? 'espanto' : 'foco' });
    pose(gr, { x: 2.4, z: 2.4, rumo: -0.7, t, bE: 0.2, bD: 0.2, rosto: 'feliz' });
    camPadrao(t, { az: mix(-6, 6, t / DUR), el: 14, dist: mix(10, 7.5, inOut(t / DUR)), alvo: [0, 1.0, 0.6], fov: 40 });
  };
  sobreCena = (ctx, t) => {
    const q = naTela(camera, W, H, [0, 2.4, 0]), seg_ = Math.min(Math.floor(t * 1.3), 5);
    txt(ctx, t < 4.6 ? `GROWING... ${seg_}s` : 'GROWING... ∞', q.x, q.y, { tam: 56, lw: 10, cor: t < 4.6 ? '#FFFFFF' : '#FF6B6B' });
    if (t > 4.6) { const k = outBack(seg(t, 4.7, 0.3), 1.6); ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(k, k); ctx.fillStyle = '#F4F2FA'; ctx.strokeStyle = DS.contorno; ctx.lineWidth = 8 * S; ctx.beginPath(); ctx.roundRect(-460 * S, -150 * S, 920 * S, 300 * S, 28 * S); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#E8403A'; ctx.beginPath(); ctx.roundRect(-460 * S, -150 * S, 920 * S, 90 * S, [28 * S, 28 * S, 0, 0]); ctx.fill(); ctx.restore();
      if (k > 0.2) { txt(ctx, 'ERROR', W / 2, H / 2 - 104 * S * k, { tam: 60 * k, lw: 0 }); txt(ctx, 'GROW TIME: FOREVER?', W / 2, H / 2 + 40 * S * k, { tam: 64 * k, lw: 0, cor: DS.contorno }); } }
  };
}

function estado(t) { estadoCena(t); if (qs.get('cam')) aplicarCamera(camera, W, H, cameraDeTexto(qs.get('cam'))); scene.updateMatrixWorld(true); }
function sobre(ctx, t) { if (ALFA) return; brilhoSol(ctx); nomes(ctx); sobreCena(ctx, t); }

// ---------------------------------------------------------------- render e contrato com o render.mjs
const pipe = criarPipeline(renderer, W, H, { fps: FPS, alfa: ALFA, sub: RASCUNHO ? 2 : 8, obturador: 0.5, ...DS.imagem });
function renderAt(t) { pipe.render(t, { estado, scene, camera, porSubquadro: LUZ.porSubquadro, sobre }); return t; }
window.renderAt = renderAt; window.grab = pipe.grab; window.DURATION = DUR; window.FPS = FPS;
window.KEYS = [0.25, 0.5, 0.75].map((f, i) => ({ id: `k${i}`, t: f * DUR, titulo: CENA }));
window.SHOTS = [0]; window.FALTAM = pecasQueFaltam();
const gl = renderer.getContext(), dbg = gl.getExtension('WEBGL_debug_renderer_info');
window.gpuInfo = dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : 'placa desconhecida';
await renderer.compileAsync(scene, camera).catch(() => {});
if (qs.has('t')) renderAt(Number(qs.get('t'))); else renderAt(0);
window.ready = true;
