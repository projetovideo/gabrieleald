// Protótipo: plano "dentro do jogo" (obby sobre lava) com o Rewind Kid em blocos 3D.
// Método dos trechos 3D da referência: câmera orbitando com profundidade real, personagem de blocos com rosto 2D,
// contorno escuro, céu em degradê com sol e brilho, interface 2D por cima (nome sobre a cabeça, placa STAGE).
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
// fontes antes de tudo: as placas 3D (STAGE, WIN) pintam texto na textura
await carregarFontes([{ familia: 'Luckiest Guy', peso: 400, url: '/fontes/luckiest-guy-latin-400-normal.woff2' }, { familia: 'Fredoka', peso: 700, url: '/fontes/fredoka-latin-700-normal.woff2' }]);

// ---------------------------------------------------------------- tempo
const DUR = 7.5;
const T = { agacha1: 1.35, pulo1: 1.6, pousa1: 2.6, agacha2: 3.65, pulo2: 3.9, pousa2: 5.0, festa: 5.25 };
const KEYS = [
  { id: '01-parado', t: 0.6, titulo: 'Na plataforma' },
  { id: '02-pulo', t: 1.75, titulo: 'Pulo 1 (no ar)' },
  { id: '03-pulo2', t: 3.65, titulo: 'Pulo 2 (giro)' },
  { id: '04-festa', t: 5.4, titulo: 'Comemora no WIN' },
];

// ---------------------------------------------------------------- cena
const renderer = new THREE.WebGLRenderer({ antialias: false, alpha: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
const scene = new THREE.Scene();
const LUZ = montarLuz(scene, renderer, { meia: 14 });
scene.fog = new THREE.Fog(new THREE.Color(DS.ceu[2]), 45, 140);   // a lava some no horizonte, como na referência

// céu: domo com degradê (gira junto com a câmera, então a órbita mostra o céu certo)
const ceuTex = canvasTex(16, 512, (g, w, h) => {
  const d = g.createLinearGradient(0, 0, 0, h);
  d.addColorStop(0, DS.ceu[0]); d.addColorStop(0.42, DS.ceu[1]); d.addColorStop(0.5, DS.ceu[2]); d.addColorStop(1, DS.ceu[2]);
  g.fillStyle = d; g.fillRect(0, 0, w, h);
}, { repetir: false });
const domo = new THREE.Mesh(new THREE.SphereGeometry(180, 32, 16), new THREE.MeshBasicMaterial({ map: ceuTex, side: THREE.BackSide, fog: false }));
scene.add(domo);
// sol com halo (sprite somado) e nuvenzinhas
const halo = canvasTex(256, 256, (g, w) => {
  const d = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
  d.addColorStop(0, 'rgba(255,255,240,1)'); d.addColorStop(0.12, 'rgba(255,250,220,1)'); d.addColorStop(0.2, 'rgba(255,230,190,.55)'); d.addColorStop(1, 'rgba(255,220,180,0)');
  g.fillStyle = d; g.fillRect(0, 0, w, w);
}, { repetir: false });
const sol = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
sol.position.set(-70, 22, -130); sol.scale.setScalar(42); scene.add(sol);
const nuvemTex = canvasTex(128, 64, (g) => { g.fillStyle = '#fff'; [[40, 40, 22], [64, 30, 26], [88, 40, 20]].forEach(([x, y, r]) => { g.beginPath(); g.arc(x, y, r, 0, 6.3); g.fill(); }); g.fillRect(40, 40, 48, 20); }, { repetir: false });
const rnd = mulberry32(7);
for (let i = 0; i < 22; i++) {
  const a = rnd() * 6.28, r = 110 + rnd() * 40, n = new THREE.Sprite(new THREE.SpriteMaterial({ map: nuvemTex, fog: false, transparent: true }));
  n.position.set(Math.cos(a) * r, 18 + rnd() * 40, Math.sin(a) * r); n.scale.set(10, 5, 1); scene.add(n);
}

// lava: plano com textura pintada (bolhas claras e manchas escuras), brilho próprio, escorre devagar
const lavaTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = DS.lava[0]; g.fillRect(0, 0, w, h);
  const r = mulberry32(3);
  for (let i = 0; i < 90; i++) { g.fillStyle = r() < 0.6 ? DS.lava[1] : DS.lava[2]; g.beginPath(); g.ellipse(r() * w, r() * h, 6 + r() * 22, 3 + r() * 8, r() * 3, 0, 6.3); g.fill(); }
});
lavaTex.repeat.set(34, 34);
const lavaMat = new THREE.MeshBasicMaterial({ map: lavaTex });   // lava pintada, sem luz: cor exata como na referência
const lava = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), lavaMat);
lava.rotation.x = -Math.PI / 2; lava.position.y = -3; scene.add(lava);

