"""Everything that lives on the terrace, with soft shading baked into the colours, for the website"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from kit import *
from mathutils.bvhtree import BVHTree
clear(); GROUPS = {}
def part(group, kind, geo, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    v, f, c = outward(geo) if kind in ('skin', 'fresh', 'wood') else geo; M = np.array(Euler(rot).to_matrix()); s = np.array([scale] * 3 if np.isscalar(scale) else scale); GROUPS.setdefault(group, {}).setdefault(kind, []).append(((np.asarray(v) * s) @ M.T + np.array(loc), f, np.asarray(c)))
def spun(prof, col, n=48, ripple=None, bands=None):
    P = np.array(prof, float); a = np.linspace(0, 2 * np.pi, n, endpoint=False); V, C = [], []
    for i, (r, z) in enumerate(P):
        rr = r * np.ones(n) if ripple is None else r + ripple(i, a, z); V.append(np.c_[np.cos(a) * rr, np.sin(a) * rr, np.full(n, z)]); C.append(np.tile(rgb(col if isinstance(col, str) else col(z, r)), (n, 1)))
    return np.concatenate(V), [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(P) - 1) for j in range(n)], np.concatenate(C)
def fine(prof, k=4): P = np.array(prof, float); t = np.linspace(0, len(P) - 1, (len(P) - 1) * k + 1); return np.c_[np.interp(t, range(len(P)), P[:, 0]), np.interp(t, range(len(P)), P[:, 1])]
def block(size, col, n=3, k=14, vary=0.12, seed=0, grain=None):
    c, r, f = cube(n, k); p = r * np.array(size) / 2; base = np.tile(rgb(col), (len(p), 1)); return p, f, mixc(base, base * 0.55, vary * (1 + noise(p * (np.ones(3) if grain is None else grain) , 5, seed)) * 0.8)
def mound(R, H, col, seed=0, n=30): 
    v, f, c = spun([(0.001, H)] + [(R * t, H * (1 - t ** 1.7)) for t in np.linspace(0.12, 1, 9)], col, n); v[:, 2] += noise(v, 14, seed) * 0.02; return v, f, mixc(c, c * 0.6, 0.35 + noise(v, 22, seed) * 0.6)
def join(gs, at): return [(g, a) for g, a in zip(gs, at)]
# cane basket of raw mango
weave = lambda i, a, z: 0.035 * np.sin(a * 36 + (i % 2) * np.pi)
part('basket', 'matte', spun([(1.05 + 0.62 * (i / 25) ** 0.7, i / 25 * 1.0) for i in range(26)], lambda z, r: '#b07a3c' if int(z * 25 + .5) % 2 else '#95622c', 108, weave)); part('basket', 'matte', spun([(1.05, 0.03), (0.01, 0.03)], '#7a5024', 40)); part('basket', 'matte', spun([(1.6, 0.98), (1.02, 0.08)], '#6d4620', 72))
part('basket', 'matte', spun([(1.6, 1.0), (1.74, 0.98), (1.78, 1.06), (1.7, 1.13), (1.6, 1.1), (1.6, 1.0)], '#a56f33', 108, lambda i, a, z: 0.02 * np.sin(a * 54 + z * 9)))
rnd = random.Random(8); done = []
for i in range(400):
    a, q = rnd.random() * 6.283, math.sqrt(rnd.random()) * 1.12; x, y, z = math.cos(a) * q, math.sin(a) * q, 0.62
    for X, Y, Z in done:
        h = 0.78 ** 2 - (x - X) ** 2 - (y - Y) ** 2
        if h > 0: z = max(z, Z + math.sqrt(h))
    if z > 1.62 - 0.45 * (q / 1.12) ** 2: continue
    done.append((x, y, z)); part('basket', 'skin', raw_mango(17, 18, len(done)), (x, y, z), (1.45 + rnd.uniform(-.4, .4), rnd.uniform(-.5, .5), rnd.random() * 6.3), 0.92)
    if len(done) > 20: break
# steel masala dabba with seven small bowls
part('dabba', 'steel', spun([(0.001, 0.03), (1.32, 0.03), (1.36, 0.08), (1.36, 0.5), (1.4, 0.53), (1.43, 0.5), (1.4, 0.05), (1.34, 0), (0.001, 0)], '#e4e4e2', 72))
for i, col in enumerate(['#b3200f', '#e0a01c', '#7d7a35', '#4a2513', '#d8b98a', '#a8501c', '#241a14']):
    a = (i - 1) * 1.0472; x, y = (0, 0) if not i else (math.cos(a) * 0.87, math.sin(a) * 0.87); part('dabba', 'steel', spun([(0.36, 0.07), (0.4, 0.42), (0.425, 0.44), (0.42, 0.4), (0.37, 0.05)], '#e4e4e2', 36), (x, y, 0)); part('dabba', 'matte', mound(0.4, 0.2, col, i), (x, y, 0.3))
    if col in ('#7d7a35', '#4a2513', '#241a14'):
        for _ in range(46): b, q = rnd.random() * 6.283, math.sqrt(rnd.random()) * 0.36; part('dabba', 'matte', seed(0.024, 2.0 if i == 2 else 1.1, col), (x + math.cos(b) * q, y + math.sin(b) * q, 0.51 - 0.2 * (q / 0.4) ** 1.7), (rnd.random() * 6, rnd.random() * 6, 0))
# old ceramic achaar jar (martaban), with a cloth cover
glz = lambda z, r: '#e9dcc0' if z > 0.95 else '#7a4a22'
part('barni', 'gloss', spun(fine([(0.01, 0), (0.62, 0), (0.7, 0.08), (0.86, 0.45), (0.9, 0.95), (0.86, 1.4), (0.72, 1.75), (0.52, 1.95), (0.48, 2.05), (0.56, 2.12)]), glz, 60)); fold = lambda i, a, z: (0.0 if z > 2.2 else 0.05 * np.sin(a * 17) * (2.25 - z) * 3)
part('barni', 'matte', spun(fine([(0.01, 2.27), (0.4, 2.26), (0.57, 2.2), (0.6, 2.1), (0.56, 2.02), (0.72, 1.86), (0.84, 1.74)], 3), '#c23a2e', 102, fold)); part('barni', 'matte', spun([(0.55, 2.0), (0.62, 2.0), (0.63, 2.04), (0.61, 2.08), (0.55, 2.08)], '#e8d2a0', 60))
# clay water pot with painted bands
def pot(z, r): return '#f1e3c8' if 1.05 < z < 1.12 or 1.24 < z < 1.29 else '#5c2413' if 1.12 < z < 1.24 else '#b5562f'
part('matka', 'matte', spun(fine([(0.01, 0), (0.4, 0.02), (0.8, 0.25), (1.05, 0.7), (1.05, 1.1), (0.85, 1.5), (0.52, 1.72), (0.44, 1.82), (0.46, 1.95), (0.62, 2.05), (0.6, 2.09), (0.42, 1.98), (0.38, 1.8), (0.01, 1.6)], 5), pot, 64)); part('matka', 'steel', spun([(0.01, 2.16), (0.3, 2.16), (0.64, 2.1), (0.66, 2.08), (0.3, 2.13)], '#dcdcda', 48))
# brass mortar and pestle
part('mortar', 'brass', spun(fine([(0.01, 0), (0.5, 0), (0.52, 0.06), (0.36, 0.16), (0.36, 0.22), (0.5, 0.45), (0.58, 0.8), (0.63, 0.98), (0.6, 1.0), (0.53, 0.8), (0.4, 0.4), (0.01, 0.34)], 3), '#d2a045', 56)); part('mortar', 'brass', spun(fine([(0.01, 0), (0.13, 0.03), (0.15, 0.2), (0.075, 0.32), (0.065, 1.2), (0.1, 1.28), (0.1, 1.42), (0.01, 1.5)], 3), '#d2a045', 24), (0.05, 0.05, 0.42), (0.28, 0.22, 0)); part('mortar', 'matte', mound(0.44, 0.07, '#8a5a24', 4), (0, 0, 0.5))
# wooden cot strung with jute rope, muslin and mango on top
L, W, H = 5.2, 2.7, 1.02; wood = '#7b4523'
for x in (-L / 2, L / 2):
    for y in (-W / 2, W / 2): part('cot', 'wood', spun(fine([(0.01, 0), (0.1, 0), (0.12, 0.1), (0.08, 0.18), (0.13, 0.34), (0.09, 0.48), (0.14, 0.6), (0.15, H + 0.12), (0.1, H + 0.2), (0.01, H + 0.22)], 3), wood, 20), (x, y, 0))
for y in (-W / 2, W / 2): part('cot', 'wood', block((L, 0.15, 0.15), wood, 6, 14, 0.4, 1, np.array([0.3, 6, 6])), (0, y, H - 0.08))
for x in (-L / 2, L / 2): part('cot', 'wood', block((0.15, W, 0.15), wood, 6, 14, 0.4, 2, np.array([6, 0.3, 6])), (x, 0, H - 0.08))
for i in range(34): x = -L / 2 + (i + 0.5) * L / 34; part('cot', 'matte', block((0.105, W, 0.03), '#d3b27a', 1, 8, 0.2, i), (x, 0, H - 0.03 + (i % 2) * 0.012))
for i in range(18): y = -W / 2 + (i + 0.5) * W / 18; part('cot', 'matte', block((L, 0.1, 0.03), '#c79f5f', 1, 8, 0.2, i), (0, y, H - 0.02 + (i % 2) * 0.014))
n = 40; X, Y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n)); p = np.c_[X.ravel() * 2.15, Y.ravel() * 1.5, np.zeros(n * n)]; q = noise(p, 1.5, 3); p[:, 2] = H + 0.05 + np.abs(q) ** 1.5 * 0.1; over = np.clip(np.abs(p[:, 1]) - 1.32, 0, 1); p[:, 2] -= over * 2.6; p[:, 1] = np.sign(p[:, 1]) * np.minimum(np.abs(p[:, 1]), 1.45); part('cot', 'cloth', (p, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(n - 1) for j in range(n - 1)], np.tile(rgb('#f6efe0'), (n * n, 1))))
for i in range(9):
    for j in range(5): part('cot', 'fresh', mango_chunk(5, i * 5 + j), (-1.75 + i * 0.44 + rnd.uniform(-.09, .09), -0.95 + j * 0.47 + rnd.uniform(-.09, .09), H + 0.24), (rnd.choice([0, 3.1]) + rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), rnd.random() * 6.3), 0.86)
# marigolds and tulsi in clay pots
def leaf(L=0.3, W=0.09, col='#4c7a2a'): t = np.linspace(0, 1, 6); v = np.concatenate([np.c_[t * L, s * W * np.sin(np.pi * t) ** 0.8, 0.06 * np.sin(t * 3) + abs(s) * 0.03] for s in (-1, 0, 1)]); return v, [[i + 6 * k, i + 1 + 6 * k, i + 7 + 6 * k, i + 6 + 6 * k] for k in range(2) for i in range(5)], np.tile(rgb(col), (18, 1)) * (0.8 + 0.4 * np.tile(t, 3))[:, None]
def bloom(col, s): 
    c, r, f = cube(5, 2.2); p = r * np.array([0.17, 0.17, 0.12]); d = noise(r, 11, s); return p * (1 + d[:, None] * 0.3), f, mixc(np.tile(rgb(col), (len(p), 1)), rgb('#a83c08'), 0.35 - d)
clay = spun(fine([(0.01, 0), (0.36, 0), (0.5, 0.6), (0.57, 0.6), (0.58, 0.74), (0.5, 0.74), (0.47, 0.62), (0.01, 0.62)], 2), '#b25a32', 40)
for g, cols, N in (('marigold', ['#f08a0c', '#f4a916', '#e8700a'], 15), ('tulsi', None, 0)):
    part(g, 'matte', clay); part(g, 'matte', mound(0.47, 0.05, '#3a2416', 2), (0, 0, 0.62)); r2 = random.Random(3)
    for k in range(150): a = r2.random() * 6.283; el = r2.uniform(0.1, 1.45); R = r2.uniform(0.2, 0.62) if cols else r2.uniform(0.15, 0.5) * 1.1; h = 0.75 + math.sin(el) * R * (1.0 if cols else 1.9); part(g, 'leaf', leaf(0.3 if cols else 0.22, 0.07 if cols else 0.08, r2.choice(['#4c7a2a', '#3d6a24', '#5f8a34'])), (math.cos(a) * math.cos(el) * R, math.sin(a) * math.cos(el) * R, h), (r2.uniform(-.6, .6), r2.uniform(-.7, .3), a))
    for k in range(N): a = k * 2.4; q = math.sqrt((k + 0.5) / N) * 0.62; part(g, 'leaf', bloom(cols[k % 3], k), (math.cos(a) * q, math.sin(a) * q, 1.46 - q * 0.75 + r2.uniform(-.05, .05)), (math.sin(a) * -q * 0.8, math.cos(a) * q * 0.8, a), r2.uniform(0.85, 1.2))
# strings of red chilli and garlic for the wall
for k in range(46): a = k * 2.399; part('chillies', 'skin', chilli(0.62, 0.085, 0.3, '#b3120c', '#7c0c08', 9, 7, k), (math.cos(a) * 0.17, math.sin(a) * 0.11, -0.3 - k * 0.05), (math.cos(a + 1.57) * -0.62, 0.5 * math.cos(a), a))
part('chillies', 'matte', block((0.03, 0.03, 0.4), '#c9a86a', 1), (0, 0, -0.05))
for k in range(11): a = k * 2.399; part('garlic', 'skin', bulb(12, 27, k), (math.cos(a) * 0.17, math.sin(a) * 0.1, -0.35 - k * 0.2), (rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), a), 0.68)
part('garlic', 'matte', block((0.05, 0.05, 0.5), '#cdb98a', 1), (0, 0, -0.1))
# loose produce, a steel bowl for filling, an oil can
part('lemons', 'skin', lemon(20, 24), (0, 0, 0.35), (1.25, .5, .4)); part('lemons', 'skin', lemon(20, 24, 2), (0.72, -0.25, 0.35), (1.5, 0, 1.9), 0.95); part('lemons', 'fresh', lemon_half(20, 72), (-0.55, -0.6, 0.36), (1.12, 0, -0.35)); part('loose', 'skin', raw_mango(22, 26), (0, 0, 0.36), (1.45, 0.2, 0.8)); part('loose', 'skin', raw_mango(22, 26, 2), (0.95, -0.35, 0.35), (1.5, -0.3, 2.4), 0.9)
part('bulbs', 'skin', bulb(20, 45), (0, 0, 0.3), (0.1, 0.1, 0)); part('bulbs', 'skin', bulb(20, 45, 3), (0.72, -0.2, 0.27), (0.7, 0.2, 1), 0.85); [part('bulbs', 'fresh', clove(12, 11, k), (0.25 + k * 0.32, -0.75 + k * 0.1, 0.16), (1.45, 0.2, k * 2.1)) for k in range(2)]
part('bowl', 'steel', spun([(0.001, 0.05)] + [(0.95 * math.sin(t) ** 0.75, 0.62 - 0.57 * math.cos(t)) for t in np.linspace(0.25, 1.57, 12)] + [(0.95, 0.64), (1.0, 0.66), (1.0, 0.63)] + [(0.97 * math.sin(t) ** 0.75, 0.6 - 0.6 * math.cos(t)) for t in np.linspace(1.5, 0.2, 11)] + [(0.001, 0)], '#e4e4e2', 60))
part('can', 'brass', spun(fine([(0.01, 0), (0.42, 0), (0.46, 0.05), (0.46, 0.6), (0.3, 0.85), (0.13, 0.95), (0.13, 1.1), (0.17, 1.14), (0.01, 1.14)], 3), '#d2a045', 48)); 
def tube(path, r, col, n=10):
    P = np.array(path, float); V = []
    for i, c in enumerate(P): d = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; d /= np.linalg.norm(d); s = np.array([0, 1, 0.0]); u = np.cross(d, s); a = np.linspace(0, 6.2832, n, endpoint=False); V.append(c + (np.outer(np.cos(a), s) + np.outer(np.sin(a), u)) * (r if np.isscalar(r) else r[i]))
    return np.concatenate(V), [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(len(P) - 1) for j in range(n)], np.tile(rgb(col), (len(P) * n, 1))
part('can', 'brass', tube([(0.4 + 0.75 * t, 0, 0.25 + 0.95 * t ** 1.3) for t in np.linspace(0, 1, 12)], np.linspace(0.1, 0.045, 12), '#d2a045')); part('can', 'brass', tube([(-0.42 - 0.36 * math.sin(t), 0, 0.42 + 0.3 * math.cos(t)) for t in np.linspace(0, 3.14, 14)], 0.045, '#d2a045'))
# ---------- soft shading, then save ----------
dirs = np.random.RandomState(1).normal(size=(40, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]; m, N, Lk = nodes('v'); a = N.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; Lk.new(a.outputs[0], N['Principled BSDF'].inputs[0]); total = 0
for g, kinds in GROUPS.items():
    V, F, k = [], [], 0
    for parts in kinds.values():
        for v, f, c in parts: V.append(v); F += [[i + k for i in q] for q in f]; k += len(v)
    V = np.concatenate(V); wall = g in ('chillies', 'garlic'); air = g in ('bowl', 'can')
    if not air: V = np.r_[V, [[-9, -9, -.01], [9, -9, -.01], [9, 9, -.01], [-9, 9, -.01]] if not wall else [[-9, .22, -9], [9, .22, -9], [9, .22, 9], [-9, .22, 9]]]; F.append([k, k + 1, k + 2, k + 3])
    tree = BVHTree.FromPolygons(V.tolist(), F)
    for kind, parts in kinds.items():
        v = np.concatenate([p[0] for p in parts]); c = np.concatenate([p[2] for p in parts]); f, k = [], 0
        for p in parts: f += [[int(i) + k for i in q] for q in p[1]]; k += len(p[0])
        me = mesh(f'{g}__{kind}', v, f, c, m); nn = np.empty(len(v) * 3, np.float32); me.vertex_normals.foreach_get('vector', nn); nn = nn.reshape(-1, 3); ao = np.ones(len(v))
        for i in range(len(v)):
            d = dirs * np.sign(dirs @ nn[i])[:, None]; o = v[i] + nn[i] * 0.012; hit = 0; w = 0
            for q in d[:22]:
                k_ = float(q @ nn[i]); w += k_; h = tree.ray_cast(Vector(o), Vector(q), 1.1)
                if h[0] is not None: hit += k_ * (1 - h[3] / 1.1) ** 0.6
            ao[i] = 1 - hit / w
        me.color_attributes['Col'].data.foreach_set('color', np.c_[c * (0.16 + 0.84 * np.clip(ao, 0, 1) ** 1.15)[:, None], np.ones(len(c))].astype(np.float32).ravel()); put(me, name=f'{g}__{kind}'); total += len(v)
print('verts', total); bpy.ops.export_scene.gltf(filepath=os.path.abspath('out/props.glb'), export_format='GLB', export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_materials='NONE', export_texcoords=False, export_yup=True)
