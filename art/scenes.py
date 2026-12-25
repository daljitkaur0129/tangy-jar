import sys, random, math, time; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from kit import *
def brick(name, a, b, mortar, scale=1.0, rot=(0, 0, 0)):
    m, N, L = nodes(name); t = N.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value = (*rgb(a), 1); t.inputs['Color2'].default_value = (*rgb(b), 1); t.inputs['Mortar'].default_value = (*rgb(mortar), 1); t.inputs['Scale'].default_value = scale; t.inputs['Mortar Size'].default_value = 0.018; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = rot; b_ = N['Principled BSDF']; b_.inputs['Roughness'].default_value = 0.9
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 9; mx = N.new('ShaderNodeMixRGB'); mx.blend_type = 'OVERLAY'; mx.inputs[0].default_value = 0.55; bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.6; bp.inputs['Distance'].default_value = 0.06; bp.invert = True
    L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], t.inputs[0]); L.new(tc.outputs['Object'], n.inputs['Vector']); L.new(t.outputs[0], mx.inputs[1]); L.new(n.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], b_.inputs['Base Color']); L.new(t.outputs[1], bp.inputs['Height']); L.new(bp.outputs[0], b_.inputs['Normal']); return m
def box(size, loc, mat, rot=(0, 0, 0)): c, r, f = cube(2, 60); return put(mesh('box', c * np.array(size) / 2, f, np.ones((len(c), 3)), mat), loc, rot)
def cloth(w, d, loc, mat, seed=0, rise=0.09, n=150):
    x, y = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n)); p = np.c_[x.ravel() * w / 2, y.ravel() * d / 2, np.zeros(n * n)]; q = noise(p * np.array([1.0, 0.5, 0]), 1.1, seed) + 0.5 * noise(p, 2.6, seed + 2); p[:, 2] = np.abs(q) ** 1.4 * rise; p[:, :2] += noise(p, 0.8, seed + 5)[:, None] * 0.12
    return put(mesh('cloth', p, [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(n - 1) for j in range(n - 1)], np.ones((n * n, 3)), mat), loc)
steel = lambda: plain('steel', '#d9d9d6', 0.16, 1.0, bump=0.02, scale=60); brass = lambda: plain('brass', '#c9973a', 0.22, 1.0, bump=0.03, scale=40)
def bowl(R, H, loc, mat, thick=0.04): P = [(0, thick)] + [(R * math.sin(t) ** 0.8 * 0.97, H - (H - thick) * math.cos(t) ** 1.2) for t in np.linspace(0.15, 1.57, 14)] + [(R, H + 0.02), (R + 0.03, H + 0.03), (R + 0.03, H)] + [(R * math.sin(t) ** 0.8 + 0.015, H - H * math.cos(t) ** 1.2) for t in np.linspace(1.5, 0.15, 12)] + [(0, 0)]; return put(spin(P, mat), loc)
def plate(R, loc, mat): return put(spin([(0, 0.03), (R * 0.82, 0.03), (R * 0.88, 0.07), (R * 0.9, 0.2), (R, 0.22), (R, 0.2), (R * 0.93, 0.18), (R * 0.9, 0.03), (R * 0.8, 0), (0, 0)], mat), loc)
def heap(shapes, n, R, H, loc, mat, seed=1, r=0.2, scale=1, variants=4):
    rnd = random.Random(seed); vs = [mesh('h', *f(s), mat) for f in shapes for s in range(variants)]; done = []
    for i in range(n * 5):
        a = rnd.random() * 6.283; q = math.sqrt(rnd.random()) * (R - r); x, y = math.cos(a) * q, math.sin(a) * q; z = r * 0.7
        for X, Y, Z in done:
            h = (1.5 * r) ** 2 - (x - X) ** 2 - (y - Y) ** 2
            if h > 0: z = max(z, Z + math.sqrt(h))
        if z > H * (1 - (q / R) ** 2) + r: continue
        done.append((x, y, z)); put(vs[len(done) % len(vs)], (loc[0] + x, loc[1] + y, loc[2] + z), [rnd.random() * 6.3 for _ in range(3)], scale)
        if len(done) >= n: break
def scatter(m, n, x0, x1, y0, y1, z, seed=0, s=1.0):
    rnd = random.Random(seed)
    for _ in range(n): put(m, (rnd.uniform(x0, x1), rnd.uniform(y0, y1), z), (rnd.random() * 6, 1.57, rnd.random() * 6), s)