// contorno de desenho: casca invertida um pouco maior, em tinta escura
const tinta = new THREE.MeshBasicMaterial({ color: DS.contorno, side: THREE.BackSide, fog: false });
function comContorno(mesh, esp = 0.04) {
  const g = new THREE.Group(); g.add(mesh);
  const c = new THREE.Mesh(mesh.geometry, tinta);
  mesh.geometry.computeBoundingBox(); const b = mesh.geometry.boundingBox, sz = new THREE.Vector3(); b.getSize(sz);
  c.scale.set(1 + 2 * esp / sz.x, 1 + 2 * esp / sz.y, 1 + 2 * esp / sz.z); c.position.copy(mesh.position); c.rotation.copy(mesh.rotation);
  g.add(c); mesh.castShadow = true; mesh.receiveShadow = true; return g;
}
const fosco = cor => M(cor, { r: 0.75 });
function bloco(w, h, d, cor, x, y, z, esp = 0.07) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), fosco(cor)); m.position.set(x, y, z); return comContorno(m, esp); }

// pilares saindo da lava (ao fundo e dos lados)
const r2 = mulberry32(11);
for (let i = 0; i < 40; i++) {
  const a = r2() * 6.28, d = 9 + r2() * 45, h = 1.5 + r2() * 4;
  const p = bloco(1 + r2() * 1.2, h, 1 + r2() * 1.2, DS.pilar, 3 + Math.cos(a) * d, -3 + h / 2 - 0.4, -2 + Math.sin(a) * d, 0.06);
  p.rotation.z = (r2() - 0.5) * 0.3; p.rotation.y = r2() * 3; scene.add(p);
}

// plataformas do obby: A → B → C (C tem o portão WIN)
const PL = [
  { p: [0, 0, 0], tam: [3, 0.6, 3], cor: DS.plataformas[0] },
  { p: [4.2, 0.6, -2.2], tam: [2.4, 0.6, 2.4], cor: DS.plataformas[1] },
  { p: [8.6, 1.4, -4.6], tam: [3.4, 0.6, 3.4], cor: DS.plataformas[2] },
];
PL.forEach(({ p, tam, cor }) => {
  scene.add(bloco(tam[0], tam[1], tam[2], cor, p[0], p[1] - tam[1] / 2, p[2]));
  scene.add(bloco(tam[0] * 0.5, 3 + p[1], tam[2] * 0.5, DS.pilar, p[0], -3 + (3 + p[1]) / 2 - 0.6, p[2], 0.05));   // coluna embaixo
});
// placa STAGE no mundo (placa 3D com textura) e portão WIN
const placaTex = canvasTex(512, 160, (g, w, h) => {
  g.fillStyle = '#1E2A5A'; g.beginPath(); g.roundRect(6, 6, w - 12, h - 12, 26); g.fill(); g.lineWidth = 10; g.strokeStyle = '#fff'; g.stroke();
  g.fillStyle = '#fff'; g.font = '400 96px "Luckiest Guy"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('STAGE 7', w / 2, h / 2 + 6);
}, { repetir: false });
const placa = new THREE.Mesh(new THREE.PlaneGeometry(2.4, 0.75), new THREE.MeshStandardMaterial({ map: placaTex, roughness: 0.7, emissive: '#ffffff', emissiveMap: placaTex, emissiveIntensity: 0.25 }));
placa.position.set(5.5, 2.4, -2.9); placa.rotation.y = -0.5; scene.add(placa);
scene.add(bloco(0.12, 2.4, 0.12, '#8C8CA0', 5.5, 1.0, -3.0, 0.03));
const listra = canvasTex(64, 256, (g, w, h) => { for (let y = 0; y < h; y += 32) { g.fillStyle = (y / 32) % 2 ? '#E8403A' : '#fff'; g.fillRect(0, y, w, 32); } });
const poste = x => { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 2.6, 16), M('#fff', { r: 0.6 })); m.material.map = listra; m.position.set(x, 1.4 + 1.3, -5.4); return comContorno(m, 0.03); };
scene.add(poste(7.4), poste(9.8));
const winTex = canvasTex(512, 128, (g, w, h) => {
  for (let x = 0; x < w; x += 32) for (let y = 0; y < h; y += 32) { g.fillStyle = ((x + y) / 32) % 2 ? '#1C1A26' : '#fff'; g.fillRect(x, y, 32, 32); }
  g.fillStyle = '#FFD21F'; g.fillRect(70, 18, w - 140, h - 36); g.fillStyle = '#1C1A26'; g.font = '400 84px "Luckiest Guy"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('WIN', w / 2, h / 2 + 6);
}, { repetir: false });
// faixa legível dos dois lados: frente com a textura, verso com a textura espelhada de volta; laterais lisas
const winVerso = winTex.clone(); winVerso.wrapS = THREE.RepeatWrapping; winVerso.repeat.x = -1; winVerso.offset.x = 1; winVerso.needsUpdate = true;
const winMat = tx => new THREE.MeshStandardMaterial({ map: tx, roughness: 0.6, emissive: '#fff', emissiveMap: tx, emissiveIntensity: 0.2 });
const lisa = fosco('#FFD21F');
const faixa = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.6, 0.12), [lisa, lisa, lisa, lisa, winMat(winTex), winMat(winVerso)]);
faixa.position.set(8.6, 3.9, -5.4); scene.add(comContorno(faixa, 0.03));

