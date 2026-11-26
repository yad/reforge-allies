"""Character customization rows of imported races: derive missing options, drop duplicates.

CharSections columns: 2 sex, 3 type (0 skin, 1 face, 2 facial hair, 3 hair, 4 underwear),
4-6 textures, 8 variation, 9 color. Skin color indexes tie the types 0, 1 and 4 together,
hair color indexes tie the types 2 and 3 together.
"""
import struct
from collections import defaultdict

SEC_SEX, SEC_TYPE, SEC_VAR, SEC_COLOR = 2, 3, 8, 9
SEC_TEXTURES = (4, 5, 6)
COLOR_GROUPS = ((0, 1, 4), (2, 3))
HAIR_TYPE, FACIAL_TYPE = 3, 2
# table -> (sex column, variation column, CharSections type)
HAIR = (2, 3, HAIR_TYPE)
FACIAL = (1, 2, FACIAL_TYPE)
FACE = (None, None, 1)
SEXES = {"male": 0, "female": 1}
# Kinds accepted by "exclude_customizations", in the order of the creation screen.
KINDS = {
    "skin_color": "Couleur de peau",
    "face": "Visage",
    "hair_style": "Coiffure / cornes",
    "hair_color": "Couleur de cheveux",
    "facial_style": "Pilosité / traits du visage",
}


