
// ================================================================ Short "Every FLOOR I climb… the LAVA gets FASTER" (vertical)
// Torre de 20 andares (plataformas em zigue-zague) com o poço do elevador ao lado; a lava sobe de baixo.
const ANDAR = 1.5, NA = 20;
const andarP = i => [(i % 2 ? 1.8 : -1.8), i * ANDAR, 0];                 // topo do andar i (1..20)
function torre() {
  for (let i = 1; i <= NA; i++) { const [x, y, z] = andarP(i); scene.add(caixa(3, 0.4, 2.6, i === NA ? '#FFD21F' : CORES[i % 6], x, y - 0.2, z, 0.05)); }
  scene.add(caixa(0.8, NA * ANDAR + 2, 0.8, '#8E9DAD', 0, (NA * ANDAR) / 2 - 1, -1.2, 0.05));        // coluna central
  const poco = new THREE.Group(); [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([x, z]) => poco.add(caixa(0.18, NA * ANDAR + 3, 0.18, '#3A4256', x, (NA * ANDAR) / 2, z, 0.02)));
  poco.position.set(5.2, 0, 0); scene.add(poco);
  const carro = new THREE.Group(); carro.add(caixa(2, 0.25, 2, '#FFC81F', 0, 0, 0, 0.03), caixa(2, 0.25, 2, '#FFC81F', 0, 2.4, 0, 0.03), caixa(0.2, 2.4, 2, '#FFC81F', -0.9, 1.2, 0, 0.03), caixa(0.2, 2.4, 2, '#FFC81F', 0.9, 1.2, 0, 0.03), caixa(2, 2.4, 0.2, '#E0A21A', 0, 1.2, -0.9, 0.03));
  carro.position.set(5.2, 0.2, 0); scene.add(carro);
  return { carro };
}
const andarTxt = (ctx, n) => painel(ctx, 'FLOOR', `${n}/20`);
function velo(ctx, x, t) { faixa(ctx, `LAVA SPEED x${x}`, 1, { y: 1640, cor: x > 3 ? '#FF5A4E' : '#FF8A1F', borda: '#5B1A0A', tam: 84 }); }

if (CENA === 'torre') {
  // Rewind e Mia sobem do andar 1 ao 5; a cada andar a lava acelera; o elevador com a placa OUT OF ORDER
  lava.visible = true; chao.visible = false; const { carro } = torre();
  const rw = boneco('rewind'), mi = boneco('mia');
  const ANDA = t => cl(t / 1.2, 0, 4);                         // andares subidos (0..4)
  const vel = t => 1 + Math.floor(ANDA(t));
  let ly = LAVA_Y, tp = 0;
  estadoCena = t => {
    if (t < tp) { ly = LAVA_Y; tp = 0; } for (; tp < t; tp += 1 / 60) ly += vel(tp) * 0.42 / 60;   // integra (puro: recomeça se voltar no tempo)
    lava.position.y = ly;
    const s = ANDA(t), i = Math.floor(s), k = s - i; const A = andarP(Math.max(1, i + 1)), B = andarP(Math.min(NA, i + 2));
    const p = i >= 4 ? andarP(5) : arco(A, B, ss(k, 0.4, 1), 0.9);
    pose(rw, { x: p[0], y: p[1], z: p[2] + 0.4, rumo: B[0] > A[0] ? Math.PI / 2 : -Math.PI / 2, t, ...corre(t, 12), rosto: 'foco' });
    const q = andarP(Math.max(1, Math.min(5, i + (k > 0.7 ? 1 : 0)))); pose(mi, { x: q[0] - 0.5, y: q[1], z: q[2] - 0.4, rumo: 0.3, t, bE: 2.3, bD: 2.3, rosto: 'espanto' });
    camPadrao(t, { az: 10, el: 8, dist: 16, alvo: [2.0, mix(2.5, 6.0, ss(t, 0, 5.5)), 0], fov: 60 });
  };
  sobreCena = (ctx, t) => {
    andarTxt(ctx, 1 + Math.floor(ANDA(t))); velo(ctx, vel(t), t);
    const q = naTela(camera, W, H, [4.6, 5.0, 0]); txt(ctx, 'OUT OF ORDER', q.x, q.y, { tam: 46, lw: 10, cor: '#FF5A4E' });
  };
}

