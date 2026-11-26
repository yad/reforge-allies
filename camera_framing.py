"""Cadrage des fonds de création de personnage (M2 WotLK 264).

Le client place le personnage sur l'attache 0 du fond (« spot »), avec la
transformation de son os : les fonds officiels y appliquent une échelle (x1,88 pour
l'humain, x0,69 pour le nain) et toutes leurs caméras 0 visent ce point, pas l'origine.
Les échelles de CreatureDisplayInfo ne s'y appliquent pas (tauren x1,35).

Les fonds _ZOOM officiels gardent la position de caméra du fond normal et ne changent
que le champ de vision et la cible. Pour une race ajoutée, on fait de même sur le fond
de sa race de référence : le champ de vision se resserre pour une race plus petite,
le personnage est réduit sur son spot pour une race plus grande, et la visée
garde la même proportion du personnage (centre du corps en vue normale, visage en
zoom). Le cadrage d'une autre race officielle peut aussi être reproduit tel quel.

Les tailles sont mesurées en pose Stand réelle (dos voûtés des trolls, worgens,
gobelins), sur le geoset 0 affiché ; la boîte englobante de l'en-tête M2 contient
toutes les animations et n'est pas utilisable.
"""
import math
import struct
from pathlib import Path

HEAD_KEY_BONE = 6
HELM_ATTACHMENT = 11
HELM_TO_HEAD = 0.92  # centre de la tête / attache du casque, médiane des modèles officiels
STAND_ANIMATION = 0
CHARACTER_ATTACHMENT = 0
SEQ_SIZE = 64
BONE_SIZE = 88
VERTEX_SIZE = 48
ATTACHMENT_SIZE = 40
SUBMESH_SIZE = 48
CAMERAS_OFFSET = 272
MIN_BODY_VERTICES = 50
MIN_HEAD_VERTICES = 8
UNCHANGED = 0.02
IDENTITY = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


class Model:
    def __init__(self, path, data=None):
        self.path = Path(path)
        self.data = data if data is not None else self.path.read_bytes()
        if len(self.data) < CAMERAS_OFFSET + 8 or self.data[:4] != b"MD20" or self.u32(4) != 264:
            raise ValueError(f"{self.path}: M2 WotLK (MD20 264) attendu")

    def u32(self, off):
        return struct.unpack_from("<I", self.data, off)[0]

    def array(self, off):
        return struct.unpack_from("<II", self.data, off)


def _find(directory, name):
    low = name.lower()
    if not directory.is_dir():
        return None
    return next((f for f in directory.iterdir() if f.name.lower() == low), None)


def _stand(model):
    count, ofs = model.array(28)
    for i in range(count):
        o = ofs + i * SEQ_SIZE
        anim, variation = struct.unpack_from("<HH", model.data, o)
        if anim == STAND_ANIMATION:
            if model.u32(o + 12) & 0x20:
                return i, model.data
            anim_file = _find(model.path.parent, f"{model.path.stem}{anim:04d}-{variation:02d}.anim")
            return i, anim_file.read_bytes() if anim_file else None
    return None, None


def _first_key(model, track, seq, anim_data, fmt):
    globalseq = struct.unpack_from("<h", model.data, track + 2)[0]
    n, ofs = model.array(track + 12)
    index, source = (0, model.data) if globalseq >= 0 else (seq, anim_data)
    if index is None or source is None or index >= n:
        return None
    count, values = struct.unpack_from("<II", model.data, ofs + 8 * index)
    if not count or values + struct.calcsize(fmt) > len(source):
        return None
    return struct.unpack_from(fmt, source, values)


def _quat(v):
    q = [(c + 32768 if c < 0 else c - 32767) / 32767.0 for c in v]
    norm = math.sqrt(sum(c * c for c in q)) or 1.0
    return [c / norm for c in q]


