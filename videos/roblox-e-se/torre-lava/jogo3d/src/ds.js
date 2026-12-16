// Sistema de design do protótipo "dentro do jogo" (modo estilo: método dos trechos 3D da referência, mundo nosso).
// Cores tiradas da nossa paleta 2D (kit) + céu e lava medidos no olho na folha referencias-baixadas/longos/folhas/3d.
export const DS = {
  ceu: ['#8C8AF2', '#C9A9F0', '#FFC9A6'],    // topo → meio → horizonte
  lava: ['#FF7A12', '#FFC23A', '#D9480F'],   // base · bolhas claras · manchas escuras
  pilar: '#3E4280', contorno: '#2B2340',
  plataformas: ['#5BD38A', '#7A7CF0', '#FFC94A', '#FF8FB8'],
  rewind: { pele: '#F6D2B0', camisa: '#19C2C2', calca: '#24304A', cabelo: '#1C1A26', fone: '#F4F2FA' },
  fonte: 'Luckiest Guy', tinta: '#FFFFFF', acento: '#FFD21F',
  heroi: [0, 1, 0],
  chave: { cor: '#FFF1DC', forca: 2.4, pos: [-6, 9, 6], raio: 1.4 },
  contra: { cor: '#FFC39A', forca: 1.6, pos: [6, 3, -8] },
  ambiente: 0.9,
  sombra: { cor: '#7A2E10', opacidade: 0.35 },
  imagem: { tom: 'neutro', exposicao: 1.05, contraste: 1.02, saturacao: 1.2, vinheta: 0.08, grao: 0.006 },
};
