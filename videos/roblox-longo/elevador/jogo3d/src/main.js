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
const CENA = qs.get('cena') || 'torre';
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

const DURS = { sobe: 7, gato: 9, cabeca: 7, teto: 7, telhado: 8, cai: 7 };
const DUR = DURS[CENA];
const CEUS = { dia: ['#3E9BFF', '#9FD6FF', '#EAF7FF'], tempestade: ['#1E2238', '#353C5C', '#56607E'], alto: ['#2F7DF2', '#86C3FF', '#F4FAFF'] };
const ceuCor = { gato: ['#FFD9A8', '#FFE7C8', '#FFF4E2'], teto: ['#5E2AD6', '#A98AF0', '#E6D8FF'], cabeca: ['#FF8FB8', '#FFC1D8', '#FFE9F1'] }[CENA] || ['#1B1450', '#4A35A8', '#8E6BE0'];

// ---------------------------------------------------------------- base
const renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
const scene = new THREE.Scene();
const alvoLuz = [0, 2, 0];
const LUZ = montarLuz(scene, renderer, { alvo: alvoLuz, meia: CENA === 'torre' ? 40 : 16 });

scene.fog = new THREE.Fog(new THREE.Color(ceuCor[2]), CENA === 'torre' ? 90 : 50, CENA === 'torre' ? 260 : 180);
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
sol.position.set(-120, 70, -260); sol.scale.setScalar(70); scene.add(sol);
const nuvemTex = canvasTex(128, 64, (g) => { g.fillStyle = '#fff'; [[40, 40, 22], [64, 30, 26], [88, 40, 20]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); }); g.fillRect(40, 40, 48, 20); }, { repetir: false });
const nuvens = [];
{ const r = mulberry32(7), escuro = false;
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
const chao = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshStandardMaterial({ map: gramaTex, roughness: 0.95, color: '#ffffff' }));
chao.rotation.x = -Math.PI / 2; chao.receiveShadow = true;
if (CENA === 'lava') scene.add(chao);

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
  noob: { pele: '#F5CD30', braco: '#F5CD30', camisa: '#1E6FD9', calca: '#8BC34A', cabelo: '#1C1A26', tipo: 'espetado', nome: 'Rewind_Kid', simbolo: '◄◄' },
  speedy: { pele: '#F6D2B0', camisa: '#E8403A', calca: '#1C1A26', cabelo: '#FFD21F', tipo: 'espetado', nome: 'SPEEDY  LV 10', simbolo: '►►' },
  pro: { pele: '#F6D2B0', camisa: '#7A3CFF', calca: '#2BD9A0', cabelo: '#39E07A', tipo: 'espetado', nome: 'xX_Pro_Xx' },
  glitch: { pele: '#F6D2B0', braco: '#FF8A1F', camisa: '#7A3CFF', calca: '#2BD9A0', cabelo: '#39E07A', tipo: 'espetado', nome: 'xX_Glitch_Xx' },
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
  const braco = lado => { const g = new THREE.Group(); g.position.set(lado * 0.66, 1.66, 0); g.add(parte(0.4, 0.62, 0.44, E.braco || E.camisa)); const mao = parte(0.38, 0.22, 0.42, E.pele); mao.position.y = -0.62; g.add(mao); corpo.add(g); return g; };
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
function brilhoSol(ctx) { const ps = naTela(camera, W, H, [sol.position.x, sol.position.y, sol.position.z]); const gr = ctx.createRadialGradient(ps.x, ps.y, 0, ps.x, ps.y, 460 * S); gr.addColorStop(0, 'rgba(255,248,225,.3)'); gr.addColorStop(1, 'rgba(255,240,210,0)'); ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; }
const fmt = n => Math.round(n).toLocaleString('en-US');

// ---------------------------------------------------------------- as cenas
let estadoCena = () => {}, sobreCena = () => {};
const camPadrao = (t, a) => aplicarCamera(camera, W, H, a);

