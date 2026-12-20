"""Rebuild the self-hosted fonts in public/fonts/ (Studio Syntropy design system 2.0: Inter and Noto Sans TC; Dancing Script
for the signature on the certificate). Run it when new questions bring Chinese characters or letters the fonts don't have yet:
    python3 tools/fonts/make_fonts.py <NotoSansTC[wght].ttf> <folder with Inter's latin-ext files> <DancingScript[wght].ttf>
- NotoSansTC[wght].ttf and DancingScript[wght].ttf: github.com/google/fonts (ofl/notosanstc, ofl/dancingscript).
- Inter's latin-ext files: the fonts/ folder of the Farm Planner repository.
Dancing Script is only converted to WOFF2, never subset (its licence reserves the name for unmodified fonts).
Needs fonttools and brotli. Characters missing from a subset fall back to the phone's own font."""
import pathlib, subprocess, sys, tempfile
from fontTools.ttLib import TTFont

root = pathlib.Path(__file__).resolve().parents[2]
out = root / 'public/fonts'
srcs = [root / 'index.html', root / 'App.tsx', root / 'constants.ts'] + sorted((root / 'components').glob('*.tsx'))
used = {c for f in srcs for c in f.read_text(encoding='utf8')}
PINYIN = 'āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜüĀÁǍÀĒÉĚÈĪÍǏÌŌÓǑÒŪÚǓÙǕǗǙǛÜ'


def subset(src, chars, dest, unicodes=''):
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf8') as t:
        t.write(''.join(sorted(chars)))
    args = ['pyftsubset', str(src), f'--text-file={t.name}', '--flavor=woff2', '--layout-features=*', f'--output-file={dest}']
    if unicodes:
        args.append(f'--unicodes={unicodes}')
    subprocess.run(args, check=True)
    pathlib.Path(t.name).unlink()


cjk = {c for c in used if ord(c) > 0x2E7F}
subset(sys.argv[1], cjk, out / 'noto-sans-tc-subset.woff2', 'U+3000-303F,U+FF00-FFEF,U+2010-2027,U+00B7')
ext = {c for c in used if 0xFF < ord(c) < 0x2E80} | set(PINYIN) | {chr(c) for c in range(0x0100, 0x0180)}
for style in ('normal', 'italic'):
    subset(pathlib.Path(sys.argv[2]) / f'inter-latin-ext-opsz-{style}.woff2', ext, out / f'inter-latin-ext-{style}-subset.woff2')
f = TTFont(sys.argv[3]); f.flavor = 'woff2'; f.save(out / 'dancing-script.woff2')
print(len(cjk), 'Chinese characters')
