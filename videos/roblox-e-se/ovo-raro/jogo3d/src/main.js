// Cenas "dentro do jogo" (vertical 1080×1920): ?cena=acorda|esmaga|rola|persegue. Short do ovo raro; base copiada de chefe-vovo.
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
const CENA = qs.get('cena') || 'acorda';
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

const DURS = { acorda: 5, esmaga: 4.5, rola: 8, persegue: 6 };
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


// ---------------------------------------------------------------- O OVO (Short "I stole the RAREST egg…")
for (let z = -90; z <= 60; z += 9) { const r = mulberry32(200 + z); arvore(-10 - r() * 7, z + r() * 5, 1 + r() * 0.8); if (CENA !== 'rola') arvore(10 + r() * 7, z + r() * 5, 1 + r() * 0.8); }
for (let z = -80; z <= 50; z += 2.2) { const r = mulberry32(Math.round(900 + z * 10)); scene.add(caixa(0.5 + r(), 0.35, 0.5 + r(), ['#FF8FB8', '#FFD21F', '#F4F2FA'][Math.abs(Math.round(z)) % 3], (r() < 0.5 ? -1 : 1) * (5.6 + r() * 2), 0.17, z, 0.03)); }
const trilha = new THREE.Mesh(new THREE.PlaneGeometry(8, 180), fosco('#E9C98A')); trilha.rotation.x = -Math.PI / 2; trilha.position.y = 0.02; trilha.receiveShadow = true; scene.add(trilha);

