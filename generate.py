import json, os, random
from PIL import Image, ImageDraw

OUT_IMG = "output/images"
OUT_META = "output/metadata"
os.makedirs(OUT_IMG, exist_ok=True)
os.makedirs(OUT_META, exist_ok=True)

COUNT = 1000
SIZE = 512

for i in range(1, COUNT + 1):
    bg = tuple(random.randint(15, 240) for _ in range(3))
    img = Image.new("RGB", (SIZE, SIZE), bg)
    draw = ImageDraw.Draw(img)

    shapes = random.randint(4, 9)
    for _ in range(shapes):
        color = tuple(random.randint(0, 255) for _ in range(3))
        x1, y1 = random.randint(0, SIZE), random.randint(0, SIZE)
        x2, y2 = random.randint(0, SIZE), random.randint(0, SIZE)
        box = [min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)]
        if random.choice([True, False]):
            draw.ellipse(box, fill=color)
        else:
            draw.rectangle(box, fill=color)

    img_p = img.quantize(colors=64, method=Image.Quantize.FASTOCTREE)
    img_p.save(f"{OUT_IMG}/{i}.png", optimize=True)

    meta = {
        "name": f"Auto NFT #{i}",
        "edition": i,
        "attributes": [{"trait_type": "Shapes", "value": shapes}],
    }
    with open(f"{OUT_META}/{i}.json", "w") as f:
        json.dump(meta, f)
