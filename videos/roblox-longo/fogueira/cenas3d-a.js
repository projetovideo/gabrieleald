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
