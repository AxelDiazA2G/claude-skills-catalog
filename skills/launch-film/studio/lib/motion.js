// motion.js: pure functions of time for seek(t) films. Nothing here keeps state between frames.
// Load as a classic <script> (exposes window.M).
(function () {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, t) => a + (b - a) * t;

  // ---- easing (for keyed moves: camera, floods, wipes) ----
  const E = {
    linear: (x) => x,
    inOutSine: (x) => -(Math.cos(Math.PI * x) - 1) / 2,
    outCubic: (x) => 1 - (1 - x) ** 3,
    inCubic: (x) => x ** 3,
    inOutCubic: (x) => (x < 0.5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2),
    inOutQuint: (x) => (x < 0.5 ? 16 * x ** 5 : 1 - (-2 * x + 2) ** 5 / 2),
    outQuint: (x) => 1 - (1 - x) ** 5,
    outExpo: (x) => (x >= 1 ? 1 : 1 - 2 ** (-10 * x)),
    inOutExpo: (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x < 0.5 ? 2 ** (20 * x - 10) / 2 : (2 - 2 ** (-20 * x + 10)) / 2),
  };
  // eased progress of t through [t0, t1]
  const seg = (t, t0, t1, ease = E.inOutCubic) => ease(clamp((t - t0) / (t1 - t0)));

  // ---- springs: closed-form step response from 0 to 1 (k stiffness, d damping, unit mass) ----
  function spring(t, k = 170, d = 26) {
    if (t <= 0) return 0;
    const w0 = Math.sqrt(k), z = d / (2 * w0);
    if (z < 1) {
      const wd = w0 * Math.sqrt(1 - z * z), e = Math.exp(-z * w0 * t);
      return 1 - e * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t));
    }
    const e = Math.exp(-w0 * t);
    return 1 - e * (1 + w0 * t);
  }
  // presets, by what is moving. A tiny overshoot at most: real objects, not jelly.
  const S = {
    ui: [420, 34],     // buttons, presses, small pops
    card: [200, 26],   // cards, bubbles, containers
    type: [150, 25],   // big type and lock-ups: heavy, no visible overshoot
    soft: [90, 19],    // slow settles
    pop: [300, 18],    // things that land with a visible bounce (use sparingly)
  };
  // A value that changes target several times: one spring per change, summed. keys = [[time, value], ...].
  // Stays a pure function of t, so any frame can be rendered without the frames before it.
  function track(t, keys, k = 200, d = 26) {
    let v = keys[0][1];
    for (let i = 1; i < keys.length; i++) v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], k, d);
    return v;
  }
  // Two edges on different springs: the leading edge runs ahead, the trailing one catches up (stretch, then settle).
  function stretch(t, stops, lead = [420, 34], trail = [160, 24]) {
    const a = track(t, stops, ...lead), b = track(t, stops, ...trail);
    return [Math.min(a, b), Math.max(a, b)];
  }

  // ---- keyed values with eased segments: keys = [[t, v, ease?], ...], ease applies on the way INTO that key ----
  function keys(t, K) {
    if (t <= K[0][0]) return K[0][1];
    for (let i = 1; i < K.length; i++) if (t <= K[i][0]) {
      const [ta, va] = K[i - 1], [tb, vb, ease = E.inOutCubic] = K[i];
      return lerp(va, vb, ease((t - ta) / (tb - ta)));
    }
    return K[K.length - 1][1];
  }
  // Camera: keys = [[t, zoom, x, y, ease?], ...] where (x, y) is the world point at the centre of the frame.
  // Zoom interpolates in log space so a 1x→3x push feels even. One move per segment; never reverse direction back to back.
  function camera(t, K) {
    const z = Math.exp(keys(t, K.map((k) => [k[0], Math.log(k[1]), k[4]])));
    return { z, x: keys(t, K.map((k) => [k[0], k[2], k[4]])), y: keys(t, K.map((k) => [k[0], k[3], k[4]])) };
  }
  // CSS transform for a world container of size W×H under camera c
  const camCSS = (c, W, H) => `translate(${W / 2}px, ${H / 2}px) scale(${c.z}) translate(${-c.x}px, ${-c.y}px)`;
  // world point → screen point, and back
  const toScreen = (c, W, H, x, y) => [(x - c.x) * c.z + W / 2, (y - c.y) * c.z + H / 2];
  const toWorld = (c, W, H, sx, sy) => [(sx - W / 2) / c.z + c.x, (sy - H / 2) / c.z + c.y];

  // ---- deterministic randomness ----
  function rng(seed) {
    let s = seed >>> 0;
    return () => {
      s = (s + 0x6d2b79f5) >>> 0; let q = s;
      q = Math.imul(q ^ (q >>> 15), q | 1); q ^= q + Math.imul(q ^ (q >>> 7), q | 61);
      return ((q ^ (q >>> 14)) >>> 0) / 4294967296;
    };
  }

  // Keystroke times for `text` typed between t0 and t1 with a human rhythm: jittered gaps, a longer
  // gap after spaces and punctuation, a short hesitation before capitals. Returns one time per character.
  function typeTimes(text, t0, t1, seed = 7) {
    const R = rng(seed), g = [];
    for (let i = 0; i < text.length; i++) {
      const c = text[i], prev = text[i - 1] || '';
      let w = 0.65 + 0.7 * R();
      if (prev === ' ') w *= 1.35;
      if (/[,.?!]/.test(prev)) w *= 2.2;
      if (/[A-Z']/.test(c)) w *= 1.25;
      g.push(i === 0 ? 0 : w);
    }
    const sum = g.reduce((a, b) => a + b, 0) || 1;
    let acc = 0;
    return g.map((w) => (acc += w, t0 + (acc / sum) * (t1 - t0)));
  }

  // Beat grid: B(n) is the time of beat n (fractional beats allowed).
  const beatGrid = (t0, spb) => (n) => t0 + n * spb;

  const M = { clamp, lerp, E, seg, spring, S, track, stretch, keys, camera, camCSS, toScreen, toWorld, rng, typeTimes, beatGrid };
  if (typeof window !== 'undefined') window.M = M;
  if (typeof module !== 'undefined') module.exports = M;
})();
