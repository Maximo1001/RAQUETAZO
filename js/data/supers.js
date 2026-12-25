// Súper golpes: dieciséis maneras de romper el punto. v: velocidad base, vp: lo que suma la potencia, top/side: efecto, ang: golpe por elevación, d: profundidad.
export const SUPERS = {
  rayo: { name: 'Rayo', col: '#ffd45a', desc: 'Pelotazo recto a toda velocidad', v: 43, vp: .07, top: 150, d: 9.9 },
  tornado: { name: 'Tornado', col: '#ff8a4a', desc: 'Bota y salta por encima del rival', v: 30, vp: .03, top: 620, d: 9 },
  curva: { name: 'Curva', col: '#5adcf0', desc: 'Se sale de la pista y vuelve a entrar', v: 30, vp: .03, top: 190, side: 760, min: 2.9, d: 9.9 },
  seda: { name: 'Seda', col: '#f0a8c8', desc: 'Dejada que muere junto a la red', ang: .42, top: -430, d: 1.7 },
  reloj: { name: 'Cámara lenta', col: '#4fd8c8', desc: 'La bola se para en el aire, el rival va a cámara lenta y luego sale disparada', v: 31, vp: .05, top: 210, d: 9.6 },
  sombra: { name: 'Sombra', col: '#9a7aff', desc: 'La bola desaparece. Solo queda su sombra en el suelo', v: 31, vp: .05, top: 170, d: 9.4 },
  gigante: { name: 'Bola gigante', col: '#ffb04a', desc: 'Crece por el camino y al botar empuja como un camión', v: 27, vp: .04, top: 260, d: 8.8 },
  meteoro: { name: 'Meteoro', col: '#ff6a3a', desc: 'Sube hasta perderse y cae a plomo', ang: 1.12, top: 60, d: 8.6 },
  zigzag: { name: 'Zigzag', col: '#8affc8', desc: 'Cambia de dirección a latigazos', v: 31, vp: .04, top: 170, d: 9.3 },
  canguro: { name: 'Canguro', col: '#ffd07a', desc: 'Va dando brincos por el aire y bota altísimo', v: 27, vp: .03, top: 130, d: 8.8 },
  miel: { name: 'Pegajosa', col: '#ffb01e', desc: 'Se queda pegada donde bota y al rival se le pegan los pies', v: 29, vp: .04, top: 90, d: 8.2 },
  bumeran: { name: 'Bumerán', col: '#7ae06a', desc: 'Bota y vuelve hacia la red', v: 29, vp: .04, top: -260, d: 9.2 },
  petardo: { name: 'Petardo', col: '#ff4a6a', desc: 'Explota al botar y sale hacia un lado', v: 32, vp: .05, top: 190, d: 9 },
  patin: { name: 'Patín', col: '#aef0ff', desc: 'No bota: resbala a un palmo del suelo', v: 32, vp: .05, top: 60, d: 8.6 },
  clones: { name: 'Clones', col: '#ff8ae0', desc: 'Salen tres bolas. Solo una es de verdad', v: 32, vp: .05, top: 180, d: 9.4 },
  onda: { name: 'Onda', col: '#6ab8ff', desc: 'Empuja al rival hacia atrás cuando bota', v: 35, vp: .05, top: 160, d: 9.8 },
};
/** Figura con la que cada personaje firma su súper: dibujo de partículas y cuántas vueltas o puntas lleva */
export const FIRMA = ['estrella', 'espiral', 'corona', 'alas', 'cruz', 'corazon', 'flor', 'garra', 'columna', 'infinito'];
