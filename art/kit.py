"""Pickles, produce and jars, modelled from scratch. Used for the pictures and for the 3D models on the website."""
import bpy, math, random, numpy as np
from mathutils import Matrix, Vector, Euler
rgb = lambda h: np.array([(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)])
mixc = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
smooth = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def noise(p, f=3.0, seed=0):
    r = np.random.RandomState(seed); out = 0
    for i in range(5):
        k = r.normal(size=3) * f; out = out + np.sin(p @ k + r.rand() * 6.28)
    return out / 5
def mesh(name, v, faces, col, mat):
    m = bpy.data.meshes.new(name); m.from_pydata(v.tolist(), [], faces); a = m.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    a.data.foreach_set('color', np.c_[col, np.ones(len(col))].astype(np.float32).ravel()); m.polygons.foreach_set('use_smooth', [True] * len(m.polygons)); m.materials.append(mat); m.update(); return m
def cube(n, k):
    """Points on a rounded cube, with the flat cube coordinates kept for colouring"""
    pts, faces, seen = [], [], {}; g = np.linspace(-1, 1, n + 1)
    for ax in range(3):
        for s in (-1, 1):
            idx = np.zeros((n + 1, n + 1), int)
            for i, a in enumerate(g):
                for j, b in enumerate(g):
                    p = [0, 0, 0]; p[ax] = s; p[(ax + 1) % 3] = a; p[(ax + 2) % 3] = b; key = tuple(round(x, 5) for x in p)
                    if key not in seen: seen[key] = len(pts); pts.append(p)
                    idx[i, j] = seen[key]
            for i in range(n):
                for j in range(n):
                    q = [idx[i, j], idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]]; faces.append([int(x) for x in (q if s > 0 else q[::-1])])
    c = np.array(pts, float); r = c / (np.sum(np.abs(c) ** k, 1) ** (1 / k))[:, None]; return c, r, faces
def lathe(nu, nv, f):
    """f(u along, a around) gives points and colours"""
    u, a = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 2 * np.pi, nv, endpoint=False), indexing='ij'); p, c = f(u.ravel(), a.ravel())
    return p, [[i * nv + j, i * nv + (j + 1) % nv, (i + 1) * nv + (j + 1) % nv, (i + 1) * nv + j] for i in range(nu - 1) for j in range(nv)], c
def outward(g):
    """Turn a closed shape right side out"""
    v, f, c = g; t = np.array([[q[0], q[i], q[i + 1]] for q in f for i in range(1, len(q) - 1)]); a, b, d = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; return (v, f, c) if (a * np.cross(b, d)).sum() >= 0 else (v, [q[::-1] for q in f], c)
# ---------- shapes: each returns points, faces, colours ----------
def mango_chunk(n=14, s=0):
    c, r, f = cube(n, 6); w = 0.30 + 0.06 * math.sin(s * 7); a = r[:, 0] * 0.62; R = 0.42 + r[:, 2] * 0.13
    p = np.c_[np.sin(a) * R * 1.05, r[:, 1] * w * (1 - 0.18 * r[:, 0]), np.cos(a) * R - 0.4]; p += noise(p, 9, s)[:, None] * 0.012
    skin = smooth(0.45, 0.72, r[:, 2]); flesh = mixc(rgb('#e9bd55'), rgb('#c98a24'), 0.5 + noise(p, 14, s + 3) * 0.8); return p, f, mixc(flesh, mixc(rgb('#6f8a2c'), rgb('#8b8a2a'), 0.5 + noise(p, 6, s)), skin)
