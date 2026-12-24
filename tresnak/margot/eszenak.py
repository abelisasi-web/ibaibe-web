from mrig import *

S = .3
G = 282  # ground
def bg(cx=150, sx=150, sw=46):
    return (f'<circle cx="{cx}" cy="158" r="128" fill="var(--bg2)"/>'
            f'<ellipse cx="{sx}" cy="{G}" rx="{sw}" ry="7" fill="#1f1a26" opacity=".12"/>')
def a(vals, dur, kind="rotate", begin=0): return anim((vals, dur, begin), kind)
def anim_attr(attr, vals, dur, begin=0, kt=None):
    n = len(vals); kt = kt or ";".join(f"{i/(n-1):.4g}" for i in range(n))
    return (f'<animate attributeName="{attr}" values="{";".join(map(str, vals))}" keyTimes="{kt}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/>')
def M(x, y, pose=None, A=None, props=None, P="m", s=S): return margot(x, y, s, pose, A, props, P)
def merge(*ds):
    o = {}
    for d in ds: o.update(d)
    return o
def heart(x, y, r, c="#d93f76"):
    return (f'<path transform="translate({x} {y}) scale({r/10:g})" d="M0 9 C-14 0 -12 -10 -5 -10 C-2 -10 0 -7 0 -5 '
            f'C0 -7 2 -10 5 -10 C12 -10 14 0 0 9Z" fill="{c}"/>')
def note(x, y, c="#5b3a8e"):
    return (f'<g transform="translate({x} {y})" fill="{c}"><ellipse cx="0" cy="0" rx="6" ry="4.5" transform="rotate(-20)"/>'
            f'<rect x="4.5" y="-22" width="2.4" height="22"/><path d="M6.9 -22 Q16 -18 14 -8 Q12 -15 6.9 -14Z"/></g>')
def floaty(inner, dur, begin, dy=-60, dx=0):
    return (f'<g opacity="0">{inner}<animateTransform attributeName="transform" type="translate" values="0 0;{dx} {dy}" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.2;.7;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>')
BREATH = {"goi": ([0, 1.5, 0], 3), "buru": ([0, -3, 0, 2, 0], 4)}

SC = {}
def sc(id, eu, es):
    def d(f): SC[id] = (f, eu, es); return f
    return d

# 1 blackboard ---------------------------------------------------------------
@sc("arbela", "Margot arbelean kontu bat idazten", "Margot escribiendo una operación en la pizarra")
def _(P):
    x, y = 92, 200
    p, A = arm_anim("bu", [(178, 104), (196, 100), (214, 106), (232, 98), (250, 104), (178, 104)], 4, x, y, S, bend=1)
    board = ('<rect x="160" y="54" width="122" height="96" rx="6" fill="#7a4b2a"/><rect x="166" y="60" width="110" height="84" rx="3" fill="#2f5d3a"/>'
             '<path d="M178 150 L170 276 M264 150 L272 276" stroke="#7a4b2a" stroke-width="5" stroke-linecap="round"/>'
             '<rect x="200" y="142" width="22" height="5" rx="2" fill="#f5efe7"/>')
    txt = (f'<clipPath id="{P}k"><rect x="168" y="70" height="60" width="0">{anim_attr("width", [0, 0, 104, 104, 0], 4, kt="0;.05;.8;.97;1")}</rect></clipPath>'
           f'<text x="174" y="112" clip-path="url(#{P}k)" font-family="Nunito Sans,system-ui,sans-serif" font-weight="800" font-size="30" fill="#f5efe7">2+3=5</text>')
    chalk = '<rect x="-4" y="-14" width="7" height="16" rx="2" fill="#fff" transform="rotate(30)"/>'
    return bg(150, 110) + board + txt + M(x, y, merge(p, {"buru": 8, "goi": 3}), merge(A, {"buru": ([8, 4, 8], 4)}), {"bu": chalk}, P)

# 2 diabolo ------------------------------------------------------------------
@sc("diaboloa", "Margot diaboloarekin jolasten", "Margot jugando con el diábolo")
def _(P):
    x, y = 150, 205
    pl, Al = arm_anim("bg", [(112, 200), (112, 200), (108, 188), (112, 200)], 2, x, y, S, bend=-1)
    pr, Ar = arm_anim("bu", [(188, 200), (188, 200), (192, 188), (188, 200)], 2, x, y, S, bend=1)
    stick = lambda sgn: f'<path d="M0 0 L{sgn*14} -48" stroke="#c8312a" stroke-width="5" stroke-linecap="round"/>'
    L, R = (112-14, 200-48), (188+14, 200-48)
    dia = ('<g><path d="M-14 -11 L14 -11 L3 0 L14 11 L-14 11 L-3 0Z" fill="#f29a1e"/><rect x="-3" y="-3" width="6" height="6" fill="#c8312a"/>'
           '<animateTransform attributeName="transform" type="rotate" values="0;360" dur=".6s" repeatCount="indefinite" additive="sum"/></g>')
    mv = '<animateTransform attributeName="transform" type="translate" values="150 184;150 184;150 40;150 184;150 184" keyTimes="0;.3;.62;.94;1" calcMode="spline" keySplines="0 0 1 1;.2 .6 .4 1;.6 0 .8 .4;0 0 1 1" dur="2s" repeatCount="indefinite"/>'
    V = f"M{L[0]} {L[1]} L150 186 L{R[0]} {R[1]}"; T = f"M{L[0]} {L[1]} L150 {L[1]} L{R[0]} {R[1]}"
    string = (f'<path fill="none" stroke="#1f1a26" stroke-width="1.4" d="{V}">'
              f'{anim_attr("d", [V, V, T, T, V], 2, kt="0;.32;.4;.9;1")}</path>')
    return (bg() + M(x, y, merge(pl, pr, {"buru": -4}), merge(Al, Ar, {"buru": ([-4, -4, -12, -4], 2)}), {"bg": stick(-1), "bu": stick(1)}, P)
            + string + f'<g transform="translate(150 184)">{mv}{dia}</g>')

