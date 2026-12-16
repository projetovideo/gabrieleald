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

const DURS = { torre: 8, slime: 8, speedy: 8, lava: 9, topo: 9 };
const DUR = DURS[CENA];
const CEUS = { dia: ['#3E9BFF', '#9FD6FF', '#EAF7FF'], tempestade: ['#1E2238', '#353C5C', '#56607E'], alto: ['#2F7DF2', '#86C3FF', '#F4FAFF'] };
const ceuCor = CENA === 'topo' ? ['#3A1E7A', '#8A5AE8', '#F2C9FF'] : CENA === 'torre' ? CEUS.alto : CEUS.dia;

// ---------------------------------------------------------------- base
const renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
const scene = new THREE.Scene();
const alvoLuz = CENA === 'torre' ? [0, 14, 0] : [0, 1, 0];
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

if (CENA === 'torre') {
  // a torre dos chefes: 8 andares flutuantes ligados por escadas de obby; a câmera sobe do noob na base até o topo
  const ANDAR = [['LV 1', '#7CD957'], ['LV 10', '#FF5D5D'], ['LV 25', '#FF8A1F'], ['LV 50', '#FFD21F'], ['LV 75', '#36C8FF'], ['LV 90', '#B58CE8'], ['LV 99', '#D6239A'], ['LV 100', '#2B2340']];
  const DY = 9, cores = ['#FFD21F', '#36C8FF', '#FF5DB1', '#7CD957'];
  ilha(0, 0, 10, 20, 12);
  ANDAR.forEach(([n, c], i) => { const w = 16 - i * 1.1; ilha(0, (i + 1) * DY, 0, w, w, c);
    for (let k = 0; k < 9; k++) { const a = i * 2.1 + k * 0.42, y = i * DY + 1 + k * 0.95, r = w / 2 + 3; scene.add(caixa(1.6, 0.4, 1.6, cores[(i + k) % 4], Math.sin(a) * r, y, Math.cos(a) * r, 0.04)); } });
  const coroa = caixa(2.4, 2.4, 2.4, ouro, 0, 8 * DY + 2.2, 0, 0.05); scene.add(coroa);
  const kid = boneco('noob'), pros = N_PRO.concat(N_PRO).map((q, i) => ({ b: boneco(q), x: -6 + i * 1.7, z: 11 + (i % 2) * 1.6 }));
  estadoCena = t => {
    pose(kid, { x: 0, z: 13.5, rumo: Math.PI, t, bE: 0.2 + respira(t), bD: 0.2 - respira(t), rosto: t > 1.2 ? 'espanto' : 'feliz' });
    pros.forEach(({ b, x, z }, i) => { b.semNome = i > 0; pose(b, { x: x + (x > -0.5 ? 2 : -1), z, rumo: Math.PI, t, ...(i % 3 ? festa(t, i * 0.13) : { bE: 0.3, bD: 0.3, rosto: 'foco' }) }); });
    coroa.rotation.y = t * 1.2;
    const afasta = inOut(seg(t, 0.7, 1.6)), sobe = inOut(seg(t, 1.6, 5.4));
    camPadrao(t, { az: mix(180, 215, sobe), el: mix(4, 16, sobe), dist: mix(12, 46, afasta), alvo: [0, mix(2.4, 8 * DY - 4, sobe), mix(12, 0, afasta)], fov: 46 });
  };
  sobreCena = (ctx, t) => {
    ANDAR.forEach(([n, c], i) => { const q = naTela(camera, W, H, [0, (i + 1) * DY + 1.2, 6]); if (q.y > 0 && q.y < H) txt(ctx, n, q.x, q.y, { tam: 64, lw: 12, cor: i === 7 ? '#FF5DB1' : '#fff' }); });
    faixa(ctx, 'BOSS TOWER', outBack(seg(t, 0.3, 0.45), 1.8));
    painel(ctx, 'BOSSES BEATEN', '0 / 8');
  };
}

