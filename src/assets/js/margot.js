// Margot patioan jolasean — begizta: amaierako jarrera = hasierakoa.
{
  const svg = document.getElementById("azala-svg"), bot = document.getElementById("azala-bot");
  const $ = (i) => svg.getElementById(i), rad = Math.PI / 180, K = 0.183;
  const lerp = (a, b, t) => a + (b - a) * t, clamp = (t) => Math.max(0, Math.min(1, t));
  const ease = (t) => t * t * (3 - 2 * t), sin = Math.sin, cos = Math.cos, TAU = Math.PI * 2;
  const R = (x, y) => [90 + (x - 190) * .185, 247 + (y - 165) * .185];   // piramidea
  const M = (x, y) => [435 + (x - 150) * .15, 232 + (y - 210) * .15];    // zurezko jolasa
  const P0 = [540, 464];

  // Bide bat (puntuak) → posizioa eta malda, luzeraren arabera
  function bidea(p) {
    const L = [0];
    for (let i = 1; i < p.length; i++) L.push(L[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]));
    const n = L[L.length - 1], at = (d) => {
      d = Math.max(0, Math.min(n, d)); let i = 1; while (i < L.length - 1 && L[i] < d) i++;
      const t = (d - L[i - 1]) / (L[i] - L[i - 1]); return [lerp(p[i - 1][0], p[i][0], t), lerp(p[i - 1][1], p[i][1], t)];
    };
    return { n, at: (u) => { const d = u * n, a = at(d - 9), b = at(d + 9); return { x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2, m: Math.atan2(b[1] - a[1], Math.abs(b[0] - a[0])) / rad }; } };
  }
  const lurEskala = (y) => .74 + (y - 392) * .0036;
  const ZUT = { lean: 0, buru: 0, bg: 14, bge: 16, bu: -12, bue: 14, hg: -3, hgk: 0, hu: 4, huk: 0, hop: 0, rot: 0 };

  function korrika(d, s) {
    const p = d / (92 * s) * TAU, a = sin(p), c = cos(p);
    return { lean: 9, buru: -5 + 2 * sin(2 * p), hg: 36 * a, hgk: 12 + 58 * Math.max(0, c), hu: -36 * a, huk: 12 + 58 * Math.max(0, -c),
      bg: -44 * a, bge: 72, bu: 44 * a, bue: 72, hop: 26 * Math.abs(c), rot: 0 };
  }
  const agurra = (t) => ({ ...ZUT, bg: 16, bge: 24, bu: 128 + 5 * sin(t * 9), bue: 30 + 24 * sin(t * 9), buru: 5 * sin(t * 4.5), lean: 2 * sin(t * 4.5), hop: 0 });
  const igo = (q) => { const a = sin(q); return { lean: 10, buru: -12, bg: 104 + 24 * a, bge: 30, bu: 140 - 24 * a, bue: 24, hg: 46 - 34 * a, hgk: 66 - 42 * a, hu: 46 + 34 * a, huk: 66 + 42 * a, hop: 0, rot: 0 }; };
  const eseri = { lean: -16, buru: 8, hg: 82, hgk: 8, hu: 76, huk: 6, bg: 98, bge: 14, bu: 136, bue: 12, hop: 0, rot: 0 };

  const mug = (dur, geru, pts, f, eskala, jarrera, ez = (u) => u) => {
    const b = bidea(pts);
    return { dur, geru, f, fn: (u, t) => { const q = b.at(ez(u)); const s = typeof eskala === "function" ? eskala(q.y, u) : eskala; return { x: q.x, y: q.y, s, ...jarrera(u, t, q, b.n * ez(u), s) }; } };
  };
  const txirrista = (dur, geru, pts, f, s) => mug(dur, geru, pts, f, s, (u, t, q) => ({ ...eseri, hip: 1, rot: q.m * .8, bg: 100 + 8 * sin(t * 14), bu: 140 - 8 * sin(t * 14), y: q.y - 9 * s }), (u) => u * u * .55 + u * .45);

  const sR = [[900,590],[800,650],[700,730],[620,800],[540,870],[450,900],[370,950],[300,1000],[215,1005]].map((p) => R(...p));
  const sM = [[590,740],[480,800],[400,890],[330,970],[250,1030],[175,1075]].map((p) => M(...p));
  const pirIgo = [[409, 424], [396, 392], [345, 326]], sP = .88, sZ = .74;
  const pirPlat = [[345, 326], [300, 330], [262, 332], sR[0]];
  const beld = [731, 474], lerroa = (y) => clamp((y - 330) / 90);
  const zuh = [M(2010, 1262), M(1960, 1080), M(1850, 965), M(1735, 925)], zG = M(1665, 918), zE = M(1100, 768), zZ = M(815, 768), zL = sM[0];

  const K0 = [
    { dur: 2.0, geru: "aurre", f: 1, fn: (u, t) => ({ x: P0[0], y: P0[1], s: 1, ...agurra(t) }) },
    mug(1.0, "aurre", [P0, [470, 462], pirIgo[0]], -1, (y) => y > 440 ? 1 : lerp(sP, 1, clamp((y - 424) / 38)), (u, t, q, d, s) => korrika(d, s)),
    mug(2.3, "aurre", pirIgo, -1, sP, (u, t) => igo(t * 8.5)),
    mug(1.7, "pir", pirPlat, -1, sP, (u, t) => ({ ...ZUT, bg: 70 + 20 * sin(t * 7), bge: 10, bu: -70 - 20 * sin(t * 7), bue: -10, hg: 16 * sin(t * 11), hu: -16 * sin(t * 11), hgk: 14, huk: 14, hop: 60 * Math.abs(sin(t * 5.54)) })),
    { dur: .5, geru: "pir", f: -1, fn: (u) => { const e = ease(u), a = lerp(42, 9, e) * sP; return { x: sR[0][0], y: sR[0][1] - a, s: sP, ...eseri, hip: 1, rot: 24 * e }; } },
    txirrista(1.35, "pir", sR, -1, sP),
    { dur: .55, geru: "aurre", f: 1, fn: (u) => ({ x: lerp(sR[8][0], 104, ease(u)), y: lerp(sR[8][1] + 14, 452, ease(u)), s: .94, ...ZUT, bg: -70, bu: 140, hg: 20, hgk: 40 * (1 - u), hu: -6, huk: 40 * (1 - u), hop: 150 * sin(Math.PI * u) }) },
    mug(2.5, "aurre", [[104, 452], [170, 488], [330, 490], [520, 484], [606, 476]], 1, 1, (u, t, q, d, s) => korrika(d, s)),
    mug(.6, "beld", [[606, 476], beld], 1, 1, (u, t, q, d, s) => korrika(d, s)),
    { dur: 4.2, geru: "beld", f: 1, begi: 1, fn: (u, t) => {
      // zulotik begiratu, desagertu, eta gora salto
      const h = (a, b) => ease(clamp((t - a) / (b - a)));
      const makur = h(0, .35) - h(2.6, 2.85) + h(3.55, 3.75) * .0, jauzi = t > 2.75 && t < 3.55 ? sin(Math.PI * (t - 2.75) / .8) : 0;
      const kulu = makur * sin(t * 5) * 1;
      return { x: beld[0] - 2 + 3.5 * kulu, y: beld[1], s: 1, ...ZUT, lean: 0, buru: 9 * kulu, hg: 100 * makur, hgk: 140 * makur, hu: 92 * makur, huk: 135 * makur,
        bg: 14 - 90 * jauzi, bge: 20, bu: 14 + 126 * jauzi, bue: 20, hop: 190 * jauzi - 96 * makur };
    } },
    mug(.75, "beld", [beld, [742, 430], zuh[0]], 1, (y, u) => lerp(1, sZ, u), (u, t, q, d, s) => korrika(d, s)),
    mug(1.4, "beld", zuh, -1, sZ, (u, t) => igo(t * 9)),
    mug(.4, "zura", [zuh[3], zG], -1, sZ, (u, t, q, d, s) => korrika(d, s)),
    { dur: .85, geru: "zura", f: -1, fn: (u) => ({ x: lerp(zG[0], zE[0], u), y: lerp(zG[1], zE[1], u), s: sZ, ...ZUT, lean: 14 * (1 - u), hg: 58 * sin(Math.PI * u), hgk: 20, hu: -50 * sin(Math.PI * u), huk: 30, bg: 120 * sin(Math.PI * u) + 14, bu: -90 * sin(Math.PI * u), bge: 16, bue: 10, hop: 170 * sin(Math.PI * u) }) },
    mug(1.2, "zura", [zE, [M(955, 0)[0], zE[1] + 7], zZ, zL], -1, sZ, (u, t) => ({ ...ZUT, bg: 78, bge: 6, bu: -78, bue: -6, lean: 6 * sin(t * 8), buru: -5 * sin(t * 8), hg: 24 * sin(t * 9), hu: -24 * sin(t * 9), hgk: 14, huk: 14 })),
    { dur: .45, geru: "zura", f: -1, fn: (u) => { const e = ease(u); return { x: sM[0][0], y: sM[0][1] - lerp(42, 9, e) * sZ, s: sZ, ...eseri, hip: 1, rot: 20 * e }; } },
    txirrista(1.05, "zura", sM, -1, sZ),
    { dur: .5, geru: "aurre", f: 1, fn: (u) => ({ x: lerp(sM[5][0], 452, ease(u)), y: lerp(sM[5][1] + 10, 404, ease(u)), s: lerp(sZ, .8, u), ...ZUT, bg: -70, bu: 140, hgk: 40 * (1 - u), huk: 40 * (1 - u), hop: 130 * sin(Math.PI * u) }) },
    mug(.85, "aurre", [[452, 404], [480, 440], P0], 1, (y) => lerp(.8, 1, clamp((y - 404) / 60)), (u, t, q, d, s) => korrika(d, s)),
    { dur: .9, geru: "aurre", f: 1, fn: (u) => ({ x: P0[0], y: P0[1], s: 1, ...agurra(0), hop: 70 * Math.max(0, sin(Math.PI * clamp(u * 1.6))) }) }
  ];
  let T = 0; for (const k of K0) { k.t0 = T; T += k.dur; }
  const ANG = ["lean", "buru", "rot", "bg", "bge", "bu", "bue", "hg", "hgk", "hu", "huk", "hop"];

  const el = {}; for (const i of ["margot", "mg", "mg-itz", "mg-goi0", "mg-goi", "mg-buru", "mg-zinta", "bu1", "bu2", "bg1", "bg2", "hu1", "hu2", "hu3", "hg1", "hg2", "hg3", "begi1", "begi2"]) el[i] = $(i);
  const geruak = { aurre: $("gune-aurre"), pir: $("gune-pir"), zura: $("gune-zura"), beld: $("gune-beld") };
  const T1 = (e, x, y, a) => el[e].setAttribute("transform", `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${a.toFixed(1)})`);

  function marraztu(t) {
    t = ((t % T) + T) % T;
    let i = K0.length - 1; while (K0[i].t0 > t) i--;
    const k = K0[i], tt = t - k.t0, p = k.fn(tt / k.dur, tt), a = K0[(i + K0.length - 1) % K0.length], q = a.fn(1, a.dur);
    const w = ease(clamp(tt / .2)); for (const n of ANG) p[n] = lerp(q[n] || 0, p[n] || 0, w);
    const fx = lerp(a.f, k.f, ease(clamp(tt / .16)));
    // aldakaren altuera: oin baxuena lurrean
    const hanka = (h, b) => 112 * cos(h * rad) + 104 * cos((h - b) * rad) + 64, alt = Math.max(hanka(p.hg, p.hgk), hanka(p.hu, p.huk));
    const s = K * p.s, y = p.hip ? p.y : p.y - (alt + p.hop) * s;
    if (el.margot.parentNode !== geruak[k.geru]) geruak[k.geru].appendChild(el.margot);
    el.mg.setAttribute("transform", `translate(${p.x.toFixed(2)} ${y.toFixed(2)}) scale(${(s * fx).toFixed(4)} ${s.toFixed(4)}) rotate(${p.rot.toFixed(1)})`);
    const lurrean = k.geru === "aurre" && !p.hip && i !== 2;
    el["mg-itz"].setAttribute("cx", p.x.toFixed(1)); el["mg-itz"].setAttribute("cy", p.y.toFixed(1)); el["mg-itz"].setAttribute("opacity", lurrean ? .35 - p.hop * .001 : 0);
    const G = `rotate(${p.lean.toFixed(1)})`; el["mg-goi"].setAttribute("transform", G); el["mg-goi0"].setAttribute("transform", G);
    T1("mg-buru", 25, -185, p.buru);
    T1("bg1", -30, -128, -p.bg); T1("bg2", 0, 82, -p.bge); T1("bu1", 84, -138, -p.bu); T1("bu2", 0, 82, -p.bue);
    T1("hg1", -28, 0, -p.hg); T1("hg2", 0, 112, p.hgk); T1("hu1", 36, 0, -p.hu); T1("hu2", 0, 112, p.huk);
    const oina = (h, b) => { const g = h - b; return p.hip ? 0 : g * .55; };
    T1("hg3", 0, 104, oina(p.hg, p.hgk)); T1("hu3", 0, 104, oina(p.hu, p.huk));
    T1("mg-zinta", -58, 6, p.lean + 6 + .3 * p.hg * (p.hip ? 0 : 1) + (p.hip ? 30 : 0));
    const b = k.begi ? ease(clamp(tt / k.dur)) * 1080 : 0;
    el.begi1.setAttribute("transform", `rotate(${b.toFixed(1)} 807 454)`); el.begi2.setAttribute("transform", `rotate(${(-b).toFixed(1)} 838.5 454.5)`);
  }

  let t = 0, azkena = 0, martxan = !matchMedia("(prefers-reduced-motion: reduce)").matches, ikusgai = true, zain = false;
  const urrats = (n) => {
    zain = false; if (!martxan || !ikusgai) { azkena = 0; return; }
    if (azkena) t = (t + Math.min(.05, (n - azkena) / 1000)) % T; azkena = n; marraztu(t); eskatu();
  };
  const eskatu = () => { if (!zain) { zain = true; requestAnimationFrame(urrats); } };
  const botoia = () => { const x = martxan ? bot.dataset.gelditu : bot.dataset.martxan; bot.setAttribute("aria-label", x); bot.title = x; bot.classList.toggle("geldirik", !martxan); };
  bot.addEventListener("click", () => { martxan = !martxan; azkena = 0; botoia(); eskatu(); });
  new IntersectionObserver((e) => { ikusgai = e[0].isIntersecting; if (ikusgai) eskatu(); }).observe(svg);
  svg.margotT = (x) => { martxan = false; marraztu(x); return T; };
  bot.hidden = false; botoia(); marraztu(0); eskatu();
}