# 3 reading a book -------------------------------------------------------------
@sc("liburua", "Margot liburu bat irakurtzen", "Margot leyendo un libro")
def _(P):
    x, y = 150, 200
    pl, _a = arm_anim("bg", [(118, 184)], 0, x, y, S, bend=-1)
    pr, _b = arm_anim("bu", [(184, 184)], 0, x, y, S, bend=1)
    book = ('<g transform="translate(0 22)">' '<path d="M150 136 Q128 128 106 134 L108 176 Q130 170 150 178Z" fill="#fffaf2" stroke="#c8312a" stroke-width="3"/>'
            '<path d="M150 136 Q172 128 194 134 L192 176 Q170 170 150 178Z" fill="#fffaf2" stroke="#c8312a" stroke-width="3"/>'
            '<path d="M114 146 H142 M114 153 H142 M114 160 H136 M158 146 H186 M158 153 H186 M158 160 H178" stroke="#c2b8c9" stroke-width="2"/>'
            '<g><path d="M150 136 Q172 128 194 134 L192 176 Q170 170 150 178Z" fill="#fff6ea" stroke="#e0d2c0" stroke-width="1.5"/>'
            '<animateTransform attributeName="transform" type="matrix" values="1 0 0 1 0 0;1 0 0 1 0 0;-1 0 0 1 300 0;-1 0 0 1 300 0" keyTimes="0;.7;.85;1" dur="4s" repeatCount="indefinite"/></g></g>')
    return bg() + M(x, y, merge(pl, pr, {"buru": 6}), {"buru": ([6, 2, 6], 4), "goi": ([0, 1, 0], 4)}, None, P) + book

# 4 waving with hearts ------------------------------------------------------------
@sc("agurka", "Margot kaixo esaten", "Margot saludando")
def _(P):
    x, y = 150, 200
    p = {"bu1": -125, "bu2": -35}
    hs = "".join(floaty(heart(0, 0, r, c), 3, b, -70, dx) for (r, c, b, dx) in [(9, "#d93f76", 0, -10), (7, "#c8312a", 1, 12), (8, "#f29a1e", 2, -4)])
    return (bg() + M(x, y, merge(p, {"buru": -5}), {"bu2": ([0, 30, 0], 1), "buru": ([-5, -1, -5], 2), "goi": ([0, -2, 0], 2)}, None, P)
            + f'<g transform="translate(216 120)">{hs}</g>')

# 5 jump rope ------------------------------------------------------------------
@sc("soka", "Margot sokasaltoan", "Margot saltando a la comba")
def _(P):
    x, y = 150, 196
    p = {"bg1": 42, "bg2": -40, "bu1": -42, "bu2": 40}
    hl, hr = hand_pos("bg", x, y, S, p), hand_pos("bu", x, y, S, p)
    def cur(peak):
        c = (peak - .25*hl[1]) / .75
        return f"M{hl[0]:.1f} {hl[1]:.1f} C{hl[0]-26:.1f} {c:.1f} {hr[0]+26:.1f} {c:.1f} {hr[0]:.1f} {hr[1]:.1f}"
    up, dn = cur(26), cur(G + 6)
    D = 1
    jump = (["0 0", "0 0", "0 -22", "0 0", "0 0"], D)
    jk = 'keyTimes="0;.3;.5;.7;1"'
    rope = (f'<path fill="none" stroke="#f29a1e" stroke-width="3" stroke-linecap="round" d="{up}">'
            f'{anim_attr("d", [up, up, dn, dn, up], D, kt="0;.1;.4;.6;1")}</path>')
    jt = a(*jump, kind="translate").replace('keyTimes="0;0.25;0.5;0.75;1"', jk)
    return (bg() + M(x, y, p, {"mg": jump, "hu2": ([0, 0, -10, 0, 0], D), "hg2": ([0, 0, 10, 0, 0], D)}, None, P).replace('keyTimes="0;0.25;0.5;0.75;1"', jk)
            + f'<g>{jt}{rope}</g>')

# 6 voting -------------------------------------------------------------------
@sc("botoa", "Margot botoa ematen", "Margot votando")
def _(P):
    x, y = 104, 200
    p, A = arm_anim("bu", [(164, 168), (166, 150), (176, 158), (176, 158), (164, 168)], 3, x, y, S, bend=1)
    box = ('<path d="M162 196 L252 196 L246 280 L168 280Z" fill="#f5efe7" stroke="#137a94" stroke-width="3"/>'
           '<rect x="158" y="188" width="98" height="10" rx="3" fill="#137a94"/><rect x="186" y="190" width="40" height="4" rx="2" fill="#0d5a6d"/>'
           '<rect x="190" y="224" width="34" height="26" rx="4" fill="#c8312a"/><path d="M199 237 l6 6 l11 -12" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    env = (f'<g><rect x="-12" y="-26" width="24" height="32" rx="2" fill="#fff" stroke="#9aa3ad" stroke-width="1.5"/><path d="M-12 -26 l12 10 l12 -10" stroke="#9aa3ad" stroke-width="1.5" fill="none"/>'
           f'{anim_attr("opacity", [1, 1, 0, 0, 1], 3, kt="0;.5;.52;.97;1")}</g>')
    return (bg(150, 120) + M(x, y, merge(p, {"buru": 6}), merge(A, {"buru": ([6, 9, 9, 9, 6], 3)}), {"bu": env}, P) + box)

# 7 balloons -------------------------------------------------------------------
@sc("puxikak", "Margot puxikekin", "Margot con globos")
def _(P):
    x, y = 130, 200
    p = {"bu1": -150, "bu2": -10}
    h = hand_pos("bu", x, y, S, p)
    bl = ""
    for (bx, by, c, d) in [(206, 40, "#c8312a", 0), (238, 62, "#137a94", .7), (212, 84, "#f29a1e", 1.4)]:
        bl += (f'<g><path d="M{h[0]:.1f} {h[1]-10:.1f} Q{(h[0]+bx)/2+6:.1f} {(h[1]+by)/2:.1f} {bx} {by+20}" stroke="#5d5566" stroke-width="1.2" fill="none"/>'
               f'<ellipse cx="{bx}" cy="{by}" rx="17" ry="21" fill="{c}"/><path d="M{bx-3} {by+20} l3 5 l3 -5Z" fill="{c}"/>'
               f'<ellipse cx="{bx-6}" cy="{by-8}" rx="4" ry="6" fill="#fff" opacity=".35"/>'
               f'{a(["0", "3", "0", "-3", "0"], 4, "rotate", d)}</g>')
    bl = bl.replace('additive="sum"', f'additive="sum"').replace('type="rotate" additive="sum" values="0;3;0;-3;0"', f'type="rotate" additive="sum" values="0 {h[0]:.0f} {h[1]:.0f};4 {h[0]:.0f} {h[1]:.0f};0 {h[0]:.0f} {h[1]:.0f};-4 {h[0]:.0f} {h[1]:.0f};0 {h[0]:.0f} {h[1]:.0f}"')
    return bg() + bl + M(x, y, merge(p, {"buru": 4}), merge(BREATH, {"bg2": ([10, 20, 10], 3)}), None, P)