// ---------------------------------------------------------------- peças da torre
function ilha(x, y, z, w, d, topo = '#62C24A') {
  const g = new THREE.Group(); g.position.set(x, y, z);
  g.add(caixa(w, 1, d, topo, 0, -0.5, 0, 0.06), caixa(w * 0.86, 1.6, d * 0.86, '#8A5A33', 0, -1.8, 0, 0.05), caixa(w * 0.55, 1.8, d * 0.55, '#6E4426', 0, -3.4, 0, 0.05));
  scene.add(g); return g;
}
// bloco com rosto (frente +z) que troca de expressão: chefes e a meia
function blocoRosto(w, h, d, pele, exprs = ['raiva', 'feliz', 'espanto']) {
  const tex = Object.fromEntries(exprs.map(e => [e, rostoTex(pele, e)]));
  const liso = fosco(pele), fr = fosco(pele).clone(); fr.map = tex[exprs[0]];
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [liso, liso, liso, liso, fr, liso]);
  const g = comContorno(m, 0.06);
  g.rosto = e => { if (fr.map !== tex[e]) { fr.map = tex[e]; fr.needsUpdate = true; } };
  return g;
}
// Steve, a meia: cano branco com listra vermelha, pé para a frente, olhinhos
function meia(esc = 1) {
  const g = new THREE.Group(); g.scale.setScalar(esc);
  const cano = blocoRosto(0.5, 0.9, 0.36, '#F4F2FA', ['feliz', 'espanto']); cano.position.y = 0.75; g.add(cano); g.cano = cano;
  g.add(caixa(0.54, 0.14, 0.4, '#E8403A', 0, 1.08, 0, 0.02), caixa(0.54, 0.1, 0.4, '#36C8FF', 0, 0.9, 0, 0.02));
  g.add(caixa(0.5, 0.32, 0.8, '#F4F2FA', 0, 0.16, 0.22, 0.04));
  scene.add(g); return g;
}
const lavaTex = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#FF6A1A'; g.fillRect(0, 0, w, h); const r = mulberry32(3); for (let i = 0; i < 40; i++) { g.fillStyle = r() < 0.5 ? '#FFB02E' : '#E8401A'; g.beginPath(); g.arc(r() * w, r() * h, 6 + r() * 14, 0, 6.3); g.fill(); } });
lavaTex.repeat.set(8, 8);
const N_PRO = ['pro', 'oops', 'mia', 'inverted'];


// ---------------------------------------------------------------- o elevador de vidro (frente aberta para a câmera)
const LX = 3.4, LY = 4.2, LZ = 1.7;   // meia largura, altura, meia profundidade
const vidro = new THREE.MeshStandardMaterial({ color: '#9FE3FF', transparent: true, opacity: 0.16, roughness: 0.1, depthWrite: false });
function elevador() {
  const g = new THREE.Group(); scene.add(g);
  g.add(caixa(LX * 2 + 0.5, 0.45, LZ * 2 + 0.5, '#FFC81F', 0, -0.24, 0, 0.06), caixa(LX * 2, 0.06, LZ * 2, '#C9473F', 0, 0.02, 0, 0));
  // teto com a portinhola aberta no meio
  const teto = new THREE.Group(); g.add(teto);
  [[-LX / 2 - 0.35, LX - 0.7, 0, LZ * 2 + 0.5], [LX / 2 + 0.35, LX - 0.7, 0, LZ * 2 + 0.5]].forEach(([x, w, z, d]) => teto.add(caixa(w + 0.45, 0.4, d, '#FFC81F', x, LY + 0.2, z, 0.06)));
  teto.add(caixa(1.5, 0.4, 0.9, '#FFC81F', 0, LY + 0.2, -LZ + 0.2, 0.04), caixa(1.5, 0.4, 0.9, '#FFC81F', 0, LY + 0.2, LZ - 0.2, 0.04));
  const tampa = caixa(1.4, 0.14, 1.5, '#E8403A', 0, LY + 0.55, -0.95, 0.04); tampa.rotation.x = 0; g.add(tampa);
  [[-LX, -LZ], [LX, -LZ], [-LX, LZ], [LX, LZ]].forEach(([x, z]) => g.add(caixa(0.34, LY, 0.34, '#FFA51F', x, LY / 2, z, 0.05)));
  const fundo = new THREE.Mesh(new THREE.BoxGeometry(LX * 2, LY, 0.08), vidro); fundo.position.set(0, LY / 2, -LZ); g.add(fundo);
  [-1, 1].forEach(s => { const v = new THREE.Mesh(new THREE.BoxGeometry(0.08, LY, LZ * 2), vidro); v.position.set(s * LX, LY / 2, 0); g.add(v); });
  g.add(caixa(0.9, 1.5, 0.14, '#3A4256', 2.75, 2.1, -LZ + 0.16, 0.04));
  const bt = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.2, 24), M('#FF2A2A', { r: 0.3, e: '#FF0000', ei: 0.6 })); bt.rotation.x = Math.PI / 2; bt.position.set(2.75, 2.25, -LZ + 0.32); g.add(bt); g.botao = bt;
  g.cabos = [-1.6, -0.8, 0, 0.8, 1.6].map(x => { const c = caixa(0.12, 60, 0.12, '#DADAE6', x, LY + 30.4, -0.4, 0.02); g.add(c); return c; });
  return g;
}
const TURMA = [['mia', -2.4, 0.1], ['oops', -1.2, 0.35], ['rewind', 0, 0.5], ['glitch', 1.2, 0.35], ['granny', 2.4, 0.1]];
const turma = () => TURMA.map(([q, x, z]) => { const b = boneco(q); b.semNome = true; return { b, q, x, z }; });
// poço do prédio: andares coloridos passando atrás do elevador; y0 = quanto já andou
const CORES_AND = ['#7CD957', '#FF5DB1', '#36C8FF', '#FF8A1F', '#B58CE8', '#FFD21F'];
function poco() {
  const P = 9, N = 9, as = Array.from({ length: N }, (_, i) => { const g = new THREE.Group(); scene.add(g); const c = CORES_AND[i % 6];
    g.add(caixa(34, 0.9, 7, c, 0, 0, -7.2, 0.07), caixa(34, P - 0.9, 0.4, '#2E2470', 0, P / 2, -10.4, 0.03));
    [-13, -8.5, 8.5, 13].forEach((x, k) => g.add(caixa(2.6, 3, 0.2, (i + k) % 3 ? '#FFF1A8' : '#5A4BC0', x, P / 2, -10.1, 0.06)));
    [-5.4, 5.4].forEach(x => g.add(caixa(0.8, P, 0.8, '#FFA51F', x, P / 2, -4.2, 0.05)));
    return g; });
  return d => as.forEach((g, i) => { const tot = P * N; g.position.y = ((i * P + d) % tot + tot) % tot - P * 4; });
}

