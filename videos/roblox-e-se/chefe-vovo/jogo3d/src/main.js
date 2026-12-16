// Cenas "dentro do jogo" (vertical 1080×1920). Uma página, várias cenas: ?cena=sobe|server|topo|desce|chefe|queda.
// chefe-vovo: o chefão de armadura no topo da torre (chefe) e a vovó apertando o botão errado (queda).
// Base copiada do Short da torre (torre-queda); as cenas antigas continuam aqui como referência.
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
const CENA = qs.get('cena') || 'torre';
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

const DURS = { torre: 7, cresce: 6, granny: 8.5, sobe: 6, server: 7, topo: 6, desce: 7, chefe: 7, queda: 6.5 };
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


// ---------------------------------------------------------------- a torre de obby (andar = 1,6 de altura; plataforma colorida em espiral)
const CORES = ['#FF5A4E', '#FFD21F', '#36C8FF', '#6CD45A', '#B48CFF', '#FF8FB8'];
const AND = 1.6, R0 = 3.2;
function torre(n) {
  const g = new THREE.Group(); scene.add(g); const andares = [], plats = [];
  for (let i = 0; i < n; i++) {
    const a = i * 1.15, y = AND * (i + 1) - 0.1, f = new THREE.Group();
    f.add(caixa(2.2, AND, 2.2, i % 2 ? '#F4F2FA' : '#D9DCEB', 0, AND / 2 + i * AND, 0, 0.05));
    const p = caixa(2.4, 0.3, 1.8, CORES[i % 6], Math.sin(a) * R0, y, Math.cos(a) * R0, 0.05); p.rotation.y = a; f.add(p);
    g.add(f); andares.push(f); plats.push([Math.sin(a) * R0, y + 0.15, Math.cos(a) * R0, a]);
  }
  const topo = new THREE.Group(); g.add(topo);   // pad dourado + bandeira, posto em cima do último andar visível
  topo.add(caixa(2.8, 0.3, 2.8, '#FFD21F', 0, 0.15, 0, 0.05), caixa(0.12, 2.2, 0.12, '#F4F2FA', -1.0, 1.4, -1.0, 0.02), caixa(0.9, 0.6, 0.06, '#FF5A4E', -0.55, 2.2, -1.0, 0.02));
  const mostra = v => { andares.forEach((f, i) => { f.visible = i < Math.ceil(v); f.scale.y = 1; }); const k = Math.ceil(v) - 1; if (k >= 0 && k < n) { const fr = v - k; andares[k].scale.y = Math.max(fr, 0.001); } topo.position.y = AND * v; };
  mostra(n); return { g, andares, plats, topo, mostra };
}
function nuvensPerto(n, y0, y1, semente = 80) { for (let i = 0; i < n; i++) { const r = mulberry32(semente + i), s = new THREE.Sprite(new THREE.SpriteMaterial({ map: nuvemTex, transparent: true, opacity: 0.9, fog: false })); const a = r() * 6.28, d = 10 + r() * 26; s.position.set(Math.cos(a) * d, y0 + r() * (y1 - y0), Math.sin(a) * d); s.scale.set(10, 5, 1); scene.add(s); } }
const lateral = (q, d) => [q[0] + Math.cos(q[3]) * d, q[1], q[2] - Math.sin(q[3]) * d];   // anda d ao longo da plataforma