def _matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def _local(pivot, translation, rotation, scale):
    x, y, z, w = rotation
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    m = [[r[i][j] * scale[j] for j in range(3)] for i in range(3)]
    t = [pivot[i] + translation[i] - sum(m[i][j] * pivot[j] for j in range(3)) for i in range(3)]
    return [m[0] + [t[0]], m[1] + [t[1]], m[2] + [t[2]], [0, 0, 0, 1]]


def _apply(m, p):
    return [m[k][0] * p[0] + m[k][1] * p[1] + m[k][2] * p[2] + m[k][3] for k in range(3)]


def _bones(model):
    """Matrices des os à la première image de Stand (animation 0 pour un fond)."""
    seq, anim_data = _stand(model)
    count, ofs = model.array(44)
    parents, matrices = [], []
    for i in range(count):
        o = ofs + i * BONE_SIZE
        parent = struct.unpack_from("<h", model.data, o + 8)[0]
        translation = _first_key(model, o + 16, seq, anim_data, "<3f") or (0.0, 0.0, 0.0)
        rotation = _first_key(model, o + 36, seq, anim_data, "<4h")
        scale = _first_key(model, o + 56, seq, anim_data, "<3f") or (1.0, 1.0, 1.0)
        pivot = struct.unpack_from("<3f", model.data, o + 76)
        local = _local(pivot, translation, _quat(rotation) if rotation else (0, 0, 0, 1), scale)
        parents.append(parent)
        matrices.append(_matmul(matrices[parent], local) if 0 <= parent < i else local)
    return parents, matrices


def _skin_vertices(model):
    """Sommets du geoset 0 (corps affiché), des options faciales (groupes 1-3, cornes
    combinées comprises) et de tous les geosets du skin 00."""
    skin = _find(model.path.parent, f"{model.path.stem}00.skin")
    if not skin:
        raise FileNotFoundError(f"{model.path}: skin 00 introuvable, mesure du personnage impossible")
    data = skin.read_bytes()
    nv, ov = struct.unpack_from("<II", data, 4)
    lookup = struct.unpack_from(f"<{nv}H", data, ov)
    ns, osub = struct.unpack_from("<II", data, 28)
    body, facial, every = set(), set(), set()
    for i in range(ns):
        sid, level, start, size = struct.unpack_from("<4H", data, osub + i * SUBMESH_SIZE)
        first = start + (level << 16)
        part = lookup[first:first + size]
        every.update(part)
        if sid == 0:
            body.update(part)
        elif 100 <= sid < 400:
            facial.update(part)
    return sorted(body), sorted(facial), sorted(every)


def measure(path):
    """Sommet et hauteur du centre de la tête, pieds au sol (z = 0), en pose Stand."""
    model = Model(path)
    parents, matrices = _bones(model)
    o_bones = model.array(44)[1]
    head_bone = next((i for i in range(len(parents))
                      if struct.unpack_from("<i", model.data, o_bones + i * BONE_SIZE)[0] == HEAD_KEY_BONE), None)
    head_bones = set()
    if head_bone is not None:
        for b in range(len(parents)):
            a = b
            while 0 <= a and a != head_bone:
                a = parents[a]
            if a == head_bone:
                head_bones.add(b)
    o_vert = model.array(60)[1]

    def posed(vertices):
        body, head = [], []
        for v in vertices:
            o = o_vert + v * VERTEX_SIZE
            pos = struct.unpack_from("<3f", model.data, o)
            weights, indices = model.data[o + 12:o + 16], model.data[o + 16:o + 20]
            total = sum(weights) or 1
            z = 0.0
            for w, b in zip(weights, indices):
                if w and b < len(matrices):
                    z += w / total * _apply(matrices[b], pos)[2]
            body.append(z)
            if indices[max(range(4), key=lambda k: weights[k])] in head_bones:
                head.append(z)
        return body, head

    body_ids, facial_ids, every_ids = _skin_vertices(model)
    body, head = posed(body_ids)
    # la plus haute option faciale (cornes) compte dans la hauteur, pas dans la tête
    body += posed(facial_ids)[0]
    # certains portages sortent le corps du geoset 0 (illidari mâle)
    if len(body) < MIN_BODY_VERTICES or (head_bones and len(head) < MIN_HEAD_VERTICES):
        body, head = posed(every_ids)
    if not body:
        raise ValueError(f"{path}: aucun sommet affiché, mesure impossible")
    if len(head) >= MIN_HEAD_VERTICES:
        return {"top": max(body), "head": (min(head) + max(head)) / 2}
    # squelettes anciens sans os clés : l'attache du casque est en haut du crâne
    n, ofs = model.array(240)
    for i in range(n):
        o = ofs + i * ATTACHMENT_SIZE
        if model.u32(o) == HELM_ATTACHMENT:
            bone = struct.unpack_from("<H", model.data, o + 4)[0]
            m = matrices[bone] if bone < len(matrices) else IDENTITY
            helm = _apply(m, struct.unpack_from("<3f", model.data, o + 8))[2]
            return {"top": max(body), "head": helm * HELM_TO_HEAD}
    raise ValueError(f"{path}: tête introuvable (ni os clé {HEAD_KEY_BONE}, ni attache {HELM_ATTACHMENT})")