def lemon_wedge(n=18, s=0):
    c, r, f = cube(n, 8); a = r[:, 0] * 1.35; R = (r[:, 2] * 0.5 + 0.5) ** 0.8 * 0.44; p = np.c_[np.sin(a) * R, r[:, 1] * (0.05 + 0.16 * R / 0.44), np.cos(a) * R - 0.2]; p += noise(p, 9, s)[:, None] * 0.008
    q = R / 0.44; seg = np.abs(((a / 0.54) % 1) - 0.5) * 2; pulp = mixc(rgb('#e8b93a'), rgb('#f3d873'), 0.5 + noise(np.c_[a * 5, q, q * 0], 9, s)); pulp = mixc(pulp, rgb('#f6e7ae'), smooth(0.86, 0.97, seg)); col = mixc(pulp, rgb('#f7e9b4'), smooth(0.76, 0.84, q)); return p, f, mixc(col, rgb('#e6b21c'), smooth(0.9, 0.95, q))
def chilli(L=1.0, R=0.1, bend=0.25, col='#4f7a22', tip='#7f9c34', nu=26, nv=14, s=0):
    def g(u, a):
        body = smooth(0, 0.09, u) * (1 - smooth(0.35, 1, u) * 0.93) * R * (1 + 0.1 * np.sin(u * 17 + s)); st = u < 0.0; z = (u - 0.42) * L; r = body * (1 + 0.07 * np.cos(3 * a + s + u * 5))
        p = np.c_[np.cos(a) * r + bend * (u - 0.4) ** 2 * L, np.sin(a) * r + 0.06 * np.sin(u * 5 + s) * L, -z]; return p, mixc(np.tile(rgb(col), (len(u), 1)), rgb(tip), 0.4 * smooth(0.4, 1, u) + 0.25 * noise(p, 7, s))
    p, f, c = lathe(nu, nv, g)
    def h(u, a): r = 0.028 + 0.055 * smooth(0.7, 1, u); r = r * R / 0.1; x0 = bend * 0.16 * L; p = np.c_[np.cos(a) * r + x0 + (1 - u) ** 2 * 0.07, np.sin(a) * r, L * 0.42 + (1 - u) * 0.24 - 0.015]; return p, np.tile(rgb('#5d6f25'), (len(u), 1))
    p2, f2, c2 = lathe(8, 8, h); return np.r_[p, p2], f + [[i + len(p) for i in q] for q in f2], np.r_[c, c2]
def clove(nu=18, nv=16, s=0):
    def g(u, a): r = np.sin(np.pi * u ** 0.75) ** 0.8 * 0.19; p = np.c_[np.cos(a) * r * 1.0, np.sin(a) * r * 0.82, (u - 0.45) * 0.62]; p[:, 0] += 0.1 * (u - 0.4) ** 2; p += noise(p, 7, s)[:, None] * 0.008; return p, mixc(np.tile(rgb('#ecd29a'), (len(u), 1)), rgb('#c48b45'), smooth(0.8, 1, u) + smooth(0.12, 0, u) + 0.4 * noise(p, 6, s))
    return lathe(nu, nv, g)
def carrot(n=12, s=0):
    c, r, f = cube(n, 7); t = 1 - 0.22 * (r[:, 2] + 1); p = np.c_[r[:, 0] * 0.095 * t, r[:, 1] * 0.095 * t, r[:, 2] * 0.4]; p[:, 0] += 0.06 * r[:, 2] ** 2; p += noise(p, 8, s)[:, None] * 0.008; return p, f, mixc(np.tile(rgb('#e0651a'), (len(p), 1)), rgb('#c0420c'), 0.4 + noise(p, 9, s))
def turnip(n=14, s=0):
    c, r, f = cube(n, 5); p = np.c_[r[:, 0] * 0.3, r[:, 1] * 0.075, (r[:, 2]) * 0.24]; q = np.hypot(r[:, 0], r[:, 2]); return p + noise(p, 7, s)[:, None] * 0.01, f, mixc(np.tile(rgb('#f0dfb4'), (len(p), 1)), rgb('#b8476e'), smooth(0.86, 1, q))
