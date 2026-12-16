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
const S = Math.min(W, H) / 1080;
const CENA = qs.get('cena') || 'torre';
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

const DURS = { pula: 7, pilar: 6, jangada: 8.5,  obby: 7, cai: 7, barra: 8.5, vidro: 8, sobe: 7, guardiao: 8, escada: 7, final: 8.5 };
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

// ================================================================ o obby que fica mais difícil a cada morte
// Mundo único: ilha de partida em x=0, 10 pulos ao longo de +x subindo, plataforma do botão em x=48 (y=9.5).
// Escada de OOF blocks (onde o Oops morreu) ao lado, em z=-2.4: bloco k em P(k), do chão até a plataforma do botão.
ELENCO.mom = { pele: '#E8B88F', camisa: '#2E4A7A', calca: '#1F2A44', cabelo: '#3B2618', tipo: 'rabo', oculos: true, nome: 'Mom' };
const LAVA_Y = -2.6;
const P = k => [4.6 + k * 0.434, LAVA_Y - 0.1 + k * 0.125, 2.2];        // topo do bloco k = P(k)[1] + 0.28
const BOT = [48, 9.5, -1.2];
const cinzaTex = canvasTex(256, 256, (g) => {
  g.fillStyle = '#A3A3B8'; g.fillRect(0, 0, 256, 256); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(0, 200, 256, 56);
  g.lineCap = 'round'; g.strokeStyle = DS.contorno; g.lineWidth = 12;
  [[84, 1], [172, -1]].forEach(([x, s]) => { g.fillStyle = DS.contorno; g.beginPath(); g.arc(x, 112, 16, 0, 6.3); g.fill(); g.beginPath(); g.moveTo(x - 30 * s, 70); g.lineTo(x + 18 * s, 84); g.stroke(); });
  g.beginPath(); g.moveTo(92, 176); g.quadraticCurveTo(128, 140, 164, 176); g.stroke();
  g.fillStyle = '#7FD3FF'; g.beginPath(); g.ellipse(196, 150, 9, 16, 0, 0, 6.3); g.fill();
  g.font = '44px "Luckiest Guy"'; g.textAlign = 'center'; g.fillStyle = '#fff'; g.lineWidth = 8; g.strokeText('OOPS', 128, 236); g.fillText('OOPS', 128, 236);
}, { repetir: false });
const cinzaLiso = fosco('#A3A3B8'), cinzaFr = fosco('#A3A3B8').clone(); cinzaFr.map = cinzaTex;
function oof(k, s = 0.56) { const m = new THREE.Mesh(new THREE.BoxGeometry(s, s, s), [cinzaLiso, cinzaLiso, cinzaLiso, cinzaLiso, cinzaFr, cinzaLiso]); const g = comContorno(m, 0.03); g.position.set(...P(k)); scene.add(g); return g; }
function escada(n, t, t0 = -99, esc = 1) { const bs = []; for (let k = 1; k <= n; k++) bs.push(oof(k)); return bs; }
const lavaTex = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#FF6A1A'; g.fillRect(0, 0, w, h); const r = mulberry32(3); for (let i = 0; i < 40; i++) { g.fillStyle = r() < 0.5 ? '#FFB02E' : '#E8401A'; g.beginPath(); g.arc(r() * w, r() * h, 6 + r() * 14, 0, 6.3); g.fill(); } });
lavaTex.repeat.set(40, 40);
const lavaMat = new THREE.MeshStandardMaterial({ map: lavaTex, emissiveMap: lavaTex, emissive: '#FFFFFF', emissiveIntensity: 0.35, roughness: 0.6, transparent: true });
const lava = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), lavaMat); lava.rotation.x = -Math.PI / 2; lava.position.y = LAVA_Y; scene.add(lava);
chao.position.y = LAVA_Y - 0.05; scene.add(chao);
function ilha(x, y, z, w, d, topo = '#62C24A') {
  const g = new THREE.Group(); g.position.set(x, y, z);
  g.add(caixa(w, 1, d, topo, 0, -0.5, 0, 0.06), caixa(w * 0.86, 1.6, d * 0.86, '#8A5A33', 0, -1.8, 0, 0.05), caixa(w * 0.55, 1.8, d * 0.55, '#6E4426', 0, -3.4, 0, 0.05));
  scene.add(g); return g;
}
function blocoRosto(w, h, d, pele, exprs = ['raiva', 'feliz', 'espanto']) {
  const tex = Object.fromEntries(exprs.map(e => [e, rostoTex(pele, e)]));
  const liso = fosco(pele), fr = fosco(pele).clone(); fr.map = tex[exprs[0]];
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), [liso, liso, liso, liso, fr, liso]);
  const g = comContorno(m, 0.06); g.rosto = e => { if (fr.map !== tex[e]) { fr.map = tex[e]; fr.needsUpdate = true; } }; return g;
}
const CORES = ['#FF5D5D', '#36C8FF', '#FFD21F', '#7CD957', '#FF8FC8', '#B58CE8'];
const PULOS = Array.from({ length: 10 }, (_, i) => [6 + i * 4, i * 0.9, 0]);
function curso({ pulos = true, botao = true, placa = true } = {}) {
  ilha(0, 0, 0, 9, 7);
  const ps = pulos ? PULOS.map(([x, y, z], i) => { const b = caixa(2, 0.6, 2, CORES[i % 6], x, y - 0.3, z, 0.05); scene.add(b); return b; }) : [];
  ilha(BOT[0], BOT[1], BOT[2], 7, 6, '#FFD21F');
  const btn = botao ? caixa(1.6, 0.5, 1.6, ouro, BOT[0], BOT[1] + 0.25, BOT[2], 0.04) : null; if (btn) scene.add(btn);
  let pl = null;
  if (placa) { const tx = canvasTex(512, 256, (g, w, h) => { g.fillStyle = '#FFF1C2'; g.fillRect(0, 0, w, h); g.strokeStyle = DS.contorno; g.lineWidth = 16; g.strokeRect(8, 8, w - 16, h - 16); g.font = '58px "Luckiest Guy"'; g.textAlign = 'center'; g.fillStyle = '#2B2340'; g.fillText('THIS OBBY GETS', w / 2, 92); g.fillStyle = '#E8403A'; g.fillText('HARDER', w / 2, 152); g.fillStyle = '#2B2340'; g.font = '44px "Luckiest Guy"'; g.fillText('EVERY TIME YOU DIE', w / 2, 210); }, { repetir: false });
    pl = new THREE.Group(); pl.add(caixa(0.25, 2.6, 0.25, '#8A5A33', 0, 1.3, 0, 0.03)); const fr = fosco('#FFF1C2').clone(); fr.map = tx; const m = new THREE.Mesh(new THREE.BoxGeometry(3.4, 1.7, 0.16), [fosco('#FFF1C2'), fosco('#FFF1C2'), fosco('#FFF1C2'), fosco('#FFF1C2'), fr, fosco('#FFF1C2')]); m.position.y = 3.0; pl.add(comContorno(m, 0.04));
    pl.position.set(-2.6, 0, -2.2); pl.rotation.y = 0.35; scene.add(pl); }
  // a alavanca do Glitch ao lado do botão
  const alav = new THREE.Group(); alav.add(caixa(0.9, 0.5, 0.9, '#3A4256', 0, 0.25, 0, 0.03)); const haste = new THREE.Group(); haste.add(caixa(0.16, 1.4, 0.16, '#C9C9D9', 0, 0.7, 0, 0.02), caixa(0.4, 0.4, 0.4, '#E8403A', 0, 1.45, 0, 0.03)); haste.position.y = 0.5; alav.add(haste); alav.position.set(BOT[0] + 2.2, BOT[1], BOT[2] + 1.2); scene.add(alav);
  return { ps, btn, pl, haste };
}
// interface: o contador de mortes do canto
function mortes(ctx, n) { painel(ctx, 'DEATHS', String(n)); }
function oofTxt(ctx, p, t, t0, tam = 90) { const k = seg(t, t0, 0.9); if (k <= 0 || k >= 1) return; const q = naTela(camera, W, H, p); txt(ctx, 'OOF!', q.x, q.y - k * 90 * S, { tam: tam * (0.7 + 0.5 * outBack(Math.min(k * 4, 1))), lw: 14, cor: '#FFFFFF', alfa: 1 - ss(k, 0.7, 1) }); }
const cai = (t, t0, d = 0.8) => { const k = seg(t, t0, d); return -k * k * 6; };