if (CENA === 'sobe') {
  const el = elevador(), gente = turma(), anda = poco();
  estadoCena = t => {
    const v = t * 9 + Math.sin(t * 2) * 0.4; anda(-v);
    el.position.y = Math.sin(t * 7) * 0.05;
    gente.forEach(({ b, q, x, z }, i) => pose(b, { x, z, y: el.position.y + 0.06, t, rumo: Math.sin(t * 1.3 + i) * 0.35, bE: 0.2 + respira(t + i), bD: q === 'granny' && t % 2 < 1 ? 2.2 : 0.2, rosto: q === 'rewind' ? (t > 3.4 ? 'espanto' : 'foco') : i % 2 ? 'espanto' : 'feliz' }));
    camPadrao(t, { az: mix(-24, 20, inOut(t / DUR)), el: mix(-6, 10, inOut(t / DUR)), dist: mix(16, 12.5, inOut(t / DUR)), alvo: [0, 2.5, 0], fov: 44 });
  };
}

if (CENA === 'gato') {
  // cozinha gigante: a turma minúscula no chão, a pata sobe, a bola de lã cai da prateleira e o gato corre atrás
  const azul = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#FFF4E2'; g.fillRect(0, 0, w, h); g.fillStyle = '#9FD6C8'; g.fillRect(0, 0, w / 2, h / 2); g.fillRect(w / 2, h / 2, w / 2, h / 2); }); azul.repeat.set(12, 12);
  const piso = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), new THREE.MeshStandardMaterial({ map: azul, roughness: 0.7 })); piso.rotation.x = -Math.PI / 2; piso.receiveShadow = true; scene.add(piso);
  scene.add(caixa(90, 40, 1, '#FFD9A8', 0, 20, -22, 0.1), caixa(90, 3, 1.4, '#C98A4B', 0, 1.5, -21.2, 0.08));
  scene.add(caixa(30, 0.8, 6, '#A0703F', 12, 15, -18.5, 0.1));                      // prateleira
  scene.add(caixa(3, 4, 3, '#E8403A', 4, 17.4, -18.5, 0.1), caixa(2.6, 5, 2.6, '#36C8FF', 8.4, 17.9, -18.5, 0.1));
  scene.add(caixa(1.6, 0.5, 14, '#DADAE6', -15, 0.3, 3, 0.07), caixa(4, 0.8, 5, '#DADAE6', -15, 0.4, -6, 0.07));   // colher
  const gato = new THREE.Group(); scene.add(gato); const L = '#FF9A3C', LC = '#FFE3C0';
  gato.add(caixa(8, 7, 11, L, 0, 5, -5.5, 0.14), caixa(5, 4, 0.4, LC, 0, 4, 0.1, 0.06));
  const cab = new THREE.Group(); cab.position.set(0, 9.6, 0); gato.add(cab);
  const cara = e => canvasTex(512, 512, (g) => { g.fillStyle = L; g.fillRect(0, 0, 512, 512); g.fillStyle = '#E87A1C'; [[226, 0, 60, 90], [130, 0, 40, 60], [342, 0, 40, 60]].forEach(r => g.fillRect(...r));
    g.strokeStyle = DS.contorno; g.lineWidth = 14; g.lineCap = 'round';
    [140, 372].forEach(x => { g.fillStyle = e === 'doce' ? '#fff' : '#D8F56A'; g.beginPath(); g.arc(x, 210, 72, 0, 6.3); g.fill(); g.stroke(); g.fillStyle = DS.contorno; g.beginPath(); g.ellipse(x, 214, e === 'doce' ? 50 : 16, 54, 0, 0, 6.3); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 18, 190, 14, 0, 6.3); g.fill(); });
    g.fillStyle = LC; g.beginPath(); g.ellipse(256, 372, 130, 88, 0, 0, 6.3); g.fill(); g.fillStyle = '#FF7A9A'; g.beginPath(); g.moveTo(222, 312); g.lineTo(290, 312); g.lineTo(256, 350); g.closePath(); g.fill(); g.stroke();
    g.beginPath(); g.moveTo(256, 350); g.lineTo(256, 380); g.moveTo(196, 380); g.quadraticCurveTo(226, 416, 256, 380); g.quadraticCurveTo(286, 416, 316, 380); g.stroke();
    g.lineWidth = 9; [[-1, 340], [-1, 384], [1, 340], [1, 384]].forEach(([s, y]) => { g.beginPath(); g.moveTo(256 + s * 120, y); g.lineTo(256 + s * 236, y + (y - 362) * 0.6); g.stroke(); }); }, { repetir: false });
  const caras = { bravo: cara('bravo'), doce: cara('doce') }, mc = fosco(L).clone(); mc.map = caras.bravo; const lc = fosco(L);
  cab.add(comContorno(new THREE.Mesh(new THREE.BoxGeometry(8.4, 7.2, 6), [lc, lc, lc, lc, mc, lc]), 0.14));
  [-1, 1].forEach(s => { const o = new THREE.Mesh(new THREE.ConeGeometry(1.9, 3.4, 4), fosco('#E87A1C')); o.position.set(s * 2.7, 5.0, 1); o.rotation.y = Math.PI / 4; cab.add(comContorno(o, 0.12)); });
  const pata = caixa(2.6, 8, 2.8, L, 0, 0, 0, 0.12), pata2 = caixa(2.6, 3, 4, L, -2.6, 1.5, 1.4, 0.12); gato.add(pata, pata2);
  const rabo = caixa(1.4, 9, 1.4, '#E87A1C', 3.4, 9, -11, 0.1); gato.add(rabo);
  const laTex = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#D6239A'; g.fillRect(0, 0, w, h); g.strokeStyle = '#FF8FD0'; g.lineWidth = 7; for (let i = -256; i < 512; i += 26) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i + 180, 256); g.stroke(); } g.strokeStyle = '#8E1264'; for (let i = 0; i < 256; i += 40) { g.beginPath(); g.moveTo(0, i); g.lineTo(256, i + 30); g.stroke(); } });
  const la = comContorno(new THREE.Mesh(new THREE.SphereGeometry(2.1, 28, 20), new THREE.MeshStandardMaterial({ map: laTex, roughness: 0.9 })), 0.1); scene.add(la);
  const gente = turma(), T = { pata: 1.6, desce: 4.0, la: 4.3, chao: 5.2, corre: 6.0 };
  estadoCena = t => {
    const k = ss(t, T.corre, T.corre + 1.6), olha = ss(t, T.la + 0.3, T.la + 0.8);
    gato.position.set(mix(-2, 22, k), Math.abs(Math.sin(k * 9.4)) * 1.6, mix(-6, -8, k)); gato.rotation.y = mix(0.12, 1.3, ss(t, T.corre - 0.4, T.corre + 0.3));
    cab.rotation.y = olha * 0.5 * (1 - k); cab.rotation.z = Math.sin(t * 1.4) * 0.05; cab.position.z = 2.4; const m = t > T.la + 0.3 ? caras.doce : caras.bravo; if (mc.map !== m) { mc.map = m; mc.needsUpdate = true; }
    const sobe = ss(t, T.pata, T.pata + 0.9) * (1 - ss(t, T.desce, T.desce + 0.35) * 0.35) * (1 - ss(t, T.la + 0.5, T.la + 1.0)); pata.position.set(2.6, 4 + sobe * 6, 2 + sobe * 3); pata.rotation.x = -sobe * 1.0;
    rabo.rotation.z = Math.sin(t * 3) * 0.35;
    const q = seg(t, T.la, T.chao - T.la), r = seg(t, T.chao, 2.6);
    la.position.set(mix(-1 + 2, 6, q) + r * 20, t < T.la ? 17.6 : r > 0 ? 2.1 + Math.abs(Math.sin(r * 9)) * 2.4 * (1 - r) : mix(17.6, 2.1, q * q), mix(-18, -3, Math.min(1, q * 1.1)) - r * 2); la.rotation.z = -t * 5 * (t > T.la); la.visible = t > T.la - 1.2;
    gente.forEach(({ b, q: quem, x, z }, i) => { const f = t > T.corre + 0.8; pose(b, { x: x * 1.1 - 3, z: 8.4 + z, rumo: f ? Math.sin(t + i) * 0.4 : Math.PI + (i - 2) * 0.2, t, ...(f ? festa(t, T.corre + 0.8 + i * 0.06) : { bE: t > T.pata ? 2.4 : 0.3, bD: t > T.pata ? 2.4 : 0.3, rosto: 'espanto' }) }); });
    camPadrao(t, { az: mix(-16, 12, inOut(t / DUR)), el: mix(5, 9, inOut(t / DUR)), dist: mix(24, 28, inOut(seg(t, 1, 4))), alvo: [mix(-2, 2, k), 7, 0], fov: 52 });
  };
  sobreCena = (ctx, t) => { if (t > T.chao) faixa(ctx, 'YARN!!!', outBack(seg(t, T.chao, 0.35), 1.8), { cor: '#FF8FD0', borda: '#5B0A3A', y: 120 }); };
}