def gobhi(n=5, s=0):
    rnd = random.Random(s); V, F, C, k = [], [], [], 0
    def add(o, size, col, sq=(1, 1, 1)):
        nonlocal k; c, r, f = cube(n, 2.2); p = r * size * np.array(sq); p += noise(p + o, 28, s)[:, None] * size * 0.16; V.append(p + o); C.append(mixc(np.tile(rgb(col), (len(p), 1)), rgb('#c99a45'), 0.25 + noise(p + o, 10, s) * 0.6)); F.extend([[i + k for i in q] for q in f]); k += len(p)
    for i in range(13): a = i * 2.4; h = i / 12; r = math.sqrt(1 - h) * 0.2; add(np.array([math.cos(a) * r, math.sin(a) * r, 0.05 + h * 0.13]), 0.085 + rnd.random() * 0.02, '#f1e2b8')
    add(np.array([0, 0, -0.12]), 0.17, '#d9d7a0', (0.42, 0.42, 1)); return np.concatenate(V), F, np.concatenate(C)
def amla(nu=22, nv=36, s=0, size=0.25):
    def g(u, a): t = u * np.pi; r = size * (1 - 0.07 * np.abs(np.cos(3 * a)) ** 18 * np.sin(t)); p = np.c_[np.sin(t) * np.cos(a) * r, np.sin(t) * np.sin(a) * r, np.cos(t) * r * 0.9]; return p, mixc(mixc(np.tile(rgb('#a9b04a'), (len(u), 1)), rgb('#7d8730'), np.abs(np.cos(3 * a)) ** 18), rgb('#c9b85a'), 0.4 * noise(p, 6, s))
    return lathe(nu, nv, g)
def shred(n=6, s=0):
    c, r, f = cube(n, 5); a = r[:, 0] * 1.1; p = np.c_[np.sin(a) * 0.24, r[:, 1] * 0.05 + 0.05 * np.sin(a * 2 + s), np.cos(a) * 0.2 - 0.17 + r[:, 2] * 0.035]; return p, f, mixc(np.tile(rgb('#e08a1c'), (len(p), 1)), rgb('#f0b440'), 0.5 + noise(p, 9, s))
def raw_mango(nu=40, nv=48, s=0):
    def g(u, a): t = u * np.pi; r = 0.5 * (1 + 0.1 * np.cos(a) * np.sin(t)); p = np.c_[np.sin(t) * np.cos(a) * r * 0.84 + 0.12 * np.cos(t) ** 2 * np.sign(-np.cos(t)), np.sin(t) * np.sin(a) * r * 0.7, np.cos(t) * r * 1.2]; return p, mixc(mixc(np.tile(rgb('#6d9030'), (len(u), 1)), rgb('#b0b040'), 0.35 + 0.6 * noise(p, 2.4, s)), rgb('#4b6420'), smooth(0.1, 0, u))
    p, f, c = lathe(nu, nv, g); h = lathe(6, 8, lambda u, a: (np.c_[np.cos(a) * 0.03 - 0.1 + u * 0.03, np.sin(a) * 0.03, 0.57 + u * 0.14], np.tile(rgb('#5a4420'), (len(u), 1)))); return np.r_[p, h[0]], f + [[i + len(p) for i in q] for q in h[1]], np.r_[c, h[2]]
def lemon(nu=40, nv=48, s=0):
    def g(u, a): z = np.cos(u * np.pi); r = 0.36 * np.sin(u * np.pi) ** 0.9; p = np.c_[np.cos(a) * r, np.sin(a) * r, z * 0.43 + np.sign(z) * smooth(0.93, 1, np.abs(z)) * 0.07]; return p, mixc(np.tile(rgb('#f2c51d'), (len(u), 1)), rgb('#c9b520'), 0.3 + 0.5 * noise(p, 3, s))
    return lathe(nu, nv, g)