if (CENA === 'obby') {
  // apresenta o obby: turma na partida, a câmera voa pelos pulos até o botão dourado e o Glitch na alavanca
  const C = curso(); lavaMat.opacity = 0; lava.visible = false;
  const tm = ['rewind', 'mia', 'oops', 'inverted'].map((q, i) => ({ b: boneco(q), x: -1.6 + i * 1.3, z: 1.4 + (i % 2) * 0.5 }));
  const gl = boneco('glitch'); const frango = caixa(0.3, 0.5, 0.25, '#FFD21F', 0, 0, 0, 0.02); scene.add(frango);
  estadoCena = t => {
    tm.forEach(({ b, x, z }, i) => pose(b, { x, z, rumo: 0.2 - i * 0.1, t, ...(i === 2 ? festa(t, 0.3) : { bE: 0.2 + respira(t), bD: 0.2, rosto: i === 3 ? 'foco' : 'feliz' }) }));
    frango.position.set(tm[2].b.g.position.x + 0.7, 1.2 + tm[2].b.g.position.y, tm[2].z + 0.3);
    pose(gl, { x: BOT[0] + 3.2, y: BOT[1], z: BOT[2] + 1.6, rumo: -0.5, t, bE: 2.2, bD: 0.4, rosto: 'festa' });
    C.haste.rotation.z = Math.sin(t * 2) * 0.2; C.btn.rotation.y = t * 0.8;
    const v = inOut(seg(t, 1.4, 5.0));
    camPadrao(t, { az: mix(10, 30, v), el: mix(8, 20, v), dist: mix(11, 16, v), alvo: [mix(0, 46, v), mix(2, 10.5, v), 0], fov: 46 });
  };
  sobreCena = (ctx, t) => {
    mortes(ctx, 0);
    const q = naTela(camera, W, H, [BOT[0], BOT[1] + 2.6, BOT[2]]); if (t > 4.5) txt(ctx, 'WIN', q.x, q.y, { tam: 70, lw: 12, cor: '#FFD21F' });
    faixa(ctx, '10 EASY JUMPS', outBack(seg(t, 0.4, 0.4), 1.8), { y: 900, cor: '#7CFF6B', borda: '#0F4A1A', tam: 100 });
  };
}