if (CENA === 'slime') {
  // o slime leva golpes e se divide até 64; o noob senta ao lado e põe a meia nele: tudo volta a ser um
  ilha(0, 0, 0, 22, 16);
  const grande = blocoRosto(3.4, 2.9, 2.9, '#5BE36B', ['raiva', 'feliz', 'espanto']); scene.add(grande);
  const r = mulberry32(9), N = 64, mini = [];
  for (let i = 0; i < N; i++) { const m = caixa(0.6, 0.5, 0.6, '#5BE36B', 0, 0, 0, 0.03); scene.add(m); const a = r() * 6.28, d = 1.5 + r() * 6.5; mini.push({ m, x: Math.cos(a) * d, z: Math.sin(a) * d * 0.7, f: r() * 6 }); }
  const kid = boneco('noob'), steve = meia(1.0);
  const pros = ['pro', 'oops', 'mia'].map((q, i) => ({ b: boneco(q), x: [-5, -3.2, 4.6][i], z: [-1.5, -3.5, -2.5][i] }));
  const T = { div: 1.4, muitos: 2.6, senta: 4.2, hat: 5.0, junta: 5.8 };
  estadoCena = t => {
    const espalha = ss(t, T.muitos, T.muitos + 0.6) * (1 - ss(t, T.junta, T.junta + 0.8));
    const inteiro = t < T.div || t > T.junta + 0.7;
    grande.visible = inteiro; grande.position.set(0, 1.45 + baque(t, T.junta + 0.7, 0.3, 4, 7), 0); grande.scale.setScalar(t < T.div ? 1 + Math.sin(t * 9) * 0.04 : 1);
    grande.rosto(t > T.junta ? 'feliz' : 'raiva');
    mini.forEach((s, i) => { const vis = !inteiro && (t > T.muitos || i < (t > T.div + 0.5 ? 4 : 2));
      s.m.visible = vis; const k = t > T.muitos ? espalha : 0.25 + 0.1 * (i % 4);
      s.m.position.set(s.x * k, 0.25 + Math.abs(Math.sin(t * 6 + s.f)) * 0.6 * k, s.z * k); });
    pros.forEach(({ b, x, z }, i) => pose(b, { x, z, rumo: x < 0 ? 0.9 : -0.9, t, ...(t < T.muitos + 0.5 ? { bE: 2.3 + Math.sin(t * 14 + i) * 0.5, bD: 0.2, rosto: 'raiva' } : { bE: 2, bD: 2, rosto: 'espanto' }) }));
    const sentado = t > T.senta;
    pose(kid, { x: mix(6, 2.6, outCubic(seg(t, 3.0, 1.1))), y: sentado ? -0.5 : 0, z: 2.4, rumo: t < 4.1 ? -Math.PI / 2 : -0.4, t, pE: sentado ? -1.4 : 0, pD: sentado ? -1.4 : 0, ...(t < 4.1 && t > 3 ? corre(t) : {}), bE: 0.2, bD: t > T.hat - 0.4 && t < T.hat + 0.3 ? 2.2 : 0.2, rosto: t > T.junta + 0.8 ? 'festa' : 'feliz' });
    const naMao = t < T.hat, ch = [grande.position.x, 2.9, 0.2];
    steve.position.set(...(naMao ? [kid.g.position.x - 0.6, 0.0, 2.2] : ch)); steve.rotation.y = naMao ? -0.4 : 0; steve.visible = t > T.senta - 0.3 && (naMao || inteiro);
    camPadrao(t, { az: mix(8, -6, inOut(t / DUR)), el: 13, dist: mix(14, 10.5, inOut(seg(t, 3, 4))), alvo: [0.8, 1.6, 1], fov: 42 });
  };
  sobreCena = (ctx, t) => {
    const n = t < T.div ? 1 : t < T.div + 0.5 ? 2 : t < T.muitos ? 4 : t < T.junta + 0.7 ? 64 : 1;
    painel(ctx, 'SLIMES', `x${n}`);
    sobeTexto(ctx, '-10', [0, 3, 0], t, 0.6, '#FF6B6B'); sobeTexto(ctx, '-10', [0.8, 3, 0], t, 1.0, '#FF6B6B');
    faixa(ctx, 'x64?!', outBack(seg(t, T.muitos + 0.2, 0.4), 1.8), { cor: '#7CFF6B', borda: '#0F4A1A' });
    if (t > T.junta + 0.8) faixa(ctx, 'BOSS DEFEATED!', outBack(seg(t, T.junta + 1.0, 0.4), 1.8), { y: 900 });
  };
}

