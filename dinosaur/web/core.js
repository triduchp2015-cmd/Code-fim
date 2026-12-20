// Shared helpers: maths, colour, seeded random numbers, smooth paths.
const W = 1920, H = 1080, GY = 840, TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
const ease = t => { t = clamp(t); return t * t * (3 - 2 * t); };
const V = (v, t) => typeof v === 'function' ? v(t) : v;
// kf([t,v],[t,v]...) -> smooth keyframed value;  ln(a,b,d) -> straight line over d seconds
const kf = (...k) => t => {
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) if (t < k[i][0])
    return lerp(k[i - 1][1], k[i][1], ease((t - k[i - 1][0]) / (k[i][0] - k[i - 1][0])));
  return k[k.length - 1][1];
};
const ln = (a, b, d = 10) => t => lerp(a, b, t / d);
const osc = (mid, amp, speed = 1, ph = 0) => t => mid + amp * Math.sin(t * speed * TAU + ph);
const pulse = (t, t0, up = .15, down = .5) => t < t0 ? 0 : t < t0 + up ? (t - t0) / up : clamp(1 - (t - t0 - up) / down);
function rng(seed) { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const hash = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const hex = h => [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16));
const mix = (a, b, t) => { a = hex(a); b = hex(b); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], t)).toString(16).padStart(2, '0')).join(''); };
const dark = (c, f) => mix(c, '#0a0808', f), light = (c, f) => mix(c, '#fff4dc', f);
const rgba = (c, a) => { const [r, g, b] = hex(c); return `rgba(${r},${g},${b},${a})`; };
function canvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; }
function poly(c, p, close = true) { c.beginPath(); p.forEach((q, i) => i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1])); if (close) c.closePath(); }
// closed or open Catmull-Rom curve through points
function curve(c, p, close = true) {
  const n = p.length, g = i => close ? p[(i + n) % n] : p[clamp(i, 0, n - 1)];
  c.beginPath(); c.moveTo(p[0][0], p[0][1]);
  for (let i = 0; i < (close ? n : n - 1); i++) {
    const a = g(i - 1), b = g(i), d = g(i + 1), e = g(i + 2);
    c.bezierCurveTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1]);
  }
  if (close) c.closePath();
}
function ell(c, x, y, rx, ry, a = 0) { c.beginPath(); c.ellipse(x, y, Math.abs(rx), Math.abs(ry), a, 0, TAU); }
// scaly skin texture used on every animal
const SKIN = (() => {
  const [cv, c] = canvas(256, 256), r = rng(7);
  for (let y = 0; y < 256; y += 8) for (let x = 0; x < 256; x += 8) {
    const ox = (y / 8 % 2) * 4, v = r();
    c.fillStyle = v < .5 ? `rgba(0,0,0,${.05 + .16 * r()})` : `rgba(255,240,210,${.03 + .1 * r()})`;
    for (const dx of [0, 256, -256]) { ell(c, x + ox + dx + r(), y + 4, 3.6, 3.2); c.fill(); }
  }
  return cv;
})();