def town(y=16, seed=3):
    rnd = random.Random(seed); cols = ['#d9a98a', '#e6c9a0', '#c98d72', '#9fb7b8', '#e2b6a4', '#d8cdb8', '#b7c3a0']
    for i in range(30):
        w, h = rnd.uniform(2.5, 5), rnd.uniform(1.5, 5.5); x = rnd.uniform(-26, 26); yy = y + rnd.uniform(0, 20); m = plain('h', rnd.choice(cols), 0.9, bump=0.2, scale=2); box((w, 3, h), (x, yy, h / 2 - 3.2), m); box((w + 0.2, 3.2, 0.25), (x, yy, h - 3.1), m)
        if rnd.random() < 0.6: put(spin([(0, 1), (0.25, 1), (0.3, 0.9), (0.55, 0.8), (0.55, 0), (0, 0)], plain('tank', '#1d1f22', 0.5)), (x + rnd.uniform(-0.8, 0.8), yy, h - 3))
        for k in range(rnd.randint(1, 3)): box((0.5, 0.1, 0.8), (x - w / 2 + 0.8 + k * 1.2, yy - 1.52, h - 4.4), plain('win', '#4a3a34', 0.4))
def sky(s, top, low, k=1.0):
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*rgb(low), 1); r.color_ramp.elements[1].color = (*rgb(top), 1); r.color_ramp.elements[0].position = 0.0; r.color_ramp.elements[1].position = 0.45; L.new(tc.outputs['Generated'], sp.inputs[0]); L.new(sp.outputs[2], r.inputs[0]); s.view_settings.exposure = 0.15; L.new(r.outputs[0], N['Background'].inputs[0]); N['Background'].inputs[1].default_value = k
def terrace(s, wall=True, evening=True):
    sky(s, '#7fb4d6' if not evening else '#8fb3cf', '#ffc56e' if evening else '#f6ead2', 0.75); box((40, 24, 0.3), (0, 2, -0.15), brick('floor', '#b8603c', '#a24d30', '#d9b795', 0.9))
    if wall: box((40, 0.7, 2.2), (0, 7.5, 1.1), brick('wall', '#efe0c8', '#e6d2b4', '#d8c3a2', 0.8, (math.pi / 2, 0, 0))); box((40, 1.0, 0.22), (0, 7.5, 2.3), plain('cap', '#f3e7d2', 0.9, bump=0.3, scale=6)); town(20)
muslin = lambda: plain('muslin', '#f8f2e6', 0.95, bump=0.25, scale=180)
def dry(s):  # raw mango drying on Nani's terrace
    terrace(s); cloth(11, 7.4, (0.4, 1.6, 0.02), muslin(), 1); fm = food('dry', 0.25, 0.45, spice=0.15, sss=0.15); vs = [mesh('m', *mango_chunk(14, k), fm) for k in range(6)]; rnd = random.Random(4)
    for i in range(17):
        for j in range(11):
            x, y = -4.6 + i * 0.62 + rnd.uniform(-0.13, 0.13), -1.5 + j * 0.6 + rnd.uniform(-0.13, 0.13)
            if rnd.random() < 0.9: put(vs[(i * 7 + j) % 6], (x, y, 0.2), (rnd.choice([0, 1.5, 3.1, 3.1]) + rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.random() * 6.3), 1.05)
    jar('aam', (3.7, 5.2, 0), 0.1); jar('nimbu', (5.9, 5.5, 0), -0.1); jar('bharwa', (1.5, 5.5, 0), 0.05); sun(5.5, (1.02, 0, 0.95), (1, 0.8, 0.55), 0.012); camera(s, (-2.6, -8.6, 3.5), (0.7, 2.2, 0.55), 42, 4, (0, 0, 0.3))
def sundry(s): dry(s); camera(s, (-1.6, -5.6, 4.6), (0.3, 1.2, 0.1), 50, 4, (-0.4, -0.6, 0.2))
def pick(s):
    terrace(s, False); cane = plain('cane', '#a8713a', 0.7, bump=0.7, scale=12); R, H = 1.75, 1.05
    for k in range(14): t = k / 13; r = R * (0.72 + 0.28 * t); a = np.linspace(0, 6.283, 90, endpoint=False); put(spin([(r - 0.05, t * H), (r + 0.045, t * H - 0.01), (r + 0.05, t * H + 0.07), (r - 0.04, t * H + 0.075), (r - 0.05, t * H)], cane))
    for k in range(40): a = k * 0.157; box((0.09, 0.05, H * 1.06), (math.cos(a) * R * 0.88, math.sin(a) * R * 0.88, H / 2), cane, (0, 0, a + 1.57)).rotation_euler = Euler((math.cos(0) * -0.42, 0, a - 1.57))
    put(spin([(R - 0.1, H), (R + 0.09, H), (R + 0.09, H + 0.13), (R - 0.1, H + 0.13), (R - 0.1, H)], cane)); fm = food('wm', 0.12, 0.42, sss=0.04, bump=0.2); heap([lambda k: raw_mango(36, 40, k)], 34, R * 0.98, 1.0, (0, 0, 0.4), fm, 3, 0.46, 0.95); [put(mesh('m', *raw_mango(s=k), fm), p, (1.45, k, k * 2), 0.95) for k, p in enumerate([(2.4, -0.9, 0.36), (-2.3, -1.0, 0.36), (2.0, -1.9, 0.36)])]
    sun(5, (0.85, 0, -0.8), (1, 0.86, 0.66), 0.015); camera(s, (0, -8.2, 5.0), (0, 0, 0.62), 60, 5.6)
