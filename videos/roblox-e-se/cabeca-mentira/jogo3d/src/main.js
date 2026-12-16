// Cenas "dentro do jogo" (vertical 1080×1920): ?cena=balao|mapa|lua|cai. Short da cabeça que cresce; base copiada de ovo-raro.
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
const W = Number(qs.get('w') || 1080), H = Number(qs.get('h') || 1920), FPS = Number(qs.get('fps') || 30);
const RASCUNHO = qs.get('q') === 'rascunho', ALFA = qs.has('alfa');
const S = Math.min(W, H) / 1080;   // interface no tamanho certo em pé ou deitado
const CENA = qs.get('cena') || 'balao';
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

const DURS = { balao: 6, mapa: 7, lua: 4.5, cai: 5 };
const DUR = DURS[CENA];
const CEUS = { dia: ['#3E9BFF', '#9FD6FF', '#EAF7FF'], tempestade: ['#1E2238', '#353C5C', '#56607E'], alto: ['#2F7DF2', '#86C3FF', '#F4FAFF'] };
const ceuCor = CEUS.alto;

// ---------------------------------------------------------------- base
const renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
const scene = new THREE.Scene();
const alvoLuz = [0, 10, 0];
const LUZ = montarLuz(scene, renderer, { alvo: alvoLuz, meia: 30 });

scene.fog = new THREE.Fog(new THREE.Color(ceuCor[2]), 70, 260);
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
scene.add(chao);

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
  mom: { pele: '#F3CBA8', camisa: '#33508F', calca: '#24304A', cabelo: '#4A2C1E', tipo: 'rabo', oculos: true, nome: 'MOM' },
  noob: { pele: '#F5D547', camisa: '#2E7BD6', calca: '#4CB050', cabelo: '#F5D547', tipo: 'careca', nome: 'noob' },
  chefe: { pele: '#4A4560', camisa: '#2A2340', calca: '#1C1A26', cabelo: '#3A3550', tipo: 'coque', capa: '#8A1A1A', nome: '??? BOSS' },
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
function painel(ctx, rot, valor, { cor = '#1E2A5A', moeda = '#FFD21F' } = {}) {
  ctx.save(); const bx = W - 420 * S, by = 36 * S;
  ctx.fillStyle = cor; ctx.strokeStyle = '#fff'; ctx.lineWidth = 6 * S; ctx.beginPath(); ctx.roundRect(bx, by, 380 * S, 96 * S, 20 * S); ctx.fill(); ctx.stroke();
  ctx.fillStyle = moeda; ctx.strokeStyle = '#8A5A00'; ctx.lineWidth = 5 * S; ctx.beginPath(); ctx.arc(bx + 54 * S, by + 48 * S, 28 * S, 0, 6.3); ctx.fill(); ctx.stroke(); ctx.restore();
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


// ---------------------------------------------------------------- A CABEÇA QUE CRESCE (Short "every LIE makes your HEAD BIGGER")
// Cabeça = b.cab (origem no pescoço): cada mentira é um degrau de escala com estouro elástico.
const incha = (b, k) => b.cab.scale.setScalar(k);
const degrau = (t, t0, de, para, d = 0.45) => mix(de, para, outBack(seg(t, t0, d), 1.9));
const ovoTex = canvasTex(512, 256, (g, w, h) => {
  const d = g.createLinearGradient(0, 0, 0, h); d.addColorStop(0, '#FFF0A0'); d.addColorStop(0.5, '#FFD21F'); d.addColorStop(1, '#F09A00'); g.fillStyle = d; g.fillRect(0, 0, w, h);
  const r = mulberry32(12); g.strokeStyle = '#8A4B00'; g.lineWidth = 5;
  for (let i = 0; i < 18; i++) { g.fillStyle = i % 2 ? '#FF7AB8' : '#FFFFFF'; g.beginPath(); g.arc((i % 6) * 85 + 30 + r() * 26, 48 + Math.floor(i / 6) * 74 + r() * 22, 12 + r() * 10, 0, 6.3); g.fill(); g.stroke(); }
}, { repetir: false });
function ovo(R) { const g = new THREE.Group(), m = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 28), new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.3 })); g.add(comContorno(m, 0.05)); g.scale.set(R, R * 1.28, R); scene.add(g); return g; }
function carro(x, z) {
  const g = new THREE.Group(); g.position.set(x, 0, z);
  g.add(caixa(2.2, 0.9, 4.2, '#E8403A', 0, 0.85, 0, 0.05), caixa(1.9, 0.8, 2.1, '#BFEAFF', 0, 1.65, -0.2, 0.05), caixa(1.95, 0.16, 2.15, '#E8403A', 0, 2.1, -0.2, 0.03));
  [[-1, 1.3], [1, 1.3], [-1, -1.3], [1, -1.3]].forEach(([a, b]) => g.add(caixa(0.34, 0.8, 0.8, '#2B2340', a * 1.05, 0.4, b, 0.03)));
  [-0.7, 0.7].forEach(a => g.add(caixa(0.4, 0.3, 0.08, '#FFF3B0', a, 0.95, 2.12, 0.02)));
  scene.add(g); return g;
}
const tremida = (t, t0, d = 0.4, a = 0.15) => t > t0 && t < t0 + d ? Math.sin(t * 70) * a * (1 - (t - t0) / d) : 0;