if (CENA === 'torre') {
  // 10 andares: o Rewind sobe pulando, o Inverted vem atrás, pousa na mesma plataforma e empurra; o Rewind cai até o chão
  const T = torre(10), kid = boneco('rewind'), inv = boneco('inverted');
  arvore(-9, -6); arvore(8, -9, 1.2); arvore(10, 6);
  const P0 = 0.3, PER = 0.6, PARA = 6, a0 = T.plats[0][3] + 0.5;
  const pts = d => [[Math.sin(a0) * 6, 0, Math.cos(a0) * 6], ...T.plats.map(q => lateral(q, d))];
  const PK = pts(-0.5), PI = pts(0.5);
  const salto = (P, t, off, ate) => {
    const k = (t - P0 - off) / PER, j = cl(Math.floor(k), 0, ate), f = k - Math.floor(k);
    if (k < 0 || j >= ate) { const q = P[k < 0 ? 0 : ate]; return { p: q, noAr: false, j: k < 0 ? 0 : ate }; }
    const voo = ss(f, 0.2, 0.9), A = P[j], B = P[j + 1];
    return { p: arco(A, B, voo, 1.4), noAr: voo > 0 && voo < 1, j: voo >= 1 ? j + 1 : j, rumo: Math.atan2(B[0] - A[0], B[2] - A[2]), ag: f < 0.2 ? Math.sin(Math.PI * f / 0.2) : 0 };
  };
  const TS = P0 + PER + (PARA - 1 + 0.9) * PER;    // o Inverted pousa ao lado do Rewind: empurrão
  const QUEDA = 1.25;
  let rumoK = 0;
  estadoCena = t => {
    const a = salto(PK, t, 0, PARA), b = salto(PI, t, PER, PARA);
    if (a.rumo !== undefined) rumoK = a.rumo;
    let ky = a.p[1], kx = a.p[0], kz = a.p[2];
    if (t < TS) pose(kid, { x: kx, y: ky, z: kz, rumo: a.rumo ?? rumoK, t, sq: (a.ag || 0) * 0.12, ...(a.noAr ? { bE: 1.85, bD: 1.85, pE: 0.5, pD: -0.35, rosto: 'foco' } : { bE: 0.2, bD: 0.2, rosto: t > TS - 0.5 ? 'espanto' : 'foco' }) });
    else {
      const k = seg(t, TS + 0.08, QUEDA), A = PK[PARA], B = [A[0] * 2.4, 0, A[2] * 2.4], kk = k * k;
      const p = [mix(A[0], B[0], k), mix(A[1], 0, kk) + 1.2 * 4 * k * (1 - k) * (1 - k), mix(A[2], B[2], k)];
      const chao_ = k >= 1;
      pose(kid, { x: p[0], y: p[1], z: p[2], rumo: rumoK + Math.PI, t, inclina: chao_ ? 0 : k * 5.5, sq: chao_ ? Math.abs(baque(t, TS + 0.08 + QUEDA, 0.2, 4, 9)) : 0, bE: 2.4, bD: 2.4, rosto: chao_ ? 'raiva' : 'espanto' });
      ky = p[1];
    }
    const empurra = t >= TS && t < TS + 0.35;
    const fe = t > TS + 0.4 ? festa(t, TS + 0.4) : null;
    pose(inv, { x: b.p[0], y: b.p[1] + (fe ? fe.y : 0), z: b.p[2], rumo: (b.rumo ?? rumoK), t, ...(b.noAr ? { bE: 1.85, bD: 1.85, pE: 0.5, pD: -0.35, rosto: 'raiva' } : empurra ? { bE: 0.3, bD: 1.5, rosto: 'raiva' } : fe ? { ...fe, y: b.p[1] + fe.y, rosto: 'feliz' } : { bE: 0.2, bD: 0.2, rosto: 'raiva' }) });
    const ang = Math.atan2(PK[Math.max(1, Math.min(a.j, PARA))][0], PK[Math.max(1, Math.min(a.j, PARA))][2]) * 180 / Math.PI;
    const cai = ss(t, TS, TS + QUEDA + 0.3);
    const kp = kid.g.position; camPadrao(t, { az: ang + 42, el: mix(8, 26, cai), dist: mix(12, 16, cai), alvo: [mix(0, kp.x * 0.7, cai), mix(ky + 1.4, kp.y + 2.4, cai), mix(0, kp.z * 0.7, cai)], fov: 58 });
  };
  sobreCena = (ctx, t) => {
    const a = salto(PK, t, 0, PARA), n = t > TS + 0.3 ? 0 : a.j;
    painel(ctx, null, `FLOOR ${n}/10`, {});
    faixa(ctx, 'INVERTED!', outBack(seg(t, TS + 0.05, 0.35), 1.8), { y: 380, cor: '#FF5DB1', borda: '#4A0A35', tam: 130 });
    if (t > TS + QUEDA) { const q = naTela(camera, W, H, [kid.g.position.x, 0.5, kid.g.position.z]); brilhos(ctx, q.x, q.y, t, TS + QUEDA + 0.05, 12, 180, 3); }
  };
}