// ovo de raridade máxima: casca roxa com pintas douradas; raio 1, centro na origem
const ovoTex = canvasTex(512, 256, (g, w, h) => {
  const d = g.createLinearGradient(0, 0, 0, h); d.addColorStop(0, '#FFC2F0'); d.addColorStop(0.5, '#B46BFF'); d.addColorStop(1, '#5B3BE0'); g.fillStyle = d; g.fillRect(0, 0, w, h);
  const r = mulberry32(12); g.strokeStyle = '#8A4B00'; g.lineWidth = 5;
  for (let i = 0; i < 18; i++) { const x = (i % 6) * 85 + 30 + r() * 26, y = 48 + Math.floor(i / 6) * 74 + r() * 22, q = 13 + r() * 13; g.fillStyle = i % 3 ? '#FFD21F' : '#7CFFF0'; g.beginPath(); g.arc(x, y, q, 0, 6.3); g.fill(); g.stroke(); }
}, { repetir: false });
const ovoMat = new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.35 });
function ovo() {
  const g = new THREE.Group(), giro = new THREE.Group(), m = new THREE.Mesh(new THREE.SphereGeometry(1, 40, 28), ovoMat);
  giro.add(comContorno(m, 0.05)); giro.scale.set(1, 1.28, 1); g.add(giro); scene.add(g); return { g, giro };
}
// guardiã: galinha gigante de blocos, desenho próprio
function galinha(esc) {
  const g = new THREE.Group(), c = new THREE.Group(); g.scale.setScalar(esc); g.add(c); scene.add(g);
  c.add(caixa(2.2, 1.9, 2.6, '#FFFFFF', 0, 1.9, 0, 0.06), caixa(1.2, 1.2, 0.7, '#F1EEF8', 0, 2.5, -1.5, 0.05));
  const cab = new THREE.Group(); cab.position.set(0, 2.7, 1.0); c.add(cab);
  const olho = s => { const e = new THREE.Group(), so = caixa(0.6, 0.15, 0.08, '#2B2340', s * 0.36, 1.05, 0.78, 0.01); so.children.forEach(k => { k.rotation.z = s * 0.35; }); e.add(caixa(0.42, 0.42, 0.06, '#FFF3B0', s * 0.36, 0.75, 0.72, 0.04), caixa(0.2, 0.22, 0.04, '#E8202A', s * 0.34, 0.72, 0.77, 0.01), so); return e; };
  cab.add(caixa(1.4, 1.4, 1.3, '#FFFFFF', 0, 0.7, 0.05, 0.06), olho(-1), olho(1), caixa(0.6, 0.34, 0.6, '#FFB000', 0, 0.36, 0.95, 0.04), caixa(0.3, 0.42, 0.22, '#E8403A', 0, -0.02, 0.86, 0.03));
  [[-0.35, 0.45], [0, 0.62], [0.35, 0.45]].forEach(([z, h]) => cab.add(caixa(0.28, h, 0.36, '#E8403A', 0, 1.4 + h / 2, -z, 0.03)));
  const asa = s => { const a = new THREE.Group(); a.position.set(s * 1.15, 2.5, 0); a.add(caixa(0.3, 1.3, 1.8, '#E6E2F2', s * 0.12, -0.6, 0, 0.05)); c.add(a); return a; };
  const pe = s => { const a = new THREE.Group(); a.position.set(s * 0.55, 1.0, 0); a.add(caixa(0.26, 1.0, 0.26, '#FFB000', 0, -0.5, 0, 0.03), caixa(0.7, 0.16, 0.9, '#FFB000', 0, -0.92, 0.2, 0.03)); c.add(a); return a; };
  return { g, c, cab, aE: asa(-1), aD: asa(1), pE: pe(-1), pD: pe(1) };
}
function galinhaCorre(G, t, v = 10) { G.pE.rotation.x = Math.sin(t * v) * 0.8; G.pD.rotation.x = -Math.sin(t * v) * 0.8; const f = 0.9 + Math.sin(t * 16) * 0.5; G.aE.rotation.z = -f; G.aD.rotation.z = f; G.c.position.y = Math.abs(Math.sin(t * v)) * 0.18; G.c.rotation.x = 0.1; G.cab.rotation.x = Math.sin(t * v) * 0.08; }
function pintinho() { const g = new THREE.Group(); g.add(caixa(0.7, 0.62, 0.66, '#FFD93B', 0, 0.45, 0, 0.04), caixa(0.2, 0.12, 0.2, '#FF8A1F', 0, 0.45, 0.4, 0.02), caixa(0.11, 0.15, 0.03, '#2B2340', -0.18, 0.58, 0.34, 0.005), caixa(0.11, 0.15, 0.03, '#2B2340', 0.18, 0.58, 0.34, 0.005), caixa(0.12, 0.2, 0.12, '#FFB000', 0, 0.85, 0, 0.02)); scene.add(g); return g; }
const passos = (ctx, n) => { ctx.save(); ctx.fillStyle = '#3A1A5E'; ctx.strokeStyle = '#fff'; ctx.lineWidth = 6 * S; ctx.beginPath(); ctx.roundRect(W / 2 - 290 * S, 150 * S, 580 * S, 112 * S, 28 * S); ctx.fill(); ctx.stroke(); ctx.restore(); txt(ctx, `STEP ${n}/100`, W / 2, 210 * S, { tam: 66, lw: 0, cor: '#FFD21F' }); };