// ---------------------------------------------------------------- o Rewind Kid em blocos
const R = DS.rewind;
const rosto = (expr) => canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = R.pele; g.fillRect(0, 0, w, h);
  g.lineWidth = 9; g.strokeStyle = DS.contorno;
  const olho = (x) => { g.fillStyle = '#fff'; g.beginPath(); g.arc(x, 110, 44, 0, 6.3); g.fill(); g.stroke(); g.fillStyle = DS.contorno; g.beginPath(); g.arc(x + 4, 116, 17, 0, 6.3); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 9, 109, 5, 0, 6.3); g.fill(); };
  if (expr === 'festa') { g.beginPath(); g.arc(88, 118, 24, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); g.beginPath(); g.arc(168, 118, 24, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
  else { olho(88); olho(168); }
  g.fillStyle = '#7A1E2B'; g.beginPath();
  if (expr === 'foco') { g.moveTo(98, 182); g.lineTo(158, 182); g.lineWidth = 10; g.stroke(); }
  else { g.moveTo(84, 168); g.quadraticCurveTo(128, 236, 172, 168); g.closePath(); g.fill(); g.lineWidth = 8; g.stroke(); g.fillStyle = '#FF8FA0'; g.beginPath(); g.ellipse(128, 200, 22, 10, 0, 0, 6.3); g.fill(); }
  g.fillStyle = 'rgba(255,120,140,.35)'; g.beginPath(); g.arc(52, 160, 18, 0, 6.3); g.arc(204, 160, 18, 0, 6.3); g.fill();
}, { repetir: false });
const ROSTOS = { foco: rosto('foco'), feliz: rosto('feliz'), festa: rosto('festa') };
const peito = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = R.camisa; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(w * 0.78, 0, w * 0.22, h);
  g.fillStyle = '#fff'; g.strokeStyle = DS.contorno; g.lineWidth = 8; g.lineJoin = 'round';
  [[150, 0], [96, 0]].forEach(([x]) => { g.beginPath(); g.moveTo(x, 96); g.lineTo(x - 50, 128); g.lineTo(x, 160); g.closePath(); g.fill(); g.stroke(); });
  g.fillStyle = '#fff'; g.beginPath(); g.moveTo(80, 0); g.lineTo(128, 40); g.lineTo(176, 0); g.fill();   // gola
}, { repetir: false });