if (CENA === 'cresce') {
  // cada queda = +andares: a torre brota andar a andar e a câmera sobe junto. ?mega=1: servidor inteiro caindo, 50 → 1000
  const MEGA = qs.has('mega'), N = MEGA ? 40 : 20, V0 = MEGA ? 18 : 10, DE = MEGA ? 50 : 10, PARA_ = MEGA ? 1000 : 20;
  const T = torre(N), kid = boneco('rewind');
  arvore(-9, -6); arvore(8, -9, 1.2); arvore(10, 6);
  if (MEGA) nuvensPerto(36, 26, 70);
  const quedas = MEGA ? [0.5, 0.9, 1.2, 1.5, 1.8, 2.05, 2.3, 2.55, 2.8, 3.0, 3.2, 3.4] : [0.6];
  const caidos = quedas.map((t0, i) => { const r = mulberry32(30 + i), b = boneco(MEGA ? 'noob' : 'inverted', 1); b.semNome = MEGA; const a = r() * 6.28; return { b, t0, a, y0: MEGA ? 10 + r() * 26 : 15, d: 4 + r() * 3 }; });
  const CRESCE0 = MEGA ? 0.7 : 1.3, CRESCE1 = MEGA ? 4.2 : 3.6;
  const v = t => mix(V0, N, ss(t, CRESCE0, CRESCE1));
  estadoCena = t => {
    T.mostra(v(t));
    caidos.forEach(c => { const k = seg(t, c.t0, 0.7); c.b.g.visible = t >= c.t0 && k < 1; pose(c.b, { x: Math.cos(c.a) * c.d, y: mix(c.y0, 0, k * k), z: Math.sin(c.a) * c.d, rumo: c.a, t, inclina: k * 4, bE: 2.4, bD: 2.4, rosto: 'espanto' }); });
    pose(kid, { x: 4.2, z: 5.2, rumo: 0.9, t, inclina: -0.25, bE: t > CRESCE0 ? 2.0 : 0.2, bD: t > CRESCE0 ? 2.0 : 0.2, rosto: 'espanto' });
    const k = inOut(seg(t, 0.2, DUR - 0.6)), topo = AND * v(t);
    camPadrao(t, { az: mix(30, 52, k), el: mix(4, 10, k), dist: mix(16, MEGA ? 62 : 30, k), alvo: [0, mix(4, topo * 0.55, k), 0], fov: 58 });
  };
  sobreCena = (ctx, t) => {
    const f = ss(t, CRESCE0, CRESCE1), n = Math.round(mix(DE, PARA_, f) / (MEGA ? 10 : 1)) * (MEGA ? 10 : 1);
    painel(ctx, null, `TOWER ${fmt(n)}`, {});
    for (let i = 0; i < 6; i++) { const ti = CRESCE0 + (CRESCE1 - CRESCE0) * i / 6; sobeTexto(ctx, MEGA ? '+100' : '+10', [0, AND * v(ti) + 1, 0], t, ti, '#7CFF6B'); }
    faixa(ctx, MEGA ? '1,000 FLOORS!' : '+10 FLOORS!', outBack(seg(t, CRESCE1 + 0.1, 0.4), 1.8), { y: 380, cor: '#7CFF6B', borda: '#0F4A1A', tam: MEGA ? 110 : 130 });
  };
}