if (CENA === 'cabeca') {
  // andar da risada: as cabeças crescem, ninguém passa na porta do elevador
  ilha(0, 0, 0, 34, 20, '#FF8FB8');
  for (let i = 0; i < 26; i++) { const r = mulberry32(i + 3); scene.add(caixa(0.7, 0.7, 0.7, CORES_AND[i % 6], -15 + r() * 30, 0.35, -8 + r() * 4, 0.04)); }
  const el = elevador(); el.position.set(0, 0.46, -5.4); const gente = turma(); const T0 = [0.5, 1.2, 3.4, 2.2, 2.8];
  const portas = [-1, 1].map(s => { const p = caixa(LX, LY, 0.2, '#FFD95A', 0, 0, 0, 0.05); scene.add(p); return p; });
  estadoCena = t => {
    const f = ss(t, 4.6, 5.6); portas.forEach((p, i) => p.position.set((i ? 1 : -1) * mix(LX * 1.5, LX / 2, f), 0.46 + LY / 2, -3.5));
    gente.forEach(({ b, x, z }, i) => { const k = outBack(seg(t, T0[i], 0.4), 2.2), k2 = outBack(seg(t, T0[i] + 1.4, 0.4), 2.2), c = 1 + k * 0.9 + k2 * 0.9; b.cab.scale.setScalar(c);
      const ri = t > T0[i] && t < 5.0; pose(b, { x: x * 2.5, z: 1.4 + z + (i % 2) * 1.4, rumo: t > 5.1 ? Math.PI * 0.86 : 0, t, ...(ri ? festa(t, T0[i]) : { bE: t > 5 ? 2.3 : 0.2, bD: t > 5 ? 2.3 : 0.2, rosto: t > 5 ? 'espanto' : 'feliz' }) }); });
    camPadrao(t, { az: mix(-12, 12, inOut(t / DUR)), el: 7, dist: mix(12.5, 15.5, inOut(t / DUR)), alvo: [0, 3, 0], fov: 46 });
  };
  sobreCena = (ctx, t) => { gente.forEach(({ b }, i) => { const p = naTela(camera, W, H, [b.g.position.x, 4.4, b.g.position.z]), k = seg(t, T0[i], 0.7); if (k > 0 && k < 1) txt(ctx, 'POP!', p.x, p.y - k * 60 * S, { tam: 84, lw: 14, cor: '#FFD21F', alfa: 1 - ss(k, 0.7, 1) }); }); };
}