if (CENA === 'cai') {
  // o Oops dá um passo com o cadarço solto e cai do primeiro pulo; nasce o 1º OOF block; a grama vira lava
  const C = curso({ placa: true }); const b1 = oof(1); const tm = ['rewind', 'mia', 'inverted'].map((q, i) => ({ b: boneco(q), x: -2.4 + i * 1.3, z: 0.6 }));
  const op = boneco('oops'); const frango = caixa(0.3, 0.5, 0.25, '#FFD21F', 0, 0, 0, 0.02); scene.add(frango);
  const T = { passo: 1.0, borda: 1.9, oof: 2.7, bloco: 3.0, lava: 4.4 };
  estadoCena = t => {
    const lv = ss(t, T.lava, T.lava + 1.4); lava.visible = lv > 0; lavaMat.opacity = lv; chao.visible = lv < 1;
    tm.forEach(({ b, x, z }, i) => pose(b, { x, z, rumo: 0.5, t, bE: t > T.oof ? 2.2 : 0.2, bD: t > T.oof ? 2.2 : 0.2, rosto: t > T.oof ? 'espanto' : 'feliz' }));
    const x = mix(1.4, 4.3, ss(t, T.passo, T.borda)), cair = t > T.borda;
    pose(op, { x: cair ? mix(4.3, P(1)[0], seg(t, T.borda, 0.8)) : x, y: cair ? Math.max(cai(t, T.borda, 0.8) * 1.2, P(1)[1]) : 0, z: cair ? mix(0.6, P(1)[2], seg(t, T.borda, 0.8)) : 0.6, rumo: Math.PI / 2, t, ...(t < T.borda ? corre(t, 8) : { bE: 2.6, bD: 2.6, rosto: 'espanto', inclina: 0.6 }) });
    op.g.visible = t < T.oof + 0.1; frango.visible = t < T.oof;
    frango.position.set(op.g.position.x + 0.3, op.g.position.y + 1.2, op.g.position.z + 0.6);
    b1.visible = t > T.bloco; b1.scale.setScalar(Math.max(pop(t, T.bloco), 0.001));
    const qd = ss(t, 1.9, 2.8), lv2 = ss(t, 4.2, 6.2); camPadrao(t, { az: mix(18, 26, qd), el: mix(14, 34, qd) - 8 * lv2, dist: mix(10, 11, qd) + 5 * lv2, alvo: [mix(2.6, 5.2, qd), mix(0.4, -1.6, qd) + 1.2 * lv2, mix(-0.6, 1.8, qd)], fov: 44 });
  };
  sobreCena = (ctx, t) => {
    mortes(ctx, t > T.oof ? 1 : 0); oofTxt(ctx, P(1), t, T.oof);
    if (t > T.bloco + 0.3 && t < T.lava) { const q = naTela(camera, W, H, [P(1)[0], P(1)[1] + 0.9, P(1)[2]]); txt(ctx, '?', q.x, q.y, { tam: 70, lw: 12, cor: '#FFD21F' }); }
    faixa(ctx, 'THE FLOOR IS LAVA', outBack(seg(t, T.lava + 1.0, 0.4), 1.8), { y: 900, cor: '#FF8A1F', borda: '#5B1A0A', tam: 100 });
  };
}

if (CENA === 'barra') {
  // a barra que gira: a Mia passa, o Rewind leva BONK e voa, o Oops abraça a barra, roda e cai na lava
  lava.visible = true; chao.visible = false; escada(6);
  const base = new THREE.Mesh(new THREE.CylinderGeometry(7, 7, 1, 48), fosco('#7CD957')); base.position.y = -0.5; scene.add(comContorno(base, 0.06));
  scene.add(caixa(1.2, 1.4, 1.2, '#3A4256', 0, 0.7, 0, 0.04));
  const barra = new THREE.Group(); barra.add(caixa(13, 0.6, 0.6, '#E8403A', 0, 0, 0, 0.05)); for (let i = -6; i <= 6; i += 2) barra.add(caixa(0.62, 0.62, 0.62, '#FFFFFF', i, 0, 0, 0.02)); barra.position.y = 1.0; scene.add(barra);
  const mi = boneco('mia'), rw = boneco('rewind'), op = boneco('oops');
  const T = { bonk: 3.3, abraca: 4.3, solta: 6.7, oof: 7.3 };
  estadoCena = t => {
    const ang = t * 1.6; barra.rotation.y = ang;
    pose(mi, { x: mix(-8, 8.5, ss(t, 0.5, 2.0)), z: 3, rumo: Math.PI / 2, t, ...(t < 2 ? corre(t, 14) : festa(t, 2)) });
    const voa = seg(t, T.bonk, 1.6);
    pose(rw, { x: t < T.bonk ? mix(-8, -3.6, ss(t, 2.2, T.bonk)) : -3.6 - voa * 14, y: t < T.bonk ? 0 : 7 * Math.sin(Math.PI * voa) , z: t < T.bonk ? 2 : 2 + voa * 6, rumo: Math.PI / 2, t, ...(t < T.bonk ? corre(t, 12) : { bE: 2.6, bD: 2.6, pE: 1, pD: -1, rosto: 'espanto' }) });
    if (t > T.bonk) rw.g.rotation.z = (t - T.bonk) * 9;
    const preso = t > T.abraca && t < T.solta, a = ang + 0.0;
    if (t < T.abraca) pose(op, { x: mix(-9, -4.6, ss(t, 3.2, T.abraca)) * 1, z: -1.2, rumo: Math.PI / 2, t, ...corre(t, 9), rosto: 'feliz' });
    else if (preso) { const r = 4.6; pose(op, { x: Math.cos(-a) * r * Math.cos(0) , y: 0.2, z: Math.sin(-a) * r, rumo: a + Math.PI, t, bE: 2.4, bD: 2.4, rosto: 'festa' }); op.g.position.set(Math.cos(a) * r, 0.3, -Math.sin(a) * r); op.g.rotation.y = a; }
    else { const k = seg(t, T.solta, 0.8), p0 = [Math.cos(ang) * 4.6, 0.3, -Math.sin(ang) * 4.6]; pose(op, { x: p0[0] + k * 6, y: p0[1] + 3 * Math.sin(Math.PI * Math.min(k * 1.4, 1)) + cai(t, T.solta + 0.5, 0.6), z: p0[2] + k * 6, rumo: t * 10, t, bE: 2.6, bD: 2.6, rosto: 'espanto' }); }
    camPadrao(t, { az: mix(8, 24, inOut(t / DUR)), el: 24, dist: 19, alvo: [0, 0.6, 1], fov: 46 });
  };
  sobreCena = (ctx, t) => {
    mortes(ctx, t > T.oof ? 10 : 5);
    if (t > T.bonk && t < T.bonk + 0.8) { const q = naTela(camera, W, H, [-3.6, 3.2, 2]); txt(ctx, 'BONK!', q.x, q.y, { tam: 96, lw: 14, cor: '#FFD21F' }); }
    if (t > 2.0 && t < 3.0) { const q = naTela(camera, W, H, [8.5, 3.4, 3]); txt(ctx, 'SAFE!', q.x, q.y, { tam: 64, lw: 10, cor: '#7CFF6B' }); }
    oofTxt(ctx, [op.g.position.x, 2.4, op.g.position.z], t, T.oof - 0.4);
  };
}