if (CENA === 'granny') {
  // "−10 por queda": a Granny cai do spawn de novo e de novo, a torre afunda no chão até o topo chegar na altura dela, e ela pisa no pad
  const N = 12, T = torre(N), gr = boneco('granny'), kid = boneco('rewind'), inv = boneco('inverted');
  arvore(-9, -6); arvore(8, -9, 1.2); arvore(-10, 7);
  const SP = [4.8, 1.2, 2.2];                     // spawn da Granny
  scene.add(caixa(1.8, 0.3, 1.8, '#9AA3B8', SP[0], SP[1] - 0.15, SP[2], 0.05));
  const QU = [0.6, 1.45, 2.3, 3.1, 3.85, 4.55, 5.2];   // cada queda
  const TOPO0 = AND * N, ALVO = SP[1], PASSO = (TOPO0 - ALVO) / QU.length;
  const desce = t => QU.reduce((s, q) => s + PASSO * outCubic(seg(t, q + 0.4, 0.35)), 0);
  const HOP = 5.75, FE = HOP + 0.55;
  estadoCena = t => {
    const d = desce(t); T.g.position.y = -d;
    let k = -1, f = 0; QU.forEach((q, i) => { if (t >= q) { k = i; f = t - q; } });
    if (t >= HOP) {   // pula do spawn para o pad dourado
      const h = seg(t, HOP, 0.5), p = arco(SP, [0.4, ALVO + 0.3, 0.4], h, 1.6), fe = t > FE ? festa(t, FE) : null;
      pose(gr, { ...(fe || { bE: 1.8, bD: 1.8, rosto: 'feliz' }), x: p[0], y: p[1] + (fe ? fe.y : 0), z: p[2], rumo: fe ? 0.5 : -1.4, t });   // festa() traz y próprio: vem antes
    } else if (k < 0 || f > 0.75) pose(gr, { x: SP[0], y: SP[1], z: SP[2], rumo: 0.6, t, bE: 0.2, bD: 0.2, rosto: 'feliz', sq: k >= 0 ? -0.2 * (1 - outBack(seg(f, 0.75, 0.2), 2)) : 0 });
    else { const w = seg(f, 0, 0.18), c = seg(f, 0.18, 0.3); pose(gr, { x: SP[0] + 1.2 * w, y: SP[1] * (1 - c * c), z: SP[2] + 0.4 * w, rumo: 1.2, t, inclina: c * 0.8, bE: 2.3, bD: 2.3, rosto: 'espanto', sq: c >= 1 ? Math.abs(baque(f, 0.48, 0.18, 3, 9)) : 0 }); }
    const pk = T.plats[N - 2], pi = T.plats[N - 3];
    pose(kid, { x: pk[0], y: pk[1] - d, z: pk[2], rumo: pk[3], t, bE: 2.1, bD: 2.1, rosto: 'espanto' });
    pose(inv, { x: pi[0], y: pi[1] - d, z: pi[2], rumo: pi[3], t, bE: 2.1, bD: 2.1, rosto: 'espanto' });
    const topo = TOPO0 - d, z_ = inOut(seg(t, 0, HOP));
    const w_ = inOut(seg(t, HOP, 1.0)); camPadrao(t, { az: 28, el: mix(mix(6, 12, z_), 20, w_), dist: mix(mix(30, 16, z_), 9, w_), alvo: [mix(mix(2.2, 3.0, z_), 0.4, w_), mix(mix(topo * 0.5 + 1, 1.8, z_), 2.3, w_), mix(1.4, 0.4, w_)], fov: 58 });   // na vitória, chega perto da Granny
  };
  sobreCena = (ctx, t) => {
    let n = 1000; QU.forEach((q, i) => { n = Math.round(mix(n, i === QU.length - 1 ? 1 : 1000 - 160 * (i + 1), outCubic(seg(t, q + 0.4, 0.35)))); });
    painel(ctx, null, t > FE ? 'TOP!' : `TOWER ${fmt(n)}`, {});
    QU.forEach(q => sobeTexto(ctx, '-10', [gr.g.position.x, 2.6, gr.g.position.z], t, q + 0.45, '#FF6B6B'));
    faixa(ctx, 'WINNER!', outBack(seg(t, FE, 0.4), 1.8), { y: 380, cor: '#FFD21F', borda: '#5B2A0A', tam: 140 });
    if (t > FE) { const q = naTela(camera, W, H, [0.4, 2.5, 0.4]); brilhos(ctx, q.x, q.y, t, FE, 18, 300); }
  };
}