function parte(w, h, d, cor, mats = null) {
  const geo = new THREE.BoxGeometry(w, h, d); geo.translate(0, -h / 2, 0);   // pivô no topo (ombro/quadril)
  const m = new THREE.Mesh(geo, mats || fosco(cor)); m.castShadow = true; return comContorno(m, 0.05);
}
const kid = new THREE.Group(); scene.add(kid);
const corpo = new THREE.Group(); kid.add(corpo);
// M() guarda materiais por cor: a face com desenho precisa de material PRÓPRIO, senão o desenho vai para todo bloco da mesma cor
const frente = (cor, mapa) => { const m = fosco(cor).clone(); m.map = mapa; return m; };
const matPeito = [fosco(R.camisa), fosco(R.camisa), fosco(R.camisa), fosco(R.camisa), frente(R.camisa, peito), fosco(R.camisa)];
const tronco = parte(0.9, 0.85, 0.48, R.camisa, matPeito); tronco.position.y = 1.7; corpo.add(tronco);
const pernaE = parte(0.42, 0.85, 0.46, R.calca); pernaE.position.set(-0.22, 0.85, 0); corpo.add(pernaE);
const pernaD = parte(0.42, 0.85, 0.46, R.calca); pernaD.position.set(0.22, 0.85, 0); corpo.add(pernaD);
function braco(lado) {
  const g = new THREE.Group(); g.position.set(lado * 0.66, 1.66, 0);
  g.add(parte(0.4, 0.62, 0.44, R.camisa)); const mao = parte(0.38, 0.22, 0.42, R.pele); mao.position.y = -0.62; g.add(mao);
  corpo.add(g); return g;
}
const bracoE = braco(-1), bracoD = braco(1);
const cabeca = new THREE.Group(); cabeca.position.y = 1.72; corpo.add(cabeca);
const matCab = [fosco(R.pele), fosco(R.pele), fosco(R.pele), fosco(R.pele), frente(R.pele, ROSTOS.foco), fosco(R.pele)];
const cab = new THREE.Mesh(new RoundedBox(0.78, 0.74, 0.74), matCab); cab.position.y = 0.42; cab.castShadow = true; cabeca.add(comContorno(cab, 0.05));
// cabelo espetado: capa + espinhos
const capa = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.2, 0.8), fosco(R.cabelo)); capa.position.y = 0.8; cabeca.add(comContorno(capa, 0.03));
for (let i = 0; i < 7; i++) {
  const sp = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.48, 4), fosco(R.cabelo));
  sp.position.set(-0.36 + i * 0.12, 0.98, (i % 2 ? 0.12 : -0.14)); sp.rotation.z = (i - 3) * -0.14; cabeca.add(comContorno(sp, 0.025));
}
// cabelo atrás da cabeça (sem isso a nuca fica careca)
const nuca = new THREE.Mesh(new THREE.BoxGeometry(0.84, 0.5, 0.12), fosco(R.cabelo)); nuca.position.set(0, 0.58, -0.38); cabeca.add(comContorno(nuca, 0.03));
// fone no pescoço
const fone = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.05, 8, 24, Math.PI), fosco(R.fone)); fone.rotation.x = Math.PI / 2; fone.rotation.z = Math.PI; fone.position.set(0, 0.02, 0.02); cabeca.add(fone);
function RoundedBox(w, h, d) { return new THREE.BoxGeometry(w, h, d); }

