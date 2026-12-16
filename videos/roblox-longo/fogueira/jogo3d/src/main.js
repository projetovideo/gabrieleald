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

const DURS = { acampa: 7.5, lago: 7, bola: 7, arvores: 6.5, tiny: 8, choro: 7, riso: 7 };
const DUR = DURS[CENA];
const CEUS = { dia: ['#3E9BFF', '#9FD6FF', '#EAF7FF'], tempestade: ['#1E2238', '#353C5C', '#56607E'], alto: ['#2F7DF2', '#86C3FF', '#F4FAFF'] };
const ceuCor = { bola: ['#3D6FC2', '#8FC2F2', '#DCEEFF'], lago: ['#123A66', '#1F5C8F', '#3D86B8'], choro: ['#10142E', '#232C55', '#36406E'], tiny: ['#1A0B3E', '#3D2270', '#5E3A9A'], arvores: ['#2B0F4E', '#5E2F86', '#8A4FA8'], riso: ['#FF8A5B', '#FFC98A', '#FFE9C0'] }[CENA] || ['#120E3A', '#2E2470', '#4A3A96'];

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


// ---------------------------------------------------------------- a floresta da fogueira
const NEVE = CENA === 'bola', AGUA = CENA === 'lago', MOLHADO = CENA === 'choro';
if (CENA !== 'riso') { scene.environmentIntensity *= NEVE ? 0.62 : 0.6; LUZ.chave.intensity *= NEVE ? 0.6 : 0.42; LUZ.chave.color.set(NEVE ? '#DCEBFF' : '#9FB4FF'); LUZ.contra.intensity *= 0.7; }
if (!AGUA) { chao.material.color.set(MOLHADO ? '#3A5E78' : '#5A7FA8'); if (NEVE) { chao.material.map = null; chao.material.color.set('#F2F8FF'); } scene.add(chao); }
if (CENA !== 'riso') nuvens_cor();
function nuvens_cor() { scene.traverse(o => { if (o.isSprite && o !== sol) o.material.color.set(NEVE ? '#E6F2FF' : MOLHADO ? '#3A4470' : '#5B55A8'); }); if (!NEVE) { sol.material.color.set('#B8C4FF'); sol.material.opacity = MOLHADO ? 0 : 0.8; } }
const CORES_P = NEVE ? ['#5E9CC8', '#7FB4D8', '#4F8AB8'] : ['#2E8A6A', '#257558', '#3A9A78'];
function pinheiro(x, z, s = 1, cor = CORES_P[0], alvo = scene) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.scale.setScalar(s); g.add(caixa(0.8, 1.6, 0.8, '#6E4A3A', 0, 0.8, 0, 0.05));
  [[3.6, 2.4, 2.4], [2.9, 2.2, 3.9], [2.1, 2.2, 5.3]].forEach(([r, h, y]) => { const c = new THREE.Mesh(new THREE.ConeGeometry(r * 0.75, h, 4), fosco(cor)); c.rotation.y = Math.PI / 4; c.position.y = y; g.add(comContorno(c, 0.07)); });
  alvo.add(g); return g;
}
function mata(raio0 = 13, raio1 = 34, n = 70, vao = 0.5) { const r = mulberry32(17); for (let i = 0; i < n; i++) { const a = r() * 6.28, d = raio0 + r() * (raio1 - raio0); if (Math.cos(a) * d > 0 && Math.abs(Math.sin(a)) < vao) continue; if (NEVE && Math.cos(a) * d > -6) continue; if (Math.cos(a) * d > 3) continue; if (CENA === 'acampa' && Math.cos(a) < 0 && d < 24 && Math.abs(Math.sin(a) * d) < 5.5) continue; pinheiro(Math.sin(a) * d, Math.cos(a) * d, 1 + r() * 0.9, CORES_P[i % 3]); } }
const brasa = c => new THREE.MeshBasicMaterial({ color: c });
// fogueira: nt toras em cruz + chama de três cones que tremem; nivel 0..1.6 muda o tamanho e a luz
function fogueira(x = 0, z = 0, nt = 5) {
  const g = new THREE.Group(); g.position.set(x, 0, z); scene.add(g); g.toras = [];
  for (let i = 0; i < 9; i++) { const a = i / 9 * 6.28; g.add(caixa(0.62, 0.45, 0.5, i % 2 ? '#8E8CA6' : '#B0AEC4', Math.cos(a) * 1.55, 0.2, Math.sin(a) * 1.55, 0.04)); }
  for (let i = 0; i < nt; i++) { const c = caixa(2.3, 0.36, 0.36, '#8A5A33', 0, 0.3 + (i % 2) * 0.22, 0, 0.04); c.rotation.y = i * 1.257; g.add(c); g.toras.push(c); }
  const ch = new THREE.Group(); ch.position.y = 0.4; g.add(ch);
  const cs = [[0.95, 2.7, '#FF5A14'], [0.66, 1.95, '#FFA028'], [0.36, 1.2, '#FFF0A0']].map(([r, h, c], i) => { const m = new THREE.Mesh(new THREE.ConeGeometry(r, h, 7), brasa(c)); m.geometry.translate(0, h / 2, 0); m.position.z = i * 0.34; ch.add(m); return m; });
  const l = new THREE.PointLight('#FF9A3C', 0, 60, 1.3); l.position.set(0, 2.4, 1.2); g.add(l);
  g.nivel = (n, t) => { const f = 1 + Math.sin(t * 17) * 0.07 + Math.sin(t * 29) * 0.05; ch.visible = n > 0.02; ch.scale.set(n * (2 - f), n * f, n * (2 - f)); cs.forEach((m, i) => { m.rotation.z = Math.sin(t * (9 + i * 4) + i) * 0.1; }); l.intensity = 52 * n * f; };
  return g;
}
// Tiny, ~9 de altura: corpo de bloco com a cara desenhada na frente (a mesma do desenho 2D)
const caraTiny = e => canvasTex(512, 640, (g) => {
  g.fillStyle = '#6A4FD8'; g.fillRect(0, 0, 512, 640); g.lineCap = g.lineJoin = 'round';
  g.fillStyle = '#B9A8FF'; g.beginPath(); g.ellipse(256, 500, 165, 130, 0, 0, 6.3); g.fill();
  g.strokeStyle = '#8E78F0'; g.lineWidth = 12; [[170, 440], [300, 440], [235, 510], [160, 560], [310, 560]].forEach(([x, y]) => { g.beginPath(); g.arc(x + 20, y, 20, 0.3, 2.8); g.stroke(); });
  g.strokeStyle = DS.contorno; g.lineWidth = 15;
  [162, 350].forEach(x => {
    if (e === 'riso') { g.lineWidth = 20; g.beginPath(); g.arc(x, 170, 48, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); g.lineWidth = 15; return; }
    g.fillStyle = '#FFF8D0'; g.beginPath(); g.arc(x, 150, 66, 0, 6.3); g.fill(); g.stroke(); g.fillStyle = DS.contorno; g.beginPath(); g.arc(x, 158, e === 'medo' ? 24 : 42, 0, 6.3); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 16, 138, 15, 0, 6.3); g.arc(x - 14, 172, 8, 0, 6.3); g.fill(); });
  if (e === 'medo' || e === 'choro') { g.lineWidth = 20; g.beginPath(); g.moveTo(88, 90); g.lineTo(180, 56); g.moveTo(424, 90); g.lineTo(332, 56); g.stroke(); g.lineWidth = 15; }
  g.fillStyle = '#7A1E2B'; g.beginPath();
  if (e === 'riso') { g.moveTo(130, 235); g.quadraticCurveTo(256, 400, 382, 235); g.closePath(); } else if (e === 'feliz') { g.moveTo(150, 250); g.quadraticCurveTo(256, 340, 362, 250); g.closePath(); }
  else if (e === 'choro') { g.moveTo(150, 318); g.quadraticCurveTo(256, 190, 362, 318); g.closePath(); } else { g.moveTo(176, 290); g.lineTo(216, 266); g.lineTo(256, 290); g.lineTo(296, 266); g.lineTo(336, 290); g.lineTo(296, 300); g.lineTo(216, 300); g.closePath(); }
  g.fill(); g.stroke();
  if (e === 'riso' || e === 'feliz') { g.fillStyle = '#fff'; [[176, 250], [306, 250]].forEach(([x, y]) => { g.beginPath(); g.moveTo(x, y); g.lineTo(x + 16, y + 40); g.lineTo(x + 32, y); g.fill(); }); }
  g.fillStyle = 'rgba(255,122,160,.5)'; g.beginPath(); g.arc(70, 250, 28, 0, 6.3); g.arc(442, 250, 28, 0, 6.3); g.fill();
}, { repetir: false });
function tiny(esc = 1) {
  const g = new THREE.Group(), c = new THREE.Group(); g.scale.setScalar(esc); g.add(c); scene.add(g); const cor = '#6A4FD8', liso = fosco(cor), fr = fosco(cor).clone(), caras = Object.fromEntries(['feliz', 'medo', 'choro', 'riso'].map(e => [e, caraTiny(e)])); fr.map = caras.feliz; fr.color.set('#fff');
  const cp = comContorno(new THREE.Mesh(new THREE.BoxGeometry(5.6, 7, 4), [liso, liso, liso, liso, fr, liso]), 0.12); cp.position.y = 4.4; c.add(cp);
  for (let i = 0; i < 4; i++) [-1, 1].forEach(s => c.add(caixa(0.5, 0.8, 2.6, i % 2 ? '#8E78F0' : cor, s * 2.95, 2.4 + i * 1.25, 0, 0.06)));
  [-1, 1].forEach(s => { const h = new THREE.Mesh(new THREE.ConeGeometry(0.7, 2.4, 5), fosco('#FFE3B0')); h.position.set(s * 1.9, 8.8, 0); h.rotation.z = -s * 0.35; c.add(comContorno(h, 0.08)); c.add(caixa(1.7, 0.9, 2.2, '#5A40C4', s * 1.4, 0.5, 0.5, 0.08)); });
  const braco = s => { const b = new THREE.Group(); b.position.set(s * 2.9, 5.6, 0.6); b.add(caixa(1.2, 3.4, 1.3, '#7A60E4', s * 0.5, -1.5, 0, 0.08)); [-0.35, 0, 0.35].forEach(x => b.add(caixa(0.24, 0.5, 0.3, '#FFE3B0', s * 0.5 + x, -3.4, 0.4, 0.03))); c.add(b); return b; };
  g.bE = braco(-1); g.bD = braco(1); g.c = c;
  const u = new THREE.Group(); u.add(caixa(1.1, 1.2, 0.8, '#A0703F', 0, 0, 0, 0.05), caixa(1, 0.9, 0.8, '#B8854E', 0, 0.95, 0.05, 0.05), caixa(0.34, 0.34, 0.2, '#A0703F', -0.42, 1.5, 0, 0.03), caixa(0.34, 0.34, 0.2, '#A0703F', 0.42, 1.5, 0, 0.03), caixa(0.14, 0.16, 0.04, '#2B2340', -0.2, 1.05, 0.5, 0.005), caixa(0.14, 0.16, 0.04, '#2B2340', 0.2, 1.05, 0.5, 0.005), caixa(0.36, 0.22, 0.06, '#F2D7AE', 0, 0.8, 0.5, 0.01)); u.position.set(2.2, 2.2, 2.7); u.scale.setScalar(1.25); c.add(u);
  g.cara = e => { if (fr.map !== caras[e]) { fr.map = caras[e]; fr.needsUpdate = true; } };
  return g;
}
// só os olhos na mata, com uma sombra atrás
function olhosM(esc = 1) {
  const g = new THREE.Group(); g.scale.setScalar(esc); const pt = brasa('#0B0820'), bl = (w, h, x, y, rz = 0) => { const s = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.6), pt); s.position.set(x, y, -0.6); s.rotation.z = rz; g.add(s); };
  bl(5, 6.6, 0, -1.2); for (let i = 0; i < 5; i++) [-1, 1].forEach(s => bl(1.1, 1.1, s * 2.5, 1 - i * 1.15, 0.78)); [-1, 1].forEach(s => { const h = new THREE.Mesh(new THREE.ConeGeometry(0.6, 2.2, 5), pt); h.position.set(s * 1.8, 2.9, -0.6); h.rotation.z = -s * 0.35; g.add(h); });
  [-1, 1].forEach(k => { const o = new THREE.Mesh(new THREE.CircleGeometry(0.75, 28), brasa('#FFF36B')), p = new THREE.Mesh(new THREE.CircleGeometry(0.28, 20), brasa('#120C28')); o.position.x = k * 1.15; p.position.set(k * 1.15 + 0.1, -0.1, 0.03); g.add(o, p); }); scene.add(g); return g;
}
const ROD = [['mia', -3.2, 1.2], ['oops', -1.9, 2.9], ['rewind', 0.4, 3.5], ['glitch', 2.5, 2.6], ['granny', 3.5, 0.9]];
const roda = sem => ROD.filter(([q]) => q !== sem).map(([q, x, z]) => { const b = boneco(q); b.semNome = true; return { b, q, x, z }; });
function tendas() { [[-9, -4, '#19C2C2'], [-5.5, -7, '#FF8A1F'], [5.5, -7, '#FFD45A'], [9, -4, '#4CC35A']].forEach(([x, z, c]) => { const t = new THREE.Mesh(new THREE.ConeGeometry(2.3, 3.2, 4), fosco(c)); t.position.set(x, 1.6, z); t.rotation.y = Math.PI / 4; scene.add(comContorno(t, 0.08), caixa(0.8, 1.5, 0.1, '#1C1546', x, 0.75, z + 1.45, 0.03)); }); }

