# Margot rig for the subpage scenes (same pieces as the hero animation)
import math
HEAD = "{{ '/assets/img/margot-burua.webp' | u }}"
SHOE = "{{ '/assets/img/margot-oina.webp' | u }}"
SPL = ".45 0 .55 1"

def grads(p):
    g = lambda i, a, b: f'<linearGradient id="{p}{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
    return (g("ros", "#c70f4e", "#e3216f") + g("ros2", "#8f0d44", "#b51158") + g("more", "#432080", "#64309b")
            + g("more2", "#33176a", "#4c247f") + g("ber", "#8fc02c", "#6d9d1c"))

def anim(spec, kind="rotate"):
    """spec: (values list, dur[, begin]) -> animateTransform added to the element's own transform"""
    if not spec: return ""
    vals, dur = spec[0], spec[1]
    begin = spec[2] if len(spec) > 2 else 0
    n = len(vals)
    kt = ";".join(f"{i/(n-1):.4g}" for i in range(n))
    ks = ";".join([SPL] * (n - 1))
    v = ";".join(x if isinstance(x, str) else " ".join(f"{c:g}" for c in (x if isinstance(x, tuple) else (x,))) for x in vals)
    return (f'<animateTransform attributeName="transform" type="{kind}" additive="sum" values="{v}" keyTimes="{kt}" '
            f'calcMode="spline" keySplines="{ks}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>')

def hand():
    return ('<g transform="translate(0 86)"><path d="M-15 -8 C-19 8 -17 26 -7 33 C2 38 13 33 15 20 L16 -8Z" fill="#fbcf9f"/>'
            '<path d="M12 -2 C24 2 27 12 21 19 C16 20 13 14 11 10Z" fill="#fbcf9f"/>'
            '<path d="M-6 31 L-5 18 M3 33 L3 19" stroke="#d99a68" stroke-width="2.2" stroke-linecap="round"/></g>')

def seg(w1, w2, L, fill):
    return f'<path d="M{-w1/2:g} 0 A{w1/2:g} {w1/2:g} 0 0 1 {w1/2:g} 0 L{w2/2:g} {L} A{w2/2:g} {w2/2:g} 0 0 1 {-w2/2:g} {L}Z" fill="{fill}"/>'

def seg2(w2, w3, L, fill):
    return f'<path d="M{-w2/2:g} 0 A{w2/2:g} {w2/2:g} 0 0 1 {w2/2:g} 0 L{w3/2:g} {L} Q0 {L+7} {-w3/2:g} {L}Z" fill="{fill}"/>'

DEF = dict(goi=0, buru=0, bu1=-12, bu2=-8, bg1=14, bg2=10, hu1=-4, hu2=0, hu3=2, hg1=3, hg2=0, hg3=-2)
SH = {"bu": (84, -138), "bg": (-30, -128)}

def arm(k, p, A, prop, behind_prop, P, s=1):
    fill = f"url(#{P}ros2)" if k == "bu" else f"url(#{P}ros)"
    w = (56, 50, 52) if k == "bu" else (60, 54, 56)
    sx, sy = SH[k]
    pr = f'<g transform="translate(0 100) rotate({-(p["goi"]+p[k+"1"]+p[k+"2"]):g}) scale({1/s:.4g})">{prop}</g>' if prop else ""
    pb = f'<g transform="translate(0 100) rotate({-(p["goi"]+p[k+"1"]+p[k+"2"]):g}) scale({1/s:.4g})">{behind_prop}</g>' if behind_prop else ""
    return (f'<g transform="translate({sx} {sy}) rotate({p[k+"1"]:g})">{anim(A.get(k+"1"))}{seg(w[0], w[1], 82, fill)}'
            f'<g transform="translate(0 82) rotate({p[k+"2"]:g})">{anim(A.get(k+"2"))}{pb}{hand()}{seg2(w[1], w[2], 84, fill)}{pr}</g></g>')

def leg(k, p, A, P):
    fill = f"url(#{P}more2)" if k == "hu" else f"url(#{P}more)"
    x = 36 if k == "hu" else -28
    w = (82, 72, 78) if k == "hu" else (84, 74, 80)
    return (f'<g transform="translate({x} 0) rotate({p[k+"1"]:g})">{anim(A.get(k+"1"))}{seg(w[0], w[1], 112, fill)}'
            f'<g transform="translate(0 112) rotate({p[k+"2"]:g})">{anim(A.get(k+"2"))}'
            f'<g transform="translate(0 104) rotate({p[k+"3"]:g})">{anim(A.get(k+"3"))}<image href="{SHOE}" x="-50" y="-14" width="142" height="84"/></g>'
            f'{seg2(w[1], w[2], 104, fill)}</g></g>')