// ---------------------------------------------------------------- pose do personagem em função do tempo
const topo = i => [PL[i].p[0], PL[i].p[1], PL[i].p[2]];
function arco(a, b, k, alt) { return [mix(a[0], b[0], k), mix(a[1], b[1], k) + alt * 4 * k * (1 - k), mix(a[2], b[2], k)]; }
const camPos = new THREE.Vector3();
function estado(t) {
  const k1 = inOut(seg(t, T.pulo1, T.pousa1 - T.pulo1)), k2 = inOut(seg(t, T.pulo2, T.pousa2 - T.pulo2));
  let pos = t < T.pulo1 ? topo(0) : t < T.pousa1 ? arco(topo(0), topo(1), seg(t, T.pulo1, T.pousa1 - T.pulo1), 2.4)
          : t < T.pulo2 ? topo(1) : t < T.pousa2 ? arco(topo(1), topo(2), seg(t, T.pulo2, T.pousa2 - T.pulo2), 2.8) : topo(2);
  // agacha antes de pular e amortece ao pousar (squash) — tremores que morrem, função pura de t
  const ag = ss(t, T.agacha1, T.pulo1) * (1 - ss(t, T.pulo1, T.pulo1 + 0.1)) + ss(t, T.agacha2, T.pulo2) * (1 - ss(t, T.pulo2, T.pulo2 + 0.1));
  const pouso = baque(t, T.pousa1, 0.18, 4, 9) + baque(t, T.pousa2, 0.2, 4, 9);
  const noAr = (t > T.pulo1 && t < T.pousa1) || (t > T.pulo2 && t < T.pousa2);
  kid.position.set(...pos);
  corpo.scale.set(1 + 0.08 * ag + Math.abs(pouso) * 0.4, 1 - 0.16 * ag - Math.abs(pouso), 1 + 0.08 * ag);
  // direção: olha para a próxima plataforma; no 2º pulo dá um giro completo (como o "you spin" da referência)
  const rumo = Math.atan2(PL[1].p[0] - PL[0].p[0], PL[1].p[2] - PL[0].p[2]);
  // parado: de três quartos para a câmera; no ar: virado para onde pula (misturas de 0,2 s, nunca troca seca)
  const voa = ss(t, T.agacha1, T.pulo1 + 0.1) * (1 - ss(t, T.pousa1 - 0.05, T.pousa1 + 0.3)) + ss(t, T.agacha2, T.pulo2 + 0.1) * (1 - ss(t, T.pousa2 - 0.05, T.pousa2 + 0.3));
  kid.rotation.y = mix(0.35, rumo, voa) + outCubic(seg(t, T.pulo2 + 0.1, 0.8)) * Math.PI * 2;
  // braços e pernas
  const respira = Math.sin(t * 3.2) * 0.06;
  let bE = 0.15 + respira, bD = -0.15 - respira, pE = 0, pD = 0;
  if (noAr) { bE = 1.85; bD = -1.85; pE = 0.5; pD = -0.35; }
  else if (ag > 0.05) { bE = -0.6 * ag; bD = 0.6 * ag; }
  if (t > T.festa) { const f = Math.sin((t - T.festa) * 11) * 0.3; bE = 2.35 + f; bD = -2.35 - f; }
  bracoE.rotation.z = -bE; bracoD.rotation.z = -bD;   // z positivo levanta o braço para fora
  bracoE.rotation.x = noAr ? 0 : respira; bracoD.rotation.x = noAr ? 0 : -respira;
  pernaE.rotation.x = pE; pernaD.rotation.x = pD;
  // pulinhos de comemoração
  if (t > T.festa) kid.position.y += Math.abs(Math.sin((t - T.festa) * 5.5)) * 0.35 * ss(t, T.festa, T.festa + 0.2);
  cabeca.rotation.z = t > T.festa ? Math.sin((t - T.festa) * 5.5) * 0.08 : Math.sin(t * 1.7) * 0.03;
  const rost = t > T.festa ? ROSTOS.festa : (noAr ? ROSTOS.feliz : ROSTOS.foco);
  if (matCab[4].map !== rost) { matCab[4].map = rost; matCab[4].needsUpdate = true; }
  lavaTex.offset.set(t * 0.012, t * 0.02);
  // câmera: órbita lenta seguindo o personagem (alvo amortecido pela média das plataformas)
  const alvo = [mix(pos[0], 4.3, 0.35), pos[1] + 2.0, mix(pos[2], -2.3, 0.35)];
  aplicarCamera(camera, W, H, { az: mix(38, -18, inOut(t / DUR)), el: mix(10, 6, t / DUR), dist: mix(11, 9, inOut(t / DUR)), alvo, fov: 42 });
  if (qs.get('cam')) aplicarCamera(camera, W, H, cameraDeTexto(qs.get('cam')));   // câmera de inspeção (--cam)
  camPos.copy(camera.position);
  scene.updateMatrixWorld(true);
}
const camera = criarCamera(W, H);