if (CENA === 'teto') {
  // gravidade ao contrário: todo mundo cai para cima e fica em pé no teto
  const TY = 9, xadrez = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#C9B8FF'; g.fillRect(0, 0, w, h); g.fillStyle = '#A78CF5'; g.fillRect(0, 0, w / 2, h / 2); g.fillRect(w / 2, h / 2, w / 2, h / 2); }); xadrez.repeat.set(8, 4);
  const mX = new THREE.MeshStandardMaterial({ map: xadrez, roughness: 0.8 });
  scene.add(caixa(40, 0.6, 18, mX, 0, -0.3, 0, 0.06), caixa(40, 0.6, 18, '#7A5AE0', 0, TY + 0.3, 0, 0.06), caixa(40, TY, 0.5, '#DCCBFF', 0, TY / 2, -8.6, 0.05));
  [-9, 9].forEach(x => { const l = new THREE.Group(); l.position.set(x, 0, -4); l.add(caixa(0.3, 2.4, 0.3, '#FFD21F', 0, 1.2, 0, 0.03), caixa(1.6, 1.2, 1.6, '#FFF1A8', 0, 2.8, 0, 0.05)); scene.add(l); });
  const sofa = new THREE.Group(); sofa.add(caixa(5, 1, 2, '#36C8FF', 0, 0.5, 0, 0.05), caixa(5, 1.6, 0.6, '#2BA8E0', 0, 1.4, -0.9, 0.05)); sofa.position.set(5.6, 0, -5); scene.add(sofa);
  // pegadas no teto
  for (let i = 0; i < 9; i++) scene.add(caixa(0.34, 0.06, 0.7, '#2B2340', -8 + i * 0.9, TY - 0.04, 3.6 + (i % 2) * 0.7, 0));
  const el = elevador(); el.scale.setScalar(0.8); el.position.set(-9.5, 0.4, -5.6); el.cabos.forEach(c => c.visible = false);
  const dent = caixa(0.6, 0.3, 0.4, '#FFFFFF', 0, 0, 0, 0.05); scene.add(dent);
  const gente = turma(), T = 1.1;
  estadoCena = t => {
    gente.forEach(({ b, x, z }, i) => { const t0 = T + i * 0.09, k = seg(t, t0, 0.8), y = mix(0, TY, k * k), gira = ss(k, 0.25, 0.95) * Math.PI, pouso = baque(t, t0 + 0.8, 0.2, 5, 8);
      pose(b, { x: x * 1.7, z: 2.4 + z, y: 0, rumo: 0, t, bE: k > 0 ? 2.3 : 0.2, bD: k > 0 ? 2.3 : 0.2, pE: k > 0 && k < 1 ? Math.sin(t * 16) * 0.6 : 0, pD: k > 0 && k < 1 ? -Math.sin(t * 16) * 0.6 : 0, rosto: k > 0 ? (i === 1 && t > 3 ? 'festa' : 'espanto') : 'feliz', sq: Math.max(0, pouso) * 0.4 });
      b.g.rotation.z = gira; b.g.position.y = y + (k >= 1 ? 0 : 0); });
    dent.position.set(mix(4, -3, seg(t, 2.6, 3)), TY - 2.5 + Math.sin(t * 5) * 0.7, 4); dent.rotation.z = t * 5; dent.visible = t > 2.4;
    camPadrao(t, { az: mix(-8, 10, inOut(t / DUR)), el: mix(6, -10, ss(t, T, T + 1.4)), dist: 17, alvo: [0, mix(2.6, TY - 2.8, ss(t, T, T + 1.2)), 0], fov: 46 });
  };
}

