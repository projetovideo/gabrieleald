// Cenas do obby que fica mais difícil a cada morte. Uma página, várias cenas: ?cena=NOME.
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

const DURS = { torre: 8, doce: 8, gelo: 8, laser: 8, pad: 8.5, topo: 8 };
const DUR = DURS[CENA];
const CEUS = { dia: ['#3E9BFF', '#9FD6FF', '#EAF7FF'], tempestade: ['#1E2238', '#353C5C', '#56607E'], alto: ['#2F7DF2', '#86C3FF', '#F4FAFF'] };
const ceuCor = ['#3E9BFF', '#9FD6FF', '#EAF7FF'];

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

let estadoCena = () => {}, sobreCena = () => {};
const camPadrao = (t, a) => aplicarCamera(camera, W, H, a);

// ================================================================ a torre da lava que sobe a cada minuto
// Torre em zigue-zague (andar i em andarP(i)), base larga no andar 1 com a plataforma TEAM JUMP; a lava vem de baixo.
// A setinha roxa (o mouse da mãe) aparece no canto da tela: é a pista que fica à vista o vídeo todo.
ELENCO.mom = { pele: '#E8B88F', camisa: '#7A3CFF', calca: '#1F2A44', cabelo: '#3B2618', tipo: 'rabo', oculos: true, nome: 'Mom' };
const CORES = ['#FF5D5D', '#36C8FF', '#FFD21F', '#7CD957', '#FF8FC8', '#B58CE8'];
const lavaTex = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#FF6A1A'; g.fillRect(0, 0, w, h); const r = mulberry32(3); for (let i = 0; i < 40; i++) { g.fillStyle = r() < 0.5 ? '#FFB02E' : '#E8401A'; g.beginPath(); g.arc(r() * w, r() * h, 6 + r() * 14, 0, 6.3); g.fill(); } });
lavaTex.repeat.set(40, 40);
const lavaMat = new THREE.MeshStandardMaterial({ map: lavaTex, emissiveMap: lavaTex, emissive: '#FFFFFF', emissiveIntensity: 0.35, roughness: 0.6 });
const lava = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), lavaMat); lava.rotation.x = -Math.PI / 2; lava.position.y = -3; scene.add(lava);
chao.visible = false;
function oofTxt(ctx, p, t, t0, tam = 90) { const k = seg(t, t0, 0.9); if (k <= 0 || k >= 1) return; const q = naTela(camera, W, H, p); txt(ctx, 'OOF!', q.x, q.y - k * 90 * S, { tam: tam * (0.7 + 0.5 * outBack(Math.min(k * 4, 1))), lw: 14, cor: '#FFFFFF', alfa: 1 - ss(k, 0.7, 1) }); }