if (CENA === 'balao' || CENA === 'cai') {
  for (let z = -60; z <= 20; z += 9) { const r = mulberry32(200 + z); arvore(-11 - r() * 7, z + r() * 5, 1 + r() * 0.8); arvore(11 + r() * 7, z + r() * 5, 1 + r() * 0.8); }
  const praca = new THREE.Mesh(new THREE.CircleGeometry(9, 40), fosco('#E9C98A')); praca.rotation.x = -Math.PI / 2; praca.position.y = 0.02; praca.receiveShadow = true; scene.add(praca);
  casa(-8, -16, '#FFE2EE', '#36C8FF', 1.2, 0.3); casa(8, -18, '#F4E3C3', '#E8604C', 1.2, -0.3);
}
if (CENA === 'balao') {
  // o Inverted se gaba: a cabeça fica do tamanho do carro, depois vira um balão e ele sai voando
  const inv = boneco('inverted'), kid = boneco('rewind'), oops = boneco('oops'); carro(3.0, -1.2);
  const P1 = 0.9, P2 = 3.0, VOO = 3.2;
  estadoCena = t => {
    const k = degrau(t, P2, degrau(t, P1, 1, 3.4), 5.6), v = Math.max(0, t - VOO), y = 2.9 * v * v;
    pose(inv, { x: -0.4 + Math.sin(v * 2) * 0.5, y, z: 0, rumo: 0, t, bE: v > 0 ? 1.6 + Math.sin(t * 22) * 0.8 : 2.4, bD: v > 0 ? 1.6 - Math.sin(t * 22) * 0.8 : 0.5, pE: v > 0 ? Math.sin(t * 20) * 0.9 : 0, pD: v > 0 ? -Math.sin(t * 20) * 0.9 : 0, rosto: t > P2 ? 'espanto' : t > P1 + 0.1 && t < P1 + 0.7 ? 'espanto' : 'festa' });
    incha(inv, k); inv.cab.rotation.z = v > 0 ? Math.sin(t * 2.4) * 0.1 : tremida(t, P1) + tremida(t, P2);
    pose(kid, { x: -2.7, z: 0.2, rumo: 0.7, t, rosto: t > P1 ? 'espanto' : 'foco', bE: t > P2 ? 2.4 : 0.2, bD: t > P2 ? 2.4 : 0.2 });
    pose(oops, { x: -2.4, z: -2.6, rumo: 0.5, t, rosto: t > P1 ? 'espanto' : 'feliz', bE: t > P2 ? 2.3 : 0.2, bD: 0.2 });
    inv.semNome = t > P1;
    const q = ss(t, P2, P2 + 0.5);
    camPadrao(t, { az: mix(-10, 14, seg(t, 0, DUR)), el: mix(mix(3, -2, q), -14, ss(v, 0, 1.6)), dist: mix(mix(9, 11, ss(t, P1, P1 + 0.4)), 16, q), alvo: [tremida(t, P2), mix(2.2, 3.6, q) + y * 0.62, 0], fov: 60 });
  };
  sobreCena = (ctx, t) => { faixa(ctx, 'LIE!', outBack(seg(t, P1, 0.25), 2) * (1 - ss(t, P1 + 1.1, P1 + 1.25)), { y: 230, cor: '#FF5A4E', borda: '#3A0A0A', tam: 190 }); faixa(ctx, 'LIE!', outBack(seg(t, P2, 0.25), 2) * (1 - ss(t, P2 + 0.7, P2 + 0.85)), { y: 230, cor: '#FF5A4E', borda: '#3A0A0A', tam: 190 }); };
}
if (CENA === 'mapa') {
  // o mapa é uma ilha no céu: a cabeça do Rewind passa a casa e depois tapa a ilha inteira
  chao.visible = false; scene.fog.near = 200; scene.fog.far = 520;
  scene.add(caixa(46, 4, 46, '#8A5A33', 0, -3.1, 0, 0.12), caixa(46, 1.2, 46, '#62C24A', 0, -0.6, 0, 0.12));
  casa(7.5, -3, '#F4E3C3', '#E8604C', 1.35, -0.25); casa(-13, -13, '#FFE2EE', '#36C8FF', 1.2, 0.4); casa(14, -15, '#E6F0FF', '#B46BFF', 1.2, -0.4);
  [[-17, 4], [-15, 13], [18, 6], [16, 15], [-5, -18], [5, -19], [-19, -6]].forEach(([x, z], i) => arvore(x, z, 1 + (i % 3) * 0.25));
  casa(-17, 18, '#FFF1C2', '#B46BFF', 1.1, 0.3); casa(17, 18, '#FFE2EE', '#36C8FF', 1.1, -0.3); [[-10, 20], [-5.5, 21], [6, 21], [10.5, 20]].forEach(([x, z]) => arvore(x, z, 1.1));   // na beirada: dão a escala quando a cabeça tapa a ilha
  const kid = boneco('rewind'), mom = boneco('mom'), mia = boneco('mia'), P1 = 1.0, P2 = 4.0;
  const eg = ovo(0.3); 
  estadoCena = t => {
    const k = degrau(t, P2, degrau(t, P1, 1.8, 9.5), 50, 0.8), q = outCubic(seg(t, P2, 0.9)), w = outCubic(seg(t, P1, 0.5));
    pose(kid, { x: 0, z: 0, rumo: 0, t, rosto: t > P2 ? 'espanto' : t > P1 ? 'espanto' : 'feliz', bE: t > P1 ? 2.2 + Math.sin(t * 12) * 0.2 : 0.2, bD: t > P1 ? 2.2 - Math.sin(t * 12) * 0.2 : 0.2 }); incha(kid, k); kid.cab.rotation.z = tremida(t, P1, 0.5, 0.08) + tremida(t, P2, 0.7, 0.05);
    pose(mom, { x: -3.4, z: 3.2, rumo: 0.9, t, rosto: t > P1 ? 'espanto' : 'raiva', bE: 1.1, bD: 0.2 }); pose(mia, { x: 3.2, z: 4.2, rumo: 2.6, t, rosto: 'espanto', bE: t > P1 ? 2.3 : 0.2, bD: t > P1 ? 2.3 : 0.2 });
    eg.position.set(3.2 - Math.sin(2.6) * 0.5, 1.45, 4.2 - Math.cos(2.6) * 0.5);     // o ovo, nas costas da Mia, à vista de quem olhar
    kid.semNome = mom.semNome = mia.semNome = t > P1;
    camPadrao(t, { az: mix(-12, 10, seg(t, 0, DUR)), el: mix(mix(5, 3, w), 19, q), dist: mix(mix(9.5, 20, w), 132, q), alvo: [tremida(t, P1) + tremida(t, P2, 0.6, 1.2), mix(mix(2.4, 5.0, w), 13, q), 0], fov: 60 });
  };
  sobreCena = (ctx, t) => { faixa(ctx, 'LIE!', outBack(seg(t, P1, 0.25), 2) * (1 - ss(t, P1 + 1.0, P1 + 1.15)), { y: 230, cor: '#FF5A4E', borda: '#3A0A0A', tam: 190 }); faixa(ctx, 'LIIIE!', outBack(seg(t, P2, 0.25), 2), { y: 230, cor: '#FF5A4E', borda: '#3A0A0A', tam: 210 }); };
}
if (CENA === 'lua') {
  // da Lua dá para ver: o noob com a bandeira olha o planeta e a cabeça do Rewind sai dele
  chao.visible = false; nuvens.length = 0; scene.children.filter(o => o.isSprite).forEach(o => { o.visible = false; }); scene.fog.near = 900; scene.fog.far = 1000;
  domo.material = new THREE.MeshBasicMaterial({ side: THREE.BackSide, fog: false, map: canvasTex(1024, 512, (g, w, h) => { const d = g.createLinearGradient(0, 0, 0, h); d.addColorStop(0, '#2A1F6B'); d.addColorStop(1, '#4B2E9A'); g.fillStyle = d; g.fillRect(0, 0, w, h); const r = mulberry32(3); for (let i = 0; i < 420; i++) { g.fillStyle = r() < 0.2 ? '#FFE98A' : '#fff'; const q = 1 + r() * 2.4; g.fillRect(r() * w, r() * h, q, q); } }, { repetir: false }) });
  const luaTex = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#D9D6E8'; g.fillRect(0, 0, w, h); const r = mulberry32(8); for (let i = 0; i < 26; i++) { g.fillStyle = i % 2 ? '#BDB8D4' : '#C9C5DC'; g.beginPath(); g.arc(r() * w, r() * h, 5 + r() * 16, 0, 6.3); g.fill(); } }); luaTex.repeat.set(5, 5);
  const lua = new THREE.Mesh(new THREE.SphereGeometry(40, 64, 40), new THREE.MeshStandardMaterial({ map: luaTex, roughness: 0.95 })); lua.position.y = -40; lua.receiveShadow = true; scene.add(lua);
  const terra = canvasTex(512, 256, (g, w, h) => { g.fillStyle = '#2F9BFF'; g.fillRect(0, 0, w, h); const r = mulberry32(21); g.fillStyle = '#4CC35A'; for (let i = 0; i < 34; i++) { const x = r() * w, y = 30 + r() * (h - 60); for (let k = 0; k < 6; k++) g.fillRect(x + (r() - 0.5) * 60, y + (r() - 0.5) * 40, 14 + r() * 26, 10 + r() * 18); } }, { repetir: false });
  const pl = new THREE.Mesh(new THREE.SphereGeometry(15, 48, 32), new THREE.MeshStandardMaterial({ map: terra, roughness: 0.7, emissive: '#1B4F8A', emissiveIntensity: 0.25 })); const PL = comContorno(pl, 0.4); PL.position.set(0, 12, -78); scene.add(PL);
  const kid = boneco('rewind', 1), noob = boneco('noob'), P = 0.9; kid.semNome = true;
  [kid.tronco, kid.bE, kid.bD, kid.pE, kid.pD].forEach(o => { o.visible = false; });
  scene.add(caixa(0.12, 3.4, 0.12, '#F4F2FA', 1.9, 1.7, 0, 0.02), caixa(1.5, 0.9, 0.06, '#FFD21F', 2.65, 2.95, 0, 0.03));
  estadoCena = t => {
    const k = degrau(t, P, 2, 26, 0.8) + Math.max(0, t - P - 0.8) * 1.6;
    pose(kid, { x: 0, y: 24.5, z: -78, rumo: 0, t, rosto: 'espanto' }); incha(kid, k); kid.cab.rotation.z = Math.sin(t * 2) * 0.05 + tremida(t, P, 0.6, 0.08);
    pose(noob, { x: -0.9, z: 0, rumo: t > P + 0.7 ? mix(Math.PI, 0.25, outBack(seg(t, P + 1.5, 0.3), 1.2)) : Math.PI, t, rosto: 'espanto', bE: t > P + 0.3 ? 2.4 + Math.sin(t * 14) * 0.2 : 0.2, bD: t > P + 0.3 ? 2.4 - Math.sin(t * 14) * 0.2 : 0.2, y: t > P && t < P + 0.6 ? Math.sin((t - P) / 0.6 * 3.14) * 0.8 : 0 });
    camPadrao(t, { az: mix(4, -4, seg(t, 0, DUR)), el: -4, dist: 9.5, alvo: [0.2 + tremida(t, P, 0.5, 0.12), 4.7, 0], fov: 62 });
  };
}
if (CENA === 'cai') {
  // a Mia mente; a cabeça incha e o ovo, que estava nas costas dela o tempo todo, despenca e rola para a frente
  const mia = boneco('mia'), kid = boneco('rewind'), oops = boneco('oops'), O = ovo(0.62), P1 = 0.7, P2 = 1.5, CAI = 2.2, CHAO = 2.65;
  estadoCena = t => {
    const k = degrau(t, P2, degrau(t, P1, 1, 2.4), 4.4), c = seg(t, CAI, CHAO - CAI), r = outCubic(seg(t, CHAO, 1.3));
    pose(mia, { x: 0, z: 0, rumo: 0, t, rosto: t > P1 ? 'espanto' : 'feliz', bE: t > CAI ? 2.4 + Math.sin(t * 12) * 0.15 : 0.2, bD: t > CAI ? 2.4 - Math.sin(t * 12) * 0.15 : 0.2 }); incha(mia, k); mia.cab.rotation.z = tremida(t, P1) + tremida(t, P2);
    const q = t > CHAO ? Math.abs(Math.sin((t - CHAO) * 7)) * 0.7 * Math.exp(-(t - CHAO) * 2.4) : 0;
    O.position.set(mix(0.62, 1.5, c) + r * 0.35, mix(1.75, 0.8, c * c) + q, mix(-0.75, 0.2, c) + r * 2.1); O.rotation.set(r * 6.2, 0, mix(-0.35, 0, c));
    pose(kid, { x: -2.9, z: 1.0, rumo: 1.0, t, rosto: t > P1 ? 'espanto' : 'foco', bE: 0.3, bD: t > CHAO ? 1.6 : 0.3 }); pose(oops, { x: -2.9, z: -1.8, rumo: 0.8, t, rosto: t > CHAO ? 'espanto' : 'feliz', bE: t > CHAO ? 2.4 : 0.2, bD: t > CHAO ? 2.4 : 0.2 });
    mia.semNome = t > P1;
    const z = ss(t, CHAO - 0.2, CHAO + 0.6);
    camPadrao(t, { az: mix(16, 24, seg(t, 0, DUR)), el: mix(5, 7, z), dist: mix(8.5, 12, ss(t, P1, P2 + 0.3)), alvo: [tremida(t, CHAO, 0.4, 0.15) - 0.2, mix(2.1, 2.6, ss(t, P1, P2 + 0.3)), 0.4], fov: 60 });
  };
  sobreCena = (ctx, t) => { faixa(ctx, 'THE EGG!!!', outBack(seg(t, CHAO, 0.3), 2), { y: 360, cor: '#FFD21F', tam: 165 }); if (t > CHAO) { const q = naTela(camera, W, H, [O.position.x, O.position.y, O.position.z]); brilhos(ctx, q.x, q.y, t, CHAO, 16, 260); } };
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