def race_size(paths):
    """Les deux sexes partagent la caméra : hauteur du plus grand, tête moyenne."""
    ms = [measure(p) for p in dict.fromkeys(Path(p) for p in paths)]
    if not ms:
        raise ValueError("aucun modèle à mesurer")
    return {"height": max(m["top"] for m in ms), "head": sum(m["head"] for m in ms) / len(ms)}


def character_spot(model):
    """Point, axe vertical et échelle du personnage : attache 0 transformée par son os."""
    _, matrices = _bones(model)
    n, ofs = model.array(240)
    for i in range(n):
        o = ofs + i * ATTACHMENT_SIZE
        if model.u32(o) == CHARACTER_ATTACHMENT:
            bone = struct.unpack_from("<H", model.data, o + 4)[0]
            m = matrices[bone] if bone < len(matrices) else IDENTITY
            spot = _apply(m, struct.unpack_from("<3f", model.data, o + 8))
            up = [m[0][2], m[1][2], m[2][2]]
            scale = math.sqrt(sum(c * c for c in up))
            return spot, [c / scale for c in up], scale
    raise ValueError(f"{model.path}: attache {CHARACTER_ATTACHMENT} (personnage) absente du fond")


def scale_character(data, factor):
    """Réduit/agrandit le personnage du fond sans toucher au décor ni à la caméra.

    Comme les fonds officiels (humain x1,876), l'échelle est portée par l'os de
    l'attache 0 lui-même : le client l'applique alors aussi aux armes et objets
    attachés au personnage, ce qu'il ne fait pas pour une échelle héritée d'un os parent.
    """
    if not math.isfinite(factor) or factor <= 0:
        raise ValueError(f"échelle de personnage invalide : {factor}")
    out = bytearray(data)

    def append(blob):
        out.extend(b"\0" * (-len(out) % 16))
        offset = len(out)
        out.extend(blob)
        return offset

    n_att, o_att = struct.unpack_from("<II", out, 240)
    att = next((o_att + i * ATTACHMENT_SIZE for i in range(n_att)
                if struct.unpack_from("<I", out, o_att + i * ATTACHMENT_SIZE)[0] == CHARACTER_ATTACHMENT), None)
    if att is None:
        raise ValueError(f"attache {CHARACTER_ATTACHMENT} (personnage) absente du fond")
    n_bones, o_bones = struct.unpack_from("<II", out, 44)
    spot = struct.unpack_from("<H", out, att + 4)[0]
    shared = spot >= n_bones or any(
        struct.unpack_from("<H", out, o_att + i * ATTACHMENT_SIZE + 4)[0] == spot
        and o_att + i * ATTACHMENT_SIZE != att for i in range(n_att))
    if not shared:
        n_vert, o_vert = struct.unpack_from("<II", out, 60)
        shared = any(spot in out[o_vert + v * VERTEX_SIZE + 16:o_vert + v * VERTEX_SIZE + 20]
                     and any(out[o_vert + v * VERTEX_SIZE + 12:o_vert + v * VERTEX_SIZE + 16])
                     for v in range(n_vert))
    if shared:
        # os partagé (fond non officiel) : os dédié, copie de l'original, rattaché à l'attache 0
        if spot < n_bones:
            bone = bytearray(out[o_bones + spot * BONE_SIZE:o_bones + (spot + 1) * BONE_SIZE])
            struct.pack_into("<i", bone, 0, -1)
        else:
            bone = bytearray(struct.pack("<iIhHI", -1, 0, -1, 0, 0) + struct.pack("<Hh4I", 0, -1, 0, 0, 0, 0) * 3
                             + bytes(out[att + 8:att + 20]))
        bones = bytes(out[o_bones:o_bones + n_bones * BONE_SIZE]) + bytes(bone)
        o_bones = append(bones)
        struct.pack_into("<II", out, 44, n_bones + 1, o_bones)
        struct.pack_into("<H", out, att + 4, n_bones)
        spot = n_bones
    o = o_bones + spot * BONE_SIZE
    globalseq = struct.unpack_from("<h", out, o + 58)[0]
    n_values, o_values = struct.unpack_from("<II", out, o + 68)
    n_seq = struct.unpack_from("<I", out, 28)[0]
    inline = globalseq >= 0 or all(struct.unpack_from("<I", out, struct.unpack_from("<I", out, 32)[0]
                                                      + i * SEQ_SIZE + 12)[0] & 0x20 for i in range(n_seq))
    keys = [struct.unpack_from("<II", out, o_values + 8 * i) for i in range(n_values)]
    if keys and inline and all(count for count, _ in keys):
        for count, values in keys:
            for k in range(count):
                v = struct.unpack_from("<3f", out, values + 12 * k)
                struct.pack_into("<3f", out, values + 12 * k, *(c * factor for c in v))
    else:
        # pas d'échelle animée exploitable : échelle constante sur une séquence globale dédiée
        n_loops, o_loops = struct.unpack_from("<II", out, 20)
        loops = bytes(out[o_loops:o_loops + 4 * n_loops]) + struct.pack("<I", 1000)
        struct.pack_into("<II", out, 20, n_loops + 1, append(loops))
        times = struct.pack("<II", 1, append(struct.pack("<I", 0)))
        values = struct.pack("<II", 1, append(struct.pack("<3f", factor, factor, factor)))
        struct.pack_into("<Hh", out, o + 56, 0, n_loops)
        struct.pack_into("<II", out, o + 60, 1, append(times))
        struct.pack_into("<II", out, o + 68, 1, append(values))
    struct.pack_into("<I", out, o + 4, struct.unpack_from("<I", out, o + 4)[0] | 0x200)
    return bytes(out)