def lemon_half(nu=46, nv=96, s=0):
    def g(u, a):
        d = u < 0.5; q = np.clip(u * 2, 0, 1); t = np.clip(u * 2 - 1, 0, 1) * np.pi / 2; r = np.where(d, q * 0.36, np.cos(t) * 0.36); p = np.c_[np.cos(a) * r, np.sin(a) * r, np.where(d, 0.004 * np.sin(a * 60) * q, -np.sin(t) * 0.42)]
        seg = np.abs(((a / (2 * np.pi) * 9) % 1) - 0.5) * 2; pulp = mixc(np.tile(rgb('#f0c93c'), (len(u), 1)), rgb('#f8e58a'), 0.5 + noise(np.c_[a * 6, q * 3, q * 0], 7, s)); pulp = mixc(pulp, rgb('#fbf3cf'), smooth(0.9, 0.97, seg) + smooth(0.12, 0.05, q)); face = mixc(pulp, rgb('#fbf3cf'), smooth(0.84, 0.88, q)); return p, mixc(face, rgb('#f0c21c'), np.where(d, smooth(0.96, 0.98, q), 1.0))
    return lathe(nu, nv, g)
def bulb(nu=40, nv=80, s=0):
    def g(u, a): r = 0.36 * np.sin(np.pi * np.clip(u * 1.25, 0, 1) ** 0.8) ** 0.75 + 0.045 * smooth(0.62, 0.8, u); r = r * (1 - 0.1 * np.abs(np.cos(4.5 * a)) ** 10 * np.sin(np.pi * np.clip(u * 1.2, 0, 1))); p = np.c_[np.cos(a) * r, np.sin(a) * r, u * 0.85 - 0.3]; return p, mixc(np.tile(rgb('#f3ecdc'), (len(u), 1)), rgb('#b58aa0'), 0.35 * np.abs(np.sin(a * 14 + noise(p, 4, s) * 2)) ** 6 + 0.1)
    return lathe(nu, nv, g)
def big_carrot(nu=50, nv=24, s=0):
    def g(u, a): r = 0.17 * smooth(0, 0.06, u) * (1 - 0.86 * u ** 1.3) * (1 + 0.03 * np.sin(u * 70)); p = np.c_[np.cos(a) * r + 0.05 * np.sin(u * 4), np.sin(a) * r, 0.7 - u * 1.5]; return p, mixc(np.tile(rgb('#e06a18'), (len(u), 1)), rgb('#b94c0c'), 0.6 * np.abs(np.sin(u * 70)) ** 8)
    return lathe(nu, nv, g)
def seed(size=0.03, L=1.6, col='#2a2018', s=0): c, r, f = cube(3, 2.2); p = r * size * np.array([1, 1, L]); return p, f, np.tile(rgb(col), (len(p), 1))
SEEDS = {'kalonji': (0.02, 1.4, '#17120e'), 'saunf': (0.022, 3.0, '#7d7a35'), 'methi': (0.025, 1.3, '#b07a24'), 'rai': (0.018, 1.0, '#4a2513'), 'ajwain': (0.014, 1.9, '#7a6238'), 'hing': (0.03, 1.0, '#c98f3c'), 'jeera': (0.016, 3.2, '#8a6230'), 'kalimirch': (0.034, 1.0, '#241a14'), 'flake': (0.032, 0.35, '#a31d10')}
# kind: shapes that fill the jar, packing radius
KINDS = {'mango': ([lambda s: mango_chunk(14, s)], 0.2), 'lemon': ([lambda s: lemon_wedge(16, s)], 0.2), 'green': ([lambda s: chilli(0.95, 0.105, 0.28, s=s)], 0.155), 'red': ([lambda s: chilli(0.86, 0.15, 0.2, '#a5140d', '#7c0c08', s=s)], 0.19), 'garlic': ([lambda s: clove(18, 16, s)], 0.185), 'mixed': ([lambda s: carrot(12, s), lambda s: gobhi(5, s), lambda s: turnip(12, s)], 0.2), 'grated': ([lambda s: shred(6, s)], 0.105), 'amla': ([lambda s: amla(s=s)], 0.225)}
def pack(r, R=0.9, H=1.98, seed=1, tight=0.8, tall=False):
    """Drop balls into a jar one at a time, each into the lowest of a few spots"""
    rnd = random.Random(seed); out = []; d = r * tight
    while len(out) < 900:
        best = None
        for _ in range(26):
            a = rnd.random() * 6.283; q = (R - r * 0.98) * (1 if rnd.random() < 0.5 else math.sqrt(rnd.random())); x, y = math.cos(a) * q, math.sin(a) * q; z = d
            for (X, Y, Z) in out[-160:]:
                h = (2 * d) ** 2 - (x - X) ** 2 - (y - Y) ** 2
                if h > 0: z = max(z, Z + math.sqrt(h))
            if best is None or z < best[2]: best = (x, y, z)
        if best[2] > H - d: break
        out.append(best)
    return out