if (CENA === 'vidro') {
  // fileira de blocos de vidro: o Rewind pula, eles quebram atrás; o LAG congela tudo e ele já está na lava
  lava.visible = true; chao.visible = false; ilha(-3, 0, 0, 5, 5); escada(14);
  const vid = new THREE.MeshStandardMaterial({ color: '#9FE8FF', roughness: 0.15, metalness: 0.1, transparent: true, opacity: 0.6 });
  const BL = Array.from({ length: 6 }, (_, i) => { const b = caixa(1.8, 0.4, 1.8, vid, 1.6 + i * 3, -0.2, 0, 0.04); scene.add(b); return b; });
  const rw = boneco('rewind'); const T = { lag: 4.3, volta: 6.3 };
  const tr = t => t < T.lag ? t : t < T.volta ? T.lag : t - (T.volta - T.lag);   // o tempo "do jogo" para durante o lag
  estadoCena = t => {
    const g = tr(t), i = Math.min(5, Math.floor(Math.max(0, g - 0.4) / 0.7)), k = ss(g, 0.4 + i * 0.7, 0.4 + i * 0.7 + 0.45);
    BL.forEach((b, j) => { const q = seg(g, 0.4 + (j + 1) * 0.7 + 0.25, 0.2); b.visible = q < 1; b.scale.setScalar(Math.max(1 - q, 0.001)); });
    const A = i === 0 ? [-1.5, 0, 0] : [1.6 + (i - 1) * 3, 0, 0], B = [1.6 + i * 3, 0, 0];
    let p = arco(A, B, k, 1.8);
    if (t > T.volta) p = [B[0] + 0.5, cai(t, T.volta, 0.7) * 0.6, 0];
    pose(rw, { x: p[0], y: Math.max(p[1], LAVA_Y), z: p[2], rumo: Math.PI / 2, t: g, ...(t > T.volta ? { bE: 2.6, bD: 2.6, rosto: 'espanto' } : k > 0 && k < 1 ? { bE: 2.2, bD: 2.2, pE: 0.6, pD: -0.4, rosto: 'foco' } : { rosto: 'feliz' }) });
    camPadrao(t, { az: 22, el: 16, dist: 13, alvo: [rw.g.position.x - 1, 0.4, 0], fov: 44 });
    window.__cinza = t > T.lag && t < T.volta ? 1 : 0;
  };
  sobreCena = (ctx, t) => {
    if (window.__cinza) { ctx.fillStyle = 'rgba(40,40,60,.35)'; ctx.fillRect(0, 0, W, H); faixa(ctx, 'LAG...', 1, { y: 520, cor: '#FFFFFF', borda: '#1E2A5A', tam: 150 }); painel(ctx, 'PING', '9,000'); }
    else mortes(ctx, t > T.volta + 0.6 ? 11 : 10);
    oofTxt(ctx, [rw.g.position.x, 1, 0], t, T.volta + 0.5);
  };
}

