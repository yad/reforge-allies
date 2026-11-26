"""Lecture des portraits PNG/BLP partagée par l'extraction et la fusion."""
import re
import struct
from pathlib import Path

TC_RE = re.compile(r'\["([A-Za-z][A-Za-z0-9_]*)"\]\s*=\s*\{\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*\}')


def crop_frac(img, l, r, t, b):
    w, h = img.size
    return img.crop((round(l * w), round(t * h), round(r * w), round(b * h)))


def load_blp(path):
    """BLP2 ARGB non compressé ; PNG, palette et DXT via Pillow."""
    from PIL import Image
    data = Path(path).read_bytes()
    if data[:4] == b"BLP2" and len(data) >= 148:
        _, encoding, _, _, _, width, height = struct.unpack_from("<IBBBBII", data, 4)
        if encoding == 3:
            offset = struct.unpack_from("<I", data, 20)[0]
            size = width * height * 4
            if not width or not height or offset < 148 or offset + size > len(data):
                raise ValueError(f"{path}: pixels BLP2 ARGB invalides ou tronqués")
            return Image.frombytes("RGBA", (width, height), data[offset:offset + size], "raw", "BGRA")
    with Image.open(path) as image:
        return image.convert("RGBA")


def recolor_green_to_blue(image, shift=100):
    """Tourne les teintes vertes saturées vers le bleu ; renvoie None s'il n'y en a pas.

    La chair et les ombres gardent exactement leurs pixels d'origine.
    """
    from PIL import Image
    image = image.convert("RGBA")
    red, green, blue, alpha = image.split()
    original = Image.merge("RGB", (red, green, blue))
    hue, saturation, value = original.convert("HSV").split()
    # PIL : teinte sur 0-255 pour 360° ; vert ≈ 55°-175°
    lo, hi = round(55 * 255 / 360), round(175 * 255 / 360)
    in_hue = hue.point([255 if lo <= i <= hi else 0 for i in range(256)])
    saturated = saturation.point([255 if i >= 64 else 0 for i in range(256)])
    mask = Image.composite(in_hue, Image.new("L", image.size, 0), saturated)
    if mask.getbbox() is None:
        return None
    shifted = hue.point([(i + round(shift * 255 / 360)) % 256 for i in range(256)])
    recolored = Image.merge("HSV", (shifted, saturation, value)).convert("RGB")
    rgb = Image.composite(recolored, original, mask)
    return Image.merge("RGBA", (*rgb.split(), alpha))


def remove_orc_pupil(image, sex):
    """Remplace les pixels sombres de la pupille par une lueur rouge diffuse."""
    from PIL import Image
    if sex not in (0, 1):
        raise ValueError(f"Sexe Orc invalide pour retirer la pupille : {sex!r}")

    image = image.convert("RGBA")
    width, height = image.size
    pupil_x = width * 0.88
    pupil_y = height * 0.45
    radius_x = width * (0.025 if sex == 0 else 0.035)
    radius_y = height * (0.10 if sex == 0 else 0.16)
    values = image.convert("HSV").getchannel("V").getdata()
    pixels = list(image.getdata())
    changed = False
    for index, (pixel, brightness) in enumerate(zip(pixels, values)):
        x, y = index % width, index // width
        dx, dy = (x - pupil_x) / radius_x, (y - pupil_y) / radius_y
        distance = dx * dx + dy * dy
        if distance > 1 or brightness > 55:
            continue
        glow = (1 - distance ** 0.5) ** 0.65
        pixels[index] = (round(170 + 85 * glow), round(8 + 85 * glow),
                         round(12 + 48 * glow), pixel[3])
        changed = True
    if not changed:
        return None
    result = Image.new("RGBA", image.size)
    result.putdata(pixels)
    return result


def recolor_orc_eyes(image, color, *, pupilless=False, sex=None):
    """Recolore les yeux Orc, en supprimant la pupille si demandé."""
    from PIL import Image
    targets = {"red": 0, "yellow": 45}
    if color not in targets:
        raise ValueError(f"Couleur d'yeux Orc inconnue : {color!r}")
    if pupilless and (color != "red" or sex not in (0, 1)):
        raise ValueError("Les yeux sans pupille nécessitent la couleur red et un sexe Orc valide")

    image = image.convert("RGBA")
    width, height = image.size
    hue, saturation, value = image.convert("HSV").split()
    hue_map = []
    for channel in range(256):
        degrees = channel * 360 / 255
        if degrees <= 48:
            source_center = 18
        elif degrees >= 312:
            source_center = 360
        elif 170 <= degrees <= 245:
            source_center = 208
        else:
            hue_map.append(channel)
            continue
        hue_map.append(round((targets[color] + (degrees - source_center) * 0.6)
                             * 255 / 360) % 256)

    mask_data = bytearray(width * height)
    for index, (h, s, v) in enumerate(zip(hue.getdata(), saturation.getdata(), value.getdata())):
        x, y = index % width, index // width
        eye_x = (x - width * 0.84) / (width * 0.15)
        eye_y = (y - height * 0.52) / (height * 0.47)
        degrees = h * 360 / 255
        colored_iris = degrees <= 48 or degrees >= 312 or 170 <= degrees <= 245
        if eye_x * eye_x + eye_y * eye_y <= 1 and colored_iris and s >= 48 and v >= 35:
            mask_data[index] = 255

    mask = Image.frombytes("L", image.size, bytes(mask_data))
    changed = mask.getbbox() is not None
    result = image
    if changed:
        recolored = Image.merge("HSV", (hue.point(hue_map), saturation, value)).convert("RGB")
        rgb = Image.composite(recolored, image.convert("RGB"), mask)
        result = Image.merge("RGBA", (*rgb.split(), image.getchannel("A")))

    if pupilless:
        pupil_free = remove_orc_pupil(result, sex)
        if pupil_free is not None:
            result = pupil_free
            changed = True

    return result if changed else None