# 8 alarm clock -----------------------------------------------------------------
@sc("erlojua", "Margot iratzargailuarekin", "Margot con el despertador")
def _(P):
    x, y = 150, 200
    pl, _1 = arm_anim("bg", [(122, 190)], 0, x, y, S, bend=-1)
    pr, _2 = arm_anim("bu", [(180, 190)], 0, x, y, S, bend=1)
    clock = ('<g><circle cx="-16" cy="-30" r="10" fill="#f29a1e"/><circle cx="16" cy="-30" r="10" fill="#f29a1e"/>'
             '<path d="M-14 26 l-6 10 M14 26 l6 10" stroke="#5d5566" stroke-width="4" stroke-linecap="round"/>'
             '<circle r="32" fill="#c8312a"/><circle r="25" fill="#fff"/>'
             '<path d="M0 -20 V-16 M20 0 H16 M0 20 V16 M-20 0 H-16" stroke="#1f1a26" stroke-width="2"/>'
             '<path d="M0 0 V-14" stroke="#1f1a26" stroke-width="3" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" values="0;360" dur="3s" repeatCount="indefinite"/></path>'
             '<path d="M0 0 H10" stroke="#1f1a26" stroke-width="3" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" values="0;360" dur="36s" repeatCount="indefinite"/></path>'
             '<circle r="3" fill="#1f1a26"/>'
             f'{a([0, -7, 7, -7, 7, 0, 0], 1.6)}</g>')
    ring = ''.join(f'<path d="{d}" stroke="#f29a1e" stroke-width="3" fill="none" stroke-linecap="round">{anim_attr("opacity", [0, 1, 0, 0], 1.6, kt="0;.2;.6;1")}</path>'
                   for d in ("M104 150 q-8 6 -6 16", "M198 150 q8 6 6 16", "M94 140 q-14 10 -12 30", "M208 140 q14 10 12 30"))
    return (bg() + M(x, y, merge(pl, pr, {"buru": -3}), {"buru": ([-3, 3, -3], .8), "goi": ([0, -2, 2, 0], 1.6)}, None, P)
            + f'<g transform="translate(151 178)">{clock}</g>' + ring)

# 9 going to school with backpack -------------------------------------------------------
@sc("motxila", "Margot motxilarekin eskolara", "Margot va al cole con su mochila")
def _(P):
    x, y = 150, 198
    p = {"bu1": -6, "bu2": -4}
    bag = ('<rect x="-22" y="0" width="44" height="50" rx="10" fill="#137a94"/><rect x="-16" y="22" width="32" height="20" rx="5" fill="#0d5a6d"/>'
           '<path d="M-10 0 Q0 -14 10 0" stroke="#0d5a6d" stroke-width="4" fill="none"/><circle cx="0" cy="30" r="3" fill="#f29a1e"/>')
    walk = .9
    return (bg() + M(x, y, merge(p, {"buru": -3}), {"mg": (["0 0", "0 -6", "0 0", "0 -6", "0 0"], walk*2, "translate"),
                                                     "hu1": ([-4, 6, -4, -12, -4], walk*2), "hg1": ([3, -10, 3, 10, 3], walk*2),
                                                     "hu2": ([0, 10, 0, 0, 0], walk*2), "hg2": ([0, 0, 0, 10, 0], walk*2),
                                                     "bg1": ([14, 26, 14, 2, 14], walk*2), "bu1": ([0, -8, 0, 8, 0], walk*2),
                                                     "buru": ([-3, 2, -3, 2, -3], walk*2)}, {"bu": bag}, P))

# 10 eating ------------------------------------------------------------------
@sc("jaten", "Margot jangelan jaten", "Margot comiendo en el comedor")
def _(P):
    x, y = 150, 196
    p, A = arm_anim("bg", [(146, 198), (146, 198), (156, 164), (156, 164), (146, 198)], 3, x, y, S, bend=1)
    pr, _ = arm_anim("bu", [(198, 206)], 0, x, y, S, bend=1)
    spoon = '<g transform="rotate(-102)"><rect x="-2" y="-4" width="4" height="24" rx="2" fill="#9aa3ad"/><ellipse cx="0" cy="25" rx="5.5" ry="7.5" fill="#b9c0c8"/></g>'
    table = ('<rect x="62" y="214" width="176" height="12" rx="4" fill="#b8763c"/><path d="M76 226 V282 M224 226 V282" stroke="#9a5f2c" stroke-width="7"/>'
             '<path d="M118 196 Q150 230 182 196Z" fill="#fff" stroke="#137a94" stroke-width="3"/><path d="M122 198 Q150 208 178 198" stroke="#f29a1e" stroke-width="5" fill="none"/>'
             '<path d="M200 214 v-26 h16 v26" fill="#bfe4ef" stroke="#137a94" stroke-width="2"/><rect x="201" y="198" width="14" height="15" fill="#e9f6fa"/>')
    steam = ''.join(floaty(f'<path d="M{sx} 190 q-5 -8 0 -16 q5 -8 0 -16" stroke="#c2b8c9" stroke-width="3" fill="none" stroke-linecap="round"/>', 2.4, b, -14)
                    for sx, b in ((138, 0), (160, 1.2)))
    return bg(150, 150, 0) + M(x, y, merge(p, pr, {"buru": 3}), merge(A, {"buru": ([3, 3, -2, -2, 3], 3)}), {"bg": spoon}, P) + table + steam