if (CENA === 'foguete') {
  // o Inverted sobe do 10 ao 12 voando; a lava acelera muito (VROOOM) e o pega
  lava.visible = true; chao.visible = false; torre();
  const iv = boneco('inverted');
  const T = { pega: 4.4 };
  const ly = t => 9.5 + 0.3 * t + 8.5 * ss(t, 2.2, T.pega) ** 2;
  estadoCena = t => {
    lava.position.y = Math.min(ly(t), 12 * ANDAR + 0.3);
    const s = cl(t / 0.9, 0, 2.4), i = Math.floor(s), k = s - i; const A = andarP(10 + Math.min(i, 2)), B = andarP(10 + Math.min(i + 1, 2));
    let p = i >= 2 ? andarP(12) : arco(A, B, ss(k, 0.3, 1), 1.0);
    if (t > T.pega) p = [p[0], Math.max(lava.position.y - 1.6, p[1] - (t - T.pega) * 3), p[2]];
    pose(iv, { x: p[0], y: p[1], z: 0.4, rumo: B[0] > A[0] ? Math.PI / 2 : -Math.PI / 2, t, ...(t < 2.2 ? corre(t, 16) : { bE: 2.6, bD: 2.6 }), rosto: t > 2.6 ? 'espanto' : 'festa' });
    iv.g.visible = t < T.pega + 0.5;
    camPadrao(t, { az: 10, el: 22, dist: 13, alvo: [-0.4, 11 * ANDAR - 0.4, 0], fov: 60 });
  };
  sobreCena = (ctx, t) => {
    andarTxt(ctx, 10 + Math.min(2, Math.floor(cl(t / 0.9, 0, 2.4)))); velo(ctx, t < 2.2 ? 10 + Math.floor(t * 2) : 50, t);
    if (t > 2.4 && t < T.pega) { const q = naTela(camera, W, H, [0, lava.position.y + 1.4, 0]); txt(ctx, 'VROOOOM!', q.x, q.y, { tam: 110, lw: 16, cor: '#FFD21F' }); }
    oofTxt(ctx, [iv.g.position.x, 12 * ANDAR + 2, 0.4], t, T.pega, 130);
  };
}

if (CENA === 'elevador') {
  // a turma dentro do elevador subindo até o andar 20; a lava lá embaixo, devagar; DING + YOU WIN
  lava.visible = true; chao.visible = false; const { carro } = torre();
  const tm = ['rewind', 'mia', 'oops'].map(q => boneco(q));
  const T = { chega: 5.6, ding: 6.8 };
  const cy = t => mix(5 * ANDAR, NA * ANDAR + 0.2, inOut(seg(t, 0.3, T.chega - 0.3)));
  estadoCena = t => {
    lava.position.y = 3 * ANDAR - 4 + 0.08 * t;
    carro.position.y = cy(t);
    tm.forEach((b, i) => { const fe = t > T.ding ? festa(t, T.ding + i * 0.1) : null; pose(b, { ...(fe || {}), x: 5.2 - 0.6 + i * 0.6, y: carro.position.y + 0.13 + (fe ? fe.y : 0), z: 0.3 - (i % 2) * 0.4, rumo: 0, t, ...(fe ? {} : { bE: 0.3, bD: 0.3, rosto: i === 2 ? 'festa' : 'foco' }) }); });
    camPadrao(t, { az: 6, el: 6, dist: 12, alvo: [4.2, carro.position.y + 1.6, 0], fov: 60 });
    window.__flash = t >= T.ding ? Math.exp(-(t - T.ding) * 4) : 0;
  };
  sobreCena = (ctx, t) => {
    const f = window.__flash || 0; if (f > 0.01) { ctx.fillStyle = `rgba(255,250,220,${0.7 * f})`; ctx.fillRect(0, 0, W, H); }
    const n = Math.max(5, Math.min(20, Math.round(cy(t) / ANDAR))); andarTxt(ctx, n); velo(ctx, 1, t);
    if (t > T.ding - 0.1) { const q = naTela(camera, W, H, [5.2, carro.position.y + 3.2, 0]); txt(ctx, 'DING!', q.x, q.y, { tam: 90, lw: 14, cor: '#FFFFFF' }); brilhos(ctx, q.x, q.y, t, T.ding, 22, 420, 4); }
    faixa(ctx, 'YOU WIN!', outBack(seg(t, T.ding + 0.1, 0.4), 1.8), { y: 420, cor: '#FFD21F', tam: 150 });
  };
}