// ---------------------------------------------------------------- LAVA (Short "Every time MOM says NO, the LAVA rises?!")
const LAVA_CENAS = ['sobe', 'server', 'topo', 'desce'];
let lava = null;
if (LAVA_CENAS.includes(CENA)) {
  const lt = canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = '#FF5A12'; g.fillRect(0, 0, w, h); const r = mulberry32(11);
    for (let i = 0; i < 70; i++) { g.fillStyle = r() < 0.5 ? '#FFB020' : '#FF8A1F'; g.beginPath(); g.ellipse(r() * w, r() * h, 6 + r() * 22, 4 + r() * 12, r() * 3, 0, 6.3); g.fill(); }
    for (let i = 0; i < 20; i++) { g.fillStyle = '#C8320A'; g.beginPath(); g.ellipse(r() * w, r() * h, 8 + r() * 16, 3 + r() * 6, r() * 3, 0, 6.3); g.fill(); }
  });
  lt.repeat.set(30, 30);
  const mat = new THREE.MeshBasicMaterial({ map: lt, fog: false });   // sem luz e sem névoa: a lava fica laranja viva, não rosa
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), mat); pl.rotation.x = -Math.PI / 2; scene.add(pl);
  const bolhas = []; { const r = mulberry32(21); for (let i = 0; i < 26; i++) { const a = r() * 6.28, d = 2.5 + r() * 14, b = caixa(0.5, 0.5, 0.5, M('#FFC23A', { e: '#FF8A00', ei: 0.9 }), 0, 0, 0, 0.03); scene.add(b); bolhas.push({ b, x: Math.cos(a) * d, z: Math.sin(a) * d, f: r() * 6.28 }); } }
  chao.visible = false;
  lava = { y: 0.2, poe(y, t) { this.y = y; pl.position.y = y; lt.offset.set(t * 0.03, t * 0.02);
    bolhas.forEach(o => { const k = (t * 0.9 + o.f) % 1; o.b.position.set(o.x, y - 0.3 + Math.sin(k * Math.PI) * 0.6, o.z); o.b.scale.setScalar(0.4 + Math.sin(k * Math.PI) * 0.8); }); } };
}
// quem escala: u = degrau contínuo (plataforma u, pulando para a próxima quando a fração passa de 0,55)
function escala(b, T, u, t, rosto = 'espanto', d = 0, olha = null) {
  const n = T.plats.length - 1, j = cl(Math.floor(u), 0, n), f = u - Math.floor(u), voo = j >= n ? 0 : ss(f, 0.55, 0.95);
  const A = lateral(T.plats[j], d), B = lateral(T.plats[Math.min(j + 1, n)], d), p = arco(A, B, voo, 1.4);
  const noAr = voo > 0 && voo < 1;
  pose(b, { x: p[0], y: p[1], z: p[2], rumo: olha ?? (Math.atan2(B[0] - A[0], B[2] - A[2]) || T.plats[j][3]), t, ...(noAr ? { bE: 1.85, bD: 1.85, pE: 0.5, pD: -0.35 } : { bE: 2.1 + Math.sin(t * 14 + d) * 0.25, bD: 2.1 - Math.sin(t * 14 + d) * 0.25 }), rosto });
}
const placarLava = (ctx, n) => painel(ctx, 'LAVA FLOOR', `${n}`, { cor: '#5A1A0A', moeda: '#FF6A1A' });

if (CENA === 'sobe') {
  // a 1ª vez: a lava pula um andar e os três pulam para a plataforma de cima
  const T = torre(12), kid = boneco('rewind'), mia = boneco('mia'), oop = boneco('oops');
  const SOBE = 1.7, CHEGA = 2.5;
  estadoCena = t => {
    lava.poe(mix(0.2, AND * 1 + 0.6, outCubic(seg(t, SOBE, CHEGA - SOBE))), t);
    const k = ss(t, SOBE - 0.1, SOBE + 0.5);
    escala(kid, T, 0 + k * 1.0, t, t > SOBE ? 'espanto' : 'feliz', -0.5, mix(20, 48, inOut(seg(t, 0, DUR))) * Math.PI / 180);
    escala(oop, T, 1 + k * 1.0, t, t > SOBE ? 'espanto' : 'feliz', 0.4, mix(20, 48, inOut(seg(t, 0, DUR))) * Math.PI / 180);
    escala(mia, T, 2 + k * 1.0, t, t > SOBE ? 'espanto' : 'feliz', 0, mix(20, 48, inOut(seg(t, 0, DUR))) * Math.PI / 180);
    const q = inOut(seg(t, 0, DUR));
    camPadrao(t, { az: mix(20, 48, q), el: mix(8, 14, q), dist: mix(17, 15, q), alvo: [0, mix(3.8, 5.6, q), 0], fov: 58 });
  };
  sobreCena = (ctx, t) => {
    placarLava(ctx, t > CHEGA ? 1 : 0);
    sobeTexto(ctx, '+1', [0, lava.y + 1, 3], t, SOBE + 0.2, '#FF6B3D');
    faixa(ctx, 'THE FLOOR IS LAVA!', outBack(seg(t, CHEGA, 0.4), 1.8), { y: 380, cor: '#FF8A1F', borda: '#5A1A0A', tam: 96 });
  };
}