if (CENA === 'speedy') {
  // pista redonda numa ilha: o Speedy dá voltas a 999, a meia está no caminho, ele escorrega e voa para o vazio
  ilha(0, 0, 0, 30, 24);
  const R = 8, pista = fosco('#6E7385');
  for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; const c = caixa(2.2, 0.12, 1.5, i % 2 ? pista : '#FFFFFF', Math.cos(a) * R, 0.06, Math.sin(a) * R, 0.0); c.rotation.y = -a; scene.add(c); }
  const sp = boneco('speedy'), kid = boneco('noob'), steve = meia(1.1);
  const pros = ['pro', 'mia', 'oops'].map((q, i) => ({ b: boneco(q), x: -2.2 + i * 2.2 }));
  const AS = Math.PI / 2;            // a meia fica no ponto da pista mais perto da câmera
  const T = { escorrega: 5.0 };
  const ang = t => AS - 2 * 6.283 + t * (2 * 6.283 + 0.0) / T.escorrega;   // duas voltas e chega na meia em T
  estadoCena = t => {
    steve.position.set(Math.cos(AS) * R, 0.1, Math.sin(AS) * R); steve.rotation.y = 0.3;
    if (t < T.escorrega) { const a = ang(t); pose(sp, { x: Math.cos(a) * R, z: Math.sin(a) * R, rumo: -a + Math.PI, t, ...corre(t, 22), rosto: 'foco' }); }
    else { const k = seg(t, T.escorrega, 2.4), p0 = [Math.cos(AS) * R, 0, Math.sin(AS) * R];
      pose(sp, { x: p0[0] + k * 22, y: 3.5 * Math.sin(Math.PI * Math.min(k * 1.6, 1)) - (k > 0.6 ? (k - 0.6) * 30 : 0), z: p0[2] + k * 6, rumo: t * 14, t, bE: 2.6, bD: 2.6, pE: 1, pD: -1, rosto: 'espanto' }); sp.g.rotation.z = t * 8; }
    pose(kid, { x: 1.2, z: 3.4, rumo: 0.2, t, bE: t > T.escorrega + 0.4 ? 2.4 : 0.2, bD: 0.2, rosto: t > T.escorrega ? 'festa' : 'feliz' });
    pros.forEach(({ b, x }, i) => pose(b, { x, z: -3.5, rumo: 0, t, bE: 0.3, bD: 0.3, rosto: t > T.escorrega ? 'espanto' : 'foco' }));
    camPadrao(t, { az: t < T.escorrega ? mix(-10, 6, t / T.escorrega) : mix(6, 30, ss(t, T.escorrega, 7.5)), el: 17, dist: t < T.escorrega ? 15 : mix(15, 24, ss(t, T.escorrega, 7.5)), alvo: [t < T.escorrega ? 0 : mix(0, 9, ss(t, T.escorrega, 7.5)), 1.2, 4], fov: 44 });
  };
  sobreCena = (ctx, t) => {
    painel(ctx, 'SPEED', '999');
    if (t < T.escorrega) { const r = mulberry32(Math.floor(t * 10)); ctx.strokeStyle = 'rgba(255,255,255,.6)'; ctx.lineWidth = 5 * S; for (let i = 0; i < 6; i++) { const y = r() * H, x = r() * W; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + 300 * S, y); ctx.stroke(); } }
    faixa(ctx, 'SLIP!', outBack(seg(t, T.escorrega + 0.1, 0.35), 1.8), { cor: '#FFFFFF', borda: '#1E2A5A' });
    if (t > T.escorrega + 1.6) faixa(ctx, 'INTO THE VOID', outBack(seg(t, T.escorrega + 1.7, 0.4), 1.8), { y: 900, cor: '#B58CE8', borda: '#2B2340', tam: 100 });
  };
}

