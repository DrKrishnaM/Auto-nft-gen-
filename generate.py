import json, math, os, random
from PIL import Image, ImageDraw

OUT_IMG = "output/images"
OUT_META = "output/metadata"
os.makedirs(OUT_IMG, exist_ok=True)
os.makedirs(OUT_META, exist_ok=True)

COUNT = 1111
SIZE = 512

# 1. Colors & Trait Lists
BACKGROUNDS = {
    "Sunset Orange": "#FF6B4A",
    "Cyber Mint": "#2EF2B7",
    "Neon Purple": "#8A2BE2",
    "Classic Blue": "#1E6091",
    "Deep Burgundy": "#4A0E17",
    "Golden Amber": "#FFB703",
    "Dark Night": "#111424",
}

FUR_COLORS = {
    "Classic Tan": {"base": "#E59848", "light": "#FFF3E0", "shadow": "#C07828", "ear": "#F1948A"},
    "Dark Sesame": {"base": "#3E3D3A", "light": "#EFEBE9", "shadow": "#252422", "ear": "#E08585"},
    "Cream White": {"base": "#FBF7F0", "light": "#FFFFFF", "shadow": "#DFD8CD", "ear": "#F5C6CB"},
    "Cyber Blue-Gray": {"base": "#5B7594", "light": "#D8E2EC", "shadow": "#3D5068", "ear": "#F08080"},
    "Golden-Gold": {"base": "#D4AF37", "light": "#FFF4CE", "shadow": "#9A7B1C", "ear": "#E6B0AA"},
}

HEADWEAR = ["Red Cap", "Gold Crown", "DJ Headphones", "Detective Hat", "Street Beanie", "Cowboy Hat", "None"]
CLOTHES = ["Cyberpunk Hoodie", "Royal Blazer", "Retro Windbreaker", "Streetwear Hoodie", "Denim Jacket", "Classic Tuxedo", "Cyber Vest", "None"]
EYES = ["Cyber Laser Visor", "Gold Monocle", "Retro Sunglasses", "Dark Sunglasses", "Manga Eyes", "Classic Doge Eyes"]
MOUTHS = ["Cool Smirk", "Playful Tongue Out", "Bubblegum", "Happy Smile", "Gold Chain Bite", "Neutral"]

# Unique combination tracker to avoid duplicates
seen_combinations = set()

