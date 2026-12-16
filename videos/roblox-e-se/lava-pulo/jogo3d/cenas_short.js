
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