# 11 breakfast at sunrise ----------------------------------------------------------------
@sc("gosaria", "Margot goizean goiz gosaltzen", "Margot desayunando temprano")
def _(P):
    x, y = 150, 200
    p, A = arm_anim("bg", [(146, 192), (146, 192), (152, 148), (152, 148), (146, 192)], 4, x, y, S, bend=1)
    pl, _ = arm_anim("bu", [(196, 172)], 0, x, y, S, bend=1)
    d = [a1 + a2 for a1, a2 in zip(A["bg1"][0], A["bg2"][0])]
    tilt = [0, 0, -18, -18, 0]
    kont = ";".join(f"{-v + t:.1f}" for v, t in zip(d, tilt))
    mug = ('<g><path d="M-12 -14 h24 v22 q0 8 -8 8 h-8 q-8 0 -8 -8Z" fill="#f29a1e"/><path d="M12 -8 q9 0 9 7 q0 7 -9 7" stroke="#f29a1e" stroke-width="4" fill="none"/>'
           '<rect x="-12" y="-14" width="24" height="4" fill="#7a4b2a"/>'
           f'<animateTransform attributeName="transform" type="rotate" additive="sum" values="{kont}" keyTimes="0;0.25;0.5;0.75;1" calcMode="spline" keySplines="{SPL};{SPL};{SPL};{SPL}" dur="4s" repeatCount="indefinite"/></g>')
    crois = '<path d="M-16 0 Q-10 -14 0 -12 Q10 -14 16 0 Q8 -4 0 -2 Q-8 -4 -16 0Z" fill="#e8a54b" stroke="#b9772b" stroke-width="1.5"/>'
    sun = ('<g transform="translate(62 70)"><circle r="20" fill="#f9c74f"/><g stroke="#f9c74f" stroke-width="4" stroke-linecap="round">'
           + "".join(f'<path d="M0 -28 V-36" transform="rotate({i*45})"/>' for i in range(8))
           + '<animateTransform attributeName="transform" type="rotate" values="0;45" dur="6s" repeatCount="indefinite"/></g></g>')
    return bg() + sun + M(x, y, merge(p, pl, {"buru": 2}), merge(A, {"buru": ([2, 2, 8, 8, 2], 4)}), {"bg": mug, "bu": crois}, P)

# 12 watering the garden -----------------------------------------------------------
@sc("baratza", "Margot baratzean ureztatzen", "Margot regando la huerta")
def _(P):
    x, y = 96, 200
    p, _ = arm_anim("bu", [(168, 150)], 0, x, y, S, bend=1)
    can = ('<g><path d="M-6 -14 h40 v34 h-40Z" fill="#6fa83a"/><path d="M-6 -6 q-14 0 -14 12 q0 12 14 12" stroke="#4f8a24" stroke-width="5" fill="none"/>'
           '<path d="M34 6 L64 -10 l4 6 L36 16Z" fill="#6fa83a"/><ellipse cx="66" cy="-7" rx="4" ry="7" transform="rotate(-30 66 -7)" fill="#4f8a24"/>'
           f'{a([0, 22, 22, 0, 0], 4, begin=0)}</g>').replace('additive="sum" values="0;22;22;0;0"', 'additive="sum" values="0 0 0;22 0 0;22 0 0;0 0 0;0 0 0"')
    drops = ''.join(f'<path d="M{dx} 150 q3 6 0 9 q-3 -3 0 -9Z" fill="#2aa3bf" opacity="0">'
                    f'<animateTransform attributeName="transform" type="translate" values="0 0;0 70" dur=".9s" begin="{b}s" repeatCount="indefinite"/>'
                    f'{anim_attr("opacity", [0, 1, 1, 0], .9, b, kt="0;.1;.8;1")}</path>' for dx, b in ((222, .1), (230, .4), (238, .7), (226, .55), (234, .25)))
    dropsg = f'<g opacity="0">{drops}{anim_attr("opacity", [0, 0, 1, 1, 0, 0], 4, kt="0;.15;.2;.55;.6;1")}</g>'
    soil = '<path d="M176 268 Q230 254 286 268 V282 H176Z" fill="#7a4b2a"/>'
    plants = ''.join(f'<g transform="translate({px} 266)"><g><path d="M0 0 V-22" stroke="#4f8a24" stroke-width="3"/><ellipse cx="-8" cy="-20" rx="8" ry="4" fill="#6fa83a" transform="rotate(-25 -8 -20)"/>'
                     f'<ellipse cx="8" cy="-24" rx="8" ry="4" fill="#6fa83a" transform="rotate(25 8 -24)"/><circle cy="-26" r="{r}" fill="{c}"/>'
                     f'<animateTransform attributeName="transform" type="scale" values="1;1;1.12;1.12;1" keyTimes="0;.3;.5;.9;1" dur="4s" repeatCount="indefinite"/></g></g>'
                     for px, r, c in ((206, 5, "#c8312a"), (232, 0, "#fff"), (258, 5, "#f29a1e")))
    return (bg(150, 100) + soil + plants + M(x, y, merge(p, {"buru": 8, "goi": 3}), {"buru": ([8, 11, 8], 4)}, {"bu": can}, P) + dropsg)

# 13 singing bertsos at a mic stand -------------------------------------------------
@sc("bertsoa", "Margot bertsotan", "Margot cantando bertsos")
def _(P):
    x, y = 150, 200
    p = {"bg1": 22, "bg2": 30, "bu1": -48, "bu2": -50}
    mic = ('<path d="M92 282 h30 M107 282 V168 L124 146" stroke="#5d5566" stroke-width="4" stroke-linecap="round" fill="none"/>'
           '<rect x="122" y="128" width="13" height="22" rx="6.5" fill="#1f1a26" transform="rotate(-50 128 139)"/>')
    notes = ''.join(floaty(note(0, 0, c), 3, b, -60, dx) for c, b, dx in (("#5b3a8e", 0, -16), ("#c8312a", 1, -30), ("#137a94", 2, -6)))
    return (bg() + M(x, y, merge(p, {"buru": -4}), {"buru": ([-4, 4, -4], 1.5), "goi": ([0, 2, 0], 1.5), "bu2": ([0, -20, 0], 1.5)}, None, P)
            + mic + f'<g transform="translate(214 120)">{notes}</g>')

