// Exemplo conferido com three@0.187.0: cômodo em corte, boneco low poly, umidade subindo do solo, setas e legenda.
import * as THREE from 'three';

export function criaCena(canvas, W, H) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H, false);
  renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFShadowMap; // PCFSoftShadowMap foi removido no r187

  const scene = new THREE.Scene();
  scene.background = new THREE.Color('#e9e4da');
  const camera = new THREE.PerspectiveCamera(35, W / H, 0.1, 100);

  scene.add(new THREE.HemisphereLight('#ffffff', '#8a7a66', 1.6));
  const sol = new THREE.DirectionalLight('#ffffff', 2.2);
  sol.position.set(4, 8, 6); sol.castShadow = true;
  sol.shadow.mapSize.set(1024, 1024);
  Object.assign(sol.shadow.camera, { left: -5, right: 5, top: 6, bottom: -6 });
  scene.add(sol);

  const mat = (c) => new THREE.MeshStandardMaterial({ color: c, flatShading: true, roughness: 0.9 });
  const caixa = (w, h, d, c, x, y, z, pai = scene) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(c));
    m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; pai.add(m); return m;
  };

  // Solo em corte (terra) e laje
  caixa(6, 1.6, 3, '#b98a4e', 0, -0.8, 0);
  caixa(6, 0.15, 3, '#9b9b9b', 0, 0.075, 0);
  // Paredes do cômodo em corte (fundo e lateral) e teto
  caixa(6, 3, 0.15, '#d8d2c6', 0, 1.65, -1.45);
  caixa(0.15, 3, 3, '#cfc8bb', -2.95, 1.65, 0);
  caixa(6, 0.2, 3, '#7d7468', 0, 3.25, 0);
  // Escada simples
  for (let i = 0; i < 8; i++) caixa(0.9, 0.12, 0.35, '#6b4a2b', 2.2, 0.25 + i * 0.37, 1.1 - i * 0.32);

  // Boneco low poly (feito de caixas e cilindros de poucos lados)
  const boneco = new THREE.Group();
  const pele = '#f2c28b';
  caixa(0.5, 0.6, 0.3, '#f2d230', 0, 1.25, 0, boneco);          // tronco
  caixa(0.5, 0.25, 0.32, '#22305a', 0, 0.85, 0, boneco);        // quadril
  const cabeca = new THREE.Mesh(new THREE.IcosahedronGeometry(0.22, 0), mat(pele));
  cabeca.position.y = 1.78; cabeca.castShadow = true; boneco.add(cabeca);
  const chapeu = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.16, 7), mat('#f2c230'));
  chapeu.position.y = 1.96; boneco.add(chapeu);
  const membro = (c, x, y, comp) => {
    const piv = new THREE.Group(); piv.position.set(x, y, 0); boneco.add(piv);
    const m = caixa(0.16, comp, 0.16, c, 0, -comp / 2, 0, piv); return piv;
  };
  const bracoE = membro(pele, -0.34, 1.5, 0.55), bracoD = membro(pele, 0.34, 1.5, 0.55);
  const pernaE = membro('#22305a', -0.13, 0.75, 0.6), pernaD = membro('#22305a', 0.13, 0.75, 0.6);
  boneco.position.set(-0.6, 0.15, 0.2);
  scene.add(boneco);

  // Partículas de água: sobem pelo solo e entram pela parede
  const N = 120, gotas = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(0.035, 0), new THREE.MeshBasicMaterial({ color: '#3fa9f5' }), N);
  scene.add(gotas);
  const semente = (i, k) => { const s = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return s - Math.floor(s); };
  const tmp = new THREE.Object3D();

  // Setas (cilindro + cone) subindo do solo
  const setas = [];
  for (let i = 0; i < 4; i++) {
    const g = new THREE.Group();
    const haste = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.9, 6), new THREE.MeshBasicMaterial({ color: '#1f6fd1' }));
    const ponta = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.2, 6), haste.material);
    ponta.position.y = 0.55; g.add(haste, ponta);
    g.position.set(-2.2 + i * 1.5, -0.8, 1.55); scene.add(g); setas.push(g);
  }

  // Legenda como sprite com textura de canvas
  const legenda = (texto) => {
    const c = document.createElement('canvas'); c.width = 512; c.height = 128;
    const x = c.getContext('2d');
    x.font = '800 84px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.lineWidth = 14; x.strokeStyle = '#000'; x.strokeText(texto, 256, 64);
    x.fillStyle = '#fff'; x.fillText(texto, 256, 64);
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: false }));
    s.scale.set(2, 0.5, 1); s.renderOrder = 10; return s;
  };
  const rotulo = legenda('Volta'); rotulo.position.set(0, -0.3, 1.6); scene.add(rotulo);

  // Desenha o quadro do instante t (segundos). Tudo depende só de t: o mesmo t dá sempre o mesmo quadro.
  function quadro(t) {
    const anda = Math.sin(t * 6);
    bracoE.rotation.z = -0.9 + Math.sin(t * 9) * 0.3; bracoD.rotation.z = 0.9 - Math.sin(t * 9) * 0.3;
    pernaE.rotation.x = anda * 0.3; pernaD.rotation.x = -anda * 0.3;
    boneco.rotation.y = Math.sin(t * 0.8) * 0.4;

    for (let i = 0; i < N; i++) {
      const f = (t * 0.25 + semente(i, 1)) % 1;
      tmp.position.set(-2.8 + semente(i, 2) * 5.6, -1.5 + f * 3.2, -1.2 + semente(i, 3) * 2.6);
      tmp.scale.setScalar(f > 0.9 ? (1 - f) * 10 : 1);
      tmp.updateMatrix(); gotas.setMatrixAt(i, tmp.matrix);
    }
    gotas.instanceMatrix.needsUpdate = true;
    setas.forEach((s, i) => { s.position.y = -0.9 + ((t * 0.5 + i * 0.25) % 1) * 0.5; });

    // Câmera: aproximação lenta e leve giro
    // distância que faz caber 'largura' unidades na horizontal, em qualquer formato (9:16, 16:9...)
    const largura = 6.6, meiaH = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
    const caber = Math.max(largura / 2 / (meiaH * camera.aspect), 4.2 / meiaH);
    const a = 0.25 + Math.sin(t * 0.3) * 0.12, d = caber * (1.05 - Math.min(t, 6) * 0.015);
    camera.position.set(Math.sin(a) * d, 2.2, Math.cos(a) * d);
    camera.lookAt(0, 0.9, 0);
    renderer.render(scene, camera);
  }
  return { quadro, renderer };
}
