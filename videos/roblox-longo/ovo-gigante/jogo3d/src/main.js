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

const DURS = { cresce: 8, abelha: 7, formigas: 7, rola: 7.5, mar: 7, chefe: 7.5, zoom: 7, volta: 7.5, dino: 8, come: 6.5, cortador: 8 };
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


// ---------------------------------------------------------------- o ovo que "cresce"
const TOALHA = ['formigas', 'chefe', 'dino', 'zoom', 'volta'].includes(CENA), SELVA = ['abelha', 'come', 'cortador'].includes(CENA), REAL = CENA === 'zoom' || CENA === 'volta';
ELENCO.mom = { pele: '#E8B88F', camisa: '#2E4A7A', calca: '#1F2A44', cabelo: '#3B2618', tipo: 'rabo', oculos: true, nome: 'Mom' };
ELENCO.dad = { pele: '#F0C49E', camisa: '#7FA37A', calca: '#3A4256', cabelo: '#5A3A24', tipo: 'curto', nome: 'Dad' };
const CORAL = '#FF5A3C', TURQ = '#2FE0D0', OURO3 = '#FFC81F', VD3 = '#7BE04A';
const liso = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.6, ...o });
const esfera = (r, mat, esp = 0.05) => comContorno(new THREE.Mesh(new THREE.SphereGeometry(r, 40, 28), typeof mat === 'string' ? fosco(mat) : mat), esp);
const cone = (r, h, n, cor, esp = 0.04) => comContorno(new THREE.Mesh(new THREE.ConeGeometry(r, h, n), fosco(cor)), esp);
const cil = (r0, r1, h, cor, esp = 0.06) => comContorno(new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, 40), typeof cor === 'string' ? fosco(cor) : cor), esp);
if (TOALHA || CENA === 'mar') { scene.fog.near = 90; scene.fog.far = 420; }
if (TOALHA) {
  const tx = canvasTex(256, 256, (g) => { g.fillStyle = '#FFF8F0'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#FF4A4A'; g.fillRect(0, 0, 128, 128); g.fillRect(128, 128, 128, 128); g.strokeStyle = 'rgba(160,40,40,.16)'; g.lineWidth = 3; for (let i = 8; i < 256; i += 16) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 256); g.moveTo(0, i); g.lineTo(256, i); g.stroke(); } });
  const q = REAL ? [13, 9, 5, 3.5] : [240, 240, 15, 15]; tx.repeat.set(q[2], q[3]);
  const m = new THREE.Mesh(new THREE.BoxGeometry(q[0], REAL ? 0.06 : 0.2, q[1]), new THREE.MeshStandardMaterial({ map: tx, roughness: 0.95 })); m.position.y = REAL ? 0.03 : -0.1; m.receiveShadow = true; scene.add(m);
}
if (!['mar', 'rola'].includes(CENA) && !(TOALHA && !REAL)) scene.add(chao);
const ovoTex = canvasTex(1024, 512, (g, w, h) => {
  g.fillStyle = CORAL; g.fillRect(0, 0, w, h); const r = mulberry32(12); g.strokeStyle = DS.contorno; g.lineWidth = 8;
  for (let i = 0; i < 27; i++) { const x = (i % 9) * 113 + 30 + r() * 46, y = 130 + Math.floor(i / 9) * 116 + r() * 40, q = 20 + r() * 20; g.fillStyle = [TURQ, '#FFD21F', TURQ, '#FFF1C2'][i % 4]; g.beginPath(); g.ellipse(x, y, q, q, 0, 0, 6.3); g.fill(); g.stroke(); }
}, { repetir: false });
// decalque na frente (+z) do ovo: pedaço de esfera um pouco maior, com fundo transparente
function decal(draw, pa, ta, tam = 1.015, wpx = 512, hpx = 512) { const t = canvasTex(wpx, hpx, draw, { repetir: false }); return new THREE.Mesh(new THREE.SphereGeometry(tam, 32, 24, Math.PI / 2 - pa / 2, pa, Math.PI / 2 - ta[0], ta[1]), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: 0.5 })); }
const CARA = [[52, 170], [84, 138], [112, 160], [148, 122], [182, 154], [214, 128], [256, 172], [238, 206], [262, 240], [222, 262], [192, 306], [152, 288], [108, 308], [84, 258], [44, 240], [66, 206]];
function caraOvo(g, w, h) { // a mesma cara do desenho 2D (miniatura)
  const k = w / 260; g.scale(k, k); g.translate(-22, -84); g.lineJoin = g.lineCap = 'round'; const cam = () => { g.beginPath(); CARA.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); };
  cam(); g.strokeStyle = '#FFF1C2'; g.lineWidth = 20; g.stroke(); g.fillStyle = VD3; g.fill(); g.strokeStyle = DS.contorno; g.lineWidth = 9; g.stroke();
  [[108, 1], [196, -1]].forEach(([x, s]) => { g.fillStyle = '#FFF04A'; g.lineWidth = 8; g.beginPath(); g.arc(x, 196, 32, 0, 6.3); g.fill(); g.stroke(); g.fillStyle = DS.contorno; g.beginPath(); g.ellipse(x - 6, 200, 8, 22, 0, 0, 6.3); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x - 12, 188, 6, 0, 6.3); g.fill(); g.lineWidth = 12; g.beginPath(); g.moveTo(x - 36 * s, 152); g.lineTo(x + 30 * s, 172); g.stroke(); });
  g.fillStyle = '#FFFDF0'; g.lineWidth = 6; g.beginPath(); [[96, 242], [152, 254], [208, 242], [196, 264], [184, 250], [170, 272], [152, 256], [134, 272], [120, 250], [108, 264]].forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fill(); g.stroke();
}
const rebirth = on => (g, w, h) => { g.fillStyle = on ? '#39E07A' : '#A9A9BE'; g.strokeStyle = DS.contorno; g.lineWidth = 16; g.beginPath(); g.roundRect(14, 14, w - 28, h - 28, 50); g.fill(); g.stroke(); g.font = '74px "Luckiest Guy"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 16; g.strokeText('REBIRTH', w / 2, h / 2 + 4); g.fillStyle = '#fff'; g.fillText('REBIRTH', w / 2, h / 2 + 4); };
const solta = (w, h, d, c, x, y, z, esp) => { const g = caixa(w, h, d, c, 0, 0, 0, esp); g.position.set(x, y, z); return g; };
function ovo(botao = true) { // raio 1, base em y = 0
  const g = new THREE.Group(), giro = new THREE.Group(); giro.position.y = 1.26; giro.scale.set(1, 1.26, 1); g.add(giro); giro.add(comContorno(new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.4 })), 0.04));
  const cara = decal(caraOvo, 1.9, [0.62, 1.4]), bt = decal(rebirth(false), 0.95, [1.02, 0.3], 1.02, 512, 160), racha = decal((c, w) => { c.strokeStyle = DS.contorno; c.lineWidth = 22; c.lineCap = c.lineJoin = 'round'; [[[150, 20], [230, 120], [180, 220], [300, 290], [250, 390], [350, 480]], [[230, 120], [350, 90]], [[300, 290], [430, 250]]].forEach(p => { c.beginPath(); p.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke(); }); }, 1.0, [0.5, 1.0]);
  cara.visible = racha.visible = false; bt.visible = botao; giro.add(cara, bt, racha); scene.add(g); return { g, giro, cara, racha, bt };
}
function lamina(x, z, h, cor, tomba = 0, alvo = scene) { const g = new THREE.Group(), m = new THREE.Mesh(new THREE.ConeGeometry(h * 0.085, h, 4), fosco(cor)); m.geometry.translate(0, h / 2, 0); const mm = comContorno(m, 0.07); mm.scale.z = 0.4; g.add(mm); g.position.set(x, 0, z); g.rotation.set(tomba * 0.6, x * 3.1, tomba); g.tomba = tomba; alvo.add(g); return g; }
const VERDES = ['#4CC24E', '#6FDB5E', '#8BE873', '#3FB34A'];
function selva3(vao = 9, n = 150, prof = 60, frente = 4) { const r = mulberry32(21), L = []; for (let i = 0; i < n; i++) { const x = (r() - 0.5) * 90, z = -r() * prof + frente; if (Math.abs(x) < vao && z > -16) continue; L.push(lamina(x, z, 9 + r() * 10, VERDES[i % 4], (r() - 0.5) * 0.35)); } return L; }
function abelha(esc = 1) {
  const g = new THREE.Group(), c = new THREE.Group(); g.scale.setScalar(esc); g.add(c); scene.add(g); c.add(caixa(1.7, 1.5, 2.6, OURO3, 0, 0, 0, 0.06), caixa(1.76, 1.56, 0.42, '#2B2340', 0, 0, -0.2, 0.01), caixa(1.76, 1.56, 0.42, '#2B2340', 0, 0, -0.95, 0.01));
  const f = cone(0.28, 0.9, 6, '#2B2340', 0.02); f.rotation.x = -Math.PI / 2; f.position.z = -1.7; c.add(f);
  [-1, 1].forEach(s => { c.add(caixa(0.5, 0.56, 0.08, '#fff', s * 0.42, 0.2, 1.33, 0.04), caixa(0.24, 0.28, 0.05, '#2B2340', s * 0.38, 0.16, 1.38, 0.005), caixa(0.08, 0.7, 0.08, '#2B2340', s * 0.4, 1.0, 1.0, 0.01), caixa(0.22, 0.22, 0.22, '#2B2340', s * 0.4, 1.4, 1.05, 0.01), caixa(0.26, 0.16, 0.05, '#FF8FB8', s * 0.62, -0.28, 1.34, 0.005)); [-0.6, 0, 0.6].forEach(z => c.add(caixa(0.14, 0.6, 0.14, '#2B2340', s * 0.5, -0.95, z, 0.01))); });
  const asa = s => { const a = new THREE.Group(), m = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 12), new THREE.MeshStandardMaterial({ color: '#DDF6FF', transparent: true, opacity: 0.82, roughness: 0.2 })); m.scale.set(1.3, 0.08, 0.62); m.position.x = s * 1.2; a.add(m); a.position.set(s * 0.4, 0.8, 0); c.add(a); return a; };
  const aE = asa(-1), aD = asa(1), L = caixa(0.36, 0.1, 0.7, '#FF7AA0', 0, -0.36, 1.6, 0.03); L.visible = false; c.add(L);
  return { g, c, lingua: L, bate: t => { const k = Math.sin(t * 55) * 0.6; aE.rotation.z = -0.3 - k; aD.rotation.z = 0.3 + k; } };
}
function formiga(esc = 1) {
  const g = new THREE.Group(); g.scale.setScalar(esc); scene.add(g); const c = '#C94E38'; g.add(caixa(0.8, 0.7, 0.9, '#D65A40', 0, 0.8, 1.1, 0.05), caixa(0.55, 0.5, 0.6, c, 0, 0.75, 0.3, 0.05), caixa(0.95, 0.8, 1.3, '#B5402E', 0, 0.85, -0.75, 0.05));
  [-1, 1].forEach(s => { g.add(caixa(0.28, 0.3, 0.06, '#fff', s * 0.22, 0.92, 1.58, 0.03), caixa(0.13, 0.15, 0.04, '#2B2340', s * 0.2, 0.9, 1.62, 0.004)); const a = caixa(0.07, 0.6, 0.07, '#2B2340', s * 0.22, 1.4, 1.3, 0.01); a.rotation.x = 0.5; g.add(a); });
  const ps = [-1, 1].flatMap(s => [0.6, 0.2, -0.2].map(z => { const p = new THREE.Group(); p.position.set(s * 0.32, 0.7, z); const q = caixa(0.1, 0.8, 0.1, '#2B2340', s * 0.2, -0.35, 0, 0.01); q.rotation.z = s * 0.5; p.add(q); g.add(p); return p; }));
  return { g, anda: (t, f = 0) => ps.forEach((p, i) => { p.rotation.x = Math.sin(t * 16 + f + i * 2.1) * 0.5; }) };
}
// Nugget, ~5 de altura na escala 1: T-rex bebê de blocos, com a mandíbula que abre
function dino(esc = 1) {
  const g = new THREE.Group(), c = new THREE.Group(); g.scale.setScalar(esc); g.add(c); scene.add(g); const v2 = '#3FA832';
  c.add(caixa(2.2, 2.0, 1.8, VD3, 0, 1.9, 0, 0.07), caixa(1.5, 1.4, 0.1, '#E9FFB0', 0, 1.85, 0.9, 0.02)); [[0.8, -1.2, 1.5], [0.6, -2.0, 1.25], [0.36, -2.7, 1.1]].forEach(([s, z, y]) => c.add(caixa(s * 1.6, s * 1.4, 1.0, v2, 0, y, z, 0.05)));
  const cab = new THREE.Group(); cab.position.set(0, 2.9, 0.1); c.add(cab); const maxi = new THREE.Group(), mand = new THREE.Group(); mand.position.set(0, 0.35, -0.5); cab.add(maxi, mand);
  maxi.add(caixa(2.9, 1.5, 2.6, VD3, 0, 1.2, 0.3, 0.07), caixa(0.2, 0.14, 0.06, '#2B2340', -0.3, 1.0, 1.62, 0.01), caixa(0.2, 0.14, 0.06, '#2B2340', 0.3, 1.0, 1.62, 0.01)); mand.add(caixa(2.6, 0.5, 2.5, VD3, 0, -0.2, 0.9, 0.06), caixa(2.2, 0.08, 2.1, '#A80C3A', 0, 0.07, 0.95, 0.01), caixa(1.1, 0.14, 1.5, '#FF7A90', 0, 0.14, 1.0, 0.03)); maxi.add(caixa(2.4, 0.08, 2.2, '#7A1E2B', 0, 0.43, 0.35, 0.01));
  const ol = [-1, 1].map(s => { const o = new THREE.Group(); o.position.set(s * 0.82, 1.6, 1.62); o.add(caixa(0.86, 0.9, 0.08, '#FFF04A', 0, 0, 0, 0.06), caixa(0.24, 0.66, 0.06, '#2B2340', -s * 0.08, 0, 0.06, 0.005), caixa(0.16, 0.16, 0.05, '#fff', -s * 0.2, 0.22, 0.09, 0.002)); const so = caixa(1.0, 0.18, 0.12, '#2B2340', 0, 0.56, 0.06, 0.01); so.rotation.z = s * 0.28; o.add(so); maxi.add(o); o.so = so; return o; });
  const dt = (x, y, z, vira, al) => { const d = cone(0.2, 0.5, 4, '#FFFDF0', 0.03); if (vira) d.rotation.x = Math.PI; d.position.set(x, y, z); al.add(d); }; [-1.1, -0.55, 0, 0.55, 1.1].forEach(x => { dt(x, 0.25, 1.48, true, maxi); dt(x * 0.9, 0.25, 1.95, false, mand); });
  const casca = comContorno(new THREE.Mesh(new THREE.SphereGeometry(1.15, 28, 14, 0, 6.2832, 0, 1.5), new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.5, side: THREE.DoubleSide })), 0.05); casca.position.set(0, 1.8, 0); maxi.add(casca);
  const bra = s => { const b = new THREE.Group(); b.position.set(s * 1.15, 2.3, 0.7); b.add(caixa(0.36, 0.36, 0.9, VD3, 0, 0, 0.35, 0.04)); c.add(b); return b; }, per = s => { const p = new THREE.Group(); p.position.set(s * 0.65, 1.1, 0); p.add(caixa(0.8, 1.0, 0.9, v2, 0, -0.45, 0, 0.05), caixa(0.9, 0.3, 1.3, v2, 0, -0.93, 0.25, 0.04)); c.add(p); return p; };
  const D = { g, c, cab, maxi, mand, ol, bE: bra(-1), bD: bra(1), pE: per(-1), pD: per(1), abre: k => { mand.rotation.x = k * 0.75; maxi.rotation.x = -k * 0.3; }, bravo: k => ol.forEach((o, i) => { o.so.rotation.z = (i ? 1 : -1) * mix(-0.15, 0.34, k); }), anda: (t, v = 8) => { D.pE.rotation.x = Math.sin(t * v) * 0.6; D.pD.rotation.x = -Math.sin(t * v) * 0.6; c.position.y = Math.abs(Math.sin(t * v)) * 0.25; c.rotation.z = Math.sin(t * v) * 0.05; D.bE.rotation.x = Math.sin(t * 14) * 0.3; D.bD.rotation.x = -Math.sin(t * 14) * 0.3; } };
  return D;
}
function bolo3(x, y, z, r, h) { const g = new THREE.Group(); g.position.set(x, y, z); scene.add(g); const a = cil(r, r, h, '#F6C98A', 0.06 * r / 2); a.position.y = h / 2; const b = cil(r * 1.04, r * 1.06, h * 0.35, '#FF8FC8', 0.06 * r / 2); b.position.y = h * 0.9; const p = cil(r * 1.35, r * 1.35, h * 0.06, '#F4F2FA', 0.04 * r / 2); const v = cil(r * 0.09, r * 0.09, h * 0.8, '#7FF3FF', 0.03 * r / 2); v.position.y = h * 1.45; const f = cone(r * 0.1, h * 0.35, 8, '#FFB02E', 0.02 * r); f.position.y = h * 2.02; g.add(p, a, b, v, f); const k = mulberry32(6); for (let i = 0; i < 16; i++) { const q = k() * 6.28, d = k() * r * 0.9 + r * 0.1; const s = solta(r * 0.16, r * 0.05, r * 0.05, ['#FFD21F', '#36C8FF', '#39E07A', '#fff'][i % 4], Math.cos(q) * d * 0.95, h * 1.09, Math.sin(q) * d * 0.95, 0.008 * r); s.rotation.y = q * 3; g.add(s); } return g; }
function jarra3(x, z, r, h) { const g = new THREE.Group(); g.position.set(x, 0, z); scene.add(g); const l = cil(r * 0.9, r * 0.8, h * 0.72, '#FFD92E', 0.02 * r); l.position.y = h * 0.4; const v = new THREE.Mesh(new THREE.CylinderGeometry(r * 1.02, r * 0.9, h, 40, 1, true), new THREE.MeshStandardMaterial({ color: '#E8FBFF', transparent: true, opacity: 0.4, side: THREE.DoubleSide, roughness: 0.1 })); v.position.y = h / 2; const a = new THREE.Mesh(new THREE.TorusGeometry(h * 0.26, r * 0.12, 10, 24), fosco('#DDF6FF')); a.position.set(r * 1.2, h * 0.5, 0); const t = new THREE.Mesh(new THREE.TorusGeometry(r * 1.02, r * 0.06, 8, 40), fosco('#fff')); t.rotation.x = Math.PI / 2; t.position.y = h; g.add(l, v, a, t); [[-0.3, 0.1, 0.3], [0.3, -0.2, 0.8]].forEach(([a1, b1, c1]) => { const q = solta(r * 0.55, r * 0.55, r * 0.55, '#E6FAFF', a1 * r, h * 0.78, b1 * r, 0.02 * r); q.rotation.set(0.3, c1, 0.2); g.add(q); }); return g; }
const gritam = (t, i = 0) => ({ bE: 2.4 + Math.sin(t * 16 + i) * 0.25, bD: 2.4 + Math.cos(t * 16 + i) * 0.25, rosto: 'espanto' });
const treme = (t, t0, f = 0.2, d = 0.45) => t > t0 && t < t0 + d ? Math.sin(t * 60) * f * (1 - (t - t0) / d) : 0;
const gente4 = (sem = []) => ['rewind', 'mia', 'oops', 'inverted'].filter(q => !sem.includes(q)).map(q => { const b = boneco(q); b.semNome = true; return b; });

