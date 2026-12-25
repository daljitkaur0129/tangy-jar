import sys, random, math; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from kit import *
TINT = {'aam': '#F2AE12', 'nimbu': '#8FA05A', 'mirch': '#7C9148', 'mixed': '#CF4A3C', 'lehsun': '#D98A45', 'meetha': '#F0A63C', 'bharwa': '#B5241F', 'amla': '#C9B24A'}
SIDE = {'aam': [(raw_mango, 1.0), (raw_mango, 0.94)], 'nimbu': [(lemon, 1), (lemon_half, 1.05)], 'mirch': [(lambda: chilli(1.5, 0.12, 0.35, '#4c8a22', '#6aa030', 60, 24), 1), (lambda: chilli(1.4, 0.11, -0.3, '#4c8a22', '#6aa030', 60, 24), 1)], 'mixed': [(big_carrot, 1), (lambda: gobhi(9), 2.1)], 'lehsun': [(bulb, 1.05), (lambda: clove(30, 26), 1.1)], 'meetha': [(raw_mango, 0.95), (raw_mango, 0.9)], 'bharwa': [(lambda: chilli(1.35, 0.155, 0.3, '#b3120c', '#8c0d08', 60, 30), 1), (lambda: chilli(1.25, 0.145, -0.3, '#b3120c', '#8c0d08', 60, 30), 1)], 'amla': [(lambda: amla(50, 72, 0, 0.32), 1), (lambda: amla(50, 72, 1, 0.3), 1)]}
def one(key, path, w=900, h=900, samples=80):
    s = clear(); c = rgb(TINT[key]); world(s, tuple(c * 0.5 + 0.35), 0.55); wall = plain('wall', tuple(c), 0.85, bump=0.12, scale=3.5)
    n = 40; prof = [(-9, 0)] + [(3.2 + math.sin(t) * 1.2, 1.2 - math.cos(t) * 1.2) for t in np.linspace(0, math.pi / 2, 12)] + [(4.4, 12)]; v = [(x, y, z) for (y, z) in prof for x in np.linspace(-14, 14, n)]; f = [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(len(prof) - 1) for j in range(n - 1)]; put(mesh('set', np.array(v), f, np.ones((len(v), 3)), wall))
    jar(key, turn=0.12); (A, sa), (B, sb) = SIDE[key]; fm = food('whole', gloss=0.12, rough=0.42, sss=0.04, bump=0.22)
    lie = {'mirch': [(-1.0, -1.45, 0.13), (1.25, -1.2, 0.13)], 'bharwa': [(-1.0, -1.45, 0.155), (1.35, -1.15, 0.155)]}.get(key)
    if lie: put(mesh('a', *A(), fm), lie[0], (math.pi / 2, 0.1, 1.25)); put(mesh('b', *B(), fm), lie[1], (math.pi / 2, 0.1, 0.45))
    elif key == 'mixed': put(mesh('a', *A(), fm), (-1.15, -1.25, 0.17), (math.pi / 2, 0, 1.15)); put(mesh('b', *B(), food('gb', 0.05, 0.7, sss=0.15)), (1.65, -0.55, 0.42), (0.35, 0.2, 0), sb)
    elif key == 'nimbu': put(mesh('a', *A(), fm), (1.55, -0.35, 0.35), (1.2, 0.5, 0.4), sa); put(mesh('b', *B(), fm), (-1.35, -1.1, 0.36), (1.2, 0.0, -0.45), sb)
    elif key == 'lehsun': put(mesh('a', *A(), food('gb', 0.1, 0.55, sss=0.2)), (1.55, -0.45, 0.33), (0.12, 0.1, 0), sa); [put(mesh('b', *B(), food('gc', 0.2, 0.45)), (x, y, 0.17), (1.45, r, r * 3), sb) for x, y, r in ((-1.3, -1.0, 0.3), (-0.95, -1.45, 1.7))]
    elif key == 'amla': [put(mesh('a', *A(), fm), p, (0.4, 0.3, i), sa) for i, p in enumerate([(1.5, -0.5, 0.3), (1.1, -1.25, 0.3), (-1.45, -0.8, 0.3)])]
    else: put(mesh('a', *A(), fm), (1.62, -0.3, 0.42), (1.35, 0.3, 0.7), sa); put(mesh('b', *B(), fm), (-1.4, -1.0, 0.38), (1.5, -0.4, -0.6), sb * 0.8)
    rnd = random.Random(5)
    for k in JARS[key][1]:
        sm = mesh('l' + k, *seed(*SEEDS[k]), plain('p' + k, SEEDS[k][2], 0.55))
        for _ in range(26): a = rnd.uniform(3.4, 6.1); q = rnd.uniform(1.2, 2.3); put(sm, (math.cos(a) * q, math.sin(a) * q * 0.9, 0.03), (rnd.random() * 6, 1.57, rnd.random() * 6), 1.25)
    sun(4.4, (0.92, 0.0, -0.75), (1, 0.9, 0.76), 0.02); area((-4, -5, 5), (0, 0, 1.2), 3.5, 260, (1, 0.95, 0.88)); area((4.5, -2, 3.2), (0, 0, 1.2), 1.6, 70); camera(s, (0, -9.2, 2.9), (0.02, 0, 1.18), 80, 5.6, (0, -1, 1.2)); shoot(s, path, w, h, samples)
if __name__ == '__main__':
    import time
    a = sys.argv[1:]; [(lambda t: (one(k, f'out/p_{k}.png', *([900, 900, 80] if '-t' not in a else [450, 450, 32])), print('DONE', k, round(time.time() - t), flush=True)))(time.time()) for k in (JARS if not [x for x in a if x != '-t'] else [x for x in a if x != '-t'])]