if (CENA === 'server') {
  // 5 → 20 andares: o servidor inteiro corre escada acima, a câmera sobe junto com a lava
  const T = torre(28), quem = ['rewind', 'mia', 'oops', 'noob', 'noob', 'noob', 'noob', 'noob', 'noob', 'noob'];
  const gente = quem.map((q, i) => { const b = boneco(q); if (q === 'noob') b.semNome = true; return { b, base: 6.2 + i * 0.85, d: (i % 3 - 1) * 0.6 }; });
  const F0 = 5, F1 = 20, A0 = 0.6, A1 = 5.6;
  const fl = t => mix(F0, F1, inOut(seg(t, A0, A1 - A0)));
  estadoCena = t => {
    const f = fl(t); lava.poe(AND * f, t);
    gente.forEach(g => escala(g.b, T, g.base + (f - F0) * 1.02, t, 'espanto', g.d));
    camPadrao(t, { az: 30 + t * 6, el: 12, dist: 26, alvo: [0, AND * f + 6, 0], fov: 58 });
  };
  sobreCena = (ctx, t) => {
    placarLava(ctx, Math.round(fl(t)));
    for (let i = 0; i < 6; i++) { const ti = A0 + (A1 - A0) * i / 6; sobeTexto(ctx, '+1', [3, AND * fl(ti) + 1, 3], t, ti, '#FF6B3D'); }
    faixa(ctx, 'RUN UPSTAIRS!', outBack(seg(t, A1 - 0.3, 0.4), 1.8), { y: 380, cor: '#FF8A1F', borda: '#5A1A0A', tam: 110 });
  };
}

const TOPO_N = 14;
if (CENA === 'topo' || CENA === 'desce') {
  const T = torre(TOPO_N), mia = boneco('mia');
  const PAD = [0, AND * TOPO_N + 0.3, 0];
  const nb = [0, 1, 2, 3].map(i => { const b = boneco('noob'); b.semNome = true; return { b, j: TOPO_N - 2 - i, d: (i % 2 ? 0.5 : -0.5) }; });
  if (CENA === 'topo') {
    // a câmera sai da lava e sobe até a Mia em pânico no topo (andar 99)
    estadoCena = t => {
      lava.poe(AND * (TOPO_N - 1.6) + Math.sin(t * 2) * 0.15, t);
      pose(mia, { x: PAD[0] + 0.4, y: PAD[1], z: PAD[2] + 0.4, rumo: 0.6, t, bE: 2.3 + Math.sin(t * 16) * 0.3, bD: 2.3 - Math.sin(t * 16) * 0.3, rosto: 'espanto', sq: Math.abs(Math.sin(t * 8)) * 0.05 });
      nb.forEach(n => escala(n.b, T, n.j + 0.2, t, 'espanto', n.d));
      const q = inOut(seg(t, 0.3, 3.4));
      camPadrao(t, { az: 36, el: mix(-6, 16, q), dist: mix(16, 8.5, q), alvo: [mix(2, 0.4, q), mix(AND * (TOPO_N - 3), PAD[1] + 1.2, q), mix(2, 0.4, q)], fov: 58 });
    };
    sobreCena = (ctx, t) => { placarLava(ctx, 99); faixa(ctx, 'FLOOR 99!', outBack(seg(t, 3.2, 0.4), 1.8), { y: 380, cor: '#FF5A4E', borda: '#4A0A0A', tam: 130 }); };
  } else {
    // cada YES: a lava desce 10 andares de uma vez; no fim escoa tudo e a Mia comemora
    const QU = [0.7, 2.2, 3.5], DRENA = 4.6, FE = 5.3;
    const y0 = AND * (TOPO_N - 1.6);
    const ly = t => { let y = y0; QU.forEach(q => { y -= AND * 2.6 * outCubic(seg(t, q, 0.45)); }); return y - (y - 0.2) * inOut(seg(t, DRENA, 0.9)); };
    estadoCena = t => {
      lava.poe(ly(t), t);
      const fe = t > FE ? festa(t, FE) : null;
      pose(mia, { ...(fe || { bE: 2.2, bD: 2.2, rosto: t > QU[0] ? 'feliz' : 'espanto' }), x: PAD[0] + 0.4, y: PAD[1] + (fe ? fe.y : 0), z: PAD[2] + 0.4, rumo: 0.6, t });
      nb.forEach((n, i) => { const f2 = t > FE + i * 0.08 ? festa(t, FE + i * 0.08) : null; const p = lateral(T.plats[n.j], n.d); pose(n.b, { ...(f2 || { bE: 2.1, bD: 2.1, rosto: 'espanto' }), x: p[0], y: p[1] + (f2 ? f2.y : 0), z: p[2], rumo: T.plats[n.j][3], t }); });
      const q = inOut(seg(t, 0, DUR));
      camPadrao(t, { az: mix(20, 44, q), el: mix(24, 14, q), dist: mix(30, 13, q), alvo: [0.3, mix(AND * TOPO_N * 0.55, PAD[1] + 0.6, q), 0.3], fov: 58 });
    };
    sobreCena = (ctx, t) => {
      let n = 99; QU.forEach(q => { if (t > q + 0.2) n -= 10; }); if (t > DRENA + 0.4) n = Math.round(mix(n, 0, seg(t, DRENA + 0.4, 0.6)));
      placarLava(ctx, n);
      QU.forEach(q => sobeTexto(ctx, '-10', [2.5, ly(q + 0.3) + 1.5, 2.5], t, q + 0.2, '#7CFF6B'));
      faixa(ctx, 'SAVED!', outBack(seg(t, FE, 0.4), 1.8), { y: 380, cor: '#7CFF6B', borda: '#0F4A1A', tam: 150 });
      if (t > FE) { const q = naTela(camera, W, H, [PAD[0], PAD[1] + 1.5, PAD[2]]); brilhos(ctx, q.x, q.y, t, FE, 18, 300); }
    };
  }
}