# ---------- materials ----------
def nodes(name): m = bpy.data.materials.new(name); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links
def food(name, gloss=0.8, rough=0.32, spice=0.0, sss=0.12, bump=0.25, warm=None):
    m, N, L = nodes(name); b = N['Principled BSDF']; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'; out = a.outputs['Color']; tc = N.new('ShaderNodeTexCoord')
    if warm: mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.inputs[2].default_value = (*warm, 1); L.new(out, mx.inputs[1]); out = mx.outputs[0]
    if spice:
        n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 26; n.inputs['Detail'].default_value = 6; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 0.62 - spice * 0.2; r.color_ramp.elements[1].position = 0.74 - spice * 0.14; mx = N.new('ShaderNodeMixRGB'); mx.inputs[2].default_value = (0.33, 0.045, 0.012, 1); L.new(tc.outputs['Object'], n.inputs['Vector']); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], mx.inputs[0]); L.new(out, mx.inputs[1]); out = mx.outputs[0]
    L.new(out, b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = gloss; b.inputs['Coat Roughness'].default_value = 0.08; b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (0.12, 0.06, 0.02); b.inputs['Subsurface Scale'].default_value = 0.4
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 34; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.02; L.new(tc.outputs['Object'], n.inputs['Vector']); L.new(n.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal']); return m
def film(name, tint, power=1.0, rough=0.02, side=0.0):
    """Thin glass or oil: tints what is behind it and reflects at the edges"""
    m, N, L = nodes(name); N.remove(N['Principled BSDF']); t = N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value = (*tint, 1); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = rough; f = N.new('ShaderNodeFresnel'); f.inputs[0].default_value = 1.5; mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = power; lp = N.new('ShaderNodeLightPath'); mm = N.new('ShaderNodeMath'); mm.operation = 'SUBTRACT'; mm.use_clamp = True; mx = N.new('ShaderNodeMixShader'); L.new(f.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], mm.inputs[0]); L.new(lp.outputs['Is Shadow Ray'], mm.inputs[1]); L.new(mm.outputs[0], mx.inputs[0]); L.new(t.outputs[0], mx.inputs[1]); L.new(g.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0]); return m
def plain(name, col, rough=0.5, metal=0.0, coat=0.0, bump=0, scale=20):
    m, N, L = nodes(name); b = N['Principled BSDF']; b.inputs['Base Color'].default_value = (*(rgb(col) if isinstance(col, str) else col), 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat
    if bump: tc = N.new('ShaderNodeTexCoord'); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.05; L.new(tc.outputs['Object'], n.inputs['Vector']); L.new(n.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    return m
# ---------- placing ----------
def put(m, loc=(0, 0, 0), rot=(0, 0, 0), scale=1, parent=None, name=None):
    o = bpy.data.objects.new(name or m.name, m); o.location = loc; o.rotation_euler = rot; o.scale = (scale,) * 3 if np.isscalar(scale) else scale; bpy.context.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def spin(profile, mat, name='spun', n=96, col='#ffffff'):
    P = np.array(profile, float); a = np.linspace(0, 2 * np.pi, n, endpoint=False); v = np.concatenate([np.c_[np.cos(a) * r, np.sin(a) * r, np.full(n, z)] for r, z in P]); f = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(P) - 1) for j in range(n)]; return mesh(name, v, f, np.tile(rgb(col), (len(v), 1)), mat)