if (CENA === 'sobe') {
  // torre de plataformas e a lava subindo; o Inverted sobe devagar (slow coil) e a lava pega o sapato dele
  lava.visible = true; chao.visible = false; escada(30);
  const PL = Array.from({ length: 9 }, (_, i) => [(i % 2 ? 2.2 : -2.2), i * 1.6, (i % 3) - 1]);
  PL.forEach(([x, y, z], i) => scene.add(caixa(2.4, 0.5, 2.2, CORES[i % 6], x, y + LAVA_Y + 1.4, z, 0.05)));
  const iv = boneco('inverted'), rw = boneco('rewind');
  const T = { pega: 5.4 };
  estadoCena = t => {
    lava.position.y = LAVA_Y + mix(0, 7.4, ss(t, 0, 6.4));
    const s = cl(t * 0.62, 0, 4), i = Math.floor(s), k = s - i; const A = PL[Math.min(i, 8)], B = PL[Math.min(i + 1, 8)];
    const p = arco([A[0], A[1] + LAVA_Y + 1.65, A[2]], [B[0], B[1] + LAVA_Y + 1.65, B[2]], ss(k, 0.3, 1), 0.8);
    pose(iv, { x: p[0], y: Math.max(p[1], lava.position.y - 1.2), z: p[2], rumo: B[0] > A[0] ? Math.PI / 2 : -Math.PI / 2, t, ...corre(t, 3), rosto: t > T.pega ? 'espanto' : 'raiva' });
    pose(rw, { x: -2.2, y: Math.max(LAVA_Y + 1.65, lava.position.y - 1.4), z: -1, rumo: 0.4, t, bE: 2.3, bD: 2.3, rosto: 'espanto' }); rw.g.visible = t < 3.6;
    camPadrao(t, { az: 12, el: 10, dist: 15, alvo: [0, mix(LAVA_Y + 3, LAVA_Y + 7, ss(t, 0, 6)), 0], fov: 46 });
  };
  sobreCena = (ctx, t) => {
    mortes(ctx, t > T.pega + 0.3 ? 26 : 25);
    const q = naTela(camera, W, H, [iv.g.position.x, iv.g.position.y + 3.4, iv.g.position.z]); if (t < T.pega) txt(ctx, 'SLOW COIL  🐌', q.x, q.y - 40 * S, { tam: 44, lw: 9, cor: '#B58CE8' });
    oofTxt(ctx, [iv.g.position.x, iv.g.position.y + 2.4, iv.g.position.z], t, T.pega + 0.2);
    faixa(ctx, 'THE LAVA RISES', outBack(seg(t, 0.3, 0.4), 1.8), { y: 900, cor: '#FF8A1F', borda: '#5B1A0A', tam: 100 });
  };
}

if (CENA === 'guardiao') {
  // o Guardião sobe da lava, ruge e dá um soco no obby: os pulos voam como pipoca
  lava.visible = true; chao.visible = false; const C = curso({ placa: false }); escada(75);
  const gd = blocoRosto(9, 8, 6, '#8E9DAD', ['raiva', 'espanto']); scene.add(gd);
  const bE = caixa(2.6, 6, 2.6, '#6B7A8A', 0, 0, 0, 0.06), bD = caixa(2.6, 6, 2.6, '#6B7A8A', 0, 0, 0, 0.06); scene.add(bE, bD);
  const olhos = [new THREE.PointLight('#FF2A2A', 0, 12), new THREE.PointLight('#FF2A2A', 0, 12)]; olhos.forEach(o => scene.add(o));
  const tm = ['rewind', 'mia', 'oops'].map((q, i) => ({ b: boneco(q), x: -1.6 + i * 1.4 }));
  const T = { sobe: 0.4, ruge: 3.0, soco: 5.0 };
  const voo = PULOS.map((p, i) => { const r = mulberry32(i + 3); return [r() * 2 - 1, 0.6 + r(), r() * 2 - 1]; });
  estadoCena = t => {
    const s = outCubic(seg(t, T.sobe, 2.4)), X = 24, Z = -10;
    gd.position.set(X, mix(LAVA_Y - 6, 9 + LAVA_Y + 4, s) + baque(t, T.ruge, 0.4, 6, 5), Z); gd.rosto(t > T.ruge ? 'raiva' : 'espanto'); gd.rotation.x = 0.05;
    const soco = ss(t, T.soco - 0.4, T.soco);
    bE.position.set(X - 6, gd.position.y - 2, Z + 1); bE.rotation.z = 0.3;
    bD.position.set(mix(X + 6, X - 4, soco), gd.position.y - 1 + mix(0, -4, soco), mix(Z + 1, -2, soco)); bD.rotation.x = soco * -1.2;
    C.ps.forEach((b, i) => { const k = seg(t, T.soco + i * 0.04, 1.8), v = voo[i]; b.position.set(PULOS[i][0] + v[0] * k * 18, PULOS[i][1] - 0.3 + k * 16 * v[1] - k * k * 10, v[2] * k * 14); b.rotation.set(k * 6 * v[0], k * 5, k * 4 * v[2]); });
    tm.forEach(({ b, x }, i) => pose(b, { x, z: 1.5, rumo: 0.6, t, bE: 2.3 + Math.sin(t * 12 + i) * 0.2, bD: 2.3, rosto: 'espanto' }));
    camPadrao(t, { az: mix(-8, 4, inOut(t / DUR)), el: mix(10, 16, s), dist: 34, alvo: [16, mix(2, 6, s), -3], fov: 50 });
  };
  sobreCena = (ctx, t) => {
    mortes(ctx, 75);
    const q = naTela(camera, W, H, [gd.position.x, gd.position.y + 5.4, -10]); if (t > T.sobe + 1.6) txt(ctx, 'OBBY GUARDIAN', q.x, q.y, { tam: 60, lw: 12, cor: '#FF6B6B' });
    if (t > T.ruge && t < T.ruge + 1.2) faixa(ctx, 'ROOOAR!', outBack(seg(t, T.ruge, 0.3), 1.8), { y: 900, cor: '#FFFFFF', borda: '#5B1A0A', tam: 130 });
    if (t > T.soco) faixa(ctx, 'POP! POP! POP!', outBack(seg(t, T.soco + 0.2, 0.3), 1.8), { y: 900, cor: '#FFD21F', tam: 110 });
  };
}

