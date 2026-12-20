// Draws frame by frame: scene picture, subtitle, episode title, fades.
const CV = document.getElementById('c'), CTX = CV.getContext('2d', { willReadFrequently: true });
let TEXT = {};
function setText(t) { TEXT = t; }
function caption(c, tx) {
  c.font = '600 46px "Noto Sans", "Noto Sans Display", "DejaVu Sans", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
  const ws = tx.split(' '), total = c.measureText(tx).width, want = Math.ceil(total / 1500); let L, max = total / want;
  do { L = ['']; for (const w of ws) { const q = (L[L.length - 1] + ' ' + w).trim(); if (c.measureText(q).width > max) L.push(w); else L[L.length - 1] = q; } max += 20; } while (L.length > want); // even lines, no stray last word
  L.forEach((l, i) => { const y = 1010 - (L.length - 1 - i) * 60; c.lineJoin = 'round'; c.strokeStyle = 'rgba(0,0,0,.85)'; c.lineWidth = 9; c.strokeText(l, W / 2, y); c.fillStyle = '#fff'; c.fillText(l, W / 2, y); });
}
function drawFrame(n, t) {
  const c = CTX; c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; let q = t, sh; for (sh of S[n]) { if (q < (sh.d || 10) - 1e-6) break; q -= sh.d || 10; }
  c.save(); drawShot(c, sh, q, t); c.restore();
  const T = TEXT[n] || {};
  if (T.ep && t < 5) { // episode title card over the first seconds
    const a = ease(t / .8) * ease((5 - t) / .8); c.globalAlpha = a; const g = c.createLinearGradient(0, 180, 0, 520); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(.5, 'rgba(0,0,0,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 180, W, 340);
    c.textAlign = 'center'; c.fillStyle = '#ffe2ae'; c.font = '600 34px "Noto Sans", "DejaVu Sans", sans-serif'; c.letterSpacing = '10px'; c.fillText(T.ep[0].toUpperCase(), W / 2, 315); c.letterSpacing = '0px'; c.fillStyle = '#fff'; c.font = '700 84px "Noto Serif", "DejaVu Serif", serif'; c.fillText(T.ep[1], W / 2, 410); c.globalAlpha = 1;
  }
  if (T.en && t >= T.start - .1 && t <= T.end + .5) caption(c, T.en);
  if (T.ep && t < .6) { c.fillStyle = `rgba(0,0,0,${1 - t / .6})`; c.fillRect(0, 0, W, H); }
}
async function frames(n, from, count, fps, q) { const o = []; for (let i = from; i < from + count; i++) { drawFrame(n, i / fps); o.push(CV.toDataURL('image/jpeg', q).slice(23)); } return o; }
