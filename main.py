import os

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT: name, material, colour, key detail], centred, 70% of frame, on [SURFACE] against [BACKGROUND: seamless colour], lit by [LIGHTING: large softbox left, white bounce right, faint rim light], shot at [ANGLE: eye-level / 45 degrees / top-down], [LENS: 85mm, f/8], [STYLE: clean premium catalogue], true colours, crisp label, sharp throughout, square crop, soft shadow, no hands, props, reflections or distorted text.
EXAMPLE: Matte sage speckled stoneware mug, centred, 70% of frame, on a pale oak plinth against a seamless warm-cream background, large softbox left, white bounce right, faint rim light, eye-level three-quarter, 85mm f/8, minimalist premium catalogue style, true colours, soft shadow, no hands or props."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
print(f"\n[{len(ENTRY)} chars, {len(ENTRY.split())} words]")