if (CENA === 'escada') {
  // a revelação: a câmera sai do Rewind e mostra os 99 OOF blocks subindo sobre a lava até o botão, com um buraco no fim
  lava.visible = true; chao.visible = false; const C = curso({ pulos: false, placa: false }); const bs = escada(99);
  const rw = boneco('rewind'), op = boneco('oops');
    estadoCena = t => {
    pose(rw, { x: 1.6, z: -1.2, rumo: Math.PI * 0.8, t, rosto: t > 2 ? 'espanto' : 'foco', bE: t > 4 ? 2.3 : 0.2, bD: t > 4 ? 2.3 : 0.2 });
    pose(op, { x: -0.6, y: -0.5, z: 0.4, rumo: 0.4, t, pE: -1.4, pD: -1.4, rosto: t > 5 ? 'espanto' : 'foco' });
    bs.forEach((b, k) => { const on = seg(t, 1.6 + k * 0.03, 0.2); b.scale.setScalar(1 + 0.35 * on * (1 - seg(t, 1.8 + k * 0.03, 0.3))); });
    const v = inOut(seg(t, 0.8, 4.6));
    camPadrao(t, { az: mix(150, 205, v), el: mix(6, 18, v), dist: mix(6, 34, v), alvo: [mix(1.6, 28, v), mix(2.2, 3.5, v), mix(-1.2, -2, v)], fov: 46 });
  };
  sobreCena = (ctx, t) => {
    mortes(ctx, 99);
    if (t > 4.4) { const q = naTela(camera, W, H, [P(100)[0], P(100)[1] + 1.5, P(100)[2]]); txt(ctx, '?', q.x, q.y, { tam: 90, lw: 14, cor: '#FF6B6B' }); }
    faixa(ctx, '99 OOF BLOCKS', outBack(seg(t, 4.8, 0.4), 1.8), { y: 900, cor: '#E8E8F4', borda: '#2B2340', tam: 110 });
  };
}

if (CENA === 'final') {
  // o Oops sobe a escada e pula no buraco (morte 100), nasce o último bloco; o Rewind sobe correndo e bate no botão
  lava.visible = true; chao.visible = false; const C = curso({ pulos: false, placa: false }); const bs = escada(100);
  const op = boneco('oops'), rw = boneco('rewind');
  const T = { pula: 3.0, oof: 3.5, bloco: 3.7, botao: 7.0 };
  const naEscada = (k, dy = 0.28) => { const q = P(Math.max(1, Math.min(100, k))); return [q[0], q[1] + dy, q[2]]; };
  estadoCena = t => {
    bs[99].visible = t > T.bloco; bs[99].scale.setScalar(Math.max(pop(t, T.bloco), 0.001));
    const ko = mix(70, 99, ss(t, 0, T.pula)); let p = naEscada(ko);
    if (t > T.pula) { const k = seg(t, T.pula, 0.5); p = arco(naEscada(99), naEscada(100, -0.2), k, 1.2); }
    pose(op, { x: p[0], y: p[1], z: p[2], rumo: Math.PI / 2, t, ...(t < T.pula ? corre(t, 13) : { bE: 2.6, bD: 2.6, rosto: 'festa' }) }); op.g.visible = t < T.oof;
    const kr = mix(60, 100, ss(t, T.bloco - 0.2, T.botao - 0.5)); let q = naEscada(kr);
    if (t > T.botao - 0.5) { const k = seg(t, T.botao - 0.5, 0.5); q = arco(naEscada(100), [BOT[0], BOT[1] + 0.5, BOT[2]], k, 1.6); }
    const fe = t > T.botao + 0.2 ? festa(t, T.botao) : null; pose(rw, { ...(fe || {}), x: q[0], y: q[1] + (fe ? fe.y : 0), z: q[2], rumo: Math.PI / 2, t, ...(t < T.botao - 0.5 ? corre(t, 15) : !fe ? { bE: 0.2, bD: 2.8, rosto: 'foco' } : {}) });
    if (C.btn) C.btn.position.y = BOT[1] + 0.25 - (t > T.botao ? 0.2 : 0);
    const alvo = t < T.oof + 0.3 ? op.g.position : rw.g.position;
    camPadrao(t, { az: 22, el: 14, dist: 15, alvo: [alvo.x, alvo.y + 1.4, -1.5], fov: 46 });
    window.__flash = t >= T.botao ? Math.exp(-(t - T.botao) * 4) : 0;
  };
  sobreCena = (ctx, t) => {
    const f = window.__flash || 0; if (f > 0.01) { ctx.fillStyle = `rgba(255,250,220,${0.7 * f})`; ctx.fillRect(0, 0, W, H); }
    mortes(ctx, t > T.oof ? 100 : 99); oofTxt(ctx, naEscada(100, 1.6), t, T.oof - 0.1, 110);
    if (t > T.botao) { const q = naTela(camera, W, H, [BOT[0], BOT[1] + 2, BOT[2]]); brilhos(ctx, q.x, q.y, t, T.botao, 22, 420, 4); brilhos(ctx, q.x - 300 * S, q.y - 100 * S, t, T.botao + 0.3, 14, 260, 9); }
    faixa(ctx, 'YOU WIN!', outBack(seg(t, T.botao + 0.1, 0.4), 1.8), { y: 300, cor: '#FFD21F', tam: 160 });
  };
}