# 14 Kaixo! speech bubbles -----------------------------------------------------------
@sc("kaixo", "Margot euskaraz hizketan", "Margot hablando en euskera")
def _(P):
    x, y = 118, 200
    p = {"bu1": -60, "bu2": -60}
    def bub(t, w, b):
        return (f'<g opacity="0"><path d="M0 0 h{w} a12 12 0 0 1 12 12 v18 a12 12 0 0 1 -12 12 h-{w-18} l-14 12 l2 -12 h-6 a12 12 0 0 1 -12 -12 v-18 a12 12 0 0 1 12 -12Z" fill="#fff" stroke="#137a94" stroke-width="2.5"/>'
                f'<text x="{w/2}" y="27" text-anchor="middle" font-family="Nunito Sans,system-ui,sans-serif" font-weight="800" font-size="16" fill="#137a94">{t}</text>'
                f'{anim_attr("opacity", [0, 1, 1, 0, 0], 6, b, kt="0;.06;.45;.5;1")}</g>')
    bubs = f'<g transform="translate(176 52)">{bub("Kaixo!", 76, 0)}</g><g transform="translate(160 52)">{bub("Eskerrik asko!", 108, 3)}</g>'
    return bg(150, 120) + bubs + M(x, y, merge(p, {"buru": -4}), merge(BREATH, {"bu2": ([-60, -40, -60], 1.5)}), None, P)

# 15 newspaper ----------------------------------------------------------------------
@sc("egunkaria", "Margot Ibaiberriak irakurtzen", "Margot leyendo Ibaiberriak")
def _(P):
    x, y = 150, 200
    pl, _1 = arm_anim("bg", [(102, 192)], 0, x, y, S, bend=-1)
    pr, _2 = arm_anim("bu", [(200, 192)], 0, x, y, S, bend=1)
    paper = ('<g transform="translate(0 16)"><g><rect x="92" y="138" width="116" height="86" rx="3" fill="#fffdf8" stroke="#c2b8c9" stroke-width="1.5"/><path d="M150 138 V224" stroke="#e5ddd2" stroke-width="2"/>'
             '<text x="150" y="156" text-anchor="middle" font-family="Oswald,Arial Narrow,sans-serif" font-weight="700" font-size="14" fill="#c8312a">IBAIBERRIAK</text>'
             '<rect x="100" y="164" width="40" height="26" fill="#bfe4ef"/><path d="M100 198 H140 M100 205 H140 M100 212 H132 M158 166 H200 M158 173 H200 M158 180 H196 M158 187 H200 M158 194 H190 M158 201 H200 M158 208 H194" stroke="#c2b8c9" stroke-width="2"/>'
             f'{a([0, 1.5, 0, -1.5, 0], 3)}</g>').replace('values="0;1.5;0;-1.5;0"', 'values="0 150 200;1.5 150 200;0 150 200;-1.5 150 200;0 150 200"') + '</g>'
    return bg() + M(x, y, merge(pl, pr, {"buru": 5}), {"buru": ([5, -3, 5], 3)}, None, P) + paper

# 16 spinning top ---------------------------------------------------------------------
@sc("ziba", "Margot zibarekin jolasten", "Margot jugando con la peonza")
def _(P):
    x, y = 100, 200
    p = {"bu1": -52, "bu2": -18}
    h = hand_pos("bu", x, y, S, p)
    top = (f'<clipPath id="{P}z"><path d="M-22 -30 Q0 -40 22 -30 Q20 -6 0 14 Q-20 -6 -22 -30Z"/></clipPath>'
           '<g><path d="M-22 -30 Q0 -40 22 -30 Q20 -6 0 14 Q-20 -6 -22 -30Z" fill="#f29a1e"/>'
           f'<g clip-path="url(#{P}z)"><g>' + "".join(f'<rect x="{-44+i*16}" y="-40" width="8" height="56" fill="{c}"/>' for i, c in enumerate(["#c8312a", "#137a94", "#c8312a", "#137a94", "#c8312a", "#137a94", "#c8312a"]))
           + '<animateTransform attributeName="transform" type="translate" values="0 0;32 0" dur=".25s" repeatCount="indefinite"/></g></g>'
           '<rect x="-3" y="-44" width="6" height="12" rx="2" fill="#7a4b2a"/><path d="M0 14 V20" stroke="#5d5566" stroke-width="3"/>'
           '<animateTransform attributeName="transform" type="rotate" values="-6;6;-6" dur="1s" repeatCount="indefinite" additive="sum"/></g>')
    topg = (f'<g><g transform="translate(220 262)">{top}</g>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;-14 0;10 0;0 0" dur="5s" repeatCount="indefinite" calcMode="spline" keySplines="{SPL};{SPL};{SPL}"/></g>')
    string = f'<path d="M{h[0]:.1f} {h[1]:.1f} q18 30 6 56 q-6 12 4 22" stroke="#7a4b2a" stroke-width="1.8" fill="none"/>'
    return (bg(150, 110) + '<ellipse cx="220" cy="283" rx="18" ry="4" fill="#1f1a26" opacity=".12"/>' + topg
            + M(x, y, merge(p, {"buru": 9, "goi": 2}), {"buru": ([9, 5, 9], 2.5)}, None, P) + string)

# 17 raising hand in the assembly --------------------------------------------------------------
@sc("eskua", "Margot eskua altxatzen", "Margot levantando la mano")
def _(P):
    x, y = 150, 200
    p = {"bu1": -168, "bu2": -8}
    bub = ('<g transform="translate(222 64)"><circle r="22" fill="#fff" stroke="#c8312a" stroke-width="2.5"/><circle cx="-14" cy="22" r="5" fill="#fff" stroke="#c8312a" stroke-width="2"/>'
           '<text y="10" text-anchor="middle" font-family="Oswald,Arial Narrow,sans-serif" font-weight="700" font-size="28" fill="#c8312a">!</text>'
           f'{anim_attr("opacity", [0, 0, 1, 1, 0], 3, kt="0;.2;.3;.85;1")}</g>')
    return (bg() + M(x, y, merge(p, {"buru": -6}), {"mg": (["0 0", "0 -8", "0 0", "0 -8", "0 0", "0 0"], 3, "translate"),
                                                    "bu1": ([0, 8, -4, 8, 0, 0], 3), "buru": ([-6, -9, -6], 1.5)}, None, P) + bub)