def _sub(a, b):
    return [x - y for x, y in zip(a, b)]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def camera_aim(model):
    """Caméra 0 : hauteur visée au-dessus du spot (unités du personnage) et écart latéral."""
    spot, up, scale = character_spot(model)
    n_cam, o = model.array(CAMERAS_OFFSET)
    if n_cam < 1:
        raise ValueError(f"{model.path}: M2 sans caméra, cadrage impossible")
    fov = struct.unpack_from("<f", model.data, o + 4)[0]
    pos = struct.unpack_from("<3f", model.data, o + 36)
    target = struct.unpack_from("<3f", model.data, o + 68)
    d, w0 = _sub(target, pos), _sub(pos, spot)
    a, b, dd, e = _dot(d, d), _dot(d, up), _dot(d, w0), _dot(up, w0)
    denom = a - b * b
    if a == 0 or abs(denom) < 1e-9:
        raise ValueError(f"{model.path}: caméra verticale ou dégénérée, cadrage impossible")
    t = (b * e - dd) / denom
    u = (a * e - b * dd) / denom
    closest = [p + t * c for p, c in zip(pos, d)]
    miss = _sub(closest, [s + u * c for s, c in zip(spot, up)])
    return {"spot": spot, "up": up, "scale": scale, "fov": fov, "position": pos,
            "target": target, "aim": u / scale, "miss": miss}


