"""Original paper grain for the exam certificate (Studio Syntropy, exam 2.6.1).

Draws a seamless tile from scratch: short paper fibres, mostly horizontal, a fine speckle and a soft mottle,
then sets its tone and strength so that, laid over the certificate paper, it looks like the light grey paper
grain the certificate had up to exam 2.6. No outside image is used; the result is Studio Syntropy's own.

    python3 tools/textures/make_paper_grain.py public/textures/paper-grain.png
"""
import sys
import numpy as np
from PIL import Image

N = 256           # tile size in px (seamless in both directions)
SEED = 2026122    # fixed, so the same file comes out every time
ALPHA_MEAN = 0.384  # tone of the grain over the paper
ALPHA_SD = 0.088    # strength of the grain
GREY_BASE, GREY_RISE = 189.5, 24.0  # the grain's grey, a little lighter where it is denser
FIBRE_LENGTH = (1.5, 4.0)  # px


def periodic_blur(f, sx, sy):
    """Gaussian blur with wrap-around (keeps the tile seamless)."""
    fy = np.fft.fftfreq(f.shape[0])[:, None]
    fx = np.fft.fftfreq(f.shape[1])[None, :]
    g = np.exp(-2 * (np.pi ** 2) * ((fx * sx) ** 2 + (fy * sy) ** 2))
    return np.real(np.fft.ifft2(np.fft.fft2(f) * g))


def fibres(rng, count):
    """Short fibres, mostly horizontal, drawn with wrap-around and soft edges."""
    canvas = np.zeros((N, N))
    for _ in range(count):
        x0, y0 = rng.uniform(0, N, 2)
        angle = rng.normal(0, np.radians(14))
        length = rng.uniform(*FIBRE_LENGTH)
        weight = rng.normal(0, 1)
        steps = int(length * 2) + 1
        for t in np.linspace(-length / 2, length / 2, steps):
            x = x0 + t * np.cos(angle)
            y = y0 + t * np.sin(angle)
            xi, yi = int(np.floor(x)), int(np.floor(y))
            dx, dy = x - xi, y - yi
            for ox, oy, w in ((0, 0, (1 - dx) * (1 - dy)), (1, 0, dx * (1 - dy)), (0, 1, (1 - dx) * dy), (1, 1, dx * dy)):
                canvas[(yi + oy) % N, (xi + ox) % N] += weight * w / steps
    return canvas


def norm(f):
    return (f - f.mean()) / f.std()


def main(out):
    rng = np.random.default_rng(SEED)
    speckle = norm(periodic_blur(rng.normal(size=(N, N)), 0.45, 0.3))
    fibre = norm(fibres(np.random.default_rng(SEED + 1), int(N * N * 0.55)))
    mottle = norm(periodic_blur(rng.normal(size=(N, N)), 11, 11))
    field = 0.9 * speckle + 0.8 * fibre
    field = field - 0.6 * periodic_blur(field, 1.2, 1.2)  # a crisp grain: most of the soft part taken out
    field = norm(norm(field) + 0.15 * mottle)                # with a faint mottle, as in real paper
    alpha = np.clip(ALPHA_MEAN + ALPHA_SD * field, 0.08, 0.80)
    grey = np.clip(GREY_BASE + GREY_RISE * alpha, 165, 210)
    rgba = np.dstack([grey, grey, grey, alpha * 255]).round().astype(np.uint8)
    img = Image.fromarray(rgba, 'RGBA').quantize(colors=64, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    img.save(out, optimize=True)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'paper-grain.png')