def margot(x, y, s, pose=None, A=None, props=None, P="m", flip=False):
    """x,y: hip position in scene; s: scale. props: dict bu/bg (in front of hand), bu_b/bg_b (behind hand)."""
    p = dict(DEF); p.update(pose or {}); A = A or {}; props = props or {}
    torso = ('<path d="M-22 -188 C-42 -180 -58 -160 -58 -135 C-54 -90 -56 -50 -72 -16 C-80 0 -92 10 -100 16 C-90 24 -66 22 -54 12 C-48 4 -46 -8 -44 -18 C-46 -2 -40 14 -28 20 C10 34 72 24 114 4 C110 -20 110 -40 114 -70 C120 -110 122 -150 104 -170 C92 -182 80 -186 66 -188Z" fill="url(#%sros)"/>' % P
             + '<path d="M84 -176 C76 -130 88 -60 92 14 L114 4 C110 -20 110 -40 114 -70 C120 -110 122 -150 104 -170Z" fill="#a80f4a" opacity=".45"/>'
             + '<path d="M-24 -192 C-20 -168 12 -156 40 -160 C60 -164 70 -178 68 -194 L30 -214 L-12 -210Z" fill="#c2145a"/>'
             + '<path d="M-24 -192 C-20 -168 12 -156 40 -160 C60 -164 70 -178 68 -194" fill="none" stroke="#8f0d40" stroke-width="3" opacity=".6"/>')
    head = f'<g transform="translate(25 -185) rotate({p["buru"]:g})">{anim(A.get("buru"))}<image href="{HEAD}" x="-175" y="-322" width="272" height="384"/></g>'
    body = (f'<g transform="rotate({p["goi"]:g})">{anim(A.get("goi"))}{arm("bu", p, A, props.get("bu"), props.get("bu_b"), P, s)}</g>'
            f'<path transform="translate(-58 6) rotate(5)" d="M-8 0 L20 0 L6 160 Q-14 166 -26 156Z" fill="url(#{P}ber)"/>'
            f'{leg("hu", p, A, P)}{leg("hg", p, A, P)}'
            f'<g transform="rotate({p["goi"]:g})">{anim(A.get("goi"))}{torso}{head}{arm("bg", p, A, props.get("bg"), props.get("bg_b"), P, s)}</g>')
    fl = " scale(-1 1)" if flip else ""
    return (f'<g transform="translate({x:g} {y:g}) scale({s:g}){fl}">{anim(A.get("mg"), "translate")}{body}</g>')

def hand_pos(k, x, y, s, pose=None, flip=False):
    """world position of the palm (forearm-local (0,100))"""
    p = dict(DEF); p.update(pose or {})
    def R(a, v):
        r = math.radians(a); return (v[0]*math.cos(r) - v[1]*math.sin(r), v[0]*math.sin(r) + v[1]*math.cos(r))
    g = p["goi"]; S = R(g, SH[k])
    a1 = g + p[k+"1"]; e = R(a1, (0, 82)); a2 = a1 + p[k+"2"]; h = R(a2, (0, 100))
    lx = S[0]+e[0]+h[0]; ly = S[1]+e[1]+h[1]
    if flip: lx = -lx
    return (x + lx*s, y + ly*s)

def scene(inner, P, label, vb="0 0 300 300"):
    return (f'<svg class="margot-eszena" viewBox="{vb}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{grads(P)}</defs>{inner}</svg>')

L1, L2 = 82, 100
def _dir(v): return math.degrees(math.atan2(-v[0], v[1]))
def ik(k, wx, wy, x, y, s, bend=1, goi=0):
    """angles (a1,a2) so the palm of arm k reaches world (wx,wy); bend=+1/-1 chooses elbow side"""
    bx, by = (wx - x) / s, (wy - y) / s
    sx, sy = SH[k]
    r = math.radians(goi); sx, sy = sx*math.cos(r) - sy*math.sin(r), sx*math.sin(r) + sy*math.cos(r)
    vx, vy = bx - sx, by - sy
    d = max(1e-3, min(L1 + L2 - 1, math.hypot(vx, vy)))
    aT = _dir((vx, vy))
    al = math.degrees(math.acos(max(-1, min(1, (L1*L1 + d*d - L2*L2) / (2*L1*d)))))
    a1 = aT + bend*al
    r1 = math.radians(a1); ex, ey = sx - L1*math.sin(r1), sy + L1*math.cos(r1)
    af = _dir((bx - ex, by - ey))
    a2 = af - a1
    a2 = (a2 + 180) % 360 - 180
    return a1 - goi, a2

def arm_anim(k, frames, dur, x, y, s, bend=1, goi=0):
    """frames: list of world targets. returns (pose dict, anim dict) with deltas"""
    A = [ik(k, fx, fy, x, y, s, bend, goi) for fx, fy in frames]
    a0 = A[0]
    pose = {k+"1": a0[0], k+"2": a0[1]}
    an = {} if len(A) == 1 else {k+"1": ([round(a[0]-a0[0], 2) for a in A], dur), k+"2": ([round(a[1]-a0[1], 2) for a in A], dur)}
    return pose, an