if (CENA === 'lava') {
  // o chão é lava de verdade e sobe; o noob pula de sofá em luminária em estante com as botas; o golem chora e a lava esfria
  const lava = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ map: lavaTex, emissiveMap: lavaTex, emissive: '#FFFFFF', emissiveIntensity: 0.12, roughness: 0.6 }));
  const pedraTex = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#8A8290'; g.fillRect(0, 0, w, h); const r = mulberry32(8); for (let i = 0; i < 40; i++) { g.fillStyle = r() < 0.5 ? '#9C94A2' : '#6F6876'; g.beginPath(); g.arc(r() * w, r() * h, 6 + r() * 14, 0, 6.3); g.fill(); } }); pedraTex.repeat.set(8, 8);
  lava.rotation.x = -Math.PI / 2; scene.add(lava);
  scene.add(caixa(40, 12, 0.5, '#FFD6A8', 0, 6, -9, 0.05));          // parede do fundo
  const MOV = [['sofa', -6, 0, 3.6, 1.4, 1.8, '#36C8FF'], ['lamp', -1.5, -1, 0.6, 3.2, 0.6, '#FFD21F'], ['estante', 3.5, -2, 2.4, 4.4, 1.2, '#A0703F'], ['mesa', 8, 1, 3, 1.6, 2, '#C98A4B']];
  MOV.forEach(([n, x, z, w, h, d, c]) => scene.add(caixa(w, h, d, c, x, h / 2, z, 0.05)));
  const golem = blocoRosto(3.2, 3.2, 2.6, '#FF5A1F', ['raiva', 'espanto', 'feliz']); scene.add(golem);
  const gb = [caixa(4, 3, 2.4, '#C9361A', 0, 0, 0, 0.06), caixa(1.2, 3, 1.2, '#C9361A', 0, 0, 0, 0.05), caixa(1.2, 3, 1.2, '#C9361A', 0, 0, 0, 0.05)]; gb.forEach(x => scene.add(x));
  const kid = boneco('noob'), steve = meia(0.8);
  const pros = ['pro', 'oops'].map((q, i) => ({ b: boneco(q), x: 7.4 + i * 1.3 }));
  const SAL = [[-6, 1.4, 0.4], [-1.5, 3.2, -1], [3.5, 4.4, -2], [-6, 1.4, 0.4]];   // sofá → luminária → estante → sofá
  const TS = [0.6, 1.8, 3.0, 4.2], T = { chora: 5.0, esfria: 6.4 };
  estadoCena = t => {
    const esfr = ss(t, T.esfria, T.esfria + 1.4);
    lava.position.y = mix(0.05, 1.1, ss(t, 0, 5)); const fria = esfr > 0.5; if ((lava.material.map === pedraTex) !== fria) { lava.material.map = fria ? pedraTex : lavaTex; lava.material.needsUpdate = true; } lava.material.emissiveIntensity = fria ? 0 : 0.12 * (1 - esfr * 2);
    golem.position.set(-2, 5.6, -6); golem.rosto(t > T.esfria ? 'feliz' : t > T.chora ? 'espanto' : 'raiva');
    gb[0].position.set(-2, 2.6, -6); gb[1].position.set(-4.4, 2.8, -6); gb[2].position.set(0.4, 2.8, -6);
    gb[1].rotation.z = -0.3 + (t < T.chora ? Math.sin(t * 5) * 0.3 : 0); gb[2].rotation.z = 0.3;
    let i = 0; while (i < 3 && t > TS[i + 1]) i++;
    const A = SAL[i], B = SAL[Math.min(i + 1, 3)], k = i < 3 ? ss(t, TS[i], TS[i] + 0.8) : 1, p = t < TS[0] ? SAL[0] : arco(A, B, k, 2.2);
    const fim = t > TS[3] + 0.8;
    pose(kid, { x: fim ? mix(-6, -3.6, ss(t, T.chora + 0.3, T.chora + 1.1)) : p[0], y: fim ? (t > T.chora + 1.1 ? 1.1 : 1.4) : p[1], z: fim ? -3.6 : p[2], rumo: fim ? 0.4 : (B[0] > A[0] ? Math.PI / 2 : -Math.PI / 2), t,
      ...(k > 0 && k < 1 ? { bE: 2.2, bD: 2.2, pE: 0.6, pD: -0.4, rosto: 'foco' } : { bE: fim && t > T.esfria ? 2.3 : 0.2, bD: 0.2, rosto: fim && t > T.esfria ? 'festa' : 'foco' }) });
    steve.position.set(kid.g.position.x + 0.8, kid.g.position.y, kid.g.position.z + 0.2); steve.rotation.z = t > T.esfria ? Math.sin(t * 8) * 0.3 : 0;
    pros.forEach(({ b, x }, j) => pose(b, { x, y: 1.6, z: 1, rumo: -0.4, t, bE: 2 + Math.sin(t * 6 + j) * 0.2, bD: 2, rosto: 'espanto' }));
    camPadrao(t, { az: mix(-6, 8, inOut(t / DUR)), el: 16, dist: mix(23, 19, inOut(t / DUR)), alvo: [0, 3, -1.5], fov: 44 });
  };
  sobreCena = (ctx, t) => {
    painel(ctx, 'LAVA RISES IN', `${Math.max(0, 10 - Math.floor(t * 2))}`);
    TS.slice(1).forEach(ts => { const q = naTela(camera, W, H, [kid.g.position.x, kid.g.position.y + 3.4, kid.g.position.z]); const k = seg(t, ts - 0.2, 0.5); if (k > 0 && k < 1) txt(ctx, 'BOING!', q.x, q.y - k * 60 * S, { tam: 70, lw: 12, cor: '#FFD21F', alfa: 1 - k }); });
    if (t > T.chora) { const q = naTela(camera, W, H, [-2, 8.4, -6]); txt(ctx, '"hi?"', q.x, q.y, { tam: 64, lw: 12 }); }
    if (t > T.esfria + 0.6) faixa(ctx, 'LAVA COOLED!', outBack(seg(t, T.esfria + 0.6, 0.4), 1.8), { cor: '#9FDBFF', borda: '#1E2A5A' });
  };
}

