"""A short looping tune for the terrace: plucked strings, a soft drone, hand drum and a few birds"""
import numpy as np, wave
R = 32000; BPM = 84; beat = 60 / BPM; BARS = 16; N = int(BARS * 4 * beat * R); L = np.zeros(N); X = np.zeros(N); rng = np.random.RandomState(4)
def add(b, s, t, g=1.0): i = (int(t * R) + np.arange(len(s))) % N; np.add.at(b, i, s * g)
def pluck(f, d=1.6, bright=0.5):
    n = int(R / f); buf = rng.uniform(-1, 1, n); buf = bright * buf + (1 - bright) * np.convolve(np.r_[buf, buf], np.ones(6) / 6, 'same')[:n]; out = np.empty(int(d * R)); 
    for i in range(0, len(out), n): out[i:i + n] = buf[:len(out[i:i + n])]; buf = 0.4985 * (buf + np.roll(buf, 1))
    return out * np.minimum(1, np.arange(len(out))[::-1] / 2000)
Sa = 146.83; note = lambda k: Sa * 2 ** (k / 12)
S = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21]  # a five-note scale
A = [(0, 4), (.75, 5), (1.5, 6), (2, 5), (3, 4), (3.5, 3), (4, 4), (5, 2), (6, 3), (6.75, 2), (7.5, 1)]; B = [(0, 5), (.5, 6), (1, 7), (2, 6), (2.75, 5), (3.5, 6), (4, 5), (4.75, 4), (5.5, 3), (6, 4), (7, 2)]; C = [(0, 7), (1, 8), (1.5, 7), (2, 6), (3, 7), (4, 5), (5, 6), (5.5, 5), (6, 4), (7, 5)]; D = [(0, 4), (1, 3), (1.5, 2), (2.5, 3), (3, 1), (4, 0), (6, 2), (6.5, 1), (7, 0)]
for p, ph in enumerate([A, D, B, D, C, B, A, D]):
    for t, k in ph:
        s = pluck(note(S[k] + 12), 1.8, 0.55); add(L, s, (p * 8 + t) * beat + rng.uniform(0, .012), 0.27); add(X, s, (p * 8 + t) * beat + 0.19, 0.09)
        if rng.rand() < 0.3: add(L, pluck(note(S[k] + 12), 0.6, 0.4), (p * 8 + t + 0.25) * beat, 0.1)
for b in range(BARS):
    for t, k in ((0, 0), (1, 7), (2, 12), (3, 7)): add(X, pluck(note(k - 12 + (5 if b % 8 in (4, 5) and k != 12 else 0)), 3.4, 0.22), (b * 4 + t) * beat, 0.2)
    for t, lo in ((0, 1), (1.5, 0), (2, 1), (2.5, 0), (3.5, 0)):
        n = int(0.28 * R); q = np.arange(n) / R; s = np.sin(2 * np.pi * np.cumsum((70 if lo else 190) + (55 if lo else 60) * np.exp(-q * 30)) / R) * np.exp(-q * (13 if lo else 24)); s[:400] += rng.uniform(-1, 1, 400) * np.linspace(.3, 0, 400); add(L if lo else X, s, (b * 4 + t) * beat, 0.24 if lo else 0.09)
for _ in range(9):
    t0 = rng.uniform(0, N / R)
    for j in range(rng.randint(2, 6)): n = int(0.09 * R); q = np.arange(n) / n; f = rng.uniform(2900, 4200); add(X, np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(q * np.pi * 2)) / R) * np.sin(q * np.pi) ** 2, t0 + j * 0.14, 0.018)
def room(x): 
    y = x.copy()
    for d, g in ((0.031, .22), (0.047, .18), (0.071, .14), (0.113, .1), (0.163, .07)): y += np.roll(x, int(d * R)) * g
    return y
L, X = room(L), room(X); st = np.c_[L + X * 0.55, L * 0.75 + X]; st = np.tanh(st / np.abs(st).max() * 1.5) * 0.8; w = wave.open('out/t.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((st * 32000).astype('<i2').tobytes()); w.close(); print(N / R)
