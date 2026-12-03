import math
from PIL import Image, ImageDraw

def draw_star(draw, cx, cy, outer_r, inner_r, fill):
    pts = []
    for i in range(10):
        angle = math.radians(-90 + i * 36)
        r = outer_r if i % 2 == 0 else inner_r
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    draw.polygon(pts, fill=fill)

def create_app_icon():
    size = 512
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Outer cyan badge border & deep navy backdrop
    draw.ellipse([16, 16, 496, 496], fill="#0b2545", outline="#00b2e3", width=24)
    inner = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    idraw = ImageDraw.Draw(inner)

    # Circle mask for inner clipping
    mask = Image.new("L", (size, size), 0)
    mdraw = ImageDraw.Draw(mask)
    mdraw.ellipse([44, 44, 468, 468], fill=255)

    # Inner deep navy backdrop
    idraw.ellipse([44, 44, 468, 468], fill="#10315a")

    # Cyan ribbon neatly clamped inside top circle
    idraw.polygon([(188, 30), (324, 30), (288, 178), (224, 178)], fill="#00b2e3")
    idraw.polygon([(224, 30), (288, 30), (272, 178), (240, 178)], fill="#0b2545")

    # Golden ring clasp + connector
    idraw.ellipse([226, 158, 286, 218], outline="#ffb703", width=16)
    idraw.rounded_rectangle([244, 198, 268, 224], radius=6, fill="#ffb703")

    # Crimson 5-point star hanging cleanly below clasp
    draw_star(idraw, 256, 330, 120, 54, fill="#e31e24")
    # Darker lower-right shadow facet like user's medal image
    draw_star(idraw, 256, 330, 82, 36, fill="#f03238")

    # Crisp cyan comic burst lines (with rounded ends via circles)
    for (x1, y1, x2, y2) in [
        (106, 178, 146, 204),
        (88, 232, 134, 238),
        (406, 178, 366, 204),
        (424, 232, 378, 238),
    ]:
        idraw.line([(x1, y1), (x2, y2)], fill="#00b2e3", width=16)
        r = 8
        idraw.ellipse([x1-r, y1-r, x1+r, y1+r], fill="#00b2e3")
        idraw.ellipse([x2-r, y2-r, x2+r, y2+r], fill="#00b2e3")

    img.paste(inner, (0, 0), mask)
    icon_256 = img.resize((256, 256), Image.Resampling.LANCZOS)
    icon_256.save("icon_preview.png", format="PNG")

    icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    icon_256.save("icon.ico", format="ICO", sizes=icon_sizes)
    print("Refined icon.ico created successfully!")

if __name__ == "__main__":
    create_app_icon()