def label(img, r=1.012, arc=2.05, z0=0.52, z1=1.62):
    n = 60; a = np.linspace(-arc / 2, arc / 2, n); v = [(math.sin(t) * r, -math.cos(t) * r, z) for z in (z0, z1) for t in a]; f = [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)]; me = bpy.data.meshes.new('label'); me.from_pydata(v, [], f); uv = me.uv_layers.new(name='uv')
    for p in me.polygons:
        p.use_smooth = True
        for li in p.loop_indices: k = me.loops[li].vertex_index; uv.data[li].uv = ((k % n) / (n - 1), k // n)
    m, N, L = nodes('label'); t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(img); b = N['Principled BSDF']; L.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.65; me.materials.append(m); return me
GLASS = [(0, 0.03), (0.86, 0.03), (0.95, 0.06), (1.0, 0.14), (1.0, 2.0), (0.985, 2.12), (0.9, 2.26), (0.82, 2.33), (0.8, 2.36), (0.8, 2.52)]
JARS = {  # what is inside each of the eight
  'aam': ('mango', ['saunf', 'kalonji', 'methi', 'rai'], 0.6, (1, 0.8, 0.42), (1.0, 0.72, 0.28)), 'nimbu': ('lemon', ['ajwain', 'kalimirch'], 0.18, (1, 0.93, 0.7), (1.0, 0.86, 0.5)),
  'mirch': ('green', ['rai', 'saunf'], 0.15, (0.95, 0.95, 0.7), (1.0, 0.92, 0.55)), 'mixed': ('mixed', ['rai', 'jeera'], 0.4, (1, 0.78, 0.5), (1.0, 0.68, 0.32)),
  'lehsun': ('garlic', ['rai', 'methi'], 0.55, (1, 0.7, 0.4), (1.0, 0.62, 0.26)), 'meetha': ('grated', ['jeera'], 0.12, (1, 0.72, 0.35), (1.0, 0.66, 0.24)),
  'bharwa': ('red', ['saunf', 'kalonji', 'methi'], 0.2, (1, 0.9, 0.85), (1.0, 0.6, 0.3)), 'amla': ('amla', ['saunf', 'rai'], 0.25, (1, 0.95, 0.65), (1.0, 0.88, 0.5))}
def jar(key, at=(0, 0, 0), turn=0.0, scale=1.0, lid=True, tag=True, fill=1.98):
    kind, seeds, spice, warm, oil = JARS[key]; shapes, r = KINDS[kind]; root = bpy.data.objects.new('jar_' + key, None); bpy.context.collection.objects.link(root); root.location = at; root.rotation_euler = (0, 0, turn); root.scale = (scale,) * 3
    fm = food('f_' + key, spice=spice, warm=warm); made = [f(s) for s in range(4 if len(shapes) == 1 else 2) for f in shapes]; raw = [m[0] for m in made]; vs = [mesh(f'{key}{i}', *m, fm) for i, m in enumerate(made)]; rnd = random.Random(hash(key) % 999 if 0 else len(key) * 7 + ord(key[0]))
    long = kind in ('green', 'red')
    for i, (x, y, z) in enumerate(pack(r, H=fill, seed=ord(key[1]), tight=0.74 if not long else 0.86)):
        a = math.atan2(y, x)
        if long: z = min(max(z, 0.5), fill - 0.42); rot = Euler((rnd.uniform(-0.38, 0.38), rnd.uniform(-0.12, 0.12) + (math.pi if rnd.random() < 0.4 else 0), a + math.pi / 2)); rot = rot
        else: rot = Euler((rnd.random() * 6.3, rnd.random() * 6.3, rnd.random() * 6.3))
        k = i % len(vs); q = raw[k] @ np.array(rot.to_matrix()).T
        for _ in range(4):  # keep every piece inside the glass
            w = np.hypot(q[:, 0] + x, q[:, 1] + y); j = int(np.argmax(w))
            if w[j] <= 0.945: break
            m = (w[j] - 0.94) / w[j]; x -= (q[j, 0] + x) * m; y -= (q[j, 1] + y) * m
        z = min(max(z, 0.07 - q[:, 2].min()), fill + 0.16 - q[:, 2].max()); put(vs[k], (x, y, z), rot, 1, root)
    put(spin([(0, 0.06), (0.62, 0.06), (0.62, fill - 0.3), (0, fill - 0.28)], plain('core' + key, tuple(np.array(oil) * [0.32, 0.16, 0.06]), 0.5)), parent=root)
    for k in seeds + ['flake'] * (2 if spice > 0.3 else 1):
        sz, L, col = SEEDS[k]; sm = mesh('s_' + k, *seed(sz, L, col), food('sm' + k, bump=0, sss=0))
        for _ in range(170): a = rnd.random() * 6.283; q = rnd.uniform(0.86, 0.935); put(sm, (math.cos(a) * q, math.sin(a) * q, rnd.uniform(0.08, fill)), (rnd.random() * 6, rnd.random() * 6, rnd.random() * 6), rnd.uniform(0.8, 1.3), root)
    put(spin([(0, 0.05), (0.9, 0.05), (0.955, 0.12), (0.955, fill + 0.03), (0.9, fill + 0.02), (0, fill + 0.02)], film('oil_' + key, oil, 0.5)), parent=root)
    put(spin(GLASS, film('glass', (0.97, 0.985, 0.98), 1.25)), parent=root); put(spin([(1.0, 0.1), (1.012, 0.05), (0.97, 0.0), (0.8, 0.0)], film('foot', (0.8, 0.86, 0.84), 1.6)), parent=root)
    if tag: put(label(f'out/l_{key}.png'), parent=root)
    if lid:
        n = 180; P = [(0, 2.79, 0), (0.8, 2.79, 0), (0.86, 2.775, 0), (0.885, 2.73, 1), (0.885, 2.45, 1), (0.9, 2.42, 0), (0.885, 2.39, 0), (0.84, 2.39, 0)]; a = np.linspace(0, 2 * np.pi, n, endpoint=False); v = np.concatenate([np.c_[np.cos(a) * (R + rid * 0.012 * np.cos(a * 60)), np.sin(a) * (R + rid * 0.012 * np.cos(a * 60)), np.full(n, z)] for R, z, rid in P])
        f = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(P) - 1) for j in range(n)]; put(mesh('lid', v, f, np.tile(rgb('#3B1D14'), (len(v), 1)), plain('lid', '#5a2c1c', 0.3, 0.75, 0.6)), parent=root)
    return root
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'; s.cycles.transparent_max_bounces = 24; s.cycles.max_bounces = 7; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = 0.03; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.use_persistent_data = False; return s
def sun(energy=4, rot=(0.85, 0.2, 0.7), col=(1, 0.88, 0.7), angle=0.03): l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.angle = angle; l.color = col; o = bpy.data.objects.new('sun', l); o.rotation_euler = rot; bpy.context.collection.objects.link(o)
def area(loc, target, size, power, col=(1, 1, 1)): l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = power; l.color = col; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
def world(s, col, k=1.0): w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = k
def camera(s, loc, target, lens=60, f=0, focus=None): c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o); s.camera = o; c.dof.use_dof = f > 0; c.dof.aperture_fstop = f or 8; c.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length
def shoot(s, path, w, h, samples): s.render.resolution_x = w; s.render.resolution_y = h; s.cycles.samples = samples; s.render.image_settings.file_format = 'PNG'; s.render.filepath = path; bpy.ops.render.render(write_still=True)