if (CENA === 'cresce') {
  // abertura: o mesmo ovo em quatro tamanhos; no último, a casca quebra e alguém espia
  arvore(-15, -14, 1.5); arvore(15, -20, 1.6); arvore(-24, -22, 2); cerca(-30, 30, -24); casa(-9, -34, '#FFF1D0', '#E8604C', 1.9, 0.2);
  const O = ovo(), kid = boneco('rewind'); kid.semNome = true; const T = [0, 1.6, 3.2, 4.8], R = [0.42, 1.7, 3.6, 8.2], ESPIA = 6.3;
  estadoCena = t => {
    const n = T.filter(x => t >= x).length - 1, r = n ? mix(R[n - 1], R[n], outBack(seg(t, T[n], 0.35), 1.6)) : R[0]; O.g.scale.setScalar(r); O.g.position.set(1.3 + r * 0.95, 0, -r * 0.55); O.g.rotation.z = treme(t, T[n], 0.05); O.g.rotation.y = -0.22; O.cara.visible = t > ESPIA; if (t > ESPIA) { const k = outBack(seg(t, ESPIA, 0.25), 1.5); O.g.position.y = Math.sin(k * 3.1) * 0.3; O.g.rotation.z = Math.sin(t * 30) * 0.008; }
    pose(kid, { x: -0.3 - n * 0.35, z: 1.6 + n * 0.5, t, rumo: t > ESPIA ? 0.25 : 0.7, ...(t > ESPIA ? gritam(t) : n === 0 ? { bD: 1.4, bE: 0.2, rosto: 'feliz' } : n < 3 ? { bE: 2.3, bD: 2.3, rosto: 'festa' } : { bE: 1.2, bD: 1.2, rosto: 'espanto' }) });
    const z = [6.2, 10, 15.5, 31][n], z0 = [6.2, 6.2, 10, 15.5][n], k = outCubic(seg(t, T[n], 0.5)); camPadrao(t, { az: mix(-8, 8, t / DUR), el: mix(7, 4, t / DUR), dist: mix(z0, z, k) - (t > ESPIA ? ss(t, ESPIA, DUR) * 4 : 0), alvo: [mix([0.6, 0.6, 1.4, 2.6][n], [0.6, 1.4, 2.6, 5.6][n], k) + treme(t, T[n]), mix([1.8, 1.8, 2.4, 4.0][n], [1.8, 2.4, 4.0, 9.4][n], k), -1], fov: 48 });
  };
  sobreCena = (ctx, t) => { const n = T.filter(x => t >= x).length - 1; if (t < ESPIA) faixa(ctx, 'LEVEL ' + [1, 25, 50, 100][n], outBack(seg(t, T[n] + 0.05, 0.25), 2), { y: 150, tam: 130, cor: n === 3 ? '#FFD21F' : '#fff', borda: n === 3 ? '#5B2A0A' : '#2B2340' }); };
}
if (CENA === 'abelha') {
  // a "selva": a abelha desce do céu, todos correm e o Oops fica
  selva3(8, 170, 62, 3); const B = abelha(1.5), G = gente4(), POUSA = 4.6; const g0 = caixa(3.4, 34, 3.4, '#FF8A1F', -17, 15, -26, 0.12), gp = cone(2.4, 6, 4, '#FFA84A', 0.1); gp.position.set(-17, 35, -26); gp.rotation.y = Math.PI / 4; scene.add(g0, gp);
  const O = ovo(); O.g.scale.setScalar(1.15); O.g.position.set(-4.6, 0, -2.6);
  estadoCena = t => {
    B.bate(t); const a = inOut(seg(t, 0.2, 2.0)), b = inOut(seg(t, 2.4, POUSA - 2.4)); B.g.position.set(mix(mix(9, -5, a), 4.6, b), mix(mix(13, 5.4, a), 2.9, b) + Math.sin(t * 6) * 0.2, mix(mix(-16, 1, a), 1.6, b)); B.g.rotation.y = mix(mix(-0.9, -0.5, a), -0.95, b); B.g.rotation.x = 0.15 * (1 - b); B.lingua.visible = t > POUSA + 0.5; B.lingua.scale.z = 1 + Math.sin(t * 12) * 0.4;
    G.forEach((b1, i) => { const f = seg(t, 1.3 + i * 0.1, 3), run = t > 1.3 + i * 0.1; if (b1.quem === 'oops') return pose(b1, { x: 2.4, z: 2.2, t, rumo: t < 1.4 ? Math.PI * 0.9 : 0.05, rosto: t > POUSA + 1.2 ? 'festa' : 'espanto', bE: 0.3, bD: 0.3 + Math.sin(t * 8) * 0.2 });
      const s = [-1, 0, 0, 1][i]; pose(b1, { x: [-2.6, -0.8, 0, 5][i] + s * f * 7 - (i === 1 ? f * 4 : 0), z: [1.4, 2.6, 0, 1.6][i] + f * 4.5, t, rumo: run ? (s || -0.6) * 0.9 : Math.PI, ...(run ? { ...corre(t, 13), ...gritam(t, i) } : { rosto: 'feliz' }) }); });
    camPadrao(t, { az: mix(-14, 12, inOut(t / DUR)), el: mix(6, 9, t / DUR), dist: mix(15, 11.5, inOut(seg(t, 2.6, 3))), alvo: [mix(0, 1.8, ss(t, 2.6, 4.6)), mix(3.8, 3.0, ss(t, 2.6, 4.6)), 0], fov: 52 });
  };
}
if (CENA === 'formigas') {
  // o "deserto" macio: cem formigas levam o ovo em fila, com o Rewind atrás
  bolo3(-46, 0, -90, 18, 20); jarra3(40, -96, 12, 30); const O = ovo(); O.g.scale.setScalar(1.75); const F = Array.from({ length: 26 }, (_, i) => formiga(0.95)), kid = boneco('rewind'), m = boneco('mia'), op = boneco('oops'); kid.semNome = m.semNome = op.semNome = true;
  estadoCena = t => {
    const x = -5 + t * 3.0; O.g.position.set(x, 1.1 + Math.abs(Math.sin(t * 8)) * 0.14, 0); O.g.rotation.z = Math.sin(t * 8) * 0.06;
    F.forEach((f, i) => { const sob = i < 8, px = sob ? x - 1.8 + (i % 4) * 1.25 : x - 5.2 - Math.floor((i - 8) / 2) * 3.1, fr = i >= 18; f.g.position.set(fr ? x + 4.4 + Math.floor((i - 18) / 2) * 3.1 : px, Math.abs(Math.sin(t * 16 + i)) * 0.05, sob ? (i < 4 ? -0.8 : 0.8) : (i % 2 ? 0.85 : -0.85)); f.g.rotation.y = Math.PI / 2; f.anda(t, i); });
    pose(kid, { x: x - 3.4, z: 3.4, t, rumo: 1.35, ...corre(t, 13), bE: 2.2, bD: 1.7, rosto: 'raiva' }); pose(op, { x: x + 1.2, z: 3.6 + Math.sin(t) * 0.2, t, rumo: 1.2, ...corre(t, 13), ...festa(t, 0), y: 0 }); pose(m, { x: x - 5.8, z: 4.6, t, rumo: 1.3, ...corre(t, 12), rosto: 'espanto' });
    camPadrao(t, { az: mix(-24, 16, inOut(t / DUR)), el: mix(12, 8, t / DUR), dist: mix(13, 15.5, t / DUR), alvo: [x - 0.4, 2.2, 0], fov: 50 });
  };
}
if (CENA === 'rola') {
  // Candy Mountain: o ovo desce a cobertura com o Rewind correndo em cima, e voa da borda
  const pink = fosco('#FF8FC8'), BORDA = 5.6; const chaoV = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshStandardMaterial({ map: gramaTex, roughness: 0.95 })); chaoV.rotation.x = -Math.PI / 2; chaoV.position.y = -40; scene.add(chaoV);
  const ram = caixa(90, 3, 34, pink, 0, 0, 0, 0.1); ram.rotation.z = -0.3; ram.position.set(-42.5, 11.2, 0); scene.add(ram); const ram2 = caixa(88, 20, 32, '#F6C98A', 0, 0, 0, 0.1); ram2.rotation.z = -0.3; ram2.position.set(-45.6, 0.6, 0); scene.add(ram2);
  const h = x => 11.2 - (x + 42.5) * 0.3093 + 1.57; { const r = mulberry32(9); for (let i = 0; i < 70; i++) { const x = -84 + r() * 82, z = (r() - 0.5) * 32; if (Math.abs(z) < 3.4) continue; const s = solta(1.7, 0.55, 0.55, ['#FFD21F', '#36C8FF', '#39E07A', '#fff', '#B58CE8'][i % 5], x, h(x) + 0.1, z, 0.05); s.rotation.set(0, r() * 6, -0.2); scene.add(s); } }
  const mr = new THREE.Mesh(new THREE.PlaneGeometry(260, 260), fosco('#FFD92E')); mr.rotation.x = -Math.PI / 2; mr.position.set(80, -18, 0); scene.add(mr);
  const O = ovo(false), piv = new THREE.Group(); scene.add(piv); piv.add(O.g); O.g.position.y = -1.26; const kid = boneco('rewind'); kid.semNome = true; const R = 3.3;
  estadoCena = t => {
    const k = Math.min(1, t / BORDA), x = t < BORDA ? mix(-62, -1, k * k * 0.5 + k * 0.5) : -1 + (t - BORDA) * 17, v = t - BORDA, y = t < BORDA ? h(x) + R * 1.06 + Math.abs(Math.sin(t * 7)) * 0.35 : h(-1) + R * 1.06 + v * 7 - v * v * 9;
    piv.position.set(x, y, 0); piv.scale.setScalar(R); piv.rotation.z = -(x + 62) / R * 0.95; piv.rotation.y = 0;
    pose(kid, { x: x + 0.2, z: 0.2, y: y + R * 1.12 + (v > 0 ? v * 2.2 : 0), t, rumo: 1.2, ...corre(t, 17), ...gritam(t), inclina: v > 0 ? -v * 1.2 : -0.12 });
    camPadrao(t, { az: mix(-30, 14, inOut(t / DUR)), el: mix(9, 3, inOut(t / DUR)), dist: mix(17, 22, k), alvo: [x + 2.5, y + 1.8, 0], fov: 52 });
  };
}
if (CENA === 'mar') {
  // o mar amarelo: o ovo deitado vira navio; o iceberg é um cubo perfeito
  const ag = canvasTex(256, 256, (g, w, hh) => { g.fillStyle = '#FFE21A'; g.fillRect(0, 0, w, hh); g.strokeStyle = '#FFF3A8'; g.lineWidth = 6; g.lineCap = 'round'; const r = mulberry32(2); for (let i = 0; i < 12; i++) { const x = r() * w, y = r() * hh; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 24 + r() * 26, y); g.stroke(); } for (let i = 0; i < 6; i++) { g.beginPath(); g.arc(r() * w, r() * hh, 8 + r() * 8, 0, 6.3); g.stroke(); } }); ag.repeat.set(26, 26);
  const s = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ map: ag, color: '#FFF04A', roughness: 1, envMapIntensity: 0.6, emissive: '#C8B400', emissiveIntensity: 0.3 })); s.rotation.x = -Math.PI / 2; scene.add(s);
  const vidro = new THREE.Mesh(new THREE.CylinderGeometry(80, 80, 60, 48, 1, true), new THREE.MeshStandardMaterial({ color: '#DDF8FF', transparent: true, opacity: 0.35, side: THREE.DoubleSide, roughness: 0.1 })); vidro.position.y = 16; scene.add(vidro); const bd = new THREE.Mesh(new THREE.TorusGeometry(80, 2, 10, 80), fosco('#fff')); bd.rotation.x = Math.PI / 2; bd.position.y = 46; scene.add(bd);
  const lim = cil(16, 16, 2, '#FFE04A', 0.2), lm2 = cil(13, 13, 2.2, '#FFF6A8', 0.01); lim.rotation.x = lm2.rotation.x = Math.PI / 2; lim.position.set(-34, 2, -50); lm2.position.set(-34, 2, -49.8); scene.add(lim, lm2);
  const O = ovo(), piv = new THREE.Group(), G = gente4(['inverted']), inv = boneco('inverted'); inv.semNome = true; piv.add(O.g); O.g.position.y = -1.26; scene.add(piv); const Y = esfera(1, liso(OURO3, { metalness: 0.35, roughness: 0.25 }), 0.05); Y.scale.set(1.3, 1, 1); scene.add(Y);
  const gelo = caixa(1, 1, 1, liso('#CFF3FF', { transparent: true, opacity: 0.88, roughness: 0.1 }), 0, 0, 0, 0.02); scene.add(gelo); const BATE = 4.4;
  estadoCena = t => {
    ag.offset.set(t * 0.05, t * 0.02); const on = Math.sin(t * 2) * 0.2, q = treme(t, BATE, 0.5, 0.7); piv.position.set(q - 1.5, 0.9 + on, 0); piv.scale.setScalar(3.1); piv.rotation.set(Math.sin(t * 1.4) * 0.04, 0, Math.PI / 2 + Math.sin(t * 1.7) * 0.05); O.racha.visible = t > BATE;
    G.forEach((b, i) => { const medo = t > 2.2; pose(b, { x: -3.6 + i * 2.0 + q, z: 0.2, y: 3.75 + on - Math.abs(i - 1) * 0.35, t, rumo: medo ? 0.9 : Math.sin(t + i) * 0.4, ...(medo ? gritam(t, i) : { rosto: 'feliz', bE: 0.3, bD: 0.9 + Math.sin(t * 5 + i) * 0.3 }) }); });
    Y.position.set(-8.5 + t * 0.4, 0.3 + Math.sin(t * 2.4) * 0.15, 5); pose(inv, { x: Y.position.x, z: 5, y: Y.position.y + 0.85, t, rumo: 0.6, bE: 1.4, bD: 1.4, rosto: t > 2.6 ? 'espanto' : 'raiva' });
    const k = outCubic(seg(t, 1.6, BATE - 1.6)); gelo.position.set(mix(34, 8.2, k) + treme(t, BATE, 0.2), 3.2 + Math.sin(t) * 0.2, mix(-14, -0.6, k)); gelo.scale.setScalar(9); gelo.rotation.set(0.12, 0.5 + t * 0.06, 0.1);
    camPadrao(t, { az: mix(-20, 8, inOut(t / DUR)), el: mix(10, 6, t / DUR), dist: mix(16, 21, inOut(seg(t, 1.4, 2.6))), alvo: [mix(-1.5, 1.6, ss(t, 1.6, 4)) + q * 0.4, 3.2, 0], fov: 52 });
  };
  sobreCena = (ctx, t) => { if (t > BATE) faixa(ctx, 'CRUNCH!', outBack(seg(t, BATE, 0.3), 2) * (1 - ss(t, BATE + 1.5, BATE + 1.8)), { cor: '#fff', borda: '#1F5C8F', y: 180, tam: 150 }); };
}
if (CENA === 'chefe') {
  // o "chefão": dois tamancos rosa do tamanho de prédios; a turma ataca e um dedo os joga longe
  bolo3(-60, 0, -80, 22, 24); const pe = s => { const g = new THREE.Group(); scene.add(g); g.add(caixa(9, 60, 9, '#2E4A7A', 0, 39, 0, 0.16), caixa(7, 4, 7, '#E8B88F', 0, 7.4, 0, 0.14), caixa(11, 6, 16, '#FF5DB1', 0, 3.6, 3, 0.16), caixa(12, 1.4, 17, '#fff', 0, 0.7, 3, 0.12)); [[-3, 4], [0, 7], [3, 4]].forEach(([x, z]) => g.add(caixa(1.4, 0.3, 1.4, '#fff', x, 6.7, z, 0.04))); return g; };
  const P1 = pe(-1), P2 = pe(1), G = gente4(), O = ovo(); O.g.scale.setScalar(9); O.g.position.set(27, 0, -12); const dedo = new THREE.Group(); scene.add(dedo); dedo.add(caixa(3, 14, 3, '#E8B88F', 0, 7, 0, 0.12), caixa(8, 8, 7, '#E8B88F', 1, 16, 0, 0.12), caixa(9, 40, 8, '#2E4A7A', 1, 40, 0, 0.12), caixa(2.4, 1.6, 0.4, '#FF8FB8', 0, 1.6, 1.6, 0.05)); const A = 0.9, B = 2.1, ATQ = 3.0, VOA = 5.6;
  estadoCena = t => {
    const pa = (g, x, t0) => { const k = inOut(seg(t, t0 - 0.7, 0.7)); g.position.set(x, (1 - k) * 14, mix(-34, -9, k)); }; pa(P1, -8, A); pa(P2, 7, B); if (t > 4.4) P1.rotation.y = Math.sin(t * 20) * 0.01;
    G.forEach((b, i) => { const k = inOut(seg(t, ATQ + i * 0.08, 1.1)), v = t - VOA - i * 0.05, sx = -13 + i * 3.0, bat = t > ATQ + 1.2 && v < 0; if (v > 0) return pose(b, { x: sx - v * (5 + i * 3), z: 4 + v * 5, y: v * 15 - v * v * 8, t, rumo: v * 6, inclina: v * 5, ...gritam(t, i) });
      pose(b, { x: mix(-7 + i * 3.4, sx, k), z: mix(13, 4.2, k), t, rumo: Math.PI, ...(k > 0 && k < 1 ? { ...corre(t, 14), bE: 2.3, bD: 2.3 } : bat ? { bE: 1.2 + Math.sin(t * 22 + i) * 1.0, bD: 1.2 - Math.sin(t * 22 + i) * 1.0, inclina: 0.2 } : gritam(t, i)), rosto: 'raiva' }); });
    const d = outCubic(seg(t, VOA - 0.6, 0.5)), s = seg(t, VOA, 0.2); dedo.position.set(mix(4, -10, d) - s * 5, mix(50, 0.6, d), 5.4); dedo.rotation.z = -0.35 + s * 0.5; dedo.visible = t > VOA - 0.7 && t < VOA + 1.6;
    camPadrao(t, { az: mix(16, -14, inOut(t / DUR)), el: mix(2, 5, t / DUR), dist: mix(30, 27, t / DUR), alvo: [treme(t, A, 0.7) + treme(t, B, 0.7) + mix(0, -3.5, ss(t, 2.6, 4)), mix(11, 7, ss(t, 2.4, 3.6)), 0], fov: 56 });
  };
  sobreCena = (ctx, t) => { [[A, 'BOOM!'], [B, 'BOOM!']].forEach(([a, s]) => { if (t > a && t < a + 1) faixa(ctx, s, outBack(seg(t, a, 0.2), 2) * (1 - ss(t, a + 0.7, a + 0.95)), { cor: '#FF5A4E', borda: '#3A0A0A', y: 200, tam: 170 }); }); };
}
if (REAL) {
  // o jardim em tamanho de verdade: a câmera sai da turma minúscula e mostra o piquenique, a mãe e o pai
  bolo3(-1.6, 0.06, -1.4, 1.25, 1.05); jarra3(2.2, -1.2, 0.55, 1.6); casa(-10, -13, '#FFF1D0', '#E8604C', 1.7, 0.35); arvore(11, -13, 1.7); arvore(16, -8, 1.3); arvore(-19, -12, 1.8); cerca(-30, 30, -17);
  const loja = new THREE.Group(); scene.add(loja); loja.position.set(8.4, 0, -5); loja.rotation.y = -0.5; loja.add(caixa(5, 1.3, 1.4, '#C98A4B', 0, 0.65, 0, 0.05), caixa(0.2, 3.6, 0.2, '#8A5A33', -2.4, 1.8, -0.5, 0.03), caixa(0.2, 3.6, 0.2, '#8A5A33', 2.4, 1.8, -0.5, 0.03)); for (let i = 0; i < 6; i++) loja.add(caixa(0.9, 0.3, 2, i % 2 ? '#fff' : '#E8403A', -2.25 + i * 0.9, 3.6, 0, 0.04)); ['#FF8FB8', '#7FF3FF', '#B58CE8', '#FFA43A'].forEach((c, i) => { const e = esfera(0.28, c, 0.03); e.scale.y = 1.25; e.position.set(-1.7 + i * 1.1, 1.65, 0); loja.add(e); });
  const sap = new THREE.Group(); scene.add(sap); sap.position.set(5.0, 0.06, 2.6); sap.rotation.y = 0.6; sap.add(caixa(0.6, 0.16, 1.5, '#fff', 0, 0.08, 0, 0.03), caixa(0.56, 0.34, 1.4, '#3E8BFF', 0, 0.32, 0, 0.03), caixa(0.56, 0.36, 0.6, '#3E8BFF', 0, 0.62, -0.4, 0.03), caixa(0.4, 0.05, 0.1, '#fff', 0, 0.52, 0.15, 0.01), caixa(0.4, 0.05, 0.1, '#fff', 0, 0.52, 0.35, 0.01));
  const mom = boneco('mom', 1.45), dad = boneco('dad', 1.5), G = gente4(), O = ovo(false); mom.semNome = dad.semNome = true; const esp = new THREE.Group(); esp.add(caixa(0.1, 1.2, 0.1, '#2B2340', 0, 0.2, 0, 0.02), caixa(0.6, 0.7, 0.06, '#C9D3DE', 0, 1.1, 0, 0.03)); scene.add(esp);
  for (let i = 0; i < 60; i++) { const r = mulberry32(700 + i), a = r() * 6.28, d = 7.6 + r() * 9; lamina(Math.cos(a) * d, Math.sin(a) * d * 0.8, 0.5 + r() * 0.4, VERDES[i % 4], (r() - 0.5) * 0.4); }
  const MINI = 0.045, cx = 0.5, cz = 1.7, VOLTA = CENA === 'volta', PASSOS = [0.8, 1.6, 2.4, 3.2, 4.0, 4.8], ESC = [0.07, 0.13, 0.24, 0.42, 0.68, 1.0], D = VOLTA ? dino(0.14) : null;
  const luzP = LUZ.chave.shadow; if (luzP) luzP.normalBias = 0.02;
  estadoCena = t => {
    let e = MINI, n = -1; if (VOLTA) { n = PASSOS.filter(p => t >= p).length - 1; if (n >= 0) e = mix(n ? ESC[n - 1] : MINI, ESC[n], outBack(seg(t, PASSOS[n], 0.25), 1.8)); }
    G.forEach((b, i) => { b.g.visible = !(VOLTA && b.quem === 'inverted'); b.g.scale.setScalar(e); const sx = (i - 1.2) * 1.5 * e; pose(b, { x: cx + sx, z: cz + (i % 2) * 0.6 * e, y: 0.06, t, rumo: VOLTA ? 0 : 0.2 - i * 0.1, ...(VOLTA ? (n >= 5 ? festa(t, i * 0.07) : { bE: 2.4, bD: 2.4, rosto: 'festa' }) : gritam(t, i)) }); b.g.position.y = 0.06 + (b.g.position.y - 0.06) * e; });
    O.g.scale.setScalar(VOLTA ? 0.001 : 0.15); O.g.visible = !VOLTA; O.g.position.set(cx + 0.35, 0.06, cz - 0.28);
    pose(mom, { x: -4.6, z: 2.6, t, rumo: 1.25, bE: 0.4, bD: 1.9 + Math.sin(t * 5) * 0.25, rosto: 'raiva' }); esp.position.set(-4.4, 4.0 + Math.sin(t * 5) * 0.15, 1.2); pose(dad, { x: 7.2, z: -3.2, t, rumo: -0.5, bD: 1.1, rosto: 'feliz' }); if (D) { D.g.visible = n >= 5; D.g.position.set(cx + 1.0, 0.06, cz + 1.1); D.abre(Math.max(0, Math.sin(t * 6)) * 0.5); D.bravo(0); }
    if (VOLTA) { const k = n < 0 ? 0 : mix(n ? n / 6 : 0, (n + 1) / 6, outCubic(seg(t, PASSOS[n], 0.35))); camPadrao(t, { az: mix(-14, 8, t / DUR), el: mix(8, 10, k), dist: 0.62 * Math.pow(9.5 / 0.62, k), alvo: [cx, 0.06 + mix(0.07, 1.6, k * k), cz], fov: 50 }); }
    else { const k = inOut(seg(t, 1.0, 4.2)); camPadrao(t, { az: mix(-10, 12, inOut(t / DUR)), el: mix(6, 20, k), dist: 0.6 * Math.pow(17 / 0.6, k), alvo: [cx * (1 - k) + 0.6 * k, 0.06 + mix(0.07, 1.4, k * k), cz * (1 - k)], fov: 50 }); }
  };
  if (VOLTA) sobreCena = (ctx, t) => { const n = PASSOS.filter(p => t >= p).length - 1; if (n >= 0 && t < 5.8) faixa(ctx, 'LEVEL ' + [75, 50, 40, 25, 10, 1][n], outBack(seg(t, PASSOS[n], 0.15), 2), { y: 170, tam: 140, cor: '#39E07A', borda: '#0B3B1C' }); };
}
if (CENA === 'dino') {
  // nível 100: a casca voa, a Nugget sai e acha que é brincadeira de correr
  bolo3(40, 0, -120, 24, 26); jarra3(-46, -110, 13, 34); const O = ovo(false), D = dino(2.1), G = gente4(), ABRE = 1.3, SAI = 3.2, CORRE = 4.4; O.g.scale.setScalar(7.5);
  const tampa = comContorno(new THREE.Mesh(new THREE.SphereGeometry(1, 40, 16, 0, 6.2832, 0, 1.35), new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.5, side: THREE.DoubleSide })), 0.04), fundo = comContorno(new THREE.Mesh(new THREE.SphereGeometry(1, 40, 16, 0, 6.2832, 1.75, 1.4), new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.5, side: THREE.DoubleSide })), 0.04); [tampa, fundo].forEach(m => { m.scale.set(7.5, 9.4, 7.5); scene.add(m); });
  const cac = Array.from({ length: 22 }, () => { const c = cone(0.7, 1.2, 3, CORAL, 0.06); scene.add(c); return c; });
  estadoCena = t => {
    const ab = t > ABRE, v = t - ABRE; O.g.visible = !ab; O.racha.visible = t > 0.5; O.g.rotation.z = Math.sin(t * 34) * 0.02 * ss(t, 0.2, ABRE); O.g.position.z = -8; tampa.visible = fundo.visible = ab; fundo.position.set(0, 9.4, -8); tampa.position.set(v * 4, 9.4 + v * 22 - v * v * 9, -8 - v * 6); tampa.rotation.z = -v * 1.8; tampa.visible = ab && v < 3;
    const r = mulberry32(4); cac.forEach(c => { const a = r() * 6.28, q = 6 + r() * 12, u = 10 + r() * 12; c.visible = v > 0 && v < 1.8; c.position.set(Math.cos(a) * (4 + q * v), 9 + u * v - 12 * v * v, -8 + Math.sin(a) * (3 + q * v)); c.rotation.set(t * 6 + a, t * 5, a); });
    const sobe = outBack(seg(t, ABRE + 0.2, 0.7), 1.3), sai = inOut(seg(t, SAI, 0.9)), cr = Math.max(0, t - CORRE); D.g.visible = ab; D.g.position.set(0, mix(-4, 3.2, sobe) * (1 - sai) + Math.sin(sai * 3.14) * 3, -8 + sai * 7 + cr * 6); if (t > SAI) D.anda(t, 9); D.abre(t > CORRE ? 0.55 + Math.sin(t * 9) * 0.4 : t > ABRE + 1.1 ? 0.35 + Math.sin(t * 5) * 0.2 : 0.05); D.bravo(t > CORRE ? 1 : 0.2); D.cab.rotation.z = Math.sin(t * 2.4) * 0.08;
    G.forEach((b, i) => { const run = t > SAI + 0.5, f = Math.max(0, t - SAI - 0.5); pose(b, { x: -4.4 + i * 2.8, z: 5.5 + f * 5.4, t, rumo: run ? 0.1 * (i - 1.5) : Math.PI, ...(run ? { ...corre(t, 15), ...gritam(t, i), inclina: 0.2 } : t > 1 ? gritam(t, i) : { rosto: 'foco' }) }); });
    const zz = Math.max(0, t - SAI - 0.5) * 5.4; camPadrao(t, { az: mix(-12, 12, inOut(t / DUR)), el: mix(4, 7, t / DUR), dist: mix(27, 22, ss(t, 3, 5)), alvo: [treme(t, ABRE, 0.5), mix(8, 6, ss(t, 3, 5)), zz - 1], fov: 54 });
  };
  sobreCena = (ctx, t) => { if (t > ABRE) faixa(ctx, 'CRACK!', outBack(seg(t, ABRE, 0.25), 2) * (1 - ss(t, ABRE + 0.7, ABRE + 0.9)), { cor: '#FFD21F', y: 180, tam: 170 }); };
}
if (CENA === 'come') {
  // o Oops no chão, a bocona aberta, e o Inverted joga o ovo de chocolate de um milhão
  selva3(13, 170, 62, -4); const D = dino(2.0), op = boneco('oops'), inv = boneco('inverted'), kid = boneco('rewind'), m = boneco('mia'); [op, inv, kid, m].forEach(b => { b.semNome = true; }); const Y = esfera(0.75, liso(OURO3, { metalness: 0.35, roughness: 0.25 }), 0.05); Y.scale.y = 1.25; scene.add(Y); const JOGA = 2.7, CAI = 3.5;
  estadoCena = t => {
    const ch = inOut(seg(t, 0, 1.2)), fe = ss(t, CAI, CAI + 0.15), fel = t > CAI + 0.7; D.g.position.set(-1.5, fel ? Math.abs(Math.sin(t * 7)) * 1.1 : 0, mix(-16, -5.6, ch)); if (ch < 1) D.anda(t, 9); else if (!fel) { D.c.position.y = 0; D.c.rotation.z = 0; } D.c.rotation.x = 0.12 * ch * (1 - fe); D.abre(mix(0.4, 1.0, ch) * (1 - fe) + (fel ? 0.25 + Math.sin(t * 8) * 0.2 : 0)); D.bravo(1 - fe); D.cab.rotation.y = fel ? Math.sin(t * 5) * 0.15 : 0;
    pose(op, { x: -1.6, z: 2.8, y: 0.1, t, rumo: 0.1, pE: -1.4, pD: -1.2, inclina: -0.3, ...(fel ? { bE: 2.2, bD: 2.2, rosto: 'festa' } : gritam(t)) }); const e = outCubic(seg(t, 1.1, 0.6)); pose(inv, { x: mix(13, 2.6, e), z: 3.4, y: Math.sin(e * 3.14) * 1.2, t, rumo: mix(-1.4, Math.PI * 1.1, ss(t, 1.6, 2.0)), bD: t > JOGA - 0.3 && t < JOGA + 0.4 ? 2.9 : 1.5, bE: t > JOGA - 0.3 && t < JOGA + 0.4 ? 2.9 : 1.5, rosto: fel ? 'festa' : 'raiva' });
    const k = seg(t, JOGA, CAI - JOGA), p = k <= 0 ? [inv.g.position.x, inv.g.position.y + 3.4, 3.0] : arco([2.6, 3.4, 3.0], [-1.5, 7.4, -3.0], k, 1.6); Y.position.set(...p); Y.visible = t < CAI; Y.rotation.z = k * 7;
    pose(kid, { x: -9, z: 1.5, t, rumo: 0.9, ...(fel ? festa(t, CAI) : gritam(t)) }); pose(m, { x: 8.4, z: 0.6, t, rumo: -0.9, ...(fel ? festa(t, CAI) : gritam(t, 2)) });
    camPadrao(t, { az: mix(16, -10, inOut(t / DUR)), el: mix(4, 7, t / DUR), dist: mix(19, 17, t / DUR), alvo: [0, 4.6, -0.5], fov: 54 });
  };
  sobreCena = (ctx, t) => { if (t > CAI) faixa(ctx, 'GULP!', outBack(seg(t, CAI, 0.25), 2) * (1 - ss(t, CAI + 1.3, CAI + 1.6)), { cor: '#FFD21F', y: 170, tam: 160 }); };
}
if (CENA === 'cortador') {
  // o cortador de grama come a selva; a abelha leva o Rewind para cima e ele pula no botão REBIRTH
  const L = selva3(7, 150, 70, 8), G = gente4(['inverted']), B = abelha(1.5), kid = G[0], CT = new THREE.Group(); scene.add(CT); CT.add(caixa(26, 13, 18, '#E8403A', 0, 12, -9, 0.2), caixa(14, 8, 10, '#3A3F58', 0, 21, -9, 0.2), caixa(25, 2.4, 1.2, '#8E9DAD', 0, 5.6, 0.4, 0.14), caixa(5, 2.6, 0.4, '#FFF3A0', -7, 13, 0.3, 0.1), caixa(5, 2.6, 0.4, '#FFF3A0', 7, 13, 0.3, 0.1));
  const la = new THREE.Group(); la.position.set(0, 3.2, 1); CT.add(la); for (let i = 0; i < 4; i++) { const b = caixa(11, 0.6, 2, '#DDE5EE', 5.5 * 0, 0, 0, 0.1); b.rotation.y = i * Math.PI / 4; la.add(b); } const rd = [-1, 1].map(s => { const r = cil(6, 6, 3, '#2B2340', 0.15); r.rotation.z = Math.PI / 2; r.position.set(s * 15, 6, -8); CT.add(r); return r; });
  const tampa = comContorno(new THREE.Mesh(new THREE.SphereGeometry(1, 40, 16, 0, 6.2832, 0, 1.5), new THREE.MeshStandardMaterial({ map: ovoTex, roughness: 0.5, side: THREE.DoubleSide })), 0.03); tampa.scale.set(9, 12, 9); tampa.position.set(16, 0, 4); scene.add(tampa); const bt = new THREE.Group(); bt.position.set(16, 12.1, 4); scene.add(bt); const pl = canvasTex(512, 160, rebirth(true), { repetir: false }); bt.add(cil(2.4, 2.6, 1.0, '#39E07A', 0.1)); const pc = new THREE.Mesh(new THREE.PlaneGeometry(7.6, 2.4), new THREE.MeshBasicMaterial({ map: pl, transparent: true })); pc.position.set(0, -2.6, 7.6); pc.rotation.x = -0.5; bt.add(pc);
  const tiras = Array.from({ length: 34 }, (_, i) => { const c = caixa(0.5, 2.2, 0.16, VERDES[i % 4], 0, 0, 0, 0.04); scene.add(c); return c; }); const PEGA = 3.4, SOLTA = 5.6, CLIC = 6.5;
  estadoCena = t => {
    const z = mix(-58, -9, Math.min(1, t / 6)); CT.position.set(-3 + Math.sin(t * 40) * 0.08, 0, z); la.rotation.y = t * 40; rd.forEach(r => { r.rotation.x = t * 5; }); L.forEach(l => { const cor = l.position.z < z + 3 && Math.abs(l.position.x + 3) < 15; l.scale.y = cor ? 0.12 : 1; l.rotation.z = l.tomba + (Math.abs(l.position.z - z) < 12 ? Math.sin(t * 30 + l.position.x) * 0.08 : 0); });
    const r = mulberry32(3); tiras.forEach(c => { const q = (t * 1.5 + r()) % 1, a = r() * 3.14, v = 12 + r() * 16; c.position.set(-3 + Math.cos(a) * v * q, 4 + Math.sin(a) * v * q - q * q * 10, z + 5 + r() * 6 * q); c.rotation.set(t * 9, a, t * 7); });
    G.slice(1).forEach((b, i) => pose(b, { x: 1.5 + i * 2.8, z: mix(-6, 9, seg(t, 0, 5)), t, rumo: 0.15, ...(t < 5 ? corre(t, 15) : {}), ...gritam(t, i) }));
    B.bate(t); const s = inOut(seg(t, PEGA, SOLTA - PEGA)), ap = inOut(seg(t, 2.2, PEGA - 2.2)), kx = -1.6, kz = mix(-6, 4, seg(t, 0, PEGA)); B.g.position.set(mix(mix(20, kx, ap), 15, s), mix(mix(14, 4.6, ap), 21, s) + Math.sin(t * 7) * 0.2 + Math.max(0, t - SOLTA) * 4, mix(mix(6, kz, ap), 4, s)); B.g.rotation.y = mix(-1.4, 0.9, ss(t, PEGA - 0.2, PEGA + 0.4));
    const q = seg(t, SOLTA, CLIC - SOLTA); if (t < PEGA) pose(kid, { x: kx, z: kz, t, rumo: 0.1, ...corre(t, 15), ...gritam(t) }); else if (t < SOLTA) pose(kid, { x: B.g.position.x, y: B.g.position.y + 1.1, z: B.g.position.z, t, rumo: 0.9, pE: -1.2, pD: -1.2, bE: 2.4, bD: 1.2, rosto: 'festa' }); else pose(kid, { x: mix(15, 16, q), z: 4, y: mix(22, 12.7, q * q) + (q < 1 ? Math.sin(q * 3.14) * 2.4 : 0), t, rumo: 0.3 + q * 6.28, bE: 2.5, bD: 2.5, rosto: 'festa' });
    bt.scale.y = t > CLIC ? 0.45 : 1; const k = inOut(seg(t, PEGA - 0.2, 1.6)); camPadrao(t, { az: mix(mix(8, -8, t / DUR), -18, k), el: mix(5, 7, k), dist: mix(22, 25, k), alvo: [mix(0, 13, k) + treme(t, CLIC, 0.5), mix(6, 14, k), mix(0, 3, k)], fov: 56 });
  };
  sobreCena = (ctx, t) => { if (t > CLIC) { faixa(ctx, 'CLICK!', outBack(seg(t, CLIC, 0.2), 2), { cor: '#39E07A', borda: '#0B3B1C', y: 180, tam: 180 }); } };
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