const ANDAR = 1.7, NA = 30;
const andarP = i => [(i % 2 ? 2.2 : -2.2), i * ANDAR, 0];
function torre(de = 2, ate = NA) {
  for (let i = de; i <= ate; i++) { const [x, y, z] = andarP(i); scene.add(caixa(3.4, 0.45, 3, CORES[i % 6], x, y - 0.22, z, 0.05)); }
  scene.add(caixa(1, NA * ANDAR + 4, 1, '#8E9DAD', 0, (NA * ANDAR) / 2, -1.6, 0.05));
}
function base(y = 0) { scene.add(caixa(14, 1, 8, '#8E9DAD', 0, y - 0.5, 0, 0.06), caixa(13, 1.6, 7, '#6B7A8A', 0, y - 1.8, 0, 0.05)); }
const padMat = M('#6B5A2A', { r: 0.5 }), padOn = M('#FFC81F', { r: 0.3, m: 0.4, e: '#FF9A00', ei: 0.9 });
function pad(x = -3.4, y = 0, z = 1.4) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 2.3, 0.3, 32), padMat); m.position.set(x, y + 0.15, z); scene.add(comContorno(m, 0.04));
  return { m, liga: on => { m.material = on ? padOn : padMat; } };
}
// a setinha roxa do mouse (2D, por cima de tudo)
function seta(ctx, x, y, k = 1, clique = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(S * k * (1 - 0.15 * clique), S * k * (1 - 0.15 * clique)); ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 64); ctx.lineTo(16, 50); ctx.lineTo(28, 76); ctx.lineTo(40, 70); ctx.lineTo(28, 46); ctx.lineTo(48, 46); ctx.closePath();
  ctx.fillStyle = '#9B4DFF'; ctx.strokeStyle = '#fff'; ctx.lineWidth = 7; ctx.stroke(); ctx.fill(); ctx.strokeStyle = DS.contorno; ctx.lineWidth = 2.5; ctx.stroke();
  if (clique > 0) { ctx.strokeStyle = `rgba(155,77,255,${clique})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, 30 + (1 - clique) * 40, 0, 6.3); ctx.stroke(); }
  ctx.restore();
}
const pulso = (t, t0) => (t >= t0 && t < t0 + 0.5 ? 1 - (t - t0) / 0.5 : 0);
function piso(ctx, n, sub = '') { painel(ctx, sub || 'FLOOR', String(n)); }

if (CENA === 'torre') {
  // abertura: a torre gigante, a turma no andar 1 ao lado da plataforma apagada; a seta clica e a lava sobe
  base(); torre(); const P = pad();
  const tm = ['mia', 'oops', 'rewind', 'inverted', 'glitch'].map(q => boneco(q));
  const CLK = 4.6;
  estadoCena = t => {
    lava.position.y = -2.8 + 1.1 * ss(t, CLK + 0.2, CLK + 1.4);
    tm.forEach((b, i) => pose(b, { x: 0.2 + i * 1.3, z: 1.2 + (i % 2) * 0.5, rumo: -0.25, t, bE: t > CLK + 0.3 ? 2.2 : 0.2 + respira(t + i), bD: t > CLK + 0.3 ? 2.2 : 0.2, rosto: t > CLK + 0.3 ? 'espanto' : i === 3 ? 'raiva' : 'feliz' }));
    const k = inOut(seg(t, 0, 4.2));
    camPadrao(t, { az: mix(30, 12, k), el: mix(-4, 14, k), dist: mix(34, 15, k), alvo: [0.5, mix(24, 1.8, k), 0], fov: 50 });
  };
  sobreCena = (ctx, t) => {
    piso(ctx, 1);
    const tm_ = Math.max(0, 59 - Math.floor(t * 6) % 60); txt(ctx, `0:${String(t < CLK ? 59 - Math.floor(t * 13) : 0).padStart(2, '0')}`, W / 2, 120 * S, { tam: 110, lw: 16, cor: t < CLK ? '#FFFFFF' : '#FF5A4E' });
    const sx = mix(W - 140 * S, W - 300 * S, ss(t, 3.6, CLK)), sy = mix(H - 120 * S, H - 260 * S, ss(t, 3.6, CLK)); seta(ctx, sx, sy, 1.1, pulso(t, CLK));
    if (t > CLK + 0.4) faixa(ctx, 'LAVA +1', outBack(seg(t, CLK + 0.4, 0.35), 2), { y: 300, cor: '#FF8A1F', tam: 110 });
  };
}

if (CENA === 'doce') {
  // andar dos doces: blocos de gelatina rosa sobre a lava; a turma pula de um em um; a lava engole tudo no fim
  const JX = [-9, -5.5, -2, 1.5, 5, 8.5], blocos = JX.map((x, i) => { const b = caixa(2.2, 1, 2.2, M(['#FF8FC8', '#FF5DB1', '#B58CE8'][i % 3], { r: 0.25, e: '#FF5DB1', ei: 0.15 }), x, 0, 0, 0.05); scene.add(b); return b; });
  JX.forEach((x, i) => { if (i % 2) { const p = caixa(0.25, 4, 0.25, '#FFFFFF', x + 1.6, 1.5, -1.6, 0.02); scene.add(p); const s = new THREE.Mesh(new THREE.SphereGeometry(0.7, 16, 12), M(CORES[i % 6], { r: 0.3 })); s.position.set(x + 1.6, 3.8, -1.6); scene.add(comContorno(s, 0.03)); } });
  const tm = ['rewind', 'mia', 'oops'].map(q => boneco(q));
  const SOB = 6.2;
  const posDe = (t, atraso) => { const s = cl((t - atraso) / 0.75, 0, JX.length - 1), i = Math.floor(s), k = s - i; const A = [JX[i], 0.5, 0], B = [JX[Math.min(i + 1, JX.length - 1)], 0.5, 0]; return { p: arco(A, B, ss(k, 0.35, 1), 1.6), sq: k < 0.35 ? Math.sin(k / 0.35 * 3.14) * 0.18 : 0 }; };
  estadoCena = t => {
    lava.position.y = mix(-2.4, 0.9, ss(t, SOB, SOB + 1.2));
    blocos.forEach((b, i) => { b.position.y = -Math.max(0, lava.position.y + 0.3) * (i < 4 ? 1 : 0) + Math.sin(t * 6 + i) * 0.04; b.scale.y = 1 + Math.sin(t * 8 + i) * 0.04; });
    tm.forEach((b, i) => { const { p, sq } = posDe(t, 0.3 + i * 0.5); pose(b, { x: p[0], y: p[1], z: (i - 1) * 0.5, rumo: Math.PI / 2, t, sq, bE: 1.4, bD: 1.4, rosto: t > SOB ? 'espanto' : 'festa' }); });
    camPadrao(t, { az: 10, el: 10, dist: 10.5, alvo: [mix(-7.5, 7, ss(t, 0.4, 5.6)), 1.6, 0], fov: 50 });
  };
  sobreCena = (ctx, t) => { piso(ctx, 10); if (t > SOB) faixa(ctx, 'LAVA +1', outBack(seg(t, SOB, 0.35), 2), { y: 260, cor: '#FF8A1F', tam: 110 }); seta(ctx, W - 160 * S, H - 140 * S, 0.8, pulso(t, SOB - 0.2)); };
}

if (CENA === 'gelo') {
  // andar de gelo: o Inverted corre, escorrega, gira três vezes e cai da borda (OOF); a turma olha
  const gelo = M('#9FE8FF', { r: 0.05, m: 0.2, e: '#7FD3FF', ei: 0.25 }); scene.add(caixa(16, 0.6, 5, gelo, 0, -0.3, 0, 0.05));
  for (let i = 0; i < 6; i++) scene.add(caixa(1.2, 0.08, 0.3, '#FFFFFF', -6 + i * 2.4, 0.03, -1 + (i % 2) * 1.6, 0.0));
  const iv = boneco('inverted'), ob = ['rewind', 'mia', 'oops'].map(q => boneco(q));
  const CAI = 4.2;
  estadoCena = t => {
    lava.position.y = -3;
    const x = t < 1 ? -7 : mix(-7, 8.6, ss(t, 1, CAI)), gira = ss(t, 1.8, CAI) * Math.PI * 6;
    const y = t > CAI ? -(t - CAI) * (t - CAI) * 5 : 0;
    pose(iv, { x: t > CAI ? 8.6 + (t - CAI) * 2 : x, y, z: 0.2, rumo: Math.PI / 2 + gira, t, ...(t < 1.8 ? corre(t, 13) : { bE: 2.4, bD: 2.4 }), rosto: t < 1.8 ? 'raiva' : 'espanto' });
    iv.g.visible = y > -7;
    ob.forEach((b, i) => pose(b, { x: -7.5 + i * 1.2, z: 1.4, rumo: 0.6, t, bE: t > CAI ? 1.2 : 0.2, bD: t > CAI ? 1.2 : 0.2, rosto: t > 2 ? 'espanto' : 'feliz' }));
    camPadrao(t, { az: 6, el: 9, dist: 10.5, alvo: [mix(-5.5, 7.5, ss(t, 0.8, CAI + 0.3)), 1.2, 0], fov: 50 });
  };
  sobreCena = (ctx, t) => { piso(ctx, 25); if (t > 2 && t < CAI) txt(ctx, ['1', '2', '3'][Math.min(2, Math.floor((t - 2) / ((CAI - 2) / 3)))] + 'x SPIN!', W / 2, 260 * S, { tam: 100, lw: 16, cor: '#7FD3FF' }); oofTxt(ctx, [9.5, 0, 0], t, CAI + 0.6, 140); };
}

if (CENA === 'laser') {
  // andar escuro com lasers vermelhos girando; a turma dança em fila e passa sem encostar
  domo.material.color.set('#3A2C70'); scene.fog.color.set('#2A2050'); sol.visible = false;
  scene.add(caixa(18, 0.6, 5, '#2A2C5A', 0, -0.3, 0, 0.05));
  const lmat = new THREE.MeshBasicMaterial({ color: '#FF2A2A' });
  const lasers = [-6, -2, 2, 6].map(x => { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.22, 6), lmat); g.add(m); g.position.set(x, 1.2, 0); scene.add(g); return g; });
  const tm = ['oops', 'rewind', 'mia', 'inverted'].map(q => boneco(q));
  estadoCena = t => {
    lava.position.y = -3.4;
    lasers.forEach((g, i) => { g.position.y = 1.1 + Math.sin(t * 2.4 + i * 1.7) * 0.9; g.rotation.x = Math.sin(t * 1.3 + i) * 0.5; });
    tm.forEach((b, i) => { const lado = Math.sin(t * 7 + i); pose(b, { x: mix(-8, 8, ss(t, 0.2 + i * 0.25, 7.4)) - i * 1.4, y: Math.abs(Math.sin(t * 7 + i)) * 0.2, z: 0.3, rumo: Math.PI / 2 + Math.sin(t * 3.5 + i) * 0.5, t, bE: lado > 0 ? 2.6 : 0.4, bD: lado > 0 ? 0.4 : 2.6, rosto: i === 3 ? 'raiva' : 'festa', inclina: Math.sin(t * 7 + i) * 0.15 }); });
    camPadrao(t, { az: 8, el: 8, dist: 9.5, alvo: [mix(-7, 4, ss(t, 0, 8)), 1.5, 0], fov: 50 });
  };
  sobreCena = (ctx, t) => { piso(ctx, 50); };
}

if (CENA === 'pad') {
  // os 6 na plataforma (a mãe é a 6ª): ela acende, BOING, todos voam torre acima até o andar 100
  base(); torre(); const P = pad(0, 0, 1);
  const quem = ['rewind', 'mia', 'oops', 'inverted', 'glitch', 'mom'], tm = quem.map(q => boneco(q));
  const LIGA = 1.4, VOA = 2.4, CHEGA = 6.2, TOPO = NA * ANDAR + 1;
  const vy = t => t < VOA ? 0 : mix(0, TOPO, inOut(seg(t, VOA, CHEGA - VOA)));
  estadoCena = t => {
    lava.position.y = -2.6; P.liga(t >= LIGA); P.m.position.y = 0.15 + (t >= VOA && t < VOA + 0.3 ? -0.2 : 0);
    tm.forEach((b, i) => { const a = i / 6 * 6.283, fe = t > CHEGA ? festa(t, CHEGA + i * 0.08) : null;
      pose(b, { ...(fe || {}), x: Math.cos(a) * 1.2, y: vy(t) + (fe ? fe.y : 0), z: 1 + Math.sin(a) * 1.2, rumo: 0, t, ...(fe ? {} : { bE: t > VOA ? 2.6 : 0.3, bD: t > VOA ? 2.6 : 0.3, rosto: t > VOA ? 'espanto' : i === 5 ? 'foco' : 'feliz' }) }); });
    camPadrao(t, { az: 14, el: t < VOA ? 14 : 6, dist: t < VOA ? 14 : 18, alvo: [0, vy(t) + 1.6, 0], fov: 50 });
  };
  sobreCena = (ctx, t) => {
    piso(ctx, t < VOA ? 1 : Math.min(100, Math.max(1, Math.round(vy(t) / TOPO * 100))));
    txt(ctx, `TEAM JUMP  ${t >= LIGA ? 6 : 5}/6`, W / 2, 130 * S, { tam: 80, lw: 14, cor: t >= LIGA ? '#FFD21F' : '#FFFFFF' });
    if (t > VOA && t < VOA + 1.2) txt(ctx, 'BOING!', W / 2, H * 0.55, { tam: 170 * (0.8 + 0.3 * outBack(seg(t, VOA, 0.3))), lw: 22, cor: '#FFD21F' });
    if (t > CHEGA + 0.2) { faixa(ctx, 'YOU WIN!', outBack(seg(t, CHEGA + 0.2, 0.4), 1.8), { y: 300, cor: '#FFD21F', tam: 160 }); brilhos(ctx, W / 2, 300 * S, t, CHEGA + 0.2, 26, 520, 4); }
  };
}

if (CENA === 'topo') {
  // andar 100: o botão WIN ali; a lava sobe TODOS os andares de uma vez; um por um, OOF; só o Rewind fica num bloquinho
  scene.add(caixa(12, 0.6, 5, '#FFD21F', 0, -0.3, 0, 0.05));
  for (let i = 1; i <= 6; i++) { const [x] = andarP(i); scene.add(caixa(3.4, 0.45, 3, CORES[i % 6], x * 1.6, -i * ANDAR, -2, 0.05)); }
  const btn = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 1, 0.5, 24), M('#39E07A', { r: 0.3, e: '#1FAF5A', ei: 0.5 })); btn.position.set(5, 0.25, 0); scene.add(comContorno(btn, 0.04));
  const bloco = caixa(1.2, 0.6, 1.2, '#A3A3B8', -1, 0.3, 0.6, 0.05); scene.add(bloco);
  const quem = ['mia', 'oops', 'inverted', 'glitch'], tm = quem.map(q => boneco(q)), rw = boneco('rewind');
  const SOBE = 2.0, MORRE = [3.4, 3.9, 4.4, 4.9];
  estadoCena = t => {
    lava.position.y = mix(-12, 0.35, inOut(seg(t, SOBE, 1.4)));
    tm.forEach((b, i) => { const m = MORRE[i], x = mix(-4 + i * 1.6, -1.6 + i * 1.6, ss(t, 0, SOBE)); const y = t > m ? -(t - m) * 3 : 0;
      pose(b, { x, y, z: i % 2 ? -0.8 : 0.9, rumo: Math.PI / 2, t, ...(t < SOBE ? corre(t, 12) : { bE: 2.5, bD: 2.5 }), rosto: t > SOBE ? 'espanto' : 'festa' }); b.g.visible = t < m + 0.6; });
    pose(rw, { x: -1, y: 0.6, z: 0.6, rumo: t < SOBE ? Math.PI / 2 : 0.2, t, ...(t < SOBE ? corre(t, 12) : { bE: 2.4, bD: 2.4 }), rosto: t > SOBE ? 'espanto' : 'feliz' });
    camPadrao(t, { az: 10, el: mix(12, 22, ss(t, 5, 7)), dist: mix(11, 7.5, ss(t, 5, 7.5)), alvo: [mix(0.5, -1, ss(t, 5, 7.5)), 1.4, 0], fov: 50 });
  };
  sobreCena = (ctx, t) => {
    piso(ctx, 100); seta(ctx, W - 160 * S, H - 140 * S, 0.8, pulso(t, SOBE - 0.3));
    if (t > SOBE && t < SOBE + 1.6) faixa(ctx, 'LAVA +99', outBack(seg(t, SOBE, 0.35), 2), { y: 280, cor: '#FF5A4E', tam: 150 });
    MORRE.forEach((m, i) => oofTxt(ctx, [-1.6 + i * 1.6, 1.8, 0], t, m, 110));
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