for i in range(1, COUNT + 1):
    # Ensure strict uniqueness
    while True:
        bg_name = random.choice(list(BACKGROUNDS.keys()))
        fur_name = random.choice(list(FUR_COLORS.keys()))
        head_name = random.choice(HEADWEAR)
        clothes_name = random.choice(CLOTHES)
        eyes_name = random.choice(EYES)
        mouth_name = random.choice(MOUTHS)
        combo = (bg_name, fur_name, head_name, clothes_name, eyes_name, mouth_name)
        if combo not in seen_combinations:
            seen_combinations.add(combo)
            break

    bg_color = BACKGROUNDS[bg_name]
    fur = FUR_COLORS[fur_name]

    # Create canvas
    img = Image.new("RGB", (SIZE, SIZE), bg_color)
    draw = ImageDraw.Draw(img)

    cx, cy = SIZE // 2, SIZE // 2 + 10

    # Draw Doge Body & Neck
    draw.ellipse([cx - 100, cy + 30, cx + 100, cy + 220], fill=fur["base"])
    draw.ellipse([cx - 60, cy + 40, cx + 60, cy + 220], fill=fur["light"])

    # Draw Ears
    # Left Ear
    draw.polygon([(cx - 95, cy - 85), (cx - 115, cy - 10), (cx - 50, cy - 50)], fill=fur["base"])
    draw.polygon([(cx - 85, cy - 75), (cx - 100, cy - 20), (cx - 60, cy - 50)], fill=fur["ear"])
    # Right Ear
    draw.polygon([(cx + 95, cy - 85), (cx + 115, cy - 10), (cx + 50, cy - 50)], fill=fur["base"])
    draw.polygon([(cx + 85, cy - 75), (cx + 100, cy - 20), (cx + 60, cy - 50)], fill=fur["ear"])

    # Draw Head Base (Doge Cheek & Face shape)
    draw.ellipse([cx - 105, cy - 65, cx + 105, cy + 90], fill=fur["base"])
    draw.ellipse([cx - 85, cy - 20, cx + 85, cy + 85], fill=fur["light"]) # Muzzle/Cheek white patch

    # Draw Clothes Layer
    if clothes_name != "None":
        if clothes_name == "Cyberpunk Hoodie":
            draw.ellipse([cx - 120, cy + 70, cx + 120, cy + 230], fill="#1E1E2E")
            draw.ellipse([cx - 105, cy + 80, cx + 105, cy + 230], fill="#00F0FF")
            draw.rectangle([cx - 65, cy + 110, cx + 65, cy + 230], fill="#1E1E2E")
            draw.polygon([(cx - 80, cy + 95), (cx - 20, cy + 140), (cx - 50, cy + 230), (cx - 110, cy + 230)], fill="#FF007F")
            draw.polygon([(cx + 80, cy + 95), (cx + 20, cy + 140), (cx + 50, cy + 230), (cx + 110, cy + 230)], fill="#FF007F")
        elif clothes_name == "Royal Blazer":
            draw.ellipse([cx - 115, cy + 70, cx + 115, cy + 230], fill="#141E30")
            draw.polygon([(cx - 90, cy + 85), (cx - 30, cy + 150), (cx - 50, cy + 230), (cx - 115, cy + 230)], fill="#FFD700")
            draw.polygon([(cx + 90, cy + 85), (cx + 30, cy + 150), (cx + 50, cy + 230), (cx + 115, cy + 230)], fill="#FFD700")
            draw.polygon([(cx - 30, cy + 100), (cx, cy + 145), (cx + 30, cy + 100)], fill="#FFF3CD") # Shirt
            draw.polygon([(cx - 15, cy + 105), (cx, cy + 125), (cx + 15, cy + 105)], fill="#8B0000") # Tie/Bow
        elif clothes_name == "Retro Windbreaker":
            draw.ellipse([cx - 115, cy + 70, cx + 115, cy + 230], fill="#FF5E62")
            draw.polygon([(cx - 100, cy + 85), (cx - 10, cy + 160), (cx - 105, cy + 230)], fill="#FF9966")
            draw.polygon([(cx + 100, cy + 85), (cx + 10, cy + 160), (cx + 105, cy + 230)], fill="#00F2FE")
            draw.rectangle([cx - 10, cy + 100, cx + 10, cy + 230], fill="#F39C12")
        elif clothes_name == "Streetwear Hoodie":
            draw.ellipse([cx - 118, cy + 70, cx + 118, cy + 230], fill="#1A1A1A")
            draw.rounded_rectangle([cx - 70, cy + 85, cx + 70, cy + 130], radius=15, fill="#F1C40F")
            draw.rectangle([cx - 55, cy + 120, cx + 55, cy + 230], fill="#1A1A1A")
            draw.line([(cx - 20, cy + 125), (cx - 20, cy + 180)], fill="#FFFFFF", width=4)
            draw.line([(cx + 20, cy + 125), (cx + 20, cy + 180)], fill="#FFFFFF", width=4)
        elif clothes_name == "Denim Jacket":
            draw.ellipse([cx - 115, cy + 70, cx + 115, cy + 230], fill="#2B5B84")
            draw.polygon([(cx - 95, cy + 85), (cx - 25, cy + 150), (cx - 105, cy + 230)], fill="#4A7C59")
            draw.polygon([(cx + 95, cy + 85), (cx + 25, cy + 150), (cx + 105, cy + 230)], fill="#4A7C59")
            draw.line([(cx - 10, cy + 110), (cx - 10, cy + 230)], fill="#E67E22", width=3)
        elif clothes_name == "Classic Tuxedo":
            draw.ellipse([cx - 115, cy + 70, cx + 115, cy + 230], fill="#111111")
            draw.polygon([(cx - 45, cy + 85), (cx, cy + 170), (cx + 45, cy + 85)], fill="#FFFFFF") # Shirt V
            draw.polygon([(cx - 20, cy + 100), (cx, cy + 115), (cx + 20, cy + 100)], fill="#000000") # Bowtie
            draw.polygon([(cx - 15, cy + 115), (cx, cy + 100), (cx + 15, cy + 115)], fill="#000000")
        elif clothes_name == "Cyber Vest":
            draw.ellipse([cx - 115, cy + 70, cx + 115, cy + 230], fill="#1B263B")
            draw.rectangle([cx - 80, cy + 90, cx + 80, cy + 230], fill="#313D5A")
            draw.rectangle([cx - 50, cy + 105, cx + 50, cy + 230], fill="#00FFCC")

    # Draw Snout & Mouth
    draw.ellipse([cx - 45, cy + 10, cx + 45, cy + 65], fill=fur["light"])
    # Nose
    draw.polygon([(cx - 14, cy + 16), (cx + 14, cy + 16), (cx, cy + 28)], fill="#1C1C1C")
    draw.line([(cx, cy + 28), (cx, cy + 38)], fill="#1C1C1C", width=3)

    if mouth_name == "Cool Smirk":
        draw.arc([cx - 25, cy + 22, cx + 25, cy + 46], start=20, end=140, fill="#1C1C1C", width=3)
    elif mouth_name == "Playful Tongue Out":
        draw.arc([cx - 15, cy + 25, cx + 15, cy + 45], start=0, end=180, fill="#1C1C1C", width=3)
        draw.ellipse([cx - 10, cy + 36, cx + 10, cy + 55], fill="#FF4D6D")
        draw.line([(cx, cy + 36), (cx, cy + 52)], fill="#A30026", width=2)
    elif mouth_name == "Bubblegum":
        draw.arc([cx - 15, cy + 25, cx + 15, cy + 45], start=0, end=180, fill="#1C1C1C", width=2)
        draw.ellipse([cx - 5, cy + 30, cx + 25, cy + 60], fill="#FF85A1", outline="#FF4D6D", width=2)
    elif mouth_name == "Happy Smile":
        draw.arc([cx - 25, cy + 20, cx, cy + 42], start=10, end=160, fill="#1C1C1C", width=3)
        draw.arc([cx, cy + 20, cx + 25, cy + 42], start=10, end=160, fill="#1C1C1C", width=3)
    elif mouth_name == "Gold Chain Bite":
        draw.line([(cx - 30, cy + 38), (cx + 30, cy + 38)], fill="#FFD700", width=6)
        draw.ellipse([cx - 25, cy + 35, cx - 15, cy + 45], outline="#B8860B", width=2)
        draw.ellipse([cx + 15, cy + 35, cx + 25, cy + 45], outline="#B8860B", width=2)
    else:  # Neutral
        draw.line([(cx - 15, cy + 36), (cx + 15, cy + 36)], fill="#1C1C1C", width=3)

    # Eyes / Eyewear
    if eyes_name == "Cyber Laser Visor":
        draw.rounded_rectangle([cx - 65, cy - 35, cx + 65, cy - 5], radius=8, fill="#FF007F", outline="#00FFFF", width=3)
        draw.line([(cx - 55, cy - 20), (cx + 55, cy - 20)], fill="#00FFFF", width=4)
    elif eyes_name == "Gold Monocle":
        # Left eye normal
        draw.ellipse([cx - 48, cy - 32, cx - 28, cy - 12], fill="#1C1C1C")
        draw.ellipse([cx - 40, cy - 30, cx - 34, cy - 24], fill="#FFFFFF")
        # Right eye Monocle
        draw.ellipse([cx + 25, cy - 35, cx + 55, cy - 5], outline="#FFD700", width=4)
        draw.line([(cx + 55, cy - 20), (cx + 85, cy + 15)], fill="#FFD700", width=2)
    elif eyes_name == "Retro Sunglasses":
        draw.polygon([(cx - 62, cy - 35), (cx - 12, cy - 35), (cx - 18, cy - 5), (cx - 56, cy - 5)], fill="#FF4E50")
        draw.polygon([(cx + 12, cy - 35), (cx + 62, cy - 35), (cx + 56, cy - 5), (cx + 18, cy - 5)], fill="#F9D423")
        draw.line([(cx - 12, cy - 28), (cx + 12, cy - 28)], fill="#111111", width=4)
    elif eyes_name == "Dark Sunglasses":
        draw.rounded_rectangle([cx - 65, cy - 35, cx - 10, cy - 5], radius=10, fill="#1C1C1C")
        draw.rounded_rectangle([cx + 10, cy - 35, cx + 65, cy - 5], radius=10, fill="#1C1C1C")
        draw.line([(cx - 10, cy - 25), (cx + 10, cy - 25)], fill="#1C1C1C", width=4)
    elif eyes_name == "Manga Eyes":
        draw.ellipse([cx - 52, cy - 36, cx - 24, cy - 8], fill="#111111")
        draw.ellipse([cx - 45, cy - 32, cx - 33, cy - 20], fill="#FFFFFF")
        draw.ellipse([cx - 36, cy - 20, cx - 30, cy - 14], fill="#FFFFFF")
        draw.ellipse([cx + 24, cy - 36, cx + 52, cy - 8], fill="#111111")
        draw.ellipse([cx + 33, cy - 32, cx + 45, cy - 20], fill="#FFFFFF")
        draw.ellipse([cx + 30, cy - 20, cx + 36, cy - 14], fill="#FFFFFF")
    else:  # Classic Doge Eyes
        draw.ellipse([cx - 48, cy - 32, cx - 28, cy - 12], fill="#1C1C1C")
        draw.ellipse([cx - 40, cy - 30, cx - 34, cy - 24], fill="#FFFFFF")
        draw.ellipse([cx + 28, cy - 32, cx + 48, cy - 12], fill="#1C1C1C")
        draw.ellipse([cx + 34, cy - 30, cx + 40, cy - 24], fill="#FFFFFF")

    # Headwear
    if head_name != "None":
        if head_name == "Red Cap":
            draw.ellipse([cx - 75, cy - 95, cx + 75, cy - 45], fill="#D32F2F")
            draw.polygon([(cx - 95, cy - 65), (cx + 95, cy - 65), (cx + 80, cy - 50), (cx - 80, cy - 50)], fill="#B71C1C")
        elif head_name == "Gold Crown":
            draw.polygon([
                (cx - 75, cy - 75), (cx - 65, cy - 115), (cx - 40, cy - 85),
                (cx, cy - 125), (cx + 40, cy - 85), (cx + 65, cy - 115),
                (cx + 75, cy - 75), (cx + 55, cy - 55), (cx - 55, cy - 55)
            ], fill="#FFD700")
            draw.ellipse([cx - 5, cy - 132, cx + 5, cy - 122], fill="#D32F2F")
            draw.ellipse([cx - 70, cy - 122, cx - 60, cy - 112], fill="#D32F2F")
            draw.ellipse([cx + 60, cy - 122, cx + 70, cy - 112], fill="#D32F2F")
        elif head_name == "DJ Headphones":
            draw.arc([cx - 92, cy - 95, cx + 92, cy + 10], start=180, end=360, fill="#2C3E50", width=12)
            draw.rounded_rectangle([cx - 115, cy - 40, cx - 85, cy + 20], radius=10, fill="#E74C3C")
            draw.rounded_rectangle([cx + 85, cy - 40, cx + 115, cy + 20], radius=10, fill="#E74C3C")
        elif head_name == "Detective Hat":
            draw.ellipse([cx - 95, cy - 75, cx + 95, cy - 40], fill="#8D6E63")
            draw.polygon([(cx - 70, cy - 65), (cx - 55, cy - 115), (cx + 55, cy - 115), (cx + 70, cy - 65)], fill="#6D4C41")
            draw.rectangle([cx - 60, cy - 75, cx + 60, cy - 65], fill="#3E2723")
        elif head_name == "Street Beanie":
            draw.rounded_rectangle([cx - 75, cy - 95, cx + 75, cy - 55], radius=15, fill="#F39C12")
            draw.rounded_rectangle([cx - 80, cy - 65, cx + 80, cy - 45], radius=8, fill="#D68910")
            draw.rectangle([cx - 20, cy - 60, cx + 20, cy - 50], fill="#FFFFFF")
        elif head_name == "Cowboy Hat":
            draw.ellipse([cx - 115, cy - 65, cx + 115, cy - 45], fill="#8B5A2B")
            draw.polygon([(cx - 65, cy - 55), (cx - 50, cy - 110), (cx + 50, cy - 110), (cx + 65, cy - 55)], fill="#A0522D")
            draw.rectangle([cx - 60, cy - 65, cx + 60, cy - 55], fill="#3A1E05")

    # Quantize for small KB size & Save
    img_p = img.quantize(colors=64, method=Image.Quantize.FASTOCTREE)
    img_p.save(f"{OUT_IMG}/{i}.png", optimize=True)

    # Metadata
    meta = {
        "name": f"Doge PFP #{i}",
        "description": "1,111 Unique Generative Doge PFP Collection",
        "image": f"ipfs://YOUR_CID_HERE/{i}.png",
        "edition": i,
        "attributes": [
            {"trait_type": "Background", "value": bg_name},
            {"trait_type": "Fur", "value": fur_name},
            {"trait_type": "Headwear", "value": head_name},
            {"trait_type": "Clothes", "value": clothes_name},
            {"trait_type": "Eyes", "value": eyes_name},
            {"trait_type": "Mouth", "value": mouth_name},
        ]
    }
    with open(f"{OUT_META}/{i}.json", "w") as f:
        json.dump(meta, f)

print(f"Success! Generated {COUNT} unique Doge NFTs.")