# 18 big heart ---------------------------------------------------------------------------
@sc("bihotza", "Margot bihotz handi batekin", "Margot con un gran corazón")
def _(P):
    x, y = 150, 200
    pl, _1 = arm_anim("bg", [(126, 186)], 0, x, y, S, bend=-1)
    pr, _2 = arm_anim("bu", [(176, 186)], 0, x, y, S, bend=1)
    big = (f'<g transform="translate(151 182)"><g>{heart(0, 0, 27, "#d93f76")}<path d="M-14 -12 q-6 6 -4 14" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".5"/>'
           '<animateTransform attributeName="transform" type="scale" values="1;1.1;1;1.06;1;1" keyTimes="0;.12;.24;.36;.5;1" dur="1.6s" repeatCount="indefinite"/></g></g>')
    small = "".join(floaty(heart(0, 0, 6, c), 3, b, -56, dx) for c, b, dx in (("#c8312a", 0, -14), ("#f29a1e", 1, 10), ("#d93f76", 2, -4)))
    return bg() + M(x, y, merge(pl, pr, {"buru": -2}), BREATH, None, P) + big + f'<g transform="translate(150 96)">{small}</g>'

# 19 dialogue gathering (book + talking) ------------------------------------------------------
@sc("solasean", "Margot liburu bati buruz hizketan", "Margot charlando sobre un libro")
def _(P):
    x, y = 132, 200
    p = {"bu1": -70, "bu2": -50}
    pl, _ = arm_anim("bg", [(122, 164)], 0, x, y, S, bend=-1)
    book = '<g transform="rotate(-8)"><rect x="-16" y="-24" width="32" height="40" rx="3" fill="#137a94"/><rect x="-12" y="-20" width="4" height="32" fill="#0d5a6d"/><rect x="-4" y="-14" width="16" height="4" fill="#fff" opacity=".7"/></g>'
    dots = "".join(f'<circle cx="{-14+i*14}" cy="0" r="4" fill="#5b3a8e">{anim_attr("opacity", [.25, 1, .25], 1.2, i*.2)}</circle>' for i in range(3))
    bub = (f'<g transform="translate(222 70)"><path d="M-34 -20 h68 a14 14 0 0 1 14 14 v12 a14 14 0 0 1 -14 14 h-40 l-16 12 l2 -12 h-14 a14 14 0 0 1 -14 -14 v-12 a14 14 0 0 1 14 -14Z" fill="#fff" stroke="#5b3a8e" stroke-width="2.5"/>'
           f'<g transform="translate(0 0)">{dots}</g></g>')
    return bg(150, 130) + bub + M(x, y, merge(p, pl, {"buru": -5}), merge(BREATH, {"bu2": ([0, 25, 0, 15, 0], 2.4), "bu1": ([0, -10, 0], 2.4)}), {"bg": book}, P)

# 20 puzzle --------------------------------------------------------------------------
@sc("puzzlea", "Margot puzzle bat egiten", "Margot montando un puzle")
def _(P):
    x, y = 98, 200
    p, A = arm_anim("bu", [(150, 200), (150, 200), (176, 156), (176, 156), (150, 200)], 4, x, y, S, bend=1)
    board = ('<path d="M172 186 L164 282 M232 186 L240 282" stroke="#9a5f2c" stroke-width="5" stroke-linecap="round"/>'
             '<rect x="156" y="98" width="90" height="90" rx="8" fill="#fff" stroke="#e0d2c0" stroke-width="2"/>'
             '<rect x="202" y="104" width="38" height="38" rx="4" fill="#c8312a"/><rect x="202" y="146" width="38" height="38" rx="4" fill="#137a94"/>'
             '<rect x="160" y="104" width="38" height="38" rx="4" fill="#6fa83a"/><rect x="160" y="146" width="38" height="38" rx="4" fill="#f29a1e" opacity=".2"/>'
             f'<rect x="160" y="146" width="38" height="38" rx="4" fill="#f29a1e">{anim_attr("opacity", [0, 0, 1, 1, 0], 4, kt="0;.49;.5;.95;1")}</rect>')
    piece = (f'<g><rect x="-17" y="-17" width="34" height="34" rx="4" fill="#f29a1e"/>{anim_attr("opacity", [1, 1, 0, 0, 1], 4, kt="0;.49;.5;.95;1")}</g>')
    return bg(150, 100) + board + M(x, y, merge(p, {"buru": 6}), merge(A, {"buru": ([6, 6, 10, 10, 6], 4)}), {"bu": piece}, P)

# 21 laptop ------------------------------------------------------------------------------
@sc("ordenagailua", "Margot ordenagailuan", "Margot con el ordenador")
def _(P):
    x, y = 150, 196
    pl, Al = arm_anim("bg", [(128, 206), (132, 202), (128, 206)], .5, x, y, S, bend=-1)
    pr, Ar = arm_anim("bu", [(174, 202), (170, 206), (174, 202)], .5, x, y, S, bend=1)
    table = '<rect x="62" y="214" width="176" height="12" rx="4" fill="#b8763c"/><path d="M76 226 V282 M224 226 V282" stroke="#9a5f2c" stroke-width="7"/>'
    lap = ('<path d="M106 214 L194 214 L186 206 L114 206Z" fill="#9aa3ad"/>'
           '<rect x="108" y="140" width="84" height="64" rx="5" fill="#2f3440"/><rect x="113" y="145" width="74" height="54" rx="2" fill="#0f2f3a"/>'
           + "".join(f'<rect x="118" y="{151+i*9}" height="4" rx="2" fill="{c}" width="0">{anim_attr("width", [0, 0, w, w, 0], 4, kt=f"0;{.1+i*.12:.2f};{.16+i*.12:.2f};.95;1")}</rect>'
                     for i, (w, c) in enumerate(((40, "#2aa3bf"), (56, "#f29a1e"), (30, "#6fa83a"), (48, "#d93f76"), (36, "#2aa3bf"))))
           + '<circle cx="150" cy="176" r="0" fill="none"/>')
    # back of screen faces viewer? Margot is behind the table, screen faces her -> we see the back of the lid
    lid = '<path d="M108 204 L112 144 Q150 138 188 144 L192 204Z" fill="#137a94"/>' + heart(150, 174, 8, "#fff")[:-2] + ' opacity=".85"/>'
    return (bg(150, 150, 0) + M(x, y, merge(pl, pr, {"buru": 4}), merge(Al, Ar, {"buru": ([4, 2, 4], 2)}), None, P)
            + table + lid + '<path d="M104 214 h92" stroke="#9aa3ad" stroke-width="4"/>')