def framing_ratios(reference, race, adjust=1.0, zoom=False):
    """(facteur du champ visible, facteur de la hauteur visée, cadrage modifié ?)."""
    if not math.isfinite(adjust) or adjust <= 0:
        raise ValueError(f"ajustement de caméra invalide : {adjust}")
    factor = race["height"] / reference["height"] * adjust
    anchor = race["head"] / reference["head"] if zoom else race["height"] / reference["height"]
    return factor, anchor, abs(factor - 1) >= UNCHANGED or abs(anchor - 1) >= UNCHANGED


def _axis_point(cam, aim):
    return [s + c * cam["scale"] * aim + m for s, c, m in zip(cam["spot"], cam["up"], cam["miss"])]


def view_framing(model):
    """Caméra 0 en unités du personnage : hauteur visée et demi-hauteur visible à sa distance."""
    cam = camera_aim(model)
    if cam["aim"] <= 0:
        raise ValueError(f"{model.path}: caméra visant sous les pieds du personnage, cadrage impossible")
    distance = math.dist(cam["position"], _axis_point(cam, cam["aim"]))
    cam["half"] = distance * math.tan(cam["fov"] / 2) / cam["scale"]
    return cam


def proportional_target(view, reference, race, adjust=1.0, zoom=False):
    """Cadrage de la race du fond, mis à l'échelle de `race` : (demi-hauteur visible, hauteur visée)."""
    factor, anchor, _ = framing_ratios(reference, race, adjust, zoom)
    return view["half"] * factor, view["aim"] * anchor


def apply_framing(path, data, half, aim):
    """Caméra 0 visant `aim` au-dessus du spot et montrant `half` de part et d'autre.

    La caméra ne bouge pas et son champ ne s'élargit jamais (le décor officiel n'est
    construit que pour lui) : pour un personnage plus grand, c'est lui qui est réduit
    sur son spot, ce qui garde le décor intact (ni déformation, ni bord visible).
    Renvoie (None, info) si le fond convient déjà.
    """
    if not (math.isfinite(half) and half > 0 and math.isfinite(aim) and aim > 0):
        raise ValueError(f"{path}: cadrage demandé invalide (demi-hauteur {half}, visée {aim})")
    model = Model(path, bytes(data))
    cam = view_framing(model)
    info = {"factor": half / cam["half"], "fov": (cam["fov"], cam["fov"]), "aim": (cam["aim"], aim), "shrink": 1.0}
    if abs(info["factor"] - 1) < UNCHANGED and abs(aim / cam["aim"] - 1) < UNCHANGED:
        return None, info
    widest = cam["fov"]
    scale = cam["scale"]
    for _ in range(20):
        point = [s + c * scale * aim + m for s, c, m in zip(cam["spot"], cam["up"], cam["miss"])]
        direction = _sub(point, cam["position"])
        distance = math.sqrt(_dot(direction, direction))
        fov = 2 * math.atan(half * scale / distance)
        if fov <= widest * (1 + 1e-9):
            break
        # demi-hauteur visible au champ maximal = half unités d'un personnage réduit
        scale = distance * math.tan(widest / 2) / half
    fov = min(fov, widest)
    unit = [c / distance for c in direction]
    length = math.dist(cam["target"], cam["position"])
    target = [p + c * length for p, c in zip(cam["position"], unit)]
    info["shrink"] = scale / cam["scale"]
    out = bytearray(data if info["shrink"] == 1.0 else scale_character(data, info["shrink"]))
    o = model.array(CAMERAS_OFFSET)[1]
    struct.pack_into("<f", out, o + 4, fov)
    struct.pack_into("<3f", out, o + 68, *target)
    info["fov"] = (cam["fov"], fov)
    return bytes(out), info