if (CENA === 'acampa') {
  // a turma em volta do fogo; a água encolhe a chama, os olhos se abrem na mata e chegam mais perto
  mata(); tendas(); const F = fogueira(0, 0), gente = roda(), O = olhosM(1.2), T = { agua: 1.0, abre: 2.6, perto: 5.2 };
  const balde = caixa(0.8, 0.7, 0.8, '#8E9DAD', 0, 0, 0, 0.04); scene.add(balde); const gotas = Array.from({ length: 26 }, () => { const g = caixa(0.22, 0.22, 0.22, '#4FC3FF', 0, 0, 0, 0.02); scene.add(g); return g; });
  estadoCena = t => {
    F.nivel(mix(1.55, 0.95, ss(t, T.agua + 0.35, T.agua + 0.7)), t); F.toras[4].visible = t < T.agua + 0.5;
    gente.forEach(({ b, q, x, z }, i) => { const m = t > T.abre + 0.4, joga = q === 'oops' ? ss(t, T.agua - 0.4, T.agua) * (1 - ss(t, T.agua + 0.5, T.agua + 0.9)) : 0; pose(b, { x, z, t, rumo: m ? Math.PI + Math.sin(t * 2 + i) * 0.1 : Math.atan2(-x, -z), bE: m ? 2.3 + Math.sin(t * 14 + i) * 0.2 : 0.2 + joga * 1.6, bD: m ? 2.3 - Math.sin(t * 14 + i) * 0.2 : 0.2 + joga * 1.6, rosto: t > T.agua + 0.3 ? 'espanto' : 'feliz' }); });
    const r = mulberry32(5), k = seg(t, T.agua, 0.5); balde.position.set(-1.5, 2.2 + Math.sin(k * 3.1) * 0.5, 2.2); balde.rotation.z = -k * 1.5; balde.visible = t < T.agua + 1.2;
    gotas.forEach(g => { const a = r(), b2 = r(), c = r(); g.visible = k > 0 && t < T.agua + 1.1; const q = seg(t, T.agua + a * 0.15, 0.5); g.position.set(mix(-1.4, (b2 - 0.5) * 2, q), 2.4 + Math.sin(q * 3.1) * 1.2 - q * 2.2 + (t > T.agua + 0.6 ? (a - 0.5) : 0), mix(2, (c - 0.5) * 1.6, q)); });
    const ab = outBack(seg(t, T.abre, 0.3), 1.6), pt = inOut(seg(t, T.perto, 0.8)); O.visible = t > T.abre; O.position.set(0, mix(4.2, 5.2, pt), mix(-15.5, -9, pt)); O.scale.set(1.25, 1.25 * Math.max(0.05, ab) * (Math.abs(t - 4.3) < 0.09 ? 0.1 : 1), 1.25);
    camPadrao(t, { az: mix(-16, 10, inOut(t / DUR)), el: mix(13, 7, inOut(t / DUR)), dist: mix(16, 13, inOut(t / DUR)), alvo: [0, mix(2, 3.2, ss(t, T.abre, T.abre + 1)), -1], fov: 50 });
  };
}
if (CENA === 'lago') {
  // barco de caixa de pizza no lago; a barbatana dá a volta e o Kevin sobe para morder a ponta
  const ag = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#1899B0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#5FE0E6'; g.lineWidth = 6; g.lineCap = 'round'; const r = mulberry32(2); for (let i = 0; i < 12; i++) { const x = r() * w, y = r() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 24 + r() * 26, y); g.stroke(); } }); ag.repeat.set(26, 26);
  const mar = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ map: ag, roughness: 0.5 })); mar.rotation.x = -Math.PI / 2; scene.add(mar);
  for (let i = 0; i < 40; i++) pinheiro(-60 + i * 3.1, -34 - (i % 3) * 3, 1.4 + (i % 4) * 0.2, CORES_P[i % 3]);
  const barco = new THREE.Group(); scene.add(barco); const pz = canvasTex(256, 128, (g, w, h) => { g.fillStyle = '#E8BC82'; g.fillRect(0, 0, w, h); g.fillStyle = '#E8403A'; g.font = '70px "Luckiest Guy"'; g.textAlign = 'center'; g.fillText('PIZZA', w / 2, 92); }, { repetir: false }); const mp = new THREE.MeshStandardMaterial({ map: pz, roughness: 0.9 });
  const partes = [-3.2, 0, 3.2].map(x => { const p = new THREE.Group(); p.add(caixa(3.1, 0.3, 3.2, '#D9A566', 0, 0.1, 0, 0.05), caixa(3.1, 1.1, 0.2, mp, 0, 0.6, 1.6, 0.05), caixa(3.1, 1.1, 0.2, '#C98A4B', 0, 0.6, -1.6, 0.05)); p.position.x = x; barco.add(p); return p; });
  const gente = [['glitch', -3], ['oops', -0.9], ['rewind', 0.9], ['mia', 2.7]].map(([q, x]) => { const b = boneco(q); b.semNome = true; return { b, q, x }; });
  const K = new THREE.Group(); scene.add(K); const az = '#5E97C6', cz = '#EAF4FB';
  K.add(caixa(4.4, 3, 9, az, 0, 0, -4.5, 0.1), caixa(4.0, 0.8, 8.4, cz, 0, -1.6, -4.3, 0.08)); const fin = new THREE.Mesh(new THREE.ConeGeometry(1.2, 2.8, 4), fosco('#4A7FA8')); fin.position.set(0, 2.7, -4.6); K.add(comContorno(fin, 0.08));
  const mand = new THREE.Group(), maxi = new THREE.Group(); K.add(mand, maxi); maxi.add(caixa(4.4, 1.6, 3.4, az, 0, 0.8, 1.6, 0.09)); mand.add(caixa(4.0, 0.7, 3.2, cz, 0, -0.5, 1.5, 0.08), caixa(3.4, 0.1, 2.8, '#B5263A', 0, -0.1, 1.4, 0.02));
  const dente = (x, y, z, vira) => { const d = new THREE.Mesh(new THREE.ConeGeometry(0.35, 0.8, 4), fosco('#fff')); if (vira) d.rotation.x = Math.PI; d.position.set(x, y, z); return comContorno(d, 0.03); };
  [-1.5, -0.5, 0.5, 1.5].forEach(x => { maxi.add(dente(x, -0.3, 3.1, true)); mand.add(dente(x * 0.9, 0.15, 2.9, false)); });
  [-1, 1].forEach(s => maxi.add(caixa(0.12, 0.9, 0.9, '#fff', s * 2.24, 1.1, 1.4, 0.05), caixa(0.1, 0.42, 0.42, '#2B2340', s * 2.32, 1.1, 1.6, 0.01)));
  const barb = comContorno(new THREE.Mesh(new THREE.ConeGeometry(1, 2.4, 4), fosco('#4A7FA8')), 0.08); scene.add(barb); const MORDE = 4.2;
  estadoCena = t => {
    ag.offset.set(t * 0.03, t * 0.05); const on = Math.sin(t * 2) * 0.16, k = seg(t, MORDE - 0.9, 0.9), m = seg(t, MORDE, 0.14), v = seg(t, MORDE + 0.5, 1.2);
    barco.position.y = 0.1 + on; barco.rotation.z = Math.sin(t * 1.6) * 0.05 - (m - v) * 0.14; partes[2].visible = t < MORDE + 0.12;
    gente.forEach(({ b, x }, i) => { const medo = t > 2.2, rec = t > MORDE - 0.5 ? ss(t, MORDE - 0.5, MORDE) * (i === 3 ? 2.2 : 0.6) : 0, xx = x * 0.95 - rec; pose(b, { x: xx, z: (i % 2) * 0.5 - 0.1, y: barco.position.y + 0.3 + Math.sin(barco.rotation.z) * xx, t, rumo: medo ? 0.9 : Math.sin(t + i) * 0.3, bE: medo ? 2.3 + Math.sin(t * 15 + i) * 0.2 : 0.25, bD: medo ? 2.3 + Math.cos(t * 15 + i) * 0.2 : 0.25, rosto: medo ? 'espanto' : i % 2 ? 'feliz' : 'foco' }); });
    const a = -2.4 + t * 1.5; barb.visible = t < MORDE - 0.8; barb.position.set(Math.cos(a) * 8, 0.5 + Math.sin(t * 5) * 0.12, Math.sin(a) * 5.5);
    K.visible = t > MORDE - 1; K.rotation.y = -Math.PI / 2; K.position.set(mix(10, 7.2, k) + v * 3, mix(-6, 0.9, outCubic(k)) - v * 7, 0); const abre = t < MORDE ? mix(0.2, 0.85, k) : mix(0.85, 0.05, m); maxi.rotation.x = -abre; mand.rotation.x = abre * 0.7;
    camPadrao(t, { az: mix(-24, 8, inOut(t / DUR)), el: mix(16, 9, inOut(t / DUR)), dist: mix(12.5, 15, inOut(seg(t, 2.5, 2))), alvo: [mix(0, 2.2, ss(t, 3, 4.4)) + (t > MORDE && t < MORDE + 0.4 ? Math.sin(t * 60) * 0.15 : 0), 1.8, 0], fov: 50 });
  };
  sobreCena = (ctx, t) => { if (t > MORDE + 0.05) faixa(ctx, 'CHOMP!', outBack(seg(t, MORDE + 0.05, 0.3), 2) * (1 - ss(t, MORDE + 1.5, MORDE + 1.8)), { cor: '#FF5A4E', borda: '#3A0A0A', y: 190, tam: 150 }); };
}
if (CENA === 'bola') {
  // a bola de neve cresce ladeira abaixo com a turma grudada; um dedo gigante a para na frente do fogo
  mata(16, 40, 60, 0.6); const F = fogueira(7.5, 1, 2), PARA = 4.7;
  const ladeira = caixa(60, 1, 26, '#F4FAFF', 0, 0, 0, 0.06); ladeira.rotation.z = -0.22; ladeira.position.set(-30, 6.1, 0); scene.add(ladeira);
  const bola = new THREE.Group(), rola = new THREE.Group(); bola.add(rola); scene.add(bola); rola.add(comContorno(new THREE.Mesh(new THREE.SphereGeometry(1, 30, 22), fosco('#FFFFFF')), 0.03));
  const pr = mulberry32(8); for (let i = 0; i < 26; i++) { const a = pr() * 6.28, b = pr() * 3.14, m = caixa(0.3, 0.3, 0.1, '#CFE3F5', 0, 0, 0, 0); m.position.set(Math.sin(b) * Math.cos(a) * 0.97, Math.cos(b) * 0.97, Math.sin(b) * Math.sin(a) * 0.97); m.lookAt(0, 0, 0); rola.add(m); }
  const gr = [['mia', 0.2, 0.5], ['glitch', 2.2, 0.75], ['oops', 4.2, 0.6]].map(([q, a, z]) => { const b = boneco(q); b.semNome = true; rola.add(b.g); return { b, a, z }; });
  const pn = pinheiro(0, 0, 0.16, '#3FAF6A', rola); pn.position.set(0, -0.95, 0.4); pn.rotation.x = Math.PI;
  const eu = boneco('rewind'), vo = boneco('granny'); eu.semNome = vo.semNome = true;
  const dedo = new THREE.Group(); scene.add(dedo); const pt = '#1A1236'; dedo.add(caixa(16, 4.2, 4.2, pt, 12.5, 0, 0, 0.1), caixa(3.4, 1.2, 1.2, pt, 3.0, 0.9, 0.6, 0.08), caixa(0.9, 0.7, 0.7, '#FFE3B0', 1.1, 0.9, 0.6, 0.05), caixa(2, 1.3, 1.3, pt, 4.4, -1.1, 1.2, 0.08));
  estadoCena = t => {
    F.nivel(0.75, t); const k = Math.min(1, t / PARA), R = mix(1.5, 4.0, ss(k, 0, 0.9)), x = mix(-26, 0.6, k * k * 0.55 + k * 0.45), ch = x < -2 ? Math.max(0, (-2 - x) * 0.224) : 0, q = t > PARA ? baque(t, PARA, 0.12, 4, 7) : 0;
    bola.position.set(x - q * 1.5, ch + R, 0); bola.scale.set(R * (1 - Math.max(0, q)), R * (1 + Math.max(0, q) * 0.6), R); rola.rotation.z = -Math.min(t, PARA) * 4.4 + 0.5;
    gr.forEach(({ b, a, z }, i) => { pose(b, { t, rosto: 'espanto', bE: 2.4 + Math.sin(t * 18 + i) * 0.3, bD: 2.4 + Math.cos(t * 18 + i) * 0.3 }); const e = 0.84 / R; b.g.scale.setScalar(e); b.g.position.set(Math.cos(a) * 0.72, Math.sin(a) * 0.72, z); b.g.rotation.set(0, 0, a - Math.PI / 2); });
    const cheg = outCubic(seg(t, PARA - 0.35, 0.35)), vai = ss(t, PARA + 1.5, PARA + 2.0); dedo.position.set(mix(26, 3.7, cheg) + vai * 24, 4.2, 0.2);
    pose(eu, { x: 7.8, z: 4.2, rumo: -1.1, t, bE: 2.4 + Math.sin(t * 16) * 0.25, bD: 2.4, rosto: 'espanto' }); pose(vo, { x: 10, z: 3.4, rumo: -1.1, t, rosto: t > PARA ? 'festa' : 'feliz' });
    const ab = t > PARA && t < PARA + 0.4 ? Math.sin(t * 60) * 0.2 : 0; camPadrao(t, { az: mix(-8, 6, k), el: mix(12, 8, k), dist: mix(19, 22, k), alvo: [mix(-15, 4, ss(t, 0, PARA - 0.2)) + ab, mix(5.4, 3.4, k), 0], fov: 50 });
  };
  sobreCena = (ctx, t) => { if (t > PARA) faixa(ctx, 'BOOP.', outBack(seg(t, PARA, 0.3), 2) * (1 - ss(t, PARA + 1.4, PARA + 1.7)), { cor: '#FFF36B', borda: '#3A2A00', y: 180, tam: 150 }); };
}
if (CENA === 'arvores') {
  // as árvores só andam quando a tela pisca
  mata(22, 44, 60, 0.2); tendas(); const F = fogueira(0, 0, 1), gente = roda(), PISCA = [1.4, 2.9, 4.4];
  const av = Array.from({ length: 11 }, (_, i) => {
    const a = (i / 10) * 3.2 - 1.6 + Math.PI, g = pinheiro(0, 0, 1.35, '#2E8A6A'), rs = new THREE.Group();
    [-1, 1].forEach(s => { const o = new THREE.Mesh(new THREE.CircleGeometry(0.46, 24), brasa('#FFF8D0')), c = new THREE.Mesh(new THREE.CircleGeometry(0.58, 24), brasa('#2B2340')), p = new THREE.Mesh(new THREE.CircleGeometry(0.18, 16), brasa('#2B2340')); o.position.set(s * 0.6, 2.2, 1.95); c.position.set(s * 0.6, 2.2, 1.93); p.position.set(s * 0.6, 2.15, 1.97); rs.add(c, o, p); }); g.add(rs); return { g, a, rs };
  });
  estadoCena = t => {
    F.nivel(0.62, t); const n = PISCA.filter(p => t > p).length, d = [19, 14, 10, 7][n];
    av.forEach(({ g, a, rs }, i) => { const r = d + (i % 3) * 1.4; g.position.set(Math.sin(a) * r, 0, Math.cos(a) * r - 1); g.rotation.y = a + Math.PI + (n % 2 ? 0.1 : -0.1) * (i % 2 ? 1 : -1); rs.visible = n > 0; });
    gente.forEach(({ b, x, z }, i) => pose(b, { x: x * 0.7, z: z * 0.8 + 0.6, t, rumo: n ? (i - 2) * 0.5 + Math.sin(t * 5 + i) * 0.3 : Math.atan2(-x, -z), bE: n ? 2.2 + Math.sin(t * 16 + i) * 0.25 : 0.2, bD: n ? 2.2 + Math.cos(t * 16 + i) * 0.25 : 0.2, rosto: n ? 'espanto' : 'foco' }));
    camPadrao(t, { az: mix(-12, 12, inOut(t / DUR)), el: 10, dist: mix(16, 13.5, inOut(t / DUR)), alvo: [0, 3, -1.5], fov: 52 });
  };
  sobreCena = (ctx, t) => { PISCA.forEach(p => { const k = Math.min(1, Math.max(0, 1 - Math.abs(t - p) / 0.13) * 1.6); if (k > 0) { ctx.fillStyle = '#0B0820'; ctx.fillRect(0, 0, W, H / 2 * k); ctx.fillRect(0, H - H / 2 * k, W, H / 2); } }); };
}
if (CENA === 'tiny') {
  // clareira: a Granny chega com a tora acesa e a luz revela o Tiny, com o ursinho
  mata(15, 36, 60, 0.35); const T0 = tiny(1), vo = boneco('granny'), eu = boneco('rewind'); vo.semNome = eu.semNome = true; const F = fogueira(0, 0, 1); F.scale.setScalar(0.5); F.children.slice(0, 9).forEach(c => { c.visible = false; });
  const ent = new THREE.PointLight('#FFC27A', 0, 50, 1.2); ent.position.set(2, 6, 8); scene.add(ent);
  for (let i = 0; i < 2; i++) scene.add(caixa(2.4 - i * 0.5, 1.6, 1.6, i ? '#3FB36C' : '#2E9A5C', -8 + i * 0.6, 0.8 + i * 0.5, 5.2 + i * 0.3, 0.06));
  estadoCena = t => {
    const a = inOut(seg(t, 0, 1.8)), l = ss(t, 1.5, 2.6), dar = ss(t, 3.4, 4.0); F.nivel(1.25, t);
    pose(vo, { x: mix(9, 3.4, a), z: mix(8, 4.6, a), rumo: mix(-2.2, -2.3, a), t, ...(a < 1 ? corre(t, 8) : {}), bD: mix(1.1, 1.5, dar), bE: a < 1 ? 0.2 : 0.4 + Math.max(0, Math.sin(t * 6)) * 1.4 * (t < 3.2), rosto: 'feliz' });
    F.position.set(mix(vo.g.position.x - 0.9, 0.4, dar), mix(1.9, 2.3, dar), mix(vo.g.position.z - 0.6, 3.5, dar)); ent.intensity = l * 55;
    T0.position.set(-0.5, mix(-0.4, 0, l), -1.5); T0.c.rotation.z = Math.sin(t * 2) * 0.03; T0.c.scale.y = 1 + Math.sin(t * 3) * 0.015; T0.cara(t > 3.6 ? 'feliz' : 'medo'); T0.bE.rotation.x = -dar * 1.2; T0.bD.rotation.x = -0.9; T0.bD.rotation.z = -0.35;
    pose(eu, { x: -7.2, z: 5.6, y: 0, rumo: 1.9, t, rosto: t > 2 ? 'espanto' : 'foco', bE: t > 2.2 ? 2.4 : 0.2, bD: t > 2.2 ? 2.4 : 0.2 });
    camPadrao(t, { az: mix(22, -8, inOut(t / DUR)), el: mix(6, 3, inOut(t / DUR)), dist: mix(15, 18.5, inOut(seg(t, 1, 3))), alvo: [0, mix(2.4, 4.6, ss(t, 1.2, 3)), 0], fov: 52 });
  };
}
const chuva = new THREE.Group(); if (MOLHADO) { const r = mulberry32(3); for (let i = 0; i < 170; i++) { const g = new THREE.Mesh(new THREE.BoxGeometry(0.05, 1.5, 0.05), new THREE.MeshBasicMaterial({ color: '#9FD4FF', transparent: true, opacity: 0.6 })); g.userData = { x: (r() - 0.5) * 34, y: r() * 20, z: (r() - 0.5) * 22 + 2 }; chuva.add(g); } scene.add(chuva); }
if (CENA === 'choro') {
  // tempestade, fogo apagado: o Tiny enorme atrás da turma solta uma lágrima que vira piscina
  mata(17, 38, 60, 0.35); tendas(); const F = fogueira(0, 0, 1), T0 = tiny(1.15), gente = roda(), CAI = 3.6, BATE = 4.5; F.nivel(0, 0);
  const luzT = new THREE.PointLight('#8FB4FF', 160, 60, 1.2); luzT.position.set(5, 10, 10); scene.add(luzT);
  const lag = comContorno(new THREE.Mesh(new THREE.SphereGeometry(1.1, 22, 16), M('#5CC4FF', { r: 0.2, e: '#2A8AD8', ei: 0.35 })), 0.07); scene.add(lag);
  const agua = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 0.5, 48), new THREE.MeshStandardMaterial({ color: '#4FC3FF', transparent: true, opacity: 0.82, roughness: 0.2 })); scene.add(agua);
  const gts = Array.from({ length: 30 }, () => { const g = caixa(0.35, 0.35, 0.35, '#7FD8FF', 0, 0, 0, 0.03); scene.add(g); return g; });
  estadoCena = t => {
    chuva.children.forEach(g => { const u = g.userData; g.position.set(u.x, ((u.y - t * 24) % 20 + 20) % 20, u.z); });
    const s = inOut(seg(t, 0, 1.2)); T0.position.set(0, mix(-5, 0, s), -6.5); T0.cara(t > 1.9 ? 'choro' : 'medo'); T0.c.rotation.z = Math.sin(t * 22) * 0.012 * (t > 1.9 ? 2.2 : 1); T0.bD.rotation.x = -0.9; T0.bD.rotation.z = -0.35; T0.bE.rotation.x = -0.6;
    const k = seg(t, CAI, BATE - CAI), e = seg(t, 2.6, 1.0); lag.visible = t > 2.6 && t < BATE; lag.scale.set(e * 1.1, e * 1.35, e * 1.1); lag.position.set(1.9 - k * 0.8, mix(6.5, 0.8, k * k), mix(-3.4, 1.2, k));
    const p = outCubic(seg(t, BATE, 1.6)); agua.visible = t > BATE; agua.scale.set(1 + p * 24, 1 + p * 3, 1 + p * 24); agua.position.set(1, p * 0.5, 1.2);
    const r = mulberry32(9); gts.forEach(g => { const a = r() * 6.28, v = 3 + r() * 6, u = 6 + r() * 6, q = t - BATE; g.visible = q > 0 && q < 1.3; g.position.set(1 + Math.cos(a) * v * q, 0.5 + u * q - 9 * q * q, 1.2 + Math.sin(a) * v * q); });
    gente.forEach(({ b, x, z }, i) => { const q = Math.max(0, t - BATE - 0.12), f = Math.min(1, q * 2), bo = q ? Math.sin(t * 4 + i * 1.7) * 0.25 : 0; pose(b, { x: x * (1 + f * 0.7), z: z * 1.1 + 1.6 + f, y: q ? Math.max(0.3 + bo, 7 * q - 8 * q * q) : 0, t, rumo: t > 1.6 ? (q ? Math.sin(t + i) * 0.5 : Math.PI + (i - 2) * 0.1) : 0, bE: t > 0.8 ? 2.3 + Math.sin(t * 15 + i) * 0.25 : 0.2, bD: t > 0.8 ? 2.3 + Math.cos(t * 15 + i) * 0.25 : 0.2, rosto: t > 0.8 ? 'espanto' : 'foco' }); });
    camPadrao(t, { az: mix(-14, 12, inOut(t / DUR)), el: mix(4, 8, ss(t, 3.6, 5)), dist: mix(17, 20, inOut(t / DUR)), alvo: [(t > BATE && t < BATE + 0.4 ? Math.sin(t * 60) * 0.2 : 0), mix(4, 4.6, t / DUR), -1], fov: 54 });
  };
  sobreCena = (ctx, t) => { if (t > BATE) faixa(ctx, 'SPLASH!', outBack(seg(t, BATE, 0.3), 2) * (1 - ss(t, BATE + 1.4, BATE + 1.7)), { cor: '#7FE3FF', borda: '#0A2A5B', y: 190, tam: 150 }); };
}
if (CENA === 'riso') {
  // o Oops no balde; o Tiny ri, sopra fogo, a fogueira volta gigante e o dia nasce
  mata(17, 38, 60, 0.35); tendas(); const F = fogueira(0, 0, 1), T0 = tiny(1.15), gente = roda('oops'), op = boneco('oops'); op.semNome = true; const RI = 0.9, FO = 2.3;
  scene.add(caixa(1.3, 1.1, 1.3, '#8E9DAD', -4.6, 0.55, 3.6, 0.06)); const am0 = scene.environmentIntensity, ch0 = LUZ.chave.intensity;
  const sopro = Array.from({ length: 34 }, (_, i) => { const m = new THREE.Mesh(new THREE.IcosahedronGeometry(0.55, 0), brasa(['#FF5A14', '#FFA028', '#FFF0A0'][i % 3])); scene.add(m); return m; });
  estadoCena = t => {
    const dia = ss(t, 4.4, 6.4), ri = t > RI, f = seg(t, FO, 1.6); scene.environmentIntensity = am0 * mix(0.55, 1, dia); LUZ.chave.intensity = ch0 * mix(0.35, 1, dia); domo.material.color.setRGB(mix(0.22, 1, dia), mix(0.2, 1, dia), mix(0.42, 1, dia)); scene.fog.color.setRGB(mix(0.16, 1, dia), mix(0.14, 0.8, dia), mix(0.34, 0.6, dia)); chao.material.color.setRGB(mix(0.35, 1, dia), mix(0.55, 1, dia), mix(0.55, 1, dia));
    const h = ri ? Math.abs(Math.sin(t * 9)) : 0; T0.position.set(0, h * 0.35, -6.5); T0.c.rotation.x = f > 0 && f < 1 ? 0.14 : ri ? -0.06 : 0.03; T0.cara(ri ? 'riso' : 'choro'); T0.bE.rotation.x = -0.6 - h * 0.5; T0.bD.rotation.x = -0.9 - h * 0.4; T0.bD.rotation.z = -0.35;
    sopro.forEach((m, i) => { const q = ((t - FO) * 2.2 - i / 34) % 1, v = f > 0 && f < 1 && q > 0; m.visible = v; if (!v) return; m.position.set(Math.sin(i * 7) * q, mix(5.6, 0.9, q), mix(-3.6, 0, q) + Math.cos(i * 5) * q * 0.7); m.scale.setScalar(0.5 + q * 1.6); m.rotation.set(t * 5 + i, t * 4, 0); });
    F.nivel(t < FO + 0.6 ? 0 : mix(0, 2.5, outBack(seg(t, FO + 0.6, 0.6), 1.6)), t);
    pose(op, { x: -4.6, z: 3.6, y: 0.9, rumo: 0.3, t, bE: 2.0 + Math.sin(t * 6) * 0.3, bD: 2.0, pE: -1.5, pD: -1.3, rosto: t > FO + 0.6 ? 'festa' : 'espanto', inclina: -0.25 });
    gente.forEach(({ b, x, z }, i) => { const c = t > FO + 0.9; pose(b, { x: x * 1.5 + (x > 0 ? 0.8 : -1.4), t, rumo: c ? Math.sin(t + i) * 0.4 : Math.PI + (i - 2) * 0.15, ...(c ? festa(t, FO + 0.9 + i * 0.07) : { bE: 0.4, bD: 0.4, rosto: 'espanto' }), z: z * 0.9 + 2.2 }); });
    camPadrao(t, { az: mix(14, -14, inOut(t / DUR)), el: mix(5, 9, inOut(t / DUR)), dist: mix(17, 21, inOut(seg(t, 1.5, 3))), alvo: [0, 4.2, -1], fov: 54 });
  };
  sobreCena = (ctx, t) => { if (t > FO + 0.6) faixa(ctx, 'FWOOOSH!', outBack(seg(t, FO + 0.6, 0.3), 2) * (1 - ss(t, 4.6, 4.9)), { cor: '#FFB02E', borda: '#5B1A00', y: 180, tam: 150 }); };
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