SKIN_HUE_FEATHER = 10      # degrees of progressive blending inside each hue bound
SKIN_MIN_COVERAGE = 0.005  # below this share of skin-toned pixels, a texture is left unchanged
SKIN_TONE_PALETTES = {
    # (low, high, target hue, brightness, hue center, saturation scale)
    # Orc skins range from yellow (~40°) to teal (~190°); orange/red eyes and lips stay below 30°.
    "brown": (30, 205, 24, 0.70, 85, 1.0),
    "red": (30, 205, 7, 0.90, 85, 1.0),
    "forest": (150, 285, 105, 0.90, 210, 0.85),
    "ice": (150, 285, 195, 1.20, 210, 0.55),
}


def _skin_mask(rgb, tone):
    """Progressive skin mask: hue window with feathered bounds times a saturation ramp."""
    from PIL import ImageChops
    if tone not in SKIN_TONE_PALETTES:
        raise ValueError(f"Teinte de peau inconnue : {tone!r}")
    low, high = SKIN_TONE_PALETTES[tone][:2]
    hue, saturation, _ = rgb.convert("HSV").split()

    def hue_weight(i):
        degrees = i * 360 / 255
        return max(0, min(255, round(255 * min(degrees - low, high - degrees) / SKIN_HUE_FEATHER)))

    skin = hue.point([hue_weight(i) for i in range(256)])
    saturated = saturation.point([max(0, min(255, round(255 * (i - 24) / 24))) for i in range(256)])
    return ImageChops.multiply(skin, saturated)


def skin_tone_coverage(image, tone):
    """Share (0-1) of the texture whose color belongs to the skin family recolored by tone."""
    from PIL import ImageStat
    return ImageStat.Stat(_skin_mask(image.convert("RGB"), tone)).mean[0] / 255


def recolor_character_skin(image, tone):
    """Tint skin hues without changing warm details or transparency; None if no skin to tint.

    The mask is progressive, so a skin whose hue straddles a bound (olive, teal) blends smoothly
    instead of being recolored in patches.
    """
    from PIL import Image, ImageStat
    _, _, target, brightness, center, saturation_scale = SKIN_TONE_PALETTES.get(tone, (0,) * 6)
    image = image.convert("RGBA")
    rgb = image.convert("RGB")
    mask = _skin_mask(rgb, tone)
    if ImageStat.Stat(mask).mean[0] / 255 < SKIN_MIN_COVERAGE:
        return None
    hue, saturation, value = rgb.convert("HSV").split()
    center = round(center * 255 / 360)
    hue = hue.point([round(target * 255 / 360 + (i - center) * 0.10) % 256
                     for i in range(256)])
    value = value.point([min(255, round(i * brightness)) for i in range(256)])
    if saturation_scale != 1.0:
        saturation = saturation.point([round(i * saturation_scale) for i in range(256)])
    recolored = Image.merge("HSV", (hue, saturation, value)).convert("RGB")
    result = Image.composite(recolored, rgb, mask)
    return Image.merge("RGBA", (*result.split(), image.getchannel("A")))


def save_blp_argb(image, path):
    """BLP2 palettisé opaque, niveau initial préservé et mipmaps jusqu'à 1 x 1."""
    from PIL import Image
    image = image.convert("RGB")
    base = image.quantize(256, method=Image.MEDIANCUT, dither=Image.NONE)
    palette = base.getpalette()[:768]
    palette += [0] * (768 - len(palette))
    palette_bytes = b"".join(bytes((palette[i + 2], palette[i + 1], palette[i], 255)) for i in range(0, 768, 3))
    levels, level = [], image
    while True:
        indexed = base if not levels else level.quantize(palette=base, dither=Image.NONE)
        levels.append(indexed.tobytes())
        if max(level.size) == 1:
            break
        level = level.resize((max(1, level.width // 2), max(1, level.height // 2)), Image.LANCZOS)
    offsets, sizes, position = [0] * 16, [0] * 16, 148 + 1024
    for i, data in enumerate(levels):
        offsets[i], sizes[i] = position, len(data)
        position += len(data)
    header = (b"BLP2" + struct.pack("<I4B2I", 1, 1, 0, 8, 1, *image.size)
              + struct.pack("<16I", *offsets) + struct.pack("<16I", *sizes) + palette_bytes)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(header + b"".join(levels))