if (CENA === 'telhado') {
  // o Rewind do futuro cai no teto do elevador e vê, pela portinhola, os cinco lá dentro (inclusive ele mesmo)
  const el = elevador(), gente = turma(), anda = poco(), eu = boneco('rewind'); eu.semNome = true;
  el.cabos.forEach((c, i) => { c.position.x = [-3, -2.5, 2.2, 2.6, 3][i]; c.position.z = -1.5; });
  const anel = new THREE.Mesh(new THREE.TorusGeometry(1, 0.12, 10, 40), new THREE.MeshBasicMaterial({ color: '#7FF3FF', transparent: true })); anel.rotation.x = Math.PI / 2; scene.add(anel);
  estadoCena = t => {
    anda(-t * 2); const y0 = LY + 0.45, k = seg(t, 0.3, 0.55), olha = ss(t, 1.9, 2.6);
    pose(eu, { x: mix(-1.9, -1.35, olha), y: mix(y0 + 6, y0, k * k), z: 0.2, rumo: mix(0, 0.75, olha), t, bE: k < 1 ? 2.4 : 0.3, bD: k < 1 ? 2.4 : 0.3, rosto: t > 4.6 ? 'espanto' : 'foco', sq: Math.max(0, baque(t, 0.85, 0.35, 5, 8)), inclina: olha * 0.5 });
    anel.position.set(-1.9, y0 + 0.1, 0.2); const a = seg(t, 0.85, 0.7); anel.visible = a > 0 && a < 1; anel.scale.setScalar(0.4 + a * 3); anel.material.opacity = 1 - a;
    gente.forEach(({ b, q, x, z }, i) => pose(b, { x: x * 0.95, y: 0.06, z, rumo: Math.sin(t * 1.1 + i * 2) * 0.5, t, bE: 0.2 + respira(t + i), bD: 0.2, rosto: i % 2 ? 'foco' : 'feliz' }));
    camPadrao(t, { az: mix(-26, 6, inOut(t / DUR)), el: mix(22, 30, inOut(seg(t, 1.5, 4))), dist: mix(13, 15.5, inOut(t / DUR)), alvo: [0, 4, 0], fov: 44 });
  };
  sobreCena = (ctx, t) => { if (t < 4.4) return; const k = outBack(seg(t, 4.4, 0.35), 1.8); [[eu, 'ME'], [gente[2].b, 'ALSO ME']].forEach(([b, s], i) => { const p = naTela(camera, W, H, [b.g.position.x, b.g.position.y + (i ? 0.5 : 3.0), b.g.position.z + (i ? 2 : 0)]); txt(ctx, s, p.x, p.y, { tam: 62 * k, lw: 13, cor: i ? '#FFD21F' : '#7FF3FF' }); }); };
}

