// Logo « Santé Sans Tabou » (SST Consulting) redessiné en vectoriel d'après l'affiche officielle
// (affiche_SST_crop.png, zone 590,185 → 665,285 : logo d'environ 60 × 80 px, trop petit pour être agrandi tel quel).
// Géométrie relevée au pixel près sur l'affiche (unités = pixels de l'affiche, origine = coin du recadrage) :
//   croix bleue en contour (bras de 24 u, trait de 6 u), feuille verte inclinée avec nervures claires et liseré blanc,
//   « SANTÉ » en capitales noires très grasses, « SANS TABOU » en petites capitales grises de même largeur.
// Validé par la production pour la version finale (6 décembre 2026). Si le fichier officiel du logo est fourni plus tard,
// le substituer ici : seules les couleurs et les proportions de l'affiche sont reprises.
const SST = {
  blue: '#2F6F9F', leafTip: '#8DC63F', leafMid: '#5EAD35', leafBase: '#3B9231', vein: '#EEF8DC', ink: '#1B232C', sub: '#3B4148',
  box: [8, 3, 68.5, 84],   // emprise : x0, y0, x1, y1
};
// contour de la croix (bras horizontal y 21 → 45,5 de x 8 → 68,5 ; bras vertical x 25,5 → 49,5 de y 3 → 52 sous la feuille)
SST.CROSS_AXIS = [[28.5, 6], [46.5, 6], [46.5, 24], [65.5, 24], [65.5, 42.5], [46.5, 42.5], [46.5, 52], [28.5, 52], [28.5, 42.5], [11, 42.5], [11, 24], [28.5, 24]];
function sstLeafPath(c) {   // feuille : pied en bas à gauche (27 ; 61,5), pointe en haut à droite (64 ; 10,5)
  c.beginPath(); c.moveTo(27, 61.5);
  c.bezierCurveTo(24, 52, 26, 36, 34, 26);
  c.bezierCurveTo(42, 16, 52, 11.5, 64, 10.5);
  c.bezierCurveTo(64, 22, 62, 38, 56, 48);
  c.bezierCurveTo(50, 57, 39, 62, 27, 61.5);
  c.closePath();
}
// nervure centrale épaisse, proche du bord gauche, qui s'arrête aux deux tiers ; 4 nervures secondaires vers le haut à droite
SST.MID = [[27.5, 60.5], [31, 38], [50.5, 19.5]];
SST.VEINS = [[0.78, 6.0, -2.4], [0.58, 6.4, -2.4], [0.40, 6.0, -2.0], [0.27, 5.6, -2.2]];
function sstQuad(P, u) { const a = 1 - u; return [a * a * P[0][0] + 2 * a * u * P[1][0] + u * u * P[2][0], a * a * P[0][1] + 2 * a * u * P[1][1] + u * u * P[2][1]]; }

// Dessine le logo. (cx, top) = centre horizontal et haut de l'emprise ; k = pixels par unité (logo ≈ 60,5 k × 81 k).
// a : avancement des animations, de 0 à 1 (cross = tracé de la croix, leaf = pousse de la feuille, vein = nervures,
// word = « SANTÉ », sub = « SANS TABOU ») ; tout à 1 par défaut.
function drawSSTLogo(c, cx, top, k, a = {}) {
  const A = Object.assign({ cross: 1, leaf: 1, vein: 1, word: 1, sub: 1 }, a);
  c.save(); c.translate(cx - 38.25 * k, top - 3 * k); c.scale(k, k);
  // croix : tracé progressif du contour (longueur totale ≈ 302 u)
  if (A.cross > 0) {   // axe du trait décalé de 3 u vers l'intérieur : le bord extérieur du trait de 6 u tombe sur l'emprise relevée
    const L = 302; c.save(); c.strokeStyle = SST.blue; c.lineWidth = 6; c.lineJoin = 'miter'; c.setLineDash([L * A.cross, L]);
    c.beginPath(); SST.CROSS_AXIS.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); c.stroke();
    c.restore();
  }
  // feuille : pousse depuis la base (échelle autour du pied), liseré blanc qui découpe la croix
  if (A.leaf > 0) {
    const e = A.leaf, s = 0.2 + 0.8 * e;
    c.save(); c.translate(26.5, 61.5); c.rotate(-0.35 * (1 - e)); c.scale(s, s); c.translate(-26.5, -61.5);
    sstLeafPath(c); c.lineWidth = 3.2; c.strokeStyle = '#FFFFFF'; c.lineJoin = 'round'; c.stroke();
    const g = c.createLinearGradient(60, 11, 28, 60); g.addColorStop(0, SST.leafTip); g.addColorStop(0.5, SST.leafMid); g.addColorStop(1, SST.leafBase);
    sstLeafPath(c); c.fillStyle = g; c.fill();
    const hl = c.createLinearGradient(40, 20, 52, 40); hl.addColorStop(0, 'rgba(255,255,255,.18)'); hl.addColorStop(1, 'rgba(255,255,255,0)');
    c.fillStyle = hl; c.fill();
    if (A.vein > 0) {
      c.strokeStyle = SST.vein; c.lineCap = 'round';
      const N = 30, M = Math.max(1, Math.round(N * A.vein));
      for (let i = 0; i < M; i++) {     // nervure centrale effilée : 2,6 u au pied → 1,2 u au bout
        const [x0, y0] = sstQuad(SST.MID, i / N), [x1, y1] = sstQuad(SST.MID, (i + 1) / N);
        c.lineWidth = 2.6 - 1.4 * i / N; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke();
      }
      SST.VEINS.forEach(([u, dx, dy], i) => {
        const v = Math.min(1, Math.max(0, (A.vein - 0.2 - i * 0.12) / 0.35)); if (v <= 0) return;
        const [x, y] = sstQuad(SST.MID, u);
        c.lineWidth = 1.9; c.beginPath(); c.moveTo(x, y);
        c.quadraticCurveTo(x + dx * 0.5 * v, y + dy * 0.1 * v, x + dx * v, y + dy * v); c.stroke();
      });
    }
    c.restore();
  }
  // texte
  const txt = (s, font, y, w, col, p, sp) => {
    if (p <= 0) return; c.save(); c.font = font; c.letterSpacing = sp + 'px';
    const m = c.measureText(s).width - sp; c.globalAlpha = Math.min(1, p * 1.4);
    c.translate(38.25, y + (1 - p) * 3); c.scale(w / m, 1); c.fillStyle = col; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    c.fillText(s, sp / 2, 0); c.restore();
  };
  txt('SANTÉ', '900 16.4px Montserrat', 75.6, 50.5, SST.ink, A.word, 0.2);
  txt('SANS TABOU', '700 6.6px Montserrat', 83.8, 48.5, SST.sub, A.sub, 0.5);
  c.restore();
}