// ---------------------------------------------------------------- CHEFÃO (Short "The FINAL BOSS of the impossible tower is someone I KNOW?!")
const CH_N = 14;
if (CENA === 'chefe' || CENA === 'queda') {
  const T = torre(CH_N), kid = boneco('rewind');
  T.topo.visible = false;
  const PAD = [0, AND * CH_N, 0];
  const pad = caixa(6.2, 0.4, 6.2, '#3A3550', PAD[0], PAD[1] + 0.2, PAD[2], 0.05); scene.add(pad);     // arena do chefão no topo
  [[-2.8, -2.8], [2.8, -2.8], [-2.8, 2.8], [2.8, 2.8]].forEach(([x, z]) => scene.add(caixa(0.5, 1.4, 0.5, '#FFD21F', x, PAD[1] + 1.1, z, 0.04)));
  nuvensPerto(30, 4, PAD[1] + 6);
  const Y = PAD[1] + 0.4;
  if (CENA === 'chefe') {
    // o Rewind pousa na arena; o chefão (armadura escura, coque em cima do capacete: a pista) se levanta do trono
    const boss = boneco('chefe', 1.7); boss.semNome = false;
    const visor = caixa(0.62, 0.12, 0.04, M('#FF3030', { e: '#FF2020', ei: 1.6 }), 0, 0.5, 0.39, 0.01); boss.cab.add(visor);
    scene.add(caixa(2.2, 1.6, 1.0, '#1C1A26', 0, Y + 0.8, -2.4, 0.05), caixa(2.2, 3.2, 0.4, '#1C1A26', 0, Y + 1.6, -2.9, 0.05));   // trono
    const POUSA = 0.9, LEVANTA = 2.6, GRITA = 3.8;
    const p0 = lateral(T.plats[CH_N - 1], 0), p1 = [1.9, Y, 0.9], RUMO_K = Math.atan2(-1.9, -2.9);
    estadoCena = t => {
      const h = seg(t, 0.2, POUSA - 0.2), p = t < POUSA ? arco(p0, p1, h, 2.2) : p1;
      pose(kid, { x: p[0], y: p[1], z: p[2], rumo: RUMO_K, t, ...(t < POUSA ? { bE: 1.85, bD: 1.85, pE: 0.5, pD: -0.35, rosto: 'foco' } : { bE: 0.3, bD: 0.3, rosto: t > LEVANTA ? 'espanto' : 'foco', sq: Math.abs(baque(t, POUSA, 0.2, 3, 9)) }) });
      const lv = outBack(seg(t, LEVANTA, 0.6), 1.6), gr = t > GRITA ? Math.sin((t - GRITA) * 10) * 0.2 : 0;
      pose(boss, { x: 0, y: mix(Y + 1.4 - 1.7 * 0.95, Y, lv), z: -2.0, rumo: 0, t, sq: mix(0.35, 0, lv), bE: t > GRITA ? 2.4 + gr : mix(0.9, 0.3, lv), bD: t > GRITA ? 2.4 - gr : mix(0.9, 0.3, lv), rosto: 'raiva' });
      const q = inOut(seg(t, 0, DUR));
      camPadrao(t, { az: mix(-40, -22, q), el: mix(6, -4, q), dist: mix(13, 10.5, q), alvo: [mix(0.6, 0.2, q), mix(Y + 1.8, Y + 2.8, q), mix(0, -1.2, q)], fov: 60 });
    };
    sobreCena = (ctx, t) => {
      painel(ctx, null, 'LEVEL 100', { cor: '#3A1240' });
      faixa(ctx, 'FINAL BOSS!', outBack(seg(t, LEVANTA + 0.3, 0.4), 1.8), { y: 380, cor: '#FF5A4E', borda: '#3A0A0A', tam: 130 });
      if (t > GRITA) { const q = naTela(camera, W, H, [0, Y + 5.2, -2]); txt(ctx, '!!!', q.x, q.y, { tam: 90, lw: 14, cor: '#FFD21F' }); }
    };
  } else {
    // a vovó pula para o lado errado, cai da torre (sem dano: aterrissa no spawn) e o Rewind vence o nível 100
    const gr = boneco('granny', 1.15);
    const PULA = 1.3, FE = 3.1;
    const g0 = [-1.7, Y, -0.6], g1 = [-6.5, Y - 2.0, -3.5];
    estadoCena = t => {
      const h = seg(t, PULA, 0.55), k = seg(t, PULA + 0.55, 1.4);
      let p = g0;
      if (t >= PULA) p = h < 1 ? arco(g0, g1, h, 1.6) : [mix(g1[0], g1[0] * 1.6, k), mix(g1[1], 0.2, k * k), mix(g1[2], g1[2] * 1.6, k)];
      pose(gr, { x: p[0], y: p[1], z: p[2], rumo: t < PULA ? 0.3 : -2.4, t, inclina: t > PULA + 0.4 ? (t - PULA) * 3 : 0, bE: t < PULA - 0.4 ? 0.3 : 2.4, bD: t < PULA - 0.4 ? 1.2 + Math.sin(t * 6) * 0.2 : 2.4, rosto: t < PULA ? 'feliz' : 'espanto', sq: t < PULA && t > PULA - 0.25 ? 0.15 : 0 });
      const fe = t > FE ? festa(t, FE) : null;
      pose(kid, { ...(fe || { bE: 0.3, bD: 0.3, rosto: t > PULA + 0.3 ? 'espanto' : 'foco' }), x: 1.3, y: Y + (fe ? fe.y : 0), z: 1.0, rumo: fe ? 0.2 : -1.0, t });
      const c = ss(t, PULA, PULA + 0.5), v = ss(t, FE - 0.4, FE + 0.6);
      const gp = gr.g.position; camPadrao(t, { az: mix(mix(8, -20, c), 15, v), el: mix(mix(10, 28, c), 8, v), dist: mix(mix(11, 13, c), 7.5, v), alvo: [mix(mix(-0.2, gp.x, c), 1.3, v), mix(mix(Y + 1.5, gp.y + 1.5, c), Y + 1.6, v), mix(mix(0.2, gp.z, c), 1.0, v)], fov: 60 });
    };
    sobreCena = (ctx, t) => {
      painel(ctx, null, 'LEVEL 100', { cor: '#3A1240' });
      if (t > PULA + 0.1 && t < PULA + 1.6) { const q = naTela(camera, W, H, [gr.g.position.x, gr.g.position.y + 2.8, gr.g.position.z]); txt(ctx, 'OOPS!', q.x, q.y, { tam: 70, lw: 12, cor: '#FFD21F' }); }
      faixa(ctx, 'LEVEL 100 CLEARED!', outBack(seg(t, FE, 0.4), 1.8), { y: 380, cor: '#7CFF6B', borda: '#0F4A1A', tam: 92 });
      if (t > FE) { const q = naTela(camera, W, H, [1.3, Y + 2.2, 1.0]); brilhos(ctx, q.x, q.y, t, FE, 18, 300); }
    };
  }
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
