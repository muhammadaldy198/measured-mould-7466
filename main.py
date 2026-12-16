import os

ENTRY = """MOULD: cast once, measure renders by it.
FACE Mara Voss 38: square jaw, flat chin; eyes one eye-width apart, amber fleck left iris; straight brows, notch right; narrow bridge, upturned tip; wide mouth, gap upper-left tooth; freckles left cheek only; copper bob to jaw, left part. Never mirror/slim/de-age.
LIGHT Portra 400 grain; key 10 o'clock 4500K, 2 stops over fill; warm rim 2 o'clock; teal-grey shadows, rust/cream/slate; scene never repaints skin/hair/key.
TEMPLATE MOULD+{POSE=folded arms}{WARDROBE=rust knit}{CAMERA=85mm}{SCENE=studio}; slots touch nothing cast.
1 Studio: notch, fleck, gap, freckles read; shadow right.
2 Laughing, candle bakery, apron, 50mm: same face; candles behind, key 10.
3 Right profile, rainy bus stop, slate coat, 135mm: notch/gap show, left freckles hidden=pass, rim on bob.
QC reject any no: notch right? fleck left? gap? jaw square, bob at jaw? key left/rim right? grain, no plastic/twin/text/fingers?
SWAP recast name/age/marks/hair; keep ratios/light/QC."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
