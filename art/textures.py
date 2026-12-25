"""Seamless brick for the terrace floor and lime-washed brick for the wall: colour and surface maps"""
import numpy as np
from PIL import Image
N = 1024; rng = np.random.RandomState(5)
def soft(beta, seed):  # seamless cloudy noise
    r = np.random.RandomState(seed); f = np.fft.fftfreq(N); k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1; s = np.fft.ifft2(np.fft.fft2(r.normal(size=(N, N))) / k ** beta).real; s -= s.mean(); return s / np.abs(s).max()
c = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def bricks(rows, cols, tones, gap, wash, name, depth):
    y, x = np.mgrid[0:N, 0:N].astype(float); wob = soft(1.6, 3) * 9; x2, y2 = x + wob, y + np.roll(wob, 300, 1); h, w = N / rows, N / cols; j = np.floor(y2 / h) % rows; xs = x2 + (j % 2) * w / 2; i = np.floor(xs / w) % cols; dx = np.minimum(xs % w, w - xs % w); dy = np.minimum(y2 % h, h - y2 % h); d = np.minimum(dx, dy) + soft(1.1, 8) * 10
    m = np.clip((d - 4.5) / 6, 0, 1)[..., None]; ids = (i * 31 + j * 17).astype(int) % 97; tone = rng.randint(0, len(tones), 97)[ids]; col = np.array([c(t) for t in tones])[tone]; col = col * (1 + rng.uniform(-.12, .12, 97)[ids][..., None]); cloud, grit = soft(1.5, 11), soft(.35, 12); col = col * (1 + cloud[..., None] * .35 + grit[..., None] * .3)
    dust = np.clip(soft(1.7, 20) * 1.7 + .05, 0, .55)[..., None]; col = col * (1 - dust * .5) + c(gap) * dust * .5; g = c(gap) * (.86 + grit[..., None] * .3 + cloud[..., None] * .2); out = g * (1 - m) + col * m
    if wash: p = np.clip(soft(1.35, 31) * 3 + .55, 0, 1)[..., None]; out = out * (1 - p * .72) + c('#f1e4cb') * (1 + grit[..., None] * .12) * p * .72
    Image.fromarray(np.clip(out, 0, 255).astype('uint8')).save(f'../public/{name}.webp', quality=80, method=6)
    H = m[..., 0] * 1.0 + cloud * .35 + grit * .32 + rng.uniform(-.14, .14, 97)[ids] * m[..., 0]; gx = (np.roll(H, -1, 1) - np.roll(H, 1, 1)) * depth; gy = (np.roll(H, -1, 0) - np.roll(H, 1, 0)) * depth; n = np.dstack([-gx, gy, np.ones_like(H)]); n /= np.linalg.norm(n, axis=2)[..., None]; Image.fromarray(((n * .5 + .5) * 255).astype('uint8')).resize((768, 768), Image.LANCZOS).save(f'../public/{name}_n.webp', quality=78, method=6)
bricks(10, 5, ['#a9522f', '#b8603a', '#9c4728', '#c06d45', '#ad5733'], '#c9a27c', False, 'floor', 2.6)
bricks(8, 4, ['#b06a48', '#a55f3e', '#bd7a56'], '#d8c3a0', True, 'wall', 2.8)
