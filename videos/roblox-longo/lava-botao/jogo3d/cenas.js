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