if (CENA === 'topo') {
  // topo da torre: o Banhammer gigante; a meia pula, sobe pelo braço e aperta o botão vermelho UNBAN ALL
  ilha(0, 0, 0, 26, 20, '#2B2340');
  for (let i = 0; i < 24; i++) { const a = i / 24 * 6.283; scene.add(caixa(0.5, 0.5, 0.5, i % 2 ? '#FF5DB1' : '#36C8FF', Math.cos(a) * 12, 0.25, Math.sin(a) * 9, 0.02)); }
  const robo = new THREE.Group(); scene.add(robo); robo.position.set(-3, 0, -4);
  robo.add(caixa(5, 5, 3, '#8E9DAD', 0, 5.5, 0, 0.07), caixa(1.6, 3, 1.6, '#6B7A8A', -1.4, 1.5, 0, 0.05), caixa(1.6, 3, 1.6, '#6B7A8A', 1.4, 1.5, 0, 0.05), caixa(1.5, 1.5, 1.5, '#E8403A', 0, 6, 1.6, 0.04));
  const cab = blocoRosto(3, 2.4, 2.4, '#B9C4D0', ['raiva', 'espanto']); cab.position.set(0, 9.3, 0); robo.add(cab);
  const braco = caixa(7, 1.2, 1.2, '#6B7A8A', 6, 6.8, 0.6, 0.05); robo.add(braco);
  const martelo = new THREE.Group(); martelo.add(caixa(0.6, 4, 0.6, '#5A3A24', 0, 0, 0, 0.04), caixa(3.2, 2, 2, '#FFD21F', 0, 2.4, 0, 0.06)); martelo.position.set(-4.5, 7, 1.8); robo.add(martelo);
  const painelB = caixa(2.6, 2.6, 2.2, '#3A4256', 7, 1.3, 1.5, 0.05); scene.add(painelB);
  const botao = caixa(1.4, 0.5, 1.4, '#FF2A2A', 7, 2.85, 1.5, 0.04); scene.add(botao);
  const kid = boneco('noob'), steve = meia(1.3);
  const gente = Array.from({ length: 14 }, (_, i) => ({ b: boneco(N_PRO[i % 4]), x: -9 + (i % 7) * 3, z: 6 + Math.floor(i / 7) * 2.4, t0: 6.0 + i * 0.07 }));
  // caminho da meia: dois pulinhos no chão, sobe o braço (de x=2 a x=9, y=7.4), desce no painel e cai no botão
  const PTS = [[2.2, 0, 4.0, 0.8], [2.0, 0, 2.6, 1.5], [0.6, 7.4, -3.4, 2.6], [6.0, 7.4, -3.4, 3.9], [7, 3.1, 1.5, 4.9]];
  const T = { aperta: 4.9 };
  estadoCena = t => {
    let i = 0; while (i < PTS.length - 1 && t > PTS[i + 1][3]) i++;
    const A = i === 0 && t < PTS[0][3] ? [2.2, 0, 5.2] : PTS[i], B = PTS[Math.min(i + 1, PTS.length - 1)];
    const k = t < PTS[0][3] ? 0 : ss(t, A[3] ?? 0, (B[3] ?? 0)), p = arco(A, B, k, i === 1 ? 3 : 1.0);
    steve.position.set(...(t < T.aperta ? p : [7, 3.1 - 0.15 * ss(t, T.aperta, T.aperta + 0.1), 1.5])); steve.rotation.y = -0.4; steve.cano.rosto(t > T.aperta ? 'feliz' : 'espanto');
    botao.position.y = 2.85 - (t > T.aperta ? 0.3 : 0);
    const susto = t > T.aperta + 0.1;
    cab.rosto(susto ? 'espanto' : 'raiva'); robo.position.y = susto ? baque(t, T.aperta + 0.1, 0.25, 5, 8) : 0;
    martelo.rotation.z = susto ? mix(0, 1.4, ss(t, T.aperta + 0.2, T.aperta + 0.8)) : Math.sin(t * 2) * 0.12;
    pose(kid, { x: 1.4, z: 5.4, rumo: 0.5, t, bE: susto ? 2.3 : 0.2, bD: susto ? 2.3 : 0.2, rosto: susto ? 'festa' : 'espanto' });
    gente.forEach(({ b, x, z, t0 }, j) => { b.g.visible = t > t0; b.semNome = j > 1; const kk = pop(t, t0); b.g.scale.setScalar(Math.max(kk, 0.001)); pose(b, { x, z, rumo: 0.0, t, ...festa(t, t0 + j * 0.05) }); b.g.scale.setScalar(Math.max(kk, 0.001)); });
    camPadrao(t, { az: mix(-10, 6, inOut(t / DUR)), el: mix(10, 14, t / DUR), dist: mix(17, 27, ss(t, 5.2, 6.6)), alvo: [2, mix(4.6, 3.6, ss(t, 5, 6)), 0], fov: 46 });
    window.__flash = t >= T.aperta ? Math.exp(-(t - T.aperta) * 5) : 0;
  };
  sobreCena = (ctx, t) => {
    const f = window.__flash || 0; if (f > 0.01) { ctx.fillStyle = `rgba(255,240,250,${0.6 * f})`; ctx.fillRect(0, 0, W, H); }
    const q = naTela(camera, W, H, [-3, 12.2, -4]); txt(ctx, 'BANHAMMER  LV 100', q.x, q.y, { tam: 46, lw: 10, cor: '#FF6B6B' });
    const qb = naTela(camera, W, H, [7, 4.6, 1.5]); if (t < T.aperta) txt(ctx, 'UNBAN ALL', qb.x, qb.y, { tam: 40, lw: 9, cor: '#FFD21F' });
    painel(ctx, 'DAMAGE', '0');
    faixa(ctx, 'UNBAN ALL!', outBack(seg(t, T.aperta + 0.15, 0.4), 1.8), { cor: '#7CFF6B', borda: '#0F4A1A' });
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