# 22 tablet ---------------------------------------------------------------------------
@sc("tableta", "Margot tabletarekin", "Margot con la tableta")
def _(P):
    x, y = 112, 200
    pl, _1 = arm_anim("bg", [(178, 168)], 0, x, y, S, bend=-1)
    pr, Ar = arm_anim("bu", [(206, 150), (186, 148), (206, 150)], 1.6, x, y, S, bend=1)
    tab = (f'<g transform="translate(196 140) rotate(8)"><rect x="-30" y="-42" width="60" height="84" rx="8" fill="#2f3440"/>'
           f'<clipPath id="{P}t"><rect x="-25" y="-36" width="50" height="72" rx="3"/></clipPath><g clip-path="url(#{P}t)"><g>'
           '<rect x="-25" y="-36" width="50" height="72" fill="#bfe4ef"/><circle cx="0" cy="-8" r="12" fill="#f29a1e"/><rect x="-18" y="12" width="36" height="5" rx="2" fill="#137a94"/>'
           '<rect x="25" y="-36" width="50" height="72" fill="#fde2ec"/><path d="M38 -16 l12 -12 l12 12 v18 h-24Z" fill="#d93f76"/><rect x="32" y="12" width="36" height="5" rx="2" fill="#c8312a"/>'
           '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;-50 0;-50 0;0 0" keyTimes="0;.4;.55;.9;1" dur="3.2s" repeatCount="indefinite"/></g></g></g>')
    return (bg(150, 120) + M(x, y, merge(pl, pr, {"buru": 8}), merge(Ar, {"buru": ([8, 6, 8], 3.2)}), None, P) + tab
            + '').replace("{ANY}", "")

# 23 painting at an easel ------------------------------------------------------------------
@sc("margoka", "Margot margotzen", "Margot pintando")
def _(P):
    x, y = 90, 200
    p, A = arm_anim("bu", [(152, 150), (160, 124), (156, 162), (162, 140), (152, 150)], 4, x, y, S, bend=1)
    pl, _ = arm_anim("bg", [(60, 196)], 0, x, y, S, bend=1)
    easel = ('<path d="M186 84 L160 282 M246 84 L272 282 M216 84 V250" stroke="#9a5f2c" stroke-width="5" stroke-linecap="round"/>'
             '<rect x="166" y="86" width="100" height="98" rx="3" fill="#fff" stroke="#e0d2c0" stroke-width="2"/><rect x="160" y="182" width="112" height="7" rx="2" fill="#b8763c"/>')
    strokes = ''.join(f'<path d="{d}" stroke="{c}" stroke-width="9" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
                      f'{anim_attr("stroke-dashoffset", [1, 1, 0, 0, 1], 8, kt=f"0;{t0};{t1};.95;1")}</path>'
                      for d, c, t0, t1 in (("M178 160 Q200 120 222 140 T252 110", "#137a94", .02, .2),
                                           ("M180 172 H252", "#6fa83a", .25, .4),
                                           ("M236 106 m-10 0 a10 10 0 1 0 20 0 a10 10 0 1 0 -20 0", "#f29a1e", .45, .6)))
    brush = '<g transform="rotate(50)"><rect x="-2.5" y="-30" width="5" height="34" rx="2" fill="#7a4b2a"/><path d="M-3 -30 L3 -30 L1 -42 L-1 -42Z" fill="#c8312a"/></g>'
    pal = '<g transform="rotate(-10)"><path d="M-26 0 Q-24 -18 0 -18 Q26 -18 26 0 Q26 16 4 14 Q-2 4 -10 12 Q-26 14 -26 0Z" fill="#e8c592"/><circle cx="-12" cy="-8" r="4" fill="#c8312a"/><circle cx="2" cy="-10" r="4" fill="#137a94"/><circle cx="14" cy="-4" r="4" fill="#f29a1e"/></g>'
    return bg(150, 100) + easel + strokes + M(x, y, merge(p, pl, {"buru": 6}), merge(A, {"buru": ([6, 9, 6], 4)}), {"bu": brush, "bg": pal}, P)

# 24 STEAM: little robot ---------------------------------------------------------------
@sc("robota", "Margot robot txiki batekin", "Margot con un pequeño robot")
def _(P):
    x, y = 100, 200
    p = {"bu1": -60, "bu2": -40}
    remote = '<g><rect x="-10" y="-16" width="20" height="30" rx="4" fill="#2f3440"/><circle cx="0" cy="-6" r="4" fill="#c8312a"/><path d="M4 -16 V-30" stroke="#2f3440" stroke-width="2"/><circle cx="4" cy="-31" r="2.5" fill="#f29a1e"/></g>'
    robot = ('<g><path d="M0 -76 V-90" stroke="#5d5566" stroke-width="3"/><circle cy="-92" r="5" fill="#c8312a">' + anim_attr("fill", ["#c8312a", "#f29a1e", "#c8312a"], 1) + '</circle>'
             '<rect x="-24" y="-76" width="48" height="36" rx="10" fill="#9aa3ad"/><rect x="-17" y="-68" width="34" height="18" rx="6" fill="#0f2f3a"/>'
             '<circle cx="-8" cy="-59" r="4" fill="#2aa3bf"/><circle cx="8" cy="-59" r="4" fill="#2aa3bf"/>'
             '<rect x="-20" y="-38" width="40" height="30" rx="6" fill="#137a94"/><circle cy="-23" r="6" fill="#f29a1e"/>'
             '<path d="M-14 -8 V0 M14 -8 V0" stroke="#5d5566" stroke-width="6"/><rect x="-22" y="0" width="16" height="7" rx="3" fill="#2f3440"/><rect x="6" y="0" width="16" height="7" rx="3" fill="#2f3440"/>'
             '<g><path d="M20 -34 l14 -14" stroke="#9aa3ad" stroke-width="6" stroke-linecap="round"/><animateTransform attributeName="transform" type="rotate" values="0 20 -34;-40 20 -34;0 20 -34" dur="1s" repeatCount="indefinite"/></g>'
             '<path d="M-20 -34 l-12 12" stroke="#9aa3ad" stroke-width="6" stroke-linecap="round"/></g>')
    robg = (f'<g><g transform="translate(226 276)">{robot}</g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur=".5s" repeatCount="indefinite"/></g>')
    gear = lambda cx, cy, r, d, c: (f'<g transform="translate({cx} {cy})"><g><circle r="{r}" fill="none" stroke="{c}" stroke-width="{r*.45:.1f}" stroke-dasharray="{r*.42:.1f} {r*.42:.1f}"/><circle r="{r*.55:.1f}" fill="{c}"/><circle r="{r*.2:.1f}" fill="var(--bg2)"/>'
                                    f'<animateTransform attributeName="transform" type="rotate" values="0;{d}" dur="6s" repeatCount="indefinite"/></g></g>')
    return (bg(150, 110) + gear(214, 82, 20, 360, "#f29a1e") + gear(246, 112, 14, -360, "#d93f76") + '<ellipse cx="226" cy="283" rx="26" ry="5" fill="#1f1a26" opacity=".12"/>'
            + robg + M(x, y, merge(p, {"buru": 6}), merge(BREATH, {}), {"bu": remote}, P))