// ---------------------------------------------------------------- interface 2D (como no jogo): nome, STAGE, brilhos, STAGE CLEAR
const ui = criarTexto('Luckiest Guy', S, '#fff'), nome = criarTexto('Fredoka', S, '#fff');
function contornado(f, ctx, s, x, y, o) { ctx.save(); ctx.lineJoin = 'round'; ctx.strokeStyle = o.borda || DS.contorno; ctx.lineWidth = (o.lw || 8) * S; ctx.font = `${o.peso || 400} ${o.tam * S}px "${o.familia}"`; ctx.textAlign = o.alinha || 'center'; ctx.textBaseline = 'middle'; ctx.globalAlpha = o.alfa ?? 1; ctx.strokeText(s, x, y); ctx.fillStyle = o.cor || '#fff'; ctx.fillText(s, x, y); ctx.restore(); }
function sobre(ctx, t) {
  if (ALFA) return;
  // brilho do sol (bloom simples): halo radial somado onde o sol está na tela
  const ps = naTela(camera, W, H, [sol.position.x, sol.position.y, sol.position.z]);
  const gr = ctx.createRadialGradient(ps.x, ps.y, 0, ps.x, ps.y, 420 * S);
  gr.addColorStop(0, 'rgba(255,248,225,.28)'); gr.addColorStop(1, 'rgba(255,240,210,0)');
  ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = gr; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over';
  // nome sobre a cabeça
  const pn = naTela(camera, W, H, [kid.position.x, kid.position.y + 3.0, kid.position.z]);
  contornado(nome, ctx, 'Rewind_Kid', pn.x, pn.y, { familia: 'Fredoka', peso: 700, tam: 30, lw: 7 });
  // placa STAGE no canto (interface)
  ctx.save(); const bx = W - 330 * S, by = 40 * S;
  ctx.fillStyle = '#1E2A5A'; ctx.strokeStyle = '#fff'; ctx.lineWidth = 6 * S; ctx.beginPath(); ctx.roundRect(bx, by, 290 * S, 84 * S, 18 * S); ctx.fill(); ctx.stroke(); ctx.restore();
  const st = t < T.pousa1 + 0.1 ? 'STAGE 6' : t < T.pousa2 + 0.1 ? 'STAGE 7' : 'LAST STAGE';
  contornado(ui, ctx, st, bx + 145 * S, by + 46 * S, { familia: 'Luckiest Guy', tam: 50, lw: 0.1, cor: '#fff' });
  // brilhos e STAGE CLEAR! ao pousar no WIN
  if (t > T.pousa2) {
    const k = outBack(seg(t, T.pousa2 + 0.1, 0.45), 1.8), pk = naTela(camera, W, H, [kid.position.x, kid.position.y + 1.2, kid.position.z]);
    const r = mulberry32(5);
    for (let i = 0; i < 14; i++) {
      const a = r() * 6.28, d = (120 + r() * 220) * S * outCubic(seg(t, T.pousa2, 0.8)), x = pk.x + Math.cos(a) * d, y = pk.y + Math.sin(a) * d, s = (10 + r() * 16) * S * (1 - seg(t, T.pousa2 + 0.4, 1.4));
      if (s <= 0) continue; ctx.fillStyle = i % 3 ? '#FFF6C8' : '#FFD21F'; ctx.beginPath();
      ctx.moveTo(x, y - s); ctx.quadraticCurveTo(x, y, x + s, y); ctx.quadraticCurveTo(x, y, x, y + s); ctx.quadraticCurveTo(x, y, x - s, y); ctx.quadraticCurveTo(x, y, x, y - s); ctx.fill();
    }
    ctx.save(); ctx.translate(W / 2, 190 * S); ctx.scale(k, k); ctx.rotate(-0.04);
    contornado(ui, ctx, 'STAGE CLEAR!', 0, 0, { familia: 'Luckiest Guy', tam: 130, lw: 22, cor: '#FFD21F', borda: '#5B2A0A' });
    ctx.restore();
  }
}

// ---------------------------------------------------------------- render e contrato com o render.mjs
const pipe = criarPipeline(renderer, W, H, { fps: FPS, alfa: ALFA, sub: RASCUNHO ? 4 : t => ((t > T.pulo2 && t < T.pousa2) ? 32 : 12), obturador: 0.5, ...DS.imagem });
function renderAt(t) { pipe.render(t, { estado, scene, camera, porSubquadro: LUZ.porSubquadro, sobre }); return t; }
window.renderAt = renderAt; window.grab = pipe.grab; window.DURATION = DUR; window.FPS = FPS; window.KEYS = KEYS;
window.SHOTS = [0]; window.FALTAM = pecasQueFaltam();
const gl = renderer.getContext(), dbg = gl.getExtension('WEBGL_debug_renderer_info');
window.gpuInfo = dbg ? gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) : 'placa desconhecida';
await renderer.compileAsync(scene, camera).catch(() => {});
if (qs.has('t')) renderAt(Number(qs.get('t'))); else if (qs.has('key')) renderAt(KEYS[Number(qs.get('key'))].t); else renderAt(0);
window.ready = true;
