import json, math, os, random
from PIL import Image, ImageDraw

OUT_IMG = "output/images"
OUT_META = "output/metadata"
os.makedirs(OUT_IMG, exist_ok=True)
os.makedirs(OUT_META, exist_ok=True)

COUNT = 1111
SIZE = 512

BACKGROUNDS = {
    "Obsidian Void": "#0A0E14",
    "Crimson Forge": "#1C0B10",
    "Cyber Slate": "#101824",
    "Emerald Grid": "#081A17",
    "Violet Core": "#140B24",
}

PALETTES = {
    "Cyan Pulse": {"mask": "#2B3440", "trim": "#5A6778", "neon": "#00F5FF", "accent": "#8A5CFF"},
    "Oni Crimson": {"mask": "#261E24", "trim": "#4E3D47", "neon": "#FF2A55", "accent": "#FFB703"},
    "Jade Ronin": {"mask": "#1B2A26", "trim": "#3B5950", "neon": "#2EF2B7", "accent": "#E0FBFC"},
    "Gold Shogun": {"mask": "#242018", "trim": "#594D36", "neon": "#FFD166", "accent": "#FF6B4A"},
}

HORNS = ["Curved Oni", "Twin Blades", "Antennae", "Broken Crown", "None"]
VISORS = ["Slit Visor", "Twin Optics", "Scanline Bar", "Halo Eyes"]
JAWS = ["Fangs Grill", "Respirator", "Vented Guard", "Tech Core"]
CRESTS = ["Diamond Sigil", "Blade Crest", "Orbit Node", "None"]
FRAMES = ["Clean", "Tech Brackets", "Double Rim"]


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def mirror_poly(draw, pts, cx, fill, outline=None, width=1):
    left = [(cx - (x - cx), y) for x, y in pts]
    draw.polygon(pts, fill=fill, outline=outline, width=width)
    draw.polygon(left, fill=fill, outline=outline, width=width)


def mirror_line(draw, x1, y1, x2, y2, cx, fill, width=2):
    draw.line([(x1, y1), (x2, y2)], fill=fill, width=width)
    draw.line([(cx - (x1 - cx), y1), (cx - (x2 - cx), y2)], fill=fill, width=width)


seen = set()