# 25 radio ------------------------------------------------------------------------------
@sc("irratia", "Margot irratian", "Margot en la radio")
def _(P):
    x, y = 108, 200
    p, _ = arm_anim("bg", [(118, 172)], 0, x, y, S, bend=-1)
    mic = '<g transform="rotate(28)"><rect x="-4" y="0" width="8" height="26" rx="3" fill="#2f3440"/><rect x="-9" y="-22" width="18" height="24" rx="9" fill="#5d5566"/><path d="M-9 -12 h18 M-9 -6 h18" stroke="#9aa3ad" stroke-width="1.5"/></g>'
    onair = (f'<g transform="translate(222 70)"><rect x="-42" y="-16" width="84" height="32" rx="8" fill="#2f3440"/>'
             f'<text y="7" text-anchor="middle" font-family="Oswald,Arial Narrow,sans-serif" font-weight="700" font-size="17" fill="#c8312a" letter-spacing="1">ON AIR{anim_attr("fill", ["#c8312a", "#ff5a4f", "#c8312a"], 1.4)}</text></g>')
    radio = ('<g transform="translate(226 220)"><path d="M-20 -40 L-34 -62" stroke="#5d5566" stroke-width="3" stroke-linecap="round"/><rect x="-44" y="-40" width="88" height="56" rx="10" fill="#c8312a"/>'
             '<circle cx="-18" cy="-12" r="16" fill="#7a1f1a"/><circle cx="-18" cy="-12" r="10" fill="#a12620"><animateTransform attributeName="transform" type="scale" values="1;1.12;1" dur=".5s" repeatCount="indefinite" additive="sum"/></circle>'
             '<rect x="6" y="-28" width="28" height="12" rx="3" fill="#fff6ea"/><circle cx="12" cy="2" r="5" fill="#f29a1e"/><circle cx="28" cy="2" r="5" fill="#f29a1e"/>'
             '<path d="M-36 16 v10 M36 16 v10" stroke="#5d5566" stroke-width="5"/></g>')
    waves = ''.join(f'<path d="M{150+i*10} {128-i*2} q8 10 0 20" stroke="#137a94" stroke-width="3" fill="none" stroke-linecap="round">{anim_attr("opacity", [0, 1, 0], 1.2, i*.25)}</path>' for i in range(3))
    return (bg(150, 120) + onair + '<ellipse cx="226" cy="246" rx="48" ry="5" fill="#1f1a26" opacity=".12"/>' + radio
            + M(x, y, merge(p, {"buru": -6}), merge(BREATH, {"buru": ([-6, -2, -6], 1)}), {"bg": mic}, P) + waves)

# 26 marbles ---------------------------------------------------------------------------
@sc("kanikak", "Margot kanikekin jolasten", "Margot jugando a las canicas")
def _(P):
    x, y = 110, 200
    p = {"bu1": -96, "bu2": -10}
    h = hand_pos("bu", x, y, S, p)
    def marble(c, r=7):
        return (f'<g><circle r="{r}" fill="{c}"/><path d="M{-r*.5:.1f} {-r*.2:.1f} q{r*.5:.1f} {-r*.6:.1f} {r:.1f} 0" stroke="#fff" stroke-width="2" fill="none" opacity=".7"/>'
                f'<circle cx="{-r*.35:.1f}" cy="{-r*.4:.1f}" r="{r*.22:.1f}" fill="#fff" opacity=".8"/></g>')
    rolling = (f'<g><g>{marble("#2aa3bf")}<animateTransform attributeName="transform" type="rotate" values="0;720" dur="2s" repeatCount="indefinite"/></g>'
               f'<animateTransform attributeName="transform" type="translate" values="{h[0]+6:.0f} {h[1]+4:.0f};{h[0]+30:.0f} 274;262 274;262 274" keyTimes="0;.25;.7;1" calcMode="spline" keySplines=".5 0 1 1;.2 .6 .4 1;0 0 1 1" dur="3s" repeatCount="indefinite"/>'
               f'{anim_attr("opacity", [1, 1, 1, 0], 3, kt="0;.85;.95;1")}</g>')
    ring = '<ellipse cx="236" cy="275" rx="46" ry="9" fill="none" stroke="#c2b8c9" stroke-width="2" stroke-dasharray="5 5"/>'
    static = f'<g transform="translate(222 274)">{marble("#c8312a")}</g><g transform="translate(244 270)">{marble("#6fa83a", 6)}</g><g transform="translate(210 268)">{marble("#f29a1e", 6)}</g>'
    bag = '<g><path d="M-14 0 Q-18 26 0 28 Q18 26 14 0Z" fill="#5b3a8e"/><path d="M-12 2 Q0 -6 12 2" stroke="#f29a1e" stroke-width="3" fill="none"/></g>'
    return (bg(150, 110) + ring + static + M(x, y, merge(p, {"buru": 7}), merge(BREATH, {"bu2": ([0, -14, 0, 0], 3)}), {"bg": bag}, P) + rolling)