// ================================================================ Short "Every time I JUMP… the LAVA rises" (vertical)
// Usa o mundo do obby (lava, ilha, caixa, boneco) de cenas.js. Cada pulo sobe a lava; a jangada boia na lava.
const jumps = (ctx, n) => painel(ctx, 'JUMPS', String(n));
function jangada() {
  const g = new THREE.Group();
  for (let i = 0; i < 5; i++) g.add(caixa(0.62, 0.32, 3.4, i % 2 ? '#B57A43' : '#C98B4F', -1.3 + i * 0.65, 0, 0, 0.04));
  g.add(caixa(3.4, 0.2, 0.4, '#8A5A33', 0, 0.22, 1.1, 0.03), caixa(3.4, 0.2, 0.4, '#8A5A33', 0, 0.22, -1.1, 0.03));
  scene.add(g); return g;
}
function trampolim() {
  const g = new THREE.Group();
  [[-0.7, -0.7], [0.7, -0.7], [-0.7, 0.7], [0.7, 0.7]].forEach(([x, z]) => g.add(caixa(0.14, 0.5, 0.14, '#3A4256', x, 0.25, z, 0.02)));
  const lona = caixa(1.8, 0.12, 1.8, '#36C8FF', 0, 0.56, 0, 0.03); g.add(lona); g.lona = lona; scene.add(g); return g;
}
// pulo de trampolim: altura e "amassa" da lona; período p
const quica = (t, p = 0.62) => { const k = ((t % p) + p) % p / p; return { y: 2.2 * 4 * k * (1 - k), base: k < 0.08 || k > 0.92 }; };

if (CENA === 'pula') {
  // ilha pequena; o Oops quica no trampolim e a cada quique a lava sobe um degrau; a jangada boia; o Rewind parado de braços cruzados
  lava.visible = true; chao.visible = false; lava.position.y = LAVA_Y;
  ilha(0, 0, 0, 7, 6); const tr = trampolim(); tr.position.set(1.3, 0, 0.6);
  const op = boneco('oops'), rw = boneco('rewind'); const jg = jangada();
  const N = t => Math.floor(Math.max(0, t - 0.6) / 0.62) + 1;         // nº de pulos
  estadoCena = t => {
    const n = Math.min(N(t), 20); const q = quica(t - 0.6);
    lava.position.y = LAVA_Y + (t > 0.6 ? n : 0) * 0.24;
    tr.lona.position.y = 0.56 - (q.base && t > 0.6 ? 0.12 : 0);
    pose(op, { x: 1.3, y: t > 0.6 ? 0.62 + q.y : 0.62, z: 0.6, rumo: 0.3, t, ...(t > 0.6 ? festa(t, 0.6) : {}), y: t > 0.6 ? 0.62 + q.y : 0.62, rosto: 'festa' });
    pose(rw, { x: -1.6, z: 0.9, rumo: 0.5, t, bE: 1.2, bD: 1.2, rosto: t > 4 ? 'espanto' : 'foco' });
    jg.position.set(-3.4, lava.position.y + 0.12, 2.4); jg.rotation.z = Math.sin(t * 1.7) * 0.05; jg.rotation.x = Math.sin(t * 1.3) * 0.04;
    camPadrao(t, { az: 12, el: 9, dist: mix(14, 12, ss(t, 0, 7)), alvo: [-0.6, -0.4, 0.6], fov: 60 });
  };
  sobreCena = (ctx, t) => {
    jumps(ctx, Math.min(N(t), 20) * (t > 0.6 ? 1 : 0));
    const q = naTela(camera, W, H, [op.g.position.x, op.g.position.y + 2.6, 0.6]); if (t > 0.7 && quica(t - 0.6).y > 1.6) txt(ctx, 'BOING!', q.x, q.y, { tam: 70, lw: 12, cor: '#36C8FF' });
    const r = naTela(camera, W, H, [-3.4, lava.position.y + 0.9, 2.4]); if (t > 2.5) txt(ctx, 'RAFT', r.x, r.y, { tam: 54, lw: 10, cor: '#FFD21F' });
    faixa(ctx, 'THE LAVA RISES', outBack(seg(t, 0.3, 0.4), 1.8), { y: 1500, cor: '#FF8A1F', borda: '#5B1A0A', tam: 110 });
  };
}