def skin_geoset_variants(skin):
    """Customization geoset variants of groups 0-3 drawn by a ``.skin``: {group: [variant, ...]}."""
    count, offset = struct.unpack_from("<II", skin, 28)
    groups = defaultdict(set)
    for i in range(count):
        geoset, _, _, _, _, triangles = struct.unpack_from("<6H", skin, offset + i * 48)
        if triangles and 0 < geoset < 400:
            groups[geoset // 100].add(geoset % 100)
    return {group: sorted(values) for group, values in groups.items()}


def skin_group_variants(skin, group):
    """Variants of one geoset group drawn by a ``.skin`` (2401..2409 -> [1, ..., 9])."""
    count, offset = struct.unpack_from("<II", skin, 28)
    return sorted({geoset % 100 for geoset, triangles in
                   (struct.unpack_from("<6H", skin, offset + i * 48)[::5] for i in range(count))
                   if geoset // 100 == group and triangles})


def hair_rows(variants, race, sex, next_id):
    """One CharHairGeosets row per horn/hair geoset of the model (value = geoset id), at least one."""
    geosets = variants.get(0) or [0]
    return [bytearray(struct.pack("<6I", next_id(), race, sex, i, geoset, 0)) for i, geoset in enumerate(geosets)]


def facial_rows(variants, race, sex):
    """CharacterFacialHairStyles rows: style 0 (nothing) then geosets of groups 1, 3 and 2 by index.

    A group with a single variant is a default body part (Mechagnome arms 301), not an option:
    no row selects it, so the skin fitting keeps it always visible.
    """
    groups = [variants.get(group, []) if len(variants.get(group, [])) > 1 else [] for group in (1, 3, 2)]
    rows = [bytearray(struct.pack("<8I", race, sex, 0, 0, 0, 0, 0, 0))]
    for i in range(max(map(len, groups))):
        values = [g[i] if i < len(g) else 0 for g in groups]
        rows.append(bytearray(struct.pack("<8I", race, sex, i + 1, *values, 0, 0)))
    return rows


# CharacterFacialHairStyles column of each facial geoset group.
FACIAL_GROUP_COLUMNS = {1: 3, 3: 4, 2: 5}
MODEL_KINDS = {"hair_style": "CharHairGeosets", "facial_style": "CharacterFacialHairStyles"}


def parse_model_kinds(value, name):
    """``customization_from_model``: true (hair and facial styles) or a list of kinds."""
    if value is True:
        return set(MODEL_KINDS.values())
    if value in (None, False):
        return set()
    if not isinstance(value, list) or not value or any(v not in MODEL_KINDS for v in value):
        raise ValueError(f"{name}: customization_from_model doit être un booléen ou une liste parmi "
                         f"{', '.join(MODEL_KINDS)}")
    return {MODEL_KINDS[v] for v in value}


def parse_fixed_facial(value, name):
    """``fixed_facial_geosets``: {"group": variant} forced in every facial style -> {column: variant}."""
    if value is None:
        return {}
    if not isinstance(value, dict) or not value:
        raise ValueError(f"{name}: fixed_facial_geosets doit être un objet {{groupe: variante}}")
    fixed = {}
    for group, variant in value.items():
        if group not in ("1", "2", "3") or type(variant) is not int or variant < 0:
            raise ValueError(f"{name}: fixed_facial_geosets attend des groupes 1, 2 ou 3 et des variantes >= 0")
        fixed[FACIAL_GROUP_COLUMNS[int(group)]] = variant
    return fixed


def parse_labels(value, name):
    """``customization_labels``: {locale: {"style"|"color"|"facial": text}} naming the creation buttons of a race."""
    if value is None:
        return {}
    if not isinstance(value, dict) or not value:
        raise ValueError(f"{name}: customization_labels doit être un objet {{locale: {{style|color|facial: texte}}}}")
    for locale, texts in value.items():
        if not isinstance(texts, dict) or not texts or any(
                k not in ("style", "color", "facial") or type(v) is not str for k, v in texts.items()):
            raise ValueError(f"{name}: customization_labels.{locale} attend style, color ou facial (texte)")
    kinds = {k for texts in value.values() for k in texts}
    return {kind: True for kind in kinds if kind in ("style", "facial")}


def parse_combined_facial(value, name):
    """``combine_facial_geosets``: {"source group": facial group} -> {source: target}."""
    if value is None:
        return {}
    if not isinstance(value, dict) or len(value) != 1:
        raise ValueError(f"{name}: combine_facial_geosets doit être un objet {{groupe source: groupe 1, 2 ou 3}}")
    (source, target), = value.items()
    if not source.isdigit() or int(source) < 4 or target not in (1, 2, 3):
        raise ValueError(f"{name}: combine_facial_geosets attend un groupe source >= 4 et un groupe facial 1, 2 ou 3")
    return {int(source): target}


def combine_facial_geosets(table, rows, sec, sec_rows, variants, column, next_section_id):
    """Every facial style x every variant of ``variants`` {sex: [variant, ...]} (horns), in ``column``.

    Style v with variant k becomes style v * n + k; its CharSections facial textures follow.
    Returns (rows, sec_rows).
    """
    new_rows, new_sec = [], []
    for sex in sorted({table.u32(r, 1) for r in rows} | set(variants)):
        options = variants.get(sex) or []
        mine = sorted((r for r in rows if table.u32(r, 1) == sex), key=lambda r: table.u32(r, 2))
        if not options:
            new_rows += mine
            continue
        n = len(options)
        for r in mine:
            for k, variant in enumerate(options):
                row = bytearray(r)
                table.set_u32(row, 2, table.u32(r, 2) * n + k)
                table.set_u32(row, column, variant)
                new_rows.append(row)
        for r in sec_rows:
            if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == FACIAL_TYPE:
                for k in range(n):
                    row = bytearray(r)
                    if k:
                        sec.set_u32(row, 0, next_section_id())
                    sec.set_u32(row, SEC_VAR, sec.u32(r, SEC_VAR) * n + k)
                    new_sec.append(row)
    untouched = [r for r in sec_rows if not (sec.u32(r, SEC_TYPE) == FACIAL_TYPE and variants.get(sec.u32(r, SEC_SEX)))]
    return new_rows, untouched + new_sec


def fix_facial_geosets(table, rows, fixed):
    for row in rows:
        for col, variant in fixed.items():
            table.set_u32(row, col, variant)


def drop_orphan_variations(sec, sec_rows, table, rows, spec):
    """Remove CharSections styles that no row of ``table`` offers anymore."""
    sex_col, var_col, section_type = spec
    offered = {(table.u32(r, sex_col), table.u32(r, var_col)) for r in rows}
    return [r for r in sec_rows if sec.u32(r, SEC_TYPE) != section_type
            or (sec.u32(r, SEC_SEX), sec.u32(r, SEC_VAR)) in offered]


def menu_counts(sec, hair, facial, race):
    """Choices of the five creation buttons (skin, face, hair style, hair color, facial) per sex."""
    counts = {}
    sections = defaultdict(lambda: defaultdict(set))
    for r in sec.recs:
        if sec.u32(r, 1) == race:
            sex, kind = sec.u32(r, SEC_SEX), sec.u32(r, SEC_TYPE)
            sections[sex][kind].add((sec.u32(r, SEC_VAR), sec.u32(r, SEC_COLOR)))
    for sex in (0, 1):
        def per(kind, key, group):
            by = defaultdict(set)
            for var, color in sections[sex][kind]:
                by[(var, color)[group]].add((var, color)[key])
            return max(map(len, by.values()), default=0)
        counts[sex] = [
            len({color for _, color in sections[sex][0]}),
            per(1, 0, 1),  # faces offered for a skin color
            sum(1 for r in hair.recs if hair.u32(r, 1) == race and hair.u32(r, 2) == sex) if hair else 0,
            per(HAIR_TYPE, 1, 0),  # colors offered for a hair style
            sum(1 for r in facial.recs if facial.u32(r, 0) == race and facial.u32(r, 1) == sex) if facial else 0,
        ]
    return counts


def _texture(db, row):
    return tuple(db.s(db.u32(row, c)).replace("\\", "/").lower() for c in SEC_TEXTURES)


def clone_variations(sec, sec_rows, table, rows, spec, next_id):
    """Give every style of ``table`` the textures of style 0 when CharSections has none for it."""
    sex_col, var_col, section_type = spec
    created = []
    for sex in {table.u32(r, sex_col) for r in rows}:
        have = {sec.u32(r, SEC_VAR) for r in sec_rows
                if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == section_type}
        template = [r for r in sec_rows if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == section_type
                    and sec.u32(r, SEC_VAR) == 0]
        if not template:
            continue
        for var in sorted({table.u32(r, var_col) for r in rows if table.u32(r, sex_col) == sex} - have):
            for r in template:
                new = bytearray(r)
                sec.set_u32(new, 0, next_id())
                sec.set_u32(new, SEC_VAR, var)
                created.append(new)
    return created


def dedupe_styles(sec, sec_rows, table, rows, spec):
    """Merge styles with the same geosets and the same textures; returns (sec_rows, rows)."""
    sex_col, var_col, section_type = spec
    for sex in sorted({table.u32(r, sex_col) for r in rows}):
        textures = defaultdict(list)
        for r in sec_rows:
            if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == section_type:
                textures[sec.u32(r, SEC_VAR)].append((sec.u32(r, SEC_COLOR), _texture(sec, r)))
        mine = [r for r in rows if table.u32(r, sex_col) == sex]
        seen, dropped = set(), set()
        for r in sorted(mine, key=lambda x: table.u32(x, var_col)):
            var = table.u32(r, var_col)
            key = (tuple(table.u32(r, c) for c in range(var_col + 1, table.rs // 4)),
                   tuple(sorted(textures.get(var, ()))))
            if key in seen:
                dropped.add(var)
            seen.add(key)
        if dropped:
            sec_rows, rows = _drop_variations(sec, sec_rows, table, rows, spec, sex, dropped)
    return sec_rows, rows


def _drop_variations(sec, sec_rows, table, rows, spec, sex, dropped):
    """Remove styles ``dropped`` of one sex and renumber the others from 0."""
    sex_col, var_col, section_type = spec
    present = {sec.u32(r, SEC_VAR) for r in sec_rows
               if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == section_type}
    if table is not None:
        present |= {table.u32(r, var_col) for r in rows if table.u32(r, sex_col) == sex}
    order = {v: i for i, v in enumerate(sorted(present - set(dropped)))}
    if table is not None:
        rows = [r for r in rows if table.u32(r, sex_col) != sex or table.u32(r, var_col) in order]
        for r in rows:
            if table.u32(r, sex_col) == sex:
                table.set_u32(r, var_col, order[table.u32(r, var_col)])
    kept = []
    for r in sec_rows:
        if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == section_type:
            if sec.u32(r, SEC_VAR) not in order:
                continue
            sec.set_u32(r, SEC_VAR, order[sec.u32(r, SEC_VAR)])
        kept.append(r)
    return kept, rows


def _drop_colors(sec, sec_rows, sex, types, dropped):
    present = {sec.u32(r, SEC_COLOR) for r in sec_rows
               if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) in types}
    order = {c: i for i, c in enumerate(sorted(present - set(dropped)))}
    kept = []
    for r in sec_rows:
        if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) in types:
            if sec.u32(r, SEC_COLOR) not in order:
                continue
            sec.set_u32(r, SEC_COLOR, order[sec.u32(r, SEC_COLOR)])
        kept.append(r)
    return kept


def dedupe_colors(sec, sec_rows):
    """Drop colors whose rows duplicate an earlier color, renumber the others, drop repeated rows."""
    remap = {}
    for sex in {sec.u32(r, SEC_SEX) for r in sec_rows}:
        for types in COLOR_GROUPS:
            by_color = defaultdict(list)
            for r in sec_rows:
                if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) in types:
                    by_color[sec.u32(r, SEC_COLOR)].append(
                        (sec.u32(r, SEC_TYPE), sec.u32(r, SEC_VAR), _texture(sec, r)))
            signatures, kept = set(), {}
            for color in sorted(by_color):
                signature = tuple(sorted(by_color[color]))
                if signature not in signatures:
                    signatures.add(signature)
                    kept[color] = len(kept)
            remap[(sex, types)] = kept
    result, seen = [], set()
    for r in sec_rows:
        sex, kind, color = sec.u32(r, SEC_SEX), sec.u32(r, SEC_TYPE), sec.u32(r, SEC_COLOR)
        kept = next((remap[(sex, types)] for types in COLOR_GROUPS if kind in types), None)
        if kept is not None:
            if color not in kept:
                continue
            sec.set_u32(r, SEC_COLOR, kept[color])
        key = (sex, kind, sec.u32(r, SEC_VAR), sec.u32(r, SEC_COLOR), _texture(sec, r))
        if key in seen:
            continue
        seen.add(key)
        result.append(r)
    return result


def dedupe_race(sec, sec_rows, hair, hair_rows_, facial, facial_rows_):
    sec_rows, hair_rows_ = dedupe_styles(sec, sec_rows, hair, hair_rows_, HAIR) if hair else (sec_rows, hair_rows_)
    if facial:
        sec_rows, facial_rows_ = dedupe_styles(sec, sec_rows, facial, facial_rows_, FACIAL)
    return dedupe_colors(sec, sec_rows), hair_rows_, facial_rows_


def _first_texture(sec, rows):
    """Main texture of the lowest style/color among rows, preferring rows that have one."""
    rows = sorted(rows, key=lambda r: (not sec.s(sec.u32(r, 4)), sec.u32(r, SEC_VAR), sec.u32(r, SEC_COLOR)))
    return sec.s(sec.u32(rows[0], 4)).replace("\\", "/") if rows else ""


def catalog(sec, sec_rows, hair, hair_rows_, facial, facial_rows_):
    """Options of a race as the creation screen offers them: {sex: {kind: [option, ...]}}.

    ``index`` is the 0-based position of the option in game; colors and faces carry a
    ``texture``, styles their ``geosets`` (group -> variant).
    """
    result = {}
    for sex in sorted({sec.u32(r, SEC_SEX) for r in sec_rows}):
        mine = [r for r in sec_rows if sec.u32(r, SEC_SEX) == sex]

        def rows_of(types, col, value):
            return [r for r in mine if sec.u32(r, SEC_TYPE) in types and sec.u32(r, col) == value]

        def values(types, col):
            return sorted({sec.u32(r, col) for r in mine if sec.u32(r, SEC_TYPE) in types})

        kinds = {
            "skin_color": [{"index": c, "texture": _first_texture(sec, rows_of((0,), SEC_COLOR, c))}
                           for c in values((0, 1, 4), SEC_COLOR)],
            "face": [{"index": v, "texture": _first_texture(sec, rows_of((1,), SEC_VAR, v))}
                     for v in values((1,), SEC_VAR)],
            "hair_color": [{"index": c, "texture": _first_texture(sec, rows_of((HAIR_TYPE,), SEC_COLOR, c)
                                                                  or rows_of((FACIAL_TYPE,), SEC_COLOR, c))}
                           for c in values((FACIAL_TYPE, HAIR_TYPE), SEC_COLOR)],
            "hair_style": [],
            "facial_style": [],
        }
        if hair is not None:
            for r in sorted((r for r in hair_rows_ if hair.u32(r, 2) == sex), key=lambda r: hair.u32(r, 3)):
                kinds["hair_style"].append({"index": hair.u32(r, 3), "geosets": {0: hair.u32(r, 4)},
                                            "bald": bool(hair.u32(r, 5))})
        if facial is not None:
            for r in sorted((r for r in facial_rows_ if facial.u32(r, 1) == sex), key=lambda r: facial.u32(r, 2)):
                kinds["facial_style"].append({"index": facial.u32(r, 2), "geosets": {
                    group: facial.u32(r, col) for group, col in ((1, 3), (3, 4), (2, 5))}})
        result[sex] = {kind: kinds[kind] for kind in KINDS}
    return result


def parse_exclusions(value, name):
    """``{kind: [i, ...]}`` (both sexes) or ``{kind: {"male": [...], "female": [...]}}`` -> {kind: {sex: set}}."""
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise ValueError(f"{name}: exclude_customizations doit être un objet")
    parsed = {}
    for kind, spec in value.items():
        if kind not in KINDS:
            raise ValueError(f"{name}: exclude_customizations.{kind} inconnu (attendu : {', '.join(KINDS)})")
        by_sex = {sex: spec for sex in SEXES} if isinstance(spec, list) else spec
        if not isinstance(by_sex, dict) or set(by_sex) - set(SEXES):
            raise ValueError(f"{name}: exclude_customizations.{kind} doit être une liste ou un objet male/female")
        for sex, indexes in by_sex.items():
            if not isinstance(indexes, list) or any(type(i) is not int or i < 0 for i in indexes):
                raise ValueError(f"{name}: exclude_customizations.{kind}.{sex} doit lister des index >= 0")
            if indexes:
                parsed.setdefault(kind, {})[SEXES[sex]] = set(indexes)
    return parsed


def exclude(sec, sec_rows, hair, hair_rows_, facial, facial_rows_, exclusions, options, name):
    """Remove excluded options (indexes listed by ``catalog``) and renumber the others."""
    for kind, by_sex in exclusions.items():
        for sex, dropped in by_sex.items():
            available = {o["index"] for o in options.get(sex, {}).get(kind, [])}
            if dropped - available:
                raise ValueError(f"{name}: exclude_customizations.{kind} : index absents pour le sexe {sex} : "
                                 f"{sorted(dropped - available)} (disponibles : {sorted(available)})")
            if not available - dropped:
                raise ValueError(f"{name}: exclude_customizations.{kind} retire toutes les options du sexe {sex}")
            if kind == "skin_color":
                sec_rows = _drop_colors(sec, sec_rows, sex, (0, 1, 4), dropped)
            elif kind == "hair_color":
                sec_rows = _drop_colors(sec, sec_rows, sex, (FACIAL_TYPE, HAIR_TYPE), dropped)
            elif kind == "face":
                sec_rows, _ = _drop_variations(sec, sec_rows, None, [], FACE, sex, dropped)
            elif kind == "hair_style":
                sec_rows, hair_rows_ = _drop_variations(sec, sec_rows, hair, hair_rows_, HAIR, sex, dropped)
            else:
                sec_rows, facial_rows_ = _drop_variations(sec, sec_rows, facial, facial_rows_, FACIAL, sex, dropped)
    return sec_rows, hair_rows_, facial_rows_


# Upper hue bound (degrees) of each French color name.
COLOR_NAMES = ((15, "rouge"), (40, "orange"), (65, "jaune"), (160, "vert"), (195, "turquoise"),
               (255, "bleu"), (290, "violet"), (335, "rose"), (361, "rouge"))


def color_name(image):
    """French name and hex code of the dominant color of a texture.

    Character textures use alpha for other purposes, so every pixel counts except the
    pure black of unused atlas areas.
    """
    from PIL import Image
    image = image.convert("RGB")
    image.thumbnail((64, 64))
    pixels = [p for p in image.getdata() if max(p) > 10] or list(image.getdata())
    rgb = Image.new("RGB", (len(pixels), 1))
    rgb.putdata(pixels)
    hsv = list(rgb.convert("HSV").getdata())
    code = "#%02x%02x%02x" % tuple(sum(p[i] for p in pixels) // len(pixels) for i in range(3))
    value = sum(p[2] for p in hsv) / len(hsv) / 255
    colored = [p for p in hsv if p[1] > 50 and p[2] > 40]
    if len(colored) < len(hsv) / 3:
        return ("noir" if value < 0.15 else "gris foncé" if value < 0.35 else "gris" if value < 0.65
                else "blanc"), code
    hues = sorted(p[0] * 360 / 255 for p in colored)
    hue = hues[len(hues) // 2]
    saturation = sum(p[1] for p in colored) / len(colored) / 255
    name = next(label for limit, label in COLOR_NAMES if hue < limit)
    if name == "jaune" and value < 0.4:
        name = "olive"
    elif name in ("rouge", "orange", "jaune") and saturation < 0.6 and value < 0.45:
        name = "brun"
    elif name == "orange" and saturation < 0.45:
        name = "beige"
    return name + (" foncé" if value < 0.25 else " clair" if value > 0.7 else ""), code


def texture_color(path):
    """``color_name`` of a texture file as text; module-level so a process pool can run it."""
    from race_images import load_blp
    if path is None:
        return "texture introuvable"
    try:
        return "{} ({})".format(*color_name(load_blp(path)))
    except (OSError, ValueError) as e:
        return f"texture illisible ({e})"