def mix(s):
    terrace(s, False); bowl(2.15, 0.95, (0, 0, 0), steel()); heap([lambda k: mango_chunk(14, k)], 190, 1.9, 0.75, (0, 0, 0.22), food('mm', 0.9, 0.3, spice=0.75, warm=(1, 0.72, 0.4)), 6, 0.2, 1.05); rnd = random.Random(1)
    for i, (col, x, y) in enumerate([('#b3200f', 2.55, -1.5), ('#e0a01c', -2.6, -1.35), ('#7d7a35', -2.75, 0.6), ('#241a14', 2.8, 0.5)]):
        bowl(0.55, 0.36, (x, y, 0), brass()); m = plain('sp', col, 0.95, bump=0.9, scale=60); put(spin([(0, 0.46), (0.2, 0.42), (0.42, 0.3), (0.5, 0.25)], m), (x, y, 0))
        if i > 1: sm = mesh('sd', *seed(0.026, 1.8 if i == 2 else 1.2, col), plain('sq', col, 0.6)); [put(sm, (x + math.cos(a) * q, y + math.sin(a) * q, 0.45 - q * 0.36 + 0.02), (rnd.random() * 6, 1.5, rnd.random() * 6)) for a, q in ((rnd.random() * 6.28, 0.45 * math.sqrt(rnd.random())) for _ in range(420))]
    for k in JARS['aam'][1]: scatter(mesh('q', *seed(*SEEDS[k]), plain('qq', SEEDS[k][2])), 30, -3.4, 3.4, -2.8, -1.9, 0.03, 3, 1.3)
    sun(5, (0.8, 0, 0.85), (1, 0.86, 0.66), 0.015); camera(s, (0, -7.4, 6.4), (0, -0.2, 0.2), 45, 6.3)
def rest(s):
    terrace(s); box((14, 1.5, 0.35), (0, 1.0, 0.18), plain('ledge', '#efe3cd', 0.9, bump=0.4, scale=5)); [jar(k, ((i - 1.5) * 2.35, 1.0, 0.355), (i - 1.5) * -0.08) for i, k in enumerate(['mirch', 'aam', 'bharwa', 'nimbu'])]; sun(5.5, (0.98, 0, 0.7), (1, 0.82, 0.58), 0.012); area((-5, -7, 4), (0, 1, 1.5), 4, 260, (1, 0.94, 0.85)); camera(s, (0, -10.5, 2.5), (0, 1, 1.5), 46, 4.5, (0, 0, 1.5))
