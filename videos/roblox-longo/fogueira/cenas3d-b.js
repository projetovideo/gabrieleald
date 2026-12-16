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