if (CENA === 'acorda') {
  // o Rewind com o ovinho na trilha; atrás dele a guardiã se levanta do ninho e corre
  const kid = boneco('rewind'), O = ovo(), G = galinha(2.0), SUS = 1.1, CORRE = 3.0;
  for (let k = 0; k < 9; k++) { const a = k / 9 * 6.28, p = caixa(2.6, 0.8, 0.8, k % 2 ? '#A0703F' : '#8A5A33', 0, 0, 0, 0.05); p.position.set(Math.cos(a) * 4.6, 0.4, -10 + Math.sin(a) * 4.2); p.rotation.y = -a + Math.PI / 2; scene.add(p); }
  estadoCena = t => {
    const lv = outBack(seg(t, SUS, 0.7), 1.4), f = Math.max(0, t - CORRE), z = 2 + f * 6.5;
    pose(kid, { x: 0, y: 0, z, rumo: 0, t, ...(f > 0 ? corre(t, 15) : {}), bE: 0.7, bD: 0.7, rosto: t > SUS + 0.3 ? 'espanto' : 'feliz' });
    O.g.position.set(0, 1.35, z + 0.62); O.giro.scale.set(0.3, 0.38, 0.3); O.giro.rotation.y = t;
    G.g.position.set(0, mix(-8, 0, lv), -10 + f * 5.2); G.cab.rotation.x = mix(0.5, 0.05, lv);
    if (f > 0) galinhaCorre(G, t, 9); else { const b = t > SUS + 0.6 ? 1.1 + Math.sin(t * 14) * 0.5 : 0.1; G.aE.rotation.z = -b; G.aD.rotation.z = b; }
    const q = ss(t, SUS, SUS + 0.8), tr = t > SUS && t < SUS + 1 ? Math.sin(t * 60) * 0.12 : 0;
    camPadrao(t, { az: mix(16, 8, q), el: mix(6, -3, q), dist: mix(8, 10.5, q), alvo: [tr, mix(1.8, 4.2, q), z - mix(0, 2, q)], fov: 62 });
  };
  sobreCena = (ctx, t) => { passos(ctx, t < CORRE ? 1 : Math.min(20, 1 + Math.floor((t - CORRE) * 8))); faixa(ctx, 'BAWK!!!', outBack(seg(t, SUS + 0.75, 0.3), 1.8) * (1 - ss(t, 2.8, 2.95)), { y: 420, cor: '#FF5A4E', borda: '#3A0A0A', tam: 150 }); };
}
if (CENA === 'esmaga') {
  // o Inverted foge com o ovo na cabeça; um passo e o ovo incha e o achata
  const inv = boneco('inverted'), kid = boneco('rewind'), O = ovo(), PASSO = 1.5, CAI = 2.6;
  estadoCena = t => {
    const c = ss(t, PASSO, PASSO + 0.9), k = outBack(seg(t, PASSO, 0.9), 1.7), esm = seg(t, CAI, 0.14), bal = t > PASSO && t < CAI ? Math.sin(t * 34) * 0.12 : 0;
    const R = mix(0.55, 2.3, k), zi = mix(0, 0.9, ss(t, PASSO - 0.2, PASSO + 0.25));
    pose(inv, { x: bal, y: 0, z: zi, rumo: 0, t, bE: 2.7, bD: 2.7, pE: t < PASSO + 0.3 ? -0.6 * Math.sin(seg(t, PASSO - 0.25, 0.5) * 3.14) : 0, rosto: t > PASSO + 0.15 ? 'espanto' : 'festa', sq: mix(mix(0, 0.22, c), 0.9, esm) });
    const alt = mix(mix(2.95, 2.5, c), 0.32, esm * esm), q = t > CAI + 0.14 ? baque(t, CAI + 0.14, 0.14, 3, 8) : 0;
    O.giro.scale.set(R * (1 + q * 0.5), R * 1.28 * (1 - q), R * (1 + q * 0.5)); O.g.position.set(bal * 2, alt + O.giro.scale.y, zi); O.g.rotation.z = bal * 0.5;
    const v = ss(t, CAI + 0.3, CAI + 0.8); inv.semNome = t > PASSO + 0.2; pose(kid, { x: -3.1, y: 0, z: -1.2, rumo: 0.9, t, rosto: v > 0.4 ? 'festa' : 'espanto', bE: mix(0.4, 2.2, v), bD: mix(0.4, 2.2, v) });
    const tr = t > CAI + 0.1 && t < CAI + 0.5 ? Math.sin(t * 70) * 0.2 : 0;
    camPadrao(t, { az: mix(-14, 12, seg(t, 0, DUR)), el: 4, dist: mix(10.5, 12.5, c), alvo: [-0.6 + tr, mix(2.3, 3.6, c), 0.5], fov: 60 });
  };
  sobreCena = (ctx, t) => { passos(ctx, t < PASSO ? 50 : 51); faixa(ctx, 'SPLAT!', outBack(seg(t, CAI + 0.1, 0.25), 2), { y: 430, cor: '#FFD21F', tam: 190 }); if (t > CAI + 0.14) brilhos(ctx, W / 2, H * 0.62, t, CAI + 0.14, 16, 380); };
}
if (CENA === 'rola') {
  // ovo do tamanho de uma casa rolando; o Rewind empurra, a guardiã vem logo atrás e a base está na frente
  const kid = boneco('rewind'), O = ovo(), G = galinha(1.8), R = 3.1; casa(-13, -10, '#F4E3C3', '#E8604C', 1.1, 0.6); casa(-13, 12, '#FFE2EE', '#36C8FF', 1.1, 0.6);
  scene.add(caixa(8, 0.3, 8, '#3BE07A', 0, 0.05, 41, 0.05), caixa(0.4, 8, 0.4, '#F4F2FA', -4.2, 4, 41, 0.04), caixa(0.4, 8, 0.4, '#F4F2FA', 4.2, 4, 41, 0.04), caixa(9, 1.3, 0.4, '#FFD21F', 0, 8.4, 41, 0.05));
  estadoCena = t => {
    const z = -24 + t * 7.0, w = t * 2.1;
    O.giro.scale.set(R, R * 1.2, R); O.g.position.set(0, R * Math.sqrt(1.44 * Math.cos(w) ** 2 + Math.sin(w) ** 2), z + R + 1.2); O.g.rotation.x = w;
    pose(kid, { x: 0.2, y: 0, z, rumo: 0, t, ...corre(t, 16), rosto: 'espanto', inclina: 0.35 }); kid.bE.rotation.x = kid.bD.rotation.x = -1.6;
    G.g.position.set(0.3, 0, z - mix(8.5, 5.4, ss(t, 0, 5))); galinhaCorre(G, t, 11);
    const q = inOut(seg(t, 0, DUR));
    camPadrao(t, { az: mix(62, 100, q), el: mix(9, 5, q), dist: mix(19, 21, q), alvo: [0, 3.6, z + mix(1.6, 0.8, q)], fov: 62 });
  };
  sobreCena = (ctx, t) => { passos(ctx, Math.min(99, 90 + Math.floor(t * 1.5))); };
}
if (CENA === 'persegue') {
  // papéis trocados: o Inverted foge com o pintinho; atrás dele, o Rewind furioso e a galinha, lado a lado
  const inv = boneco('inverted'), kid = boneco('rewind', 1.1), G = galinha(1.7), P = pintinho(), DOIS = 2.0;
  estadoCena = t => {
    const z = -22 + t * 7.4, cg = ss(t, DOIS - 0.8, DOIS);
    pose(inv, { x: 0.3, y: Math.abs(Math.sin(t * 15)) * 0.15, z: z + 3.4, rumo: 0, t, ...corre(t, 17), bE: 2.8, bD: 2.8, rosto: 'espanto' });
    P.position.set(0.3, 2.95 + Math.abs(Math.sin(t * 15)) * 0.3, z + 3.4); P.rotation.y = Math.sin(t * 5) * 0.4;
    pose(kid, { x: -1.9, y: 0, z: z - 0.4, rumo: 0.12, t, ...corre(t, 15), bE: 2.2 + Math.sin(t * 15) * 0.3, bD: 2.2 - Math.sin(t * 15) * 0.3, rosto: 'raiva' });
    G.g.position.set(2.1, 0, z - mix(12, 3, outCubic(seg(t, DOIS - 0.9, 1.0)))); galinhaCorre(G, t, 12);
    camPadrao(t, { az: mix(-16, 10, inOut(seg(t, 0, DUR))), el: mix(8, 3, seg(t, 0, DUR)), dist: mix(10, 12.5, cg), alvo: [0.1, mix(2.2, 3.3, cg), z + 1], fov: 62 });
  };
  sobreCena = (ctx, t) => { faixa(ctx, 'GUARDIANS: 2', outBack(seg(t, DOIS, 0.35), 1.8), { y: 330, cor: '#FF5A4E', borda: '#3A0A0A', tam: 125 }); };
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