def group(s, keys, tint, gap=2.3, back=0.75):
    c = rgb(tint); world(s, tuple(c * 0.5 + 0.35), 0.55); w = plain('wall', tuple(c), 0.85, bump=0.12, scale=3.5); prof = [(-9, 0)] + [(3.6 + math.sin(t) * 1.2, 1.2 - math.cos(t) * 1.2) for t in np.linspace(0, 1.57, 12)] + [(4.8, 14)]; n = 30; put(mesh('set', np.array([(x, y, z) for y, z in prof for x in np.linspace(-18, 18, n)]), [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(len(prof) - 1) for j in range(n - 1)], np.ones((len(prof) * n, 3)), w)); m = (len(keys) - 1) / 2
    [jar(k, ((i - m) * gap, 0 if i % 2 == (len(keys) // 2) % 2 or len(keys) == 2 else back, 0), (i - m) * -0.12) for i, k in enumerate(keys)]
    for k in ('saunf', 'kalonji', 'rai'): scatter(mesh('q', *seed(*SEEDS[k]), plain('qq', SEEDS[k][2])), 34, -3.6, 3.6, -2.4, -1.25, 0.03, 9, 1.25)
    sun(4.4, (0.92, 0, -0.75), (1, 0.9, 0.76), 0.02); area((-4, -5, 5), (0, 0, 1.2), 3.5, 320, (1, 0.95, 0.88)); camera(s, (0, -11.5, 3.1), (0, 0, 1.25), 56 if len(keys) > 2 else 62, 7)
def thali(s):  # parathas, dal and achaar on a steel thali
    box((40, 40, 0.3), (0, 0, -0.15), plain('wood', '#7a3f22', 0.55, coat=0.2, bump=0.3, scale=3)); world(s, (0.75, 0.68, 0.6), 0.5); cloth(7.5, 7.5, (0, 0, 0.0), plain('red', '#a3211b', 0.95, bump=0.25, scale=150), 4, 0.05); plate(2.75, (0, 0, 0.06), steel())
    m, N, L = nodes('roti'); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 3.4; t.inputs['Detail'].default_value = 7; r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0.42; e[0].color = (*rgb('#e9c380'), 1); e[1].position = 0.6; e[1].color = (*rgb('#d59a4a'), 1); q = r.color_ramp.elements.new(0.68); q.color = (*rgb('#7a4319'), 1); tc = N.new('ShaderNodeTexCoord'); b = N['Principled BSDF']; b.inputs['Roughness'].default_value = 0.6; b.inputs['Coat Weight'].default_value = 0.25; L.new(tc.outputs['Object'], t.inputs['Vector']); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; bp.inputs['Distance'].default_value = 0.05; L.new(t.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    for k in range(3):
        a, rr = np.meshgrid(np.linspace(0, 2 * np.pi, 90, endpoint=False), np.linspace(0.001, 1, 34)); p = np.c_[np.cos(a.ravel()) * rr.ravel() * 1.36, np.sin(a.ravel()) * rr.ravel() * 1.36, 0 * a.ravel()]; p[:, 2] = noise(p, 1.6, k) * 0.09 + noise(p, 4, k + 9) * 0.03; put(mesh('roti', p, [[i * 90 + j, i * 90 + (j + 1) % 90, (i + 1) * 90 + (j + 1) % 90, (i + 1) * 90 + j] for i in range(33) for j in range(90)], np.ones((len(p), 3)), m), (-0.95 + k * 0.06, -0.3 + k * 0.1, 0.22 + k * 0.1), (0, 0, k * 1.3))
    for x, y, col, bmp in ((1.35, 1.15, '#d9921f', 0.1), (-0.1, 1.72, '#f7f2e8', 0.12)): bowl(0.72, 0.5, (x, y, 0.09), steel()); put(spin([(0, 0.47), (0.4, 0.468), (0.69, 0.46)], plain('dal', col, 0.25, coat=0.5, bump=bmp, scale=9)), (x, y, 0.09))
    heap([lambda k: mango_chunk(14, k)], 13, 0.62, 0.5, (1.55, -0.65, 0.05), food('mm', 0.9, 0.3, spice=0.6, warm=(1, 0.72, 0.4)), 2, 0.19, 1.0); [put(mesh('c', *chilli(1.15, 0.09, 0.3, '#4c8a22', '#6aa030', 50, 20, k), food('g', 0.2, 0.4)), (0.85 + k * 0.28, -1.75 + k * 0.1, 0.2), (1.57, 0, 1.2 + k * 0.2)) for k in range(2)]
    jar('aam', (3.55, 2.0, 0.05), 0.45); jar('mixed', (-3.6, 2.35, 0.05), -0.4); sun(4.6, (0.88, 0, -0.85), (1, 0.86, 0.68), 0.02); area((-5, 3, 6), (0, 0, 0), 4, 280); camera(s, (0, -7.3, 6.3), (0, 0.35, 0.35), 48, 5.6)
ALL = {'sun': (sundry, 900, 1100), 'dry': (dry, 1600, 1000), 'pick': (pick, 900, 1100), 'mix': (mix, 900, 1100), 'rest': (rest, 1600, 1000), 'trio': (lambda s: group(s, ['mixed', 'aam', 'mirch'], '#6B7F3A'), 1200, 900), 'duo': (lambda s: group(s, ['meetha', 'bharwa'], '#C0292B', 2.5), 1200, 900), 'thali': (thali, 1600, 1100)}
quick = '-t' in sys.argv
for k in [x for x in sys.argv[1:] if x != '-t'] or ALL:
    t = time.time(); f, w, h = ALL[k]; s = clear(); f(s); shoot(s, f'out/s_{k}.png', *((w * 2 // 5, h * 2 // 5, 20) if quick else (w, h, 40))); print('DONE', k, round(time.time() - t), flush=True)