if (CENA === 'cai') {
  // os cabos se soltam e o elevador despenca: andares voando para cima, todo mundo flutuando
  const el = elevador(), gente = turma(), anda = poco();
  estadoCena = t => {
    const d = 6 * t * t + 10 * t; anda(d);
    el.position.set(Math.sin(t * 31) * 0.09, Math.sin(t * 27) * 0.1, 0); el.rotation.z = Math.sin(t * 2.6) * 0.07;
    el.cabos.forEach((c, i) => { c.rotation.z = Math.sin(t * 9 + i) * 0.03; c.position.y = LY + 33 + t * 5; });
    const fl = ss(t, 0.1, 0.7);
    gente.forEach(({ b, x, z }, i) => { pose(b, { x: x * 0.92, z, y: 0.1 + fl * (0.75 + Math.sin(t * 4 + i * 1.3) * 0.35), t, rumo: Math.sin(t * 2 + i) * 0.5, bE: 2.3 + Math.sin(t * 15 + i) * 0.3, bD: 2.3 + Math.cos(t * 15 + i) * 0.3, pE: Math.sin(t * 12 + i) * 0.6, pD: -Math.sin(t * 12 + i) * 0.6, rosto: i === 4 && t > 4 ? 'festa' : 'espanto' }); b.g.rotation.z = Math.sin(t * 3 + i * 2) * 0.22 * fl; });
    camPadrao(t, { az: mix(16, -18, inOut(t / DUR)), el: mix(14, -8, inOut(t / DUR)), dist: mix(15, 12.5, inOut(t / DUR)), alvo: [Math.sin(t * 37) * 0.06, 2.4 + Math.sin(t * 41) * 0.06, 0], fov: 48 });
  };
  sobreCena = (ctx, t) => { const r = mulberry32(Math.floor(t * 15)); ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 6 * S; for (let i = 0; i < 16; i++) { const x = r() * W, y = r() * H; if (Math.abs(x - W / 2) < W * 0.26) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + 260 * S); ctx.stroke(); } };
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