for i in range(1, COUNT + 1):
    while True:
        bg_name = random.choice(list(BACKGROUNDS.keys()))
        pal_name = random.choice(list(PALETTES.keys()))
        horn = random.choice(HORNS)
        visor = random.choice(VISORS)
        jaw = random.choice(JAWS)
        crest = random.choice(CRESTS)
        frame = random.choice(FRAMES)
        combo = (bg_name, pal_name, horn, visor, jaw, crest, frame)
        if combo not in seen:
            seen.add(combo)
            break

    bg = hex_to_rgb(BACKGROUNDS[bg_name])
    pal = PALETTES[pal_name]
    mask_c = hex_to_rgb(pal["mask"])
    trim_c = hex_to_rgb(pal["trim"])
    neon_c = hex_to_rgb(pal["neon"])
    acc_c = hex_to_rgb(pal["accent"])

    img = Image.new("RGB", (SIZE, SIZE), bg)
    draw = ImageDraw.Draw(img)
    cx, cy = SIZE // 2, SIZE // 2 + 12

    # Subtle background circuit rings
    for r in (135, 185):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=trim_c, width=1)

    # Frame
    if frame == "Double Rim":
        draw.rectangle([18, 18, SIZE - 18, SIZE - 18], outline=trim_c, width=2)
        draw.rectangle([28, 28, SIZE - 28, SIZE - 28], outline=neon_c, width=1)
    elif frame == "Tech Brackets":
        b = 46
        for sx, sy in [(22, 22), (SIZE - 22, 22), (22, SIZE - 22), (SIZE - 22, SIZE - 22)]:
            dx = 1 if sx < cx else -1
            dy = 1 if sy < cy else -1
            draw.line([(sx, sy), (sx + dx * b, sy)], fill=neon_c, width=3)
            draw.line([(sx, sy), (sx, sy + dy * b)], fill=neon_c, width=3)

    # Collar / Armor base
    mirror_poly(
        draw,
        [(cx, cy + 85), (cx + 125, cy + 115), (cx + 150, cy + 195), (cx + 45, cy + 205), (cx, cy + 165)],
        cx,
        fill=mask_c,
        outline=trim_c,
        width=2,
    )
    mirror_line(draw, cx + 30, cy + 110, cx + 120, cy + 175, cx, neon_c, width=2)

    # Horns
    if horn == "Curved Oni":
        mirror_poly(
            draw,
            [(cx + 38, cy - 92), (cx + 95, cy - 195), (cx + 122, cy - 175), (cx + 76, cy - 78)],
            cx,
            fill=trim_c,
            outline=neon_c,
            width=2,
        )
    elif horn == "Twin Blades":
        mirror_poly(
            draw,
            [(cx + 45, cy - 85), (cx + 138, cy - 180), (cx + 92, cy - 72)],
            cx,
            fill=mask_c,
            outline=acc_c,
            width=2,
        )
    elif horn == "Antennae":
        mirror_line(draw, cx + 48, cy - 88, cx + 108, cy - 195, cx, neon_c, width=4)
        draw.ellipse([cx + 102, cy - 203, cx + 114, cy - 191], fill=acc_c)
        draw.ellipse([cx - 114, cy - 203, cx - 102, cy - 191], fill=acc_c)
    elif horn == "Broken Crown":
        mirror_poly(
            draw,
            [(cx + 35, cy - 92), (cx + 68, cy - 150), (cx + 88, cy - 122), (cx + 75, cy - 78)],
            cx,
            fill=trim_c,
            outline=acc_c,
            width=2,
        )

    # Side cheek guards (Kabuto style)
    mirror_poly(
        draw,
        [(cx + 85, cy - 45), (cx + 158, cy - 10), (cx + 142, cy + 95), (cx + 88, cy + 75)],
        cx,
        fill=mask_c,
        outline=trim_c,
        width=2,
    )
    mirror_line(draw, cx + 98, cy + 15, cx + 142, cy + 35, cx, neon_c, width=2)
    mirror_line(draw, cx + 95, cy + 48, cx + 136, cy + 68, cx, acc_c, width=2)

    # Main Helmet / Mask shell
    mirror_poly(
        draw,
        [
            (cx, cy - 122),
            (cx + 96, cy - 82),
            (cx + 108, cy + 10),
            (cx + 78, cy + 98),
            (cx + 36, cy + 136),
            (cx, cy + 146),
        ],
        cx,
        fill=mask_c,
        outline=trim_c,
        width=3,
    )

    # Circuit lines on cheeks
    mirror_line(draw, cx + 52, cy - 55, cx + 88, cy - 35, cx, neon_c, width=2)
    mirror_line(draw, cx + 88, cy - 35, cx + 96, cy + 5, cx, acc_c, width=2)

    # Forehead Crest
    if crest == "Diamond Sigil":
        draw.polygon(
            [(cx, cy - 108), (cx + 22, cy - 76), (cx, cy - 44), (cx - 22, cy - 76)],
            fill=bg,
            outline=neon_c,
            width=3,
        )
    elif crest == "Blade Crest":
        mirror_poly(draw, [(cx, cy - 115), (cx + 26, cy - 55), (cx + 6, cy - 48)], cx, fill=neon_c)
    elif crest == "Orbit Node":
        draw.ellipse([cx - 22, cy - 96, cx + 22, cy - 52], fill=bg, outline=acc_c, width=3)
        draw.ellipse([cx - 8, cy - 82, cx + 8, cy - 66], fill=neon_c)

    # Visor / Eyes
    if visor == "Slit Visor":
        mirror_poly(
            draw,
            [(cx + 12, cy - 26), (cx + 82, cy - 36), (cx + 74, cy - 4), (cx + 18, cy - 8)],
            cx,
            fill=neon_c,
        )
    elif visor == "Twin Optics":
        for sx in (cx - 48, cx + 48):
            draw.polygon([(sx - 26, cy - 16), (sx, cy - 32), (sx + 26, cy - 16), (sx, cy + 2)], fill=neon_c)
            draw.ellipse([sx - 7, cy - 21, sx + 7, cy - 7], fill=bg)
    elif visor == "Scanline Bar":
        draw.rounded_rectangle([cx - 86, cy - 30, cx + 86, cy - 4], radius=6, fill=bg, outline=neon_c, width=2)
        draw.line([(cx - 76, cy - 17), (cx + 76, cy - 17)], fill=acc_c, width=4)
    else:  # Halo Eyes
        mirror_poly(draw, [(cx + 14, cy - 22), (cx + 78, cy - 28), (cx + 68, cy - 6)], cx, fill=acc_c)

    # Jaw / Mouth guard
    if jaw == "Fangs Grill":
        mirror_poly(draw, [(cx + 8, cy + 32), (cx + 58, cy + 44), (cx + 42, cy + 92), (cx + 8, cy + 114)], cx, fill=bg, outline=trim_c, width=2)
        for fy in (cy + 46, cy + 68, cy + 90):
            mirror_line(draw, cx + 10, fy, cx + 44, fy + 6, cx, neon_c, width=3)
    elif jaw == "Respirator":
        draw.rounded_rectangle([cx - 56, cy + 36, cx + 56, cy + 102], radius=14, fill=bg, outline=neon_c, width=2)
        for gx in range(-36, 37, 18):
            draw.line([(cx + gx, cy + 46), (cx + gx, cy + 92)], fill=acc_c, width=4)
    elif jaw == "Vented Guard":
        for vy in (cy + 36, cy + 56, cy + 76, cy + 96):
            mirror_line(draw, cx + 8, vy, cx + 52, vy - 8, cx, trim_c, width=5)
    else:  # Tech Core
        draw.polygon([(cx, cy + 28), (cx + 46, cy + 68), (cx, cy + 116), (cx - 46, cy + 68)], fill=bg, outline=acc_c, width=3)
        draw.ellipse([cx - 14, cy + 56, cx + 14, cy + 84], fill=neon_c)

    img_p = img.quantize(colors=64, method=Image.Quantize.FASTOCTREE)
    img_p.save(f"{OUT_IMG}/{i}.png", optimize=True)

    meta = {
        "name": f"Cyber Oni #{i}",
        "description": "1,111 Procedural Cyber Oni Mask NFTs",
        "image": f"ipfs://YOUR_CID_HERE/{i}.png",
        "edition": i,
        "attributes": [
            {"trait_type": "Background", "value": bg_name},
            {"trait_type": "Palette", "value": pal_name},
            {"trait_type": "Horns", "value": horn},
            {"trait_type": "Visor", "value": visor},
            {"trait_type": "Jaw", "value": jaw},
            {"trait_type": "Crest", "value": crest},
            {"trait_type": "Frame", "value": frame},
        ],
    }
    with open(f"{OUT_META}/{i}.json", "w") as f:
        json.dump(meta, f)

print(f"Generated {COUNT} unique Cyber Oni masks.")
