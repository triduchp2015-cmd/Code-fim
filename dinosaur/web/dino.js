// The five species. Each is a spine with thickness, IK legs and its own head.
// Units are metres; feet stand on y = 0; animals face right before flipping.
const SP = {
  rex: {
    spine: [[-7, -3.5, .05, .05], [-5.4, -3.45, .2, .2], [-3.6, -3.4, .4, .42], [-1.8, -3.4, .68, .72], [-.3, -3.45, .95, 1.05], [1.1, -3.4, .95, 1.1], [2.1, -3.75, .78, .85], [2.8, -4.3, .6, .62], [3.25, -4.7, .52, .55]],
    hip: 4, neck: 6, stride: 4.4, headAng: .02, headS: 1.25,
    legs: [{ x: -.2, y: -3.2, l1: 1.5, l2: 1.45, a: [-.45, -.95], w: [.78, .42, .2, .2], bend: 1, foot: 'claw', fs: .62 }],
    arm: [1.75, -3.0]
  },
  tri: {
    spine: [[-4.3, -1.55, .05, .05], [-3.4, -1.85, .22, .22], [-2.4, -2.15, .52, .5], [-1.3, -2.25, .9, .95], [.1, -2.2, 1.05, 1.1], [1.3, -2.15, .9, .95], [2.1, -2.2, .7, .65], [2.6, -2.2, .6, .55]],
    hip: 3, neck: 5, stride: 2.6, headAng: .12, headS: 1.12,
    legs: [{ x: -1.35, y: -1.9, l1: .95, l2: .95, a: [0, -.18], w: [.6, .36, .26, .27], bend: 1, foot: 'pad', fs: .34 },
    { x: 1.35, y: -1.65, l1: .75, l2: .8, a: [0, -.18], w: [.44, .29, .23, .25], bend: -1, foot: 'pad', fs: .32, ph: .25 }]
  },
  ank: {
    spine: [[-4.6, -1.0, .1, .1], [-3.6, -1.1, .17, .17], [-2.5, -1.22, .34, .34], [-1.4, -1.32, .68, .68], [-.1, -1.4, .84, .82], [1.1, -1.25, .68, .68], [1.8, -1.15, .42, .42], [2.2, -1.12, .34, .34]],
    hip: 3, neck: 6, stride: 1.8, headAng: .12, headS: .95,
    legs: [{ x: -1.1, y: -1.05, l1: .58, l2: .55, a: [0, -.14], w: [.42, .28, .22, .23], bend: 1, foot: 'pad', fs: .28 },
    { x: 1.0, y: -.95, l1: .5, l2: .5, a: [0, -.14], w: [.34, .25, .2, .22], bend: -1, foot: 'pad', fs: .27, ph: .25 }]
  },
  edm: {
    spine: [[-5.2, -2.45, .06, .08], [-4, -2.5, .25, .25], [-2.6, -2.6, .45, .42], [-1.2, -2.75, .72, .75], [.1, -2.7, .78, .9], [1.2, -2.55, .62, .72], [1.9, -2.85, .42, .45], [2.3, -3.4, .32, .32], [2.6, -3.85, .28, .28]],
    hip: 3, neck: 5, stride: 3.2, headAng: .12, headS: 1.0,
    legs: [{ x: -1, y: -2.5, l1: 1.25, l2: 1.15, a: [-.16, -.36], w: [.62, .33, .2, .2], bend: 1, foot: 'pad', fs: .34 },
    { x: 1.2, y: -2.15, l1: 1.0, l2: 1.0, a: [0, -.16], w: [.28, .17, .12, .13], bend: -1, foot: 'pad', fs: .2, ph: .25 }]
  },
  pac: {
    spine: [[-2.5, -1.35, .03, .03], [-1.8, -1.35, .1, .1], [-1, -1.36, .19, .2], [-.25, -1.38, .33, .36], [.5, -1.45, .31, .36], [.9, -1.7, .2, .21], [1.1, -1.98, .16, .16]],
    hip: 3, neck: 4, stride: 1.7, headAng: .1, headS: 1.0,
    legs: [{ x: -.2, y: -1.3, l1: .58, l2: .58, a: [-.14, -.34], w: [.28, .16, .08, .08], bend: 1, foot: 'claw', fs: .22 }],
    arm: [.72, -1.3]
  }
};
const WHO = {
  vexa: { sp: 'rex', col: '#62616a', belly: '#a39a90', mark: '#2e2d35', eye: '#f2a81d', scar: 1 },
  korr: { sp: 'rex', col: '#6d4a35', belly: '#b08d6c', mark: '#38231a', eye: '#e8b52a', torn: 1 },
  ember: { sp: 'rex', col: '#9a9691', belly: '#d8d2c6', mark: '#7c7772', eye: '#ffb020', baby: 1 },
  thorn: { sp: 'tri', col: '#b48a58', belly: '#dcc193', mark: '#7d5530', eye: '#6b3d18', chip: 1 },
  tri: { sp: 'tri', col: '#a37d55', belly: '#d2b68b', mark: '#6e4c2e', eye: '#5b3414' },
  boulder: { sp: 'ank', col: '#6c6e6d', belly: '#a09c8e', mark: '#43474a', eye: '#c08a2a', moss: 1 },
  reed: { sp: 'edm', col: '#7c8449', belly: '#cdc792', mark: '#4c552c', eye: '#8a4a1a', stripe: '#e6dfae' },
  edm: { sp: 'edm', col: '#727a50', belly: '#beb98c', mark: '#485034', eye: '#7a441c', stripe: '#cfc99c' },
  flint: { sp: 'pac', col: '#c0622c', belly: '#ecc18a', mark: '#713113', eye: '#f0c030' },
  pac: { sp: 'pac', col: '#a85a30', belly: '#dfb582', mark: '#642f17', eye: '#e0b030' }
};
const rot = (p, o, a) => { const c = Math.cos(a), s = Math.sin(a), x = p[0] - o[0], y = p[1] - o[1]; return [o[0] + x * c - y * s, o[1] + x * s + y * c, p[2], p[3]]; };
function limbPath(p, w) { // tapered limb through joints, as one path
  const P = new Path2D(), E = (x, y, r) => { P.moveTo(x + r, y); P.arc(x, y, r, 0, TAU); };
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[i], b = p[i + 1], an = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2, x = Math.cos(an), y = Math.sin(an), A = w[i], B = w[i + 1];
    P.moveTo(a[0] - x * A, a[1] - y * A); P.lineTo(b[0] - x * B, b[1] - y * B); P.lineTo(b[0] + x * B, b[1] + y * B); P.lineTo(a[0] + x * A, a[1] + y * A); P.closePath(); E(b[0], b[1], B);
  }
  E(p[0][0], p[0][1], w[0]); return P;
}
const limb = (c, p, w) => c.fill(limbPath(p, w));
function ik(h, f, l1, l2, bend) {
  let dx = f[0] - h[0], dy = f[1] - h[1], d = Math.hypot(dx, dy); const D = Math.min(d, (l1 + l2) * .995), k = Math.max(1, d / (l1 + l2));
  const a = (l1 * l1 - l2 * l2 + D * D) / (2 * D), q = Math.sqrt(Math.max(0, l1 * l1 - a * a)); dx /= d; dy /= d;
  return [h[0] + dx * a * k + dy * q * bend, h[1] + dy * a * k - dx * q * bend];
}
function leg(c, L, C, S, ph, move, shade, hipOff, rest) {
  ph = ((ph % 1) + 1) % 1; const st = S.stride * .5; let fx, fy = 0;
  if (ph < .6) fx = lerp(st * .55, -st * .5, ph / .6); else { const u = (ph - .6) / .4; fx = lerp(-st * .5, st * .55, ease(u)); fy = -Math.sin(u * Math.PI) * st * .3; }
  fx = lerp(rest, fx, move); fy *= move;
  const F = [L.x + fx, fy], hip = [L.x + hipOff[0], L.y + hipOff[1]], lift = -fy * .5, an = [F[0] + L.a[0] - lift * .5, F[1] + L.a[1]];
  const kn = ik(hip, an, L.l1, L.l2, L.bend), w = L.w, s = L.fs;
  const g = c.createLinearGradient(0, L.y - w[0], 0, 0); g.addColorStop(0, dark(C.col, shade)); g.addColorStop(.55, dark(C.col, shade + .12)); g.addColorStop(1, dark(C.col, shade + .38)); c.fillStyle = g;
  const J = L.foot === 'claw' ? [hip, kn, an, [F[0], F[1] - w[3] * .6]] : [hip, kn, an], PA = limbPath(J, w), near = shade < .2;
  if (near) { const top = hip[1] - w[0], m = c.createLinearGradient(0, top, 0, 0); m.addColorStop(0, rgba(C.col, 0)); m.addColorStop(.28, rgba(C.col, .85)); m.addColorStop(.45, C.col); m.addColorStop(1, dark(C.col, .36)); c.fillStyle = m; }
  c.fill(PA);
  if (near) {
    c.save(); c.clip(PA); const pt = c.createPattern(SKIN, 'repeat'); pt.setTransform(new DOMMatrix().scale(.012)); c.fillStyle = pt; c.fillRect(hip[0] - 4, hip[1] - 1, 8, 6);
    c.lineCap = 'round'; c.strokeStyle = 'rgba(8,5,3,.13)'; for (const q of [1.1, .7]) { c.lineWidth = w[1] * q; c.beginPath(); c.moveTo(hip[0] - w[0] * 1.05, hip[1] + w[0] * .3); for (let i = 1; i < J.length; i++) c.lineTo(J[i][0] - w[i] * 1.05, J[i][1]); c.stroke(); }
    c.strokeStyle = 'rgba(255,236,200,.13)'; c.lineWidth = w[1] * .45; c.beginPath(); c.moveTo(hip[0] + w[0] * .55, hip[1]); for (let i = 1; i < J.length; i++) c.lineTo(J[i][0] + w[i] * .5, J[i][1]); c.stroke(); c.restore();
  }
  c.fillStyle = g;
  if (L.foot === 'claw') for (const [i, q] of [[-.35, .9], [.05, 1.15], [.4, 1]]) {
    const tx = F[0] + s * q, ty = F[1] - .02 + i * .1 * s; c.fillStyle = g;
    poly(c, [[F[0] - s * .35, F[1] - s * .42], [F[0] + s * .3, F[1] - s * .34], [tx, ty - s * .13], [tx, ty], [F[0] - s * .4, F[1]]]); c.fill();
    c.fillStyle = dark('#d8cbb0', shade + .15); poly(c, [[tx - s * .06, ty - s * .17], [tx + s * .32, ty + .01], [tx - s * .06, ty + .01]]); c.fill();
  } else {
    poly(c, [[F[0] - s * .85, F[1]], [F[0] - s * .7, F[1] - s * .8], [F[0] + s * .6, F[1] - s * .8], [F[0] + s * 1.1, F[1] - s * .2], [F[0] + s * 1.1, F[1]]]); c.fill();
    c.fillStyle = dark('#cdbfa0', shade + .2); for (let i = 0; i < 3; i++) { ell(c, F[0] + s * (.25 + i * .36), F[1] - s * .1, s * .17, s * .15); c.fill(); }
  }
}
function eyeSmall(c, x, y, r, C, P) {
  const b = P.blink || 0; c.fillStyle = dark(C.col, .6); ell(c, x, y, r * 1.45, r * 1.25); c.fill();
  c.fillStyle = C.eye; ell(c, x, y, r, r * (1 - b)); c.fill(); c.fillStyle = '#0d0906';
  if (C.sp === 'rex' && !C.baby) ell(c, x + r * .1, y, r * .24, r * .85 * (1 - b)); else ell(c, x + r * .1, y, r * .58, r * .58 * (1 - b)); c.fill();
  if (b < .6) { c.fillStyle = 'rgba(255,255,255,.9)'; ell(c, x + r * .35, y - r * .35, r * .2, r * .2); c.fill(); }
}
function skinClip(c, fn, C, a = 1) { c.save(); fn(); c.clip(); const p = c.createPattern(SKIN, 'repeat'); p.setTransform(new DOMMatrix().scale(.011)); c.globalAlpha = a; c.fillStyle = p; c.fillRect(-9, -9, 18, 18); c.restore(); }
function hg(c, C, y0, y1) { const g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, light(C.col, .14)); g.addColorStop(.5, C.col); g.addColorStop(1, mix(C.col, C.belly, .75)); return g; }
const cone = (c, x, y, tx, ty, w, bx = 0, by = 0, col = '#e6d9b8') => { // curved horn
  const a = Math.atan2(ty - y, tx - x) + Math.PI / 2, dx = Math.cos(a) * w, dy = Math.sin(a) * w, mx = (x + tx) / 2 + bx, my = (y + ty) / 2 + by;
  const g = c.createLinearGradient(x, y, tx, ty); g.addColorStop(0, dark(col, .35)); g.addColorStop(.5, col); g.addColorStop(1, dark(col, .25)); c.fillStyle = g;
  c.beginPath(); c.moveTo(x + dx, y + dy); c.quadraticCurveTo(mx + dx * .6, my + dy * .6, tx, ty); c.quadraticCurveTo(mx - dx * .6, my - dy * .6, x - dx, y - dy); c.closePath(); c.fill();
};
const HEAD = {
  rex(c, C, P) {
    const j = P.jaw || 0, up = [[-.4, -.42], [.05, -.56], [.38, -.62], [.62, -.5], [1.0, -.47], [1.35, -.36], [1.52, -.12], [1.46, .06], [1.1, .08], [.7, .12], [.3, .16], [.05, .34], [-.35, .42]];
    const lo = [[-.1, .1], [.35, .12], [.8, .1], [1.2, .07], [1.36, .08], [1.36, .2], [1.1, .31], [.7, .38], [.25, .44], [-.15, .42]], J = [.02, .16];
    c.save(); c.translate(...J); c.rotate(j * .62); c.translate(-J[0], -J[1]);
    c.fillStyle = mix(C.col, C.belly, .45); curve(c, lo); c.fill(); skinClip(c, () => curve(c, lo), C, .8);
    if (j > .04) {
      c.fillStyle = '#7c2226'; poly(c, [[.1, .16], [1.3, .1], [1.3, .16], [.2, .27]]); c.fill();
      c.fillStyle = '#b4525a'; ell(c, .72, .12, .45, .07, -.03); c.fill();
      c.fillStyle = '#efe6cb'; for (let i = 0; i < 9; i++) { const x = .5 + i * .092, h = .1 + .04 * (i % 2); poly(c, [[x, .12], [x + .07, .12], [x + .045, .12 - h]]); c.fill(); }
    }
    c.restore();
    if (j > .04) { const a = j * .62, e = rot([1.1, .12], J, a), f = rot([.4, .13], J, a); c.fillStyle = '#4b1015'; poly(c, [[.05, .1], [1.2, .04], lerp2([1.2, .04], e, .25), lerp2([.5, .1], f, .75), [.1, .3]]); c.fill(); }
    if (j > .04 || 1) { c.fillStyle = '#f3ead0'; for (let i = 0; i < 11; i++) { const x = .42 + i * .094, h = (.1 + .09 * Math.sin(i * 1.9 + 1) ** 2) * (j > .04 ? 1.15 : .55); poly(c, [[x, .06], [x + .08, .06], [x + .035, .08 + h]]); c.fill(); } }
    c.fillStyle = hg(c, C, -.6, .5); curve(c, up); c.fill(); skinClip(c, () => curve(c, up), C);
    c.strokeStyle = rgba(dark(C.col, .65), .55); c.lineWidth = .025; c.beginPath(); c.moveTo(1.45, .05); c.quadraticCurveTo(.8, .06, .25, .18); c.stroke();
    c.fillStyle = rgba(dark(C.col, .7), .28); ell(c, .78, -.2, .2, .1, -.1); c.fill(); ell(c, .12, -.05, .16, .22, .3); c.fill();
    c.fillStyle = dark(C.col, .75); ell(c, 1.32, -.22, .055, .035, .5); c.fill();
    if (C.torn) { c.strokeStyle = '#c98f78'; c.lineWidth = .035; c.beginPath(); c.moveTo(1.32, -.22); c.lineTo(1.5, -.13); c.stroke(); }
    eyeSmall(c, .4, -.36, C.baby ? .125 : .08, C, P);
    c.fillStyle = dark(C.mark, .1); if (!C.baby) { poly(c, [[.2, -.5], [.45, -.64], [.62, -.5], [.5, -.43], [.3, -.44]]); c.fill(); }
    if (C.scar) { c.strokeStyle = '#d9b3a4'; c.lineWidth = .035; c.beginPath(); c.moveTo(.28, -.62); c.lineTo(.4, -.36); c.lineTo(.56, -.1); c.stroke(); }
    if (P.hold) { // ferns or a bush carried in the jaws
      c.save(); c.translate(1.0, .14); for (let i = 0; i < 9; i++) frond(c, 0, 0, (i - 4) * .32 + Math.PI / 2 + .05 * Math.sin(i + (P.t || 0) * 5), 1 + .35 * hash(i), i % 2 ? '#5f8a3a' : '#3f6b2c'); c.restore();
      c.fillStyle = hg(c, C, -.6, .5); curve(c, [[.55, -.25], [1.1, -.3], [1.48, -.1], [1.46, .07], [1.1, .09], [.6, .13]]); c.fill();
    }
  },
  tri(c, C, P) {
    const j = P.jaw || 0, fr = []; for (let i = 0; i <= 14; i++) { const a = lerp(2.5, 5.35, i / 14), r = 1.02 + (i % 2 ? .07 : 0); fr.push([-.1 + Math.cos(a) * r * .95, -.3 + Math.sin(a) * r * 1.12]); }
    c.fillStyle = dark(C.mark, .15); curve(c, [...fr, [.3, .1]]); c.fill();
    const f2 = fr.map(([x, y]) => [lerp(-.05, x, .88), lerp(-.3, y, .88)]), g = c.createRadialGradient(-.1, -.3, .1, -.1, -.3, 1.1); g.addColorStop(0, C.col); g.addColorStop(.7, light(C.col, .12)); g.addColorStop(1, C.mark); c.fillStyle = g; curve(c, [...f2, [.3, .1]]); c.fill(); skinClip(c, () => curve(c, [...f2, [.3, .1]]), C);
    c.fillStyle = rgba('#a0421f', .4); ell(c, -.45, -.75, .2, .28, -.5); c.fill(); ell(c, .05, -1.0, .15, .26, .15); c.fill();
    cone(c, .38, -.42, 1.35, -1.12, .13, -.05, .16, '#b5a88a');
    c.save(); c.translate(.2, .3); c.rotate(j * .35); c.translate(-.2, -.3); c.fillStyle = mix(C.col, C.belly, .5); curve(c, [[.1, .3], [.7, .38], [1.15, .42], [1.2, .52], [.85, .62], [.2, .6]]); c.fill(); c.restore();
    const face = [[-.2, -.55], [.25, -.55], [.6, -.35], [.95, -.2], [1.25, 0], [1.42, .3], [1.36, .5], [1.2, .36], [.85, .38], [.4, .48], [0, .55], [-.3, .25]];
    c.fillStyle = hg(c, C, -.6, .6); curve(c, face); c.fill(); skinClip(c, () => curve(c, face), C);
    c.fillStyle = '#6f614b'; curve(c, [[1.08, -.02], [1.25, .0], [1.42, .3], [1.36, .5], [1.2, .36], [1.08, .28]]); c.fill();
    cone(c, .98, -.15, 1.16, -.58, .13, .04, 0); 
    const L = C.chip ? (P.broken ? .35 : .86) : 1; cone(c, .25, -.45, .25 + 1.05 * L, -.45 - 1.0 * L, .16, -.1 * L, .2 * L); if (C.chip) { c.fillStyle = '#f6efd8'; const bx = .25 + 1.05 * L, by = -.45 - L; poly(c, [[bx - .1, by + .02], [bx - .01, by - .03], [bx + .03, by + .1], [bx - .04, by + .13]]); c.fill(); }
    c.fillStyle = dark(C.col, .7); ell(c, 1.03, .06, .07, .045, .4); c.fill(); eyeSmall(c, .36, -.2, .08, C, P);
    c.strokeStyle = rgba(dark(C.col, .6), .5); c.lineWidth = .025; c.beginPath(); c.moveTo(1.3, .4); c.quadraticCurveTo(.8, .36, .3, .42); c.stroke();
    if (P.red) { c.fillStyle = rgba('#a8121c', .8); ell(c, 1.28, .38, .13, .12); c.fill(); }
  },
  ank(c, C, P) {
    const j = P.jaw || 0; cone(c, -.1, -.22, -.42, -.5, .13, 0, 0, '#a89f88');
    c.fillStyle = mix(C.col, C.belly, .5); c.save(); c.rotate(j * .35); curve(c, [[0, .1], [.5, .16], [.78, .2], [.7, .32], [.1, .34]]); c.fill(); c.restore();
    const f = [[-.25, -.3], [.15, -.36], [.5, -.27], [.8, -.08], [.88, .12], [.74, .2], [.3, .2], [-.2, .3]]; c.fillStyle = hg(c, C, -.35, .35); curve(c, f); c.fill(); skinClip(c, () => curve(c, f), C);
    c.fillStyle = dark(C.mark, .05); for (const [x, y] of [[0, -.26], [.2, -.27], [.4, -.2], [.56, -.1]]) { ell(c, x, y, .085, .06, .3); c.fill(); }
    cone(c, -.08, .12, -.4, .3, .11, 0, 0, '#b8ae94'); eyeSmall(c, .3, -.07, .062, C, P); c.fillStyle = '#26211c'; ell(c, .76, .02, .035, .025); c.fill();
    c.strokeStyle = rgba('#1b1815', .5); c.lineWidth = .02; c.beginPath(); c.moveTo(.82, .17); c.lineTo(.3, .2); c.stroke();
  },
  edm(c, C, P) {
    const j = P.jaw || 0; c.save(); c.translate(.05, .1); c.rotate(j * .45); c.translate(-.05, -.1);
    c.fillStyle = mix(C.col, C.belly, .6); curve(c, [[0, .05], [.5, .12], [1.0, .16], [1.12, .22], [1.0, .29], [.5, .3], [.05, .3]]); c.fill(); c.restore();
    if (j > .1) { c.fillStyle = '#5a1c1c'; poly(c, [[.2, .1], [1, .14], [.95, .14 + j * .25], [.2, .18]]); c.fill(); }
    c.fillStyle = mix(C.mark, '#a0402a', .45); curve(c, [[-.25, -.2], [-.12, -.42], [.15, -.42], [.3, -.25]]); c.fill();
    const f = [[-.3, -.2], [0, -.31], [.3, -.29], [.6, -.13], [.9, -.05], [1.15, .0], [1.24, .12], [1.12, .2], [.7, .15], [.3, .18], [0, .3], [-.28, .26]];
    c.fillStyle = hg(c, C, -.35, .35); curve(c, f); c.fill(); skinClip(c, () => curve(c, f), C);
    const bill = [[.82, -.07], [1.15, .0], [1.25, .12], [1.12, .21], [.82, .16]]; c.fillStyle = '#5d5540'; curve(c, bill); c.fill();
    if (P.red) { c.fillStyle = rgba('#b3121f', .92); curve(c, [[.72, .02], [.95, -.02], [1.18, .04], [1.26, .13], [1.12, .23], [.8, .2], [.62, .14]]); c.fill(); for (let i = 0; i < 4; i++) { const x = .75 + i * .13, l = .1 + .12 * hash(i + 3); c.fillRect(x, .15, .03, l); ell(c, x + .015, .15 + l, .022, .03); c.fill(); } }
    c.fillStyle = '#221a12'; ell(c, .88, -.0, .07, .025, .2); c.fill(); eyeSmall(c, .2, -.1, .07, C, P);
    c.strokeStyle = rgba(C.stripe, .7); c.lineWidth = .05; c.beginPath(); c.moveTo(.02, -.22); c.quadraticCurveTo(.02, .05, -.1, .2); c.stroke();
  },
  pac(c, C, P) {
    const j = P.jaw || 0; c.fillStyle = mix(C.col, C.belly, .6); c.save(); c.rotate(j * .4); curve(c, [[0, .04], [.3, .08], [.42, .1], [.36, .16], [.05, .17]]); c.fill(); c.restore();
    c.fillStyle = C.mark; for (const [x, y] of [[-.17, -.1], [-.14, -.0], [-.2, -.19], [-.08, .05]]) { cone(c, x + .05, y, x - .05, y + .01, .035, 0, 0, '#d8c9a4'); }
    const g = c.createRadialGradient(.02, -.28, .02, 0, -.16, .25); g.addColorStop(0, '#fbefcf'); g.addColorStop(1, '#b89a6c'); c.fillStyle = g; ell(c, 0, -.14, .22, .2, -.15); c.fill();
    const f = [[-.17, -.1], [.05, -.13], [.22, -.1], [.36, -.0], [.44, .07], [.4, .12], [.2, .1], [0, .15], [-.16, .12]]; c.fillStyle = hg(c, C, -.15, .16); curve(c, f); c.fill(); skinClip(c, () => curve(c, f), C, .8);
    c.fillStyle = '#c9ba92'; for (let i = 0; i < 5; i++) { ell(c, .2 + i * .04, -.1 + i * .03, .02, .02); c.fill(); }
    eyeSmall(c, .12, -.03, .042, C, P); c.fillStyle = '#20140c'; ell(c, .37, .03, .015, .01); c.fill();
  }
};
const lerp2 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)];
function frond(c, x, y, a, l, col) { // one fern leaf
  c.save(); c.translate(x, y); c.rotate(a); c.strokeStyle = col; c.lineCap = 'round'; c.lineWidth = l * .025; c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(l * .5, -l * .12, l, l * .1); c.stroke(); c.fillStyle = col;
  for (let i = 1; i < 12; i++) { const u = i / 12, px = l * u, py = -l * .24 * u * (1 - u) + l * .1 * u * u, s = l * .2 * Math.sin(Math.PI * (u * .85 + .12)); for (const d of [1, -1]) { poly(c, [[px - l * .02, py], [px + s * .45, py + d * s], [px + l * .035, py]]); c.fill(); } }
  c.restore();
}
/* Draw one animal. P: {phase, move, t, jaw, head, neck, tail, pitch, dy, hold, red, broken, blink, seed} */
function dino(c, who, P) {
  const C = WHO[who], S = SP[C.sp], t = P.t || 0, sd = P.seed || 0, mv = P.move || 0, HIP = S.spine[S.hip];
  const dy = (P.dy || 0) - Math.abs(Math.sin(P.phase * TAU)) * .05 * S.stride * .4 * mv + Math.sin(t * 1.7 + sd) * .018;
  const pitch = P.pitch || 0, neck = P.neck || 0, tail = P.tail || 0; let pts = S.spine.map(p => p.slice());
  for (let i = 0; i < S.hip; i++) { const u = (S.hip - i) / S.hip; pts[i][1] += Math.sin(t * 1.6 - u * 2.4 + sd) * .16 * u * u - tail * u * u * 1.6; pts[i][0] += Math.abs(tail) * u * u * .5; }
  const N = S.spine[S.neck - 1]; for (let i = S.neck; i < pts.length; i++) pts[i] = rot(pts[i], N, neck * (.5 + .5 * (i - S.neck) / (pts.length - S.neck)));
  pts = pts.map(p => { const q = rot(p, HIP, pitch); q[1] += dy; return q; });
  const at = q => { const r = rot(q, HIP, pitch); return [r[0] - q[0], r[1] - q[1] + dy]; };
  const ht = pts[pts.length - 1], legs = (far) => S.legs.forEach((L, i) => leg(c, L, C, S, P.phase + (far ? .5 : 0) + (L.ph || 0), mv, far ? .42 : .02, at([L.x, L.y]), (far ? .35 : -.12) * L.l1 * (L.bend)));
  const arm = (sh, o) => { if (!S.arm) return; const a = S.arm, q = at(a), x = a[0] + q[0] + o, y = a[1] + q[1], s = C.sp === 'rex' ? .75 : .42, w = Math.sin(t * 2 + sd) * .06; c.fillStyle = dark(C.col, sh); limb(c, [[x, y], [x + s * .25, y + s * .6], [x + s * .75, y + s * (.5 + w)]], [s * .2, s * .12, s * .08]); c.fillStyle = '#d8cbb0'; for (const k of [0, .14]) { poly(c, [[x + s * .75, y + s * (.45 + w + k)], [x + s * 1.02, y + s * (.6 + w + k)], [x + s * .75, y + s * (.56 + w + k)]]); c.fill(); } };
  legs(true); arm(.4, .12);
  const top = [], bot = []; pts.forEach((p, i) => { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = (b[1] - a[1]) / l, ny = -(b[0] - a[0]) / l; top.push([p[0] + nx * p[2], p[1] + ny * p[2]]); bot.push([p[0] - nx * p[3], p[1] - ny * p[3]]); });
  const out = [...top, ...bot.slice().reverse()];
  if (C.sp === 'ank') { const q = pts[0]; c.fillStyle = dark(C.col, .25); ell(c, q[0] - .25, q[1], .46, .34); c.fill(); c.fillStyle = C.col; ell(c, q[0] - .35, q[1] - .08, .27, .22); c.fill(); c.fillStyle = light(C.col, .15); ell(c, q[0] - .08, q[1] - .12, .2, .16); c.fill(); }
  const y0 = HIP[1] - HIP[2] + dy, y1 = HIP[1] + HIP[3] + dy, g = c.createLinearGradient(0, y0 - .1, 0, y1 + .1);
  g.addColorStop(0, light(C.col, .2)); g.addColorStop(.35, C.col); g.addColorStop(.72, mix(C.col, C.belly, .55)); g.addColorStop(1, dark(C.belly, .38));
  c.fillStyle = g; curve(c, out); c.fill();
  c.save(); curve(c, out); c.clip();
  const r = rng(sd * 31 + 5); // markings
  for (let i = 0; i < pts.length - 1; i++) for (let k = 0; k < 3; k++) { const u = k / 3, p = lerp2(pts[i], pts[i + 1], u), T = lerp2(top[i], top[i + 1], u), q = .35 + r() * .5, w = .07 + r() * .09; c.fillStyle = rgba(C.mark, .5); const e = lerp2(T, p, q * 1.5), an = [p[1] - T[1], T[0] - p[0]], L = Math.hypot(...an) || 1, nx = an[0] / L * w * (C.sp === 'pac' ? .5 : 1.3), ny = an[1] / L * w * (C.sp === 'pac' ? .5 : 1.3); c.beginPath(); c.moveTo(T[0] - nx * 1.4, T[1] - ny * 1.4); c.quadraticCurveTo(p[0] - nx, p[1] - ny, e[0], e[1]); c.quadraticCurveTo(p[0] + nx, p[1] + ny, T[0] + nx * 1.4, T[1] + ny * 1.4); c.fill(); }
  if (C.stripe) { c.strokeStyle = rgba(C.stripe, .75); c.lineWidth = .075; for (let i = S.neck - 1; i < pts.length - 1; i++) for (const u of [.15, .6]) { const a = lerp2(top[i], top[i + 1], u), b = lerp2(bot[i], bot[i + 1], u); c.beginPath(); c.moveTo(...a); c.lineTo(...b); c.stroke(); } }
  const pt = c.createPattern(SKIN, 'repeat'); pt.setTransform(new DOMMatrix().scale(.013)); c.fillStyle = pt; c.fillRect(-9, -8, 18, 10);
  c.strokeStyle = 'rgba(8,5,4,.13)'; for (const w of [.9, .55, .25]) { c.lineWidth = w * HIP[3] * .8; curve(c, bot, false); c.stroke(); }
  c.strokeStyle = 'rgba(255,238,205,.16)'; for (const w of [.28, .12]) { c.lineWidth = w * HIP[2]; curve(c, top, false); c.stroke(); }
  c.restore();
  if (C.sp === 'ank') for (let i = 2; i < pts.length - 1; i++) for (let k = 0; k < 3; k++) { // armour plates
    const u = k / 3, T = lerp2(top[i], top[i + 1], u), p = lerp2(pts[i], pts[i + 1], u), s = .1 + .12 * (i > 2 && i < 6); cone(c, T[0], T[1] + s * .4, T[0] - s * .5, T[1] - s * 1.1, s * .8, 0, 0, '#a59f8d');
    const m = lerp2(T, p, .55); c.fillStyle = dark(C.mark, .2); ell(c, m[0], m[1], s * .95, s * .62); c.fill(); c.fillStyle = light(C.col, .2); ell(c, m[0] - .01, m[1] - .03, s * .7, s * .4); c.fill(); if (i > 2) { const b = lerp2(p, T, -.12); cone(c, b[0], b[1], b[0] - s * .6, b[1] + s * 1.2, s * .6, 0, 0, '#bdb59d'); }
    if (C.moss && i > 2) { c.fillStyle = rgba('#5d7a35', .8); ell(c, T[0] + .1, T[1] + .06, .18, .08, .1); c.fill(); }
  }
  if (C.sp === 'edm') { c.fillStyle = C.mark; top.slice(1, 7).forEach((p, i) => { const q = top[i + 2]; for (let k = 0; k < 4; k++) { const e = lerp2(p, q, k / 4); poly(c, [[e[0] - .09, e[1] + .04], [e[0] - .03, e[1] - .1], [e[0] + .09, e[1] + .04]]); c.fill(); } }); }
  legs(false);
  if (C.baby) { c.strokeStyle = rgba('#e9e4da', .8); c.lineWidth = .05; for (let i = 1; i < pts.length; i++) for (let k = 0; k < 7; k++) { const p = lerp2(top[i - 1], top[i], k / 7), a = -2 + hash(i * 9 + k) * .9; c.beginPath(); c.moveTo(...p); c.lineTo(p[0] + Math.cos(a) * .3, p[1] + Math.sin(a) * .3); c.stroke(); } }
  arm(.06, 0);
  c.save(); c.translate(ht[0], ht[1]); c.rotate(S.headAng + neck * .45 + (P.head || 0) + pitch); const hs = S.headS * (C.baby ? 1.5 : P.calf ? 1.25 : 1); c.scale(hs, hs); HEAD[C.sp](c, C, P); c.restore();
}
// where the head of an animal sits (metres), used for close-up framing
const headAt = who => { const S = SP[WHO[who].sp], p = S.spine[S.spine.length - 1]; return [p[0] + .5, p[1]]; };