if (CENA === 'pilar') {
  // Inverted parado num pilar alto; o Glitch, no pilar ao lado, faz cócegas; ele ri, dá um pulinho e cai na lava (OOF)
  lava.visible = true; chao.visible = false; lava.position.y = 2.2;
  scene.add(caixa(1.4, 6, 1.4, '#B58CE8', 0, 0, 0, 0.05), caixa(1.4, 6, 1.4, '#7CD957', 1.9, -0.2, -0.4, 0.05));
  const iv = boneco('inverted'), gl = boneco('glitch');
  const T = { coce: 1.6, pula: 3.4, cai: 3.9 };
  estadoCena = t => {
    let y = 3, x = 0, z = 0;
    if (t > T.pula) { const k = seg(t, T.pula, 0.5); const p = arco([0, 3, 0], [-0.9, 2.6, 0.4], k, 0.9); x = p[0]; y = p[1] + cai(t, T.pula + 0.5, 0.6); z = p[2]; }
    const rindo = t > T.coce && t < T.pula; const tremor = rindo ? Math.sin(t * 40) * 0.04 : 0;
    pose(iv, { x: x + tremor, y, z, rumo: 0.2, t, bE: rindo ? 0.6 + Math.sin(t * 20) * 0.3 : t > T.pula ? 2.6 : 1.2, bD: rindo ? 0.6 : t > T.pula ? 2.6 : 1.2, rosto: t > T.pula ? 'espanto' : rindo ? 'festa' : 'foco' });
    iv.g.visible = y > 1.6;
    pose(gl, { x: 1.9, y: 2.8, z: -0.4, rumo: -1.2, t, bE: t > T.coce - 0.3 && t < T.pula ? 1.5 + Math.sin(t * 30) * 0.4 : 0.3, bD: 0.3, rosto: 'festa' });
    camPadrao(t, { az: 14, el: 12, dist: 9, alvo: [0.6, 3.4, 0], fov: 60 });
  };
  sobreCena = (ctx, t) => {
    jumps(ctx, t > T.pula ? 41 : 40);
    const q = naTela(camera, W, H, [0, 5.6, 0]); if (t > T.coce && t < T.pula) txt(ctx, 'HEHEHE!', q.x, q.y, { tam: 64, lw: 12, cor: '#FF8FC8' });
    const g = naTela(camera, W, H, [1.9, 5.4, -0.4]); if (t > T.coce - 0.3 && t < T.pula) txt(ctx, 'TICKLE TICKLE', g.x + 60 * S, g.y - 40 * S, { tam: 48, lw: 10, cor: '#7CFF6B' });
    oofTxt(ctx, [-0.9, 3.4, 0.4], t, T.cai, 120);
  };
}

if (CENA === 'jangada') {
  // a turma na jangada; o Oops quica no trampolim em cima dela; a lava sobe rápido e leva a jangada até a ilha do botão
  lava.visible = true; chao.visible = false;
  const TOPO = 9; ilha(3.4, TOPO, -0.6, 4.5, 4, '#FFD21F'); const btn = caixa(1.2, 0.4, 1.2, ouro, 3.4, TOPO + 0.2, -0.6, 0.04); scene.add(btn);
  [[-3, 1.5], [3.5, 4], [-2.6, 6.5]].forEach(([x, y], i) => scene.add(caixa(2, 0.5, 2, CORES[i + 1], x, y + LAVA_Y + 2, -2.5, 0.05)));
  const jg = jangada(); const tr = trampolim(); jg.add(tr); tr.scale.setScalar(0.7); tr.position.set(0.9, 0.16, 0.2);
  const tm = { rewind: boneco('rewind'), mia: boneco('mia'), oops: boneco('oops') };
  const T = { chega: 5.6, salta: 6.2, bate: 6.8 };
  const ly = t => LAVA_Y + mix(0, TOPO - LAVA_Y - 0.4, inOut(seg(t, 0.2, T.chega - 0.2)));
  estadoCena = t => {
    lava.position.y = ly(t); jg.position.set(0, lava.position.y + 0.14, 0); jg.rotation.z = Math.sin(t * 1.7) * 0.04;
    const yb = jg.position.y + 0.3, q = quica(t);
    tr.lona.position.y = 0.56 - (q.base ? 0.12 : 0);
    pose(tm.oops, { x: 0.9, y: yb + 0.4 + (t < T.chega + 0.4 ? q.y * 0.8 : 0), z: 0.2, rumo: 0.2, t, ...festa(t, 0), y: yb + 0.4 + (t < T.chega + 0.4 ? q.y * 0.8 : 0) });
    pose(tm.mia, { x: -0.2, y: yb, z: -0.7, rumo: 0.3, t, bE: 2.4, bD: 2.4, rosto: t > T.bate ? 'festa' : 'espanto' });
    let p = [-1.0, yb, 0.9];
    if (t > T.salta) { const k = seg(t, T.salta, 0.6); p = arco([-1.0, yb, 0.9], [3.4, TOPO + 0.4, -0.6], k, 1.6); }
    const fe = t > T.bate + 0.15 ? festa(t, T.bate) : null;
    pose(tm.rewind, { ...(fe || {}), x: p[0], y: p[1] + (fe ? fe.y : 0), z: p[2], rumo: t > T.salta ? Math.PI / 2 : 0.2, t, ...(fe ? {} : { bE: 0.3, bD: t > T.salta ? 2.8 : 1.4, rosto: 'foco' }) });
    btn.position.y = TOPO + 0.2 - (t > T.bate ? 0.15 : 0);
    camPadrao(t, { az: 16, el: 10, dist: 12, alvo: [mix(0, 1.6, ss(t, T.chega - 1, T.bate)), jg.position.y + 1.8, 0], fov: 60 });
    window.__flash = t >= T.bate ? Math.exp(-(t - T.bate) * 4) : 0;
  };
  sobreCena = (ctx, t) => {
    const f = window.__flash || 0; if (f > 0.01) { ctx.fillStyle = `rgba(255,250,220,${0.7 * f})`; ctx.fillRect(0, 0, W, H); }
    jumps(ctx, t > T.chega ? 99 : Math.round(mix(80, 99, seg(t, 0.2, T.chega - 0.2))));
    const q = naTela(camera, W, H, [3.4, TOPO + 1.6, -0.6]); if (t < T.bate) txt(ctx, 'WIN', q.x, q.y, { tam: 70, lw: 12, cor: '#FFD21F' });
    if (t > T.bate) brilhos(ctx, q.x, q.y, t, T.bate, 22, 420, 4);
    faixa(ctx, 'YOU WIN!', outBack(seg(t, T.bate + 0.1, 0.4), 1.8), { y: 420, cor: '#FFD21F', tam: 150 });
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
