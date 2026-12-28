import json, math, os, random
from PIL import Image, ImageDraw

OUT_IMG = "output/images"
OUT_META = "output/metadata"
os.makedirs(OUT_IMG, exist_ok=True)
os.makedirs(OUT_META, exist_ok=True)

COUNT = 1000
SIZE = 512

PALETTES = {
    "Cyber Neon": ["#0b0f19", "#00f5d4", "#ff2a85", "#fee440", "#7209b7"],
    "Sunset Retro": ["#1d1a31", "#f39f5a", "#e85d75", "#9d44b5", "#fff1d0"],
    "Mint Minimal": ["#f4f7f5", "#1b4332", "#40916c", "#95d5b2", "#d8f3dc"],
    "Gold Noir": ["#121212", "#d4af37", "#f5e6ab", "#3a3a3a", "#ffffff"],
}

STYLES = ["Symmetry Badge", "Tile Mosaic", "Orbit Rings"]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


for i in range(1, COUNT + 1):
    pal_name = random.choice(list(PALETTES.keys()))
    colors = [hex_to_rgb(c) for c in PALETTES[pal_name]]
    bg, c1, c2, c3, accent = colors[0], colors[1], colors[2], colors[3], colors[4]

    style = random.choice(STYLES)
    img = Image.new("RGB", (SIZE, SIZE), bg)
    draw = ImageDraw.Draw(img)

    # Outer frame
    pad = 24
    draw.rectangle([pad, pad, SIZE - pad, SIZE - pad], outline=accent, width=4)

    cx, cy = SIZE // 2, SIZE // 2

    if style == "Symmetry Badge":
        layers = random.randint(4, 7)
        for k in range(layers, 0, -1):
            r = int((SIZE * 0.36) * (k / layers))
            fill = random.choice([c1, c2, c3])
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=bg, width=3)
        # Symmetrical bars
        bars = random.randint(3, 6)
        for b in range(bars):
            y = cy - 110 + b * 36
            w = random.randint(70, 170)
            draw.rounded_rectangle([cx - w, y, cx + w, y + 18], radius=9, fill=accent)

    elif style == "Tile Mosaic":
        grid = random.choice([4, 6, 8])
        inner = SIZE - pad * 2 - 24
        cell = inner // grid
        start = pad + 12
        for gx in range(grid):
            for gy in range(grid):
                if random.random() < 0.22:
                    continue
                x0 = start + gx * cell
                y0 = start + gy * cell
                x1, y1 = x0 + cell - 4, y0 + cell - 4
                fill = random.choice([c1, c2, c3, accent])
                kind = random.choice(["rect", "circle", "diag"])
                if kind == "rect":
                    draw.rectangle([x0, y0, x1, y1], fill=fill)
                elif kind == "circle":
                    draw.ellipse([x0, y0, x1, y1], fill=fill)
                else:
                    draw.polygon([(x0, y1), (x1, y1), (x1, y0)], fill=fill)

    else:  # Orbit Rings
        rings = random.randint(4, 7)
        for r_idx in range(1, rings + 1):
            radius = r_idx * 28
            draw.ellipse(
                [cx - radius, cy - radius, cx + radius, cy + radius],
                outline=random.choice([c1, c2, c3, accent]),
                width=4,
            )
            dots = r_idx * 3
            for d in range(dots):
                ang = (2 * math.pi * d) / dots + (r_idx * 0.3)
                dx = cx + int(radius * math.cos(ang))
                dy = cy + int(radius * math.sin(ang))
                draw.ellipse([dx - 5, dy - 5, dx + 5, dy + 5], fill=accent)

    img_p = img.quantize(colors=64, method=Image.Quantize.FASTOCTREE)
    img_p.save(f"{OUT_IMG}/{i}.png", optimize=True)

    meta = {
        "name": f"GridCraft #{i}",
        "edition": i,
        "attributes": [
            {"trait_type": "Palette", "value": pal_name},
            {"trait_type": "Style", "value": style},
        ],
    }
    with open(f"{OUT_META}/{i}.json", "w") as f:
        json.dump(meta, f)
