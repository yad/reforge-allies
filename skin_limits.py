"""Fit modern character skins within the 16-bit index limits of the 3.3.5 client.

WotLK submeshes address the triangle list with 16-bit starts. Newer exports store
the high bits in ``level``, which build 12340 ignores: past 65535 indices,
submeshes wrap around and draw unrelated triangles as stretched ribbons.
"""
import heapq
import struct

INDEX_LIMIT = 65535
# Build 12340 only enables character geoset groups below 20 (hair .. belt).
MAX_CLIENT_GEOSET = 2000
# Groups selected by CharHairGeosets (0) and CharacterFacialHairStyles (1-3).
CUSTOMIZED_GROUPS = (0, 1, 2, 3)
# Geosets shown by 3.3.5 on an unequipped character, besides id 0.
NAKED_GEOSETS = {702} | {group * 100 + 1 for group in range(4, 20)}
EYEGLOW_GROUP = 17
NO_EYEGLOW = 1701
DK_EYEGLOW = 1703
DROPPED = 0xFFFF
MIN_SEAM_EDGES = 4
MIN_SEAM_RATIO = 0.5
SKIN_HEADER = 48
SUBMESH_SIZE = 48
BATCH_SIZE = 24
MAX_NORMAL_TURN = 0.2
# Eyeballs (texture type 5) and small closed pieces collapse visibly when simplified.
EYE_TEXTURE_TYPE = 5
SMALL_PART_TRIANGLES = 300


class SkinLimitError(ValueError):
    """The skin cannot be made compatible without losing locked geometry."""


def _array(data, offset, size, name):
    count, start = struct.unpack_from("<2I", data, offset)
    if count and (start < SKIN_HEADER or start + count * size > len(data)):
        raise ValueError(f"tableau {name} hors limites")
    return count, start


def _positions(m2):
    if len(m2) < 88 or m2[:4] != b"MD20" or struct.unpack_from("<I", m2, 4)[0] != 264:
        raise ValueError("M2 WotLK (MD20 264) attendu")
    count, start = struct.unpack_from("<2I", m2, 60)
    if count and start + count * 48 > len(m2):
        raise ValueError("sommets M2 hors limites")
    return [struct.unpack_from("<3f", m2, start + i * 48) for i in range(count)]


def _sub(a, b):
    return a[0] - b[0], a[1] - b[1], a[2] - b[2]


def _cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _plane_quadric(p0, p1, p2):
    n = _cross(_sub(p1, p0), _sub(p2, p0))
    length = _dot(n, n) ** 0.5
    if length == 0:
        return None
    a, b, c = n[0] / length, n[1] / length, n[2] / length
    d = -_dot((a, b, c), p0)
    w = length / 2
    return [w * x for x in (a * a, a * b, a * c, a * d, b * b, b * c, b * d, c * c, c * d, d * d)]


def _quadric_error(q, p):
    x, y, z = p
    return (q[0] * x * x + 2 * q[1] * x * y + 2 * q[2] * x * z + 2 * q[3] * x
            + q[4] * y * y + 2 * q[5] * y * z + 2 * q[6] * y
            + q[7] * z * z + 2 * q[8] * z + q[9])


def _simplify(triangles, owners, points, target, protected=frozenset()):
    """Half-edge collapses keeping original vertices, so bones, UVs and normals stay exact.

    Open edges (UV seams, geoset joins) and vertices shared between submeshes are
    locked, preventing cracks between pieces that are simplified independently.
    Vertices of ``protected`` owners (eyes, small pieces) are locked as well.
    """
    alive = [True] * len(triangles)
    remaining = len(triangles)
    faces = {}
    edges = {}
    vertex_owner = {}
    locked = set()
    for t, tri in enumerate(triangles):
        if len(set(tri)) < 3:
            alive[t] = False
            remaining -= 1
            continue
        for i in range(3):
            v = tri[i]
            faces.setdefault(v, set()).add(t)
            if vertex_owner.setdefault(v, owners[t]) != owners[t] or owners[t] in protected:
                locked.add(v)
            e = (min(v, tri[i - 1]), max(v, tri[i - 1]))
            edges[e] = edges.get(e, 0) + 1
    for (a, b), n in edges.items():
        if n != 2:
            locked.update((a, b))
    quadrics = {v: [0.0] * 10 for v in faces}
    for t, tri in enumerate(triangles):
        if alive[t]:
            q = _plane_quadric(*(points[v] for v in tri))
            if q:
                for v in tri:
                    quadrics[v] = [x + y for x, y in zip(quadrics[v], q)]

    def neighbors(v):
        return {w for t in faces[v] for w in triangles[t]} - {v}

    def valid(u, v):
        shared = faces[u] & faces[v]
        if len(shared) != 2:
            return False
        opposite = {w for t in shared for w in triangles[t]} - {u, v}
        if neighbors(u) & neighbors(v) != opposite:
            return False
        for t in faces[u] - shared:
            tri = triangles[t]
            moved = tuple(v if w == u else w for w in tri)
            before = _cross(_sub(points[tri[1]], points[tri[0]]), _sub(points[tri[2]], points[tri[0]]))
            after = _cross(_sub(points[moved[1]], points[moved[0]]), _sub(points[moved[2]], points[moved[0]]))
            la, lb = _dot(before, before) ** 0.5, _dot(after, after) ** 0.5
            if lb == 0 or (la and _dot(before, after) < MAX_NORMAL_TURN * la * lb):
                return False
        return True

    version = {}
    heap = []

    def push(u):
        if u in locked or not faces.get(u):
            return
        version[u] = version.get(u, 0) + 1
        best = None
        for v in neighbors(u):
            q = [x + y for x, y in zip(quadrics[u], quadrics[v])]
            cost = _quadric_error(q, points[v])
            if best is None or cost < best[0]:
                best = (cost, v)
        if best:
            heapq.heappush(heap, (best[0], u, best[1], version[u]))

    for v in faces:
        push(v)
    while remaining > target and heap:
        _, u, v, ver = heapq.heappop(heap)
        if version.get(u) != ver or not faces.get(u) or v not in faces:
            continue
        if not valid(u, v):
            # Retry later with another neighbour once the surroundings have changed.
            version[u] += 1
            continue
        for t in list(faces[u]):
            tri = triangles[t]
            if v in tri:
                alive[t] = False
                remaining -= 1
                for w in tri:
                    faces[w].discard(t)
            else:
                triangles[t] = tuple(v if w == u else w for w in tri)
                faces[v].add(t)
        faces[u] = set()
        quadrics[v] = [x + y for x, y in zip(quadrics[u], quadrics[v])]
        for w in neighbors(v) | {v}:
            push(w)
    if remaining > target:
        raise SkinLimitError(f"simplification bloquée à {remaining * 3} indices (limite {target * 3})")
    return [tri for tri, ok in zip(triangles, alive) if ok], [o for o, ok in zip(owners, alive) if ok]


def _open_edges(triangles, key):
    counts = {}
    for tri in triangles:
        for i in range(3):
            edge = tuple(sorted((key[tri[i]], key[tri[i - 1]])))
            counts[edge] = counts.get(edge, 0) + 1
    return {edge for edge, n in counts.items() if n == 1}


def _body_parts(sections, key, hidden):
    """Hidden geoset groups whose first variant closes holes of the visible body.

    Newer models move the torso, face, horns, arms or hands out of geoset 0 into
    groups the WotLK client never shows: groups 20 and above, or customization
    groups that no DBC row of the race can select (``hidden`` tells which). Optional pieces (beards, jewelry) do not seal the
    body, nor do overlays drawn over visible geometry (eye reflections). Alternatives
    sealing exactly the same opening keep the best fitting one.
    """
    base = [tri for geoset, tris in sections if geoset == 0 or geoset in NAKED_GEOSETS for tri in tris]
    openings = _open_edges(base, key)
    surface = {frozenset(key[v] for v in tri) for tri in base}
    first = {}
    for geoset, _ in sections:
        if hidden(geoset):
            first[geoset // 100] = min(first.get(geoset // 100, geoset), geoset)
    candidates = []
    for geoset in first.values():
        members = [i for i, (other, _) in enumerate(sections) if other == geoset]
        tris = [tri for i in members for tri in sections[i][1]]
        if sum(frozenset(key[v] for v in tri) in surface for tri in tris) * 2 > len(tris):
            continue
        border = _open_edges(tris, key)
        sealed = border & openings
        if len(sealed) >= MIN_SEAM_EDGES and len(sealed) >= MIN_SEAM_RATIO * len(border):
            candidates.append((-len(sealed) / len(border), geoset, sealed, members))
    promoted, used = [], set()
    for _, geoset, sealed, members in sorted(candidates):
        if frozenset(sealed) in used:
            continue
        used.add(frozenset(sealed))
        promoted.append((geoset, members))
    return promoted


def _selectable(geoset, choices):
    group, variant = divmod(geoset, 100)
    if geoset == 0 or group not in CUSTOMIZED_GROUPS or group not in choices:
        return True
    return variant in choices[group]


def _consistent_choices(choices, geosets):
    """Ignore DBC choices naming variants absent from the skin: their column mapping is unreliable."""
    present = {}
    for geoset in geosets:
        present.setdefault(geoset // 100, set()).add(geoset % 100)
    hair = {0: choices[0]} if 0 in choices and choices[0] - {0} <= present.get(0, set()) else {}
    facial = {group: choices[group] for group in (1, 2, 3) if group in choices}
    if any(values - {0} - present.get(group, set()) for group, values in facial.items()):
        facial = {}
    return {**hair, **facial}


def _eye_sections(m2, batches):
    """Submeshes drawn with the eye texture (type 5) of the M2."""
    n_tex, o_tex = struct.unpack_from("<II", m2, 80)
    n_lookup, o_lookup = struct.unpack_from("<II", m2, 128)
    types = [struct.unpack_from("<I", m2, o_tex + 16 * i)[0] for i in range(n_tex)]
    lookup = struct.unpack_from(f"<{n_lookup}H", m2, o_lookup)
    eyes = set()
    for batch in batches:
        section, combo = struct.unpack_from("<H", batch, 4)[0], struct.unpack_from("<H", batch, 16)[0]
        if combo < len(lookup) and lookup[combo] < len(types) and types[lookup[combo]] == EYE_TEXTURE_TYPE:
            eyes.add(section)
    return eyes


def fit_skin(skin, m2, limit=INDEX_LIMIT, choices=None):
    """Return ``(skin, report)``; skins already within ``limit`` are returned unchanged.

    ``choices`` maps customization groups 0-3 to the geoset variants reachable from
    the race's DBC rows; other variants of those groups are never displayed.
    """
    if len(skin) < SKIN_HEADER or skin[:4] != b"SKIN":
        raise ValueError("en-tête SKIN invalide")
    n_lookup, o_lookup = _array(skin, 4, 2, "sommets")
    n_index, o_index = _array(skin, 12, 2, "indices")
    n_props, o_props = _array(skin, 20, 4, "os")
    n_sub, o_sub = _array(skin, 28, SUBMESH_SIZE, "sous-maillages")
    n_batch, o_batch = _array(skin, 36, BATCH_SIZE, "batches")
    report = {"indices_before": n_index, "indices_after": n_index, "removed_geosets": [], "simplified": 0,
              "eyeglow_moved": False}
    if n_index <= limit:
        return skin, report
    lookup = struct.unpack_from(f"<{n_lookup}H", skin, o_lookup)
    indices = struct.unpack_from(f"<{n_index}H", skin, o_index)
    submeshes = [bytearray(skin[o_sub + i * SUBMESH_SIZE:o_sub + (i + 1) * SUBMESH_SIZE]) for i in range(n_sub)]
    batches = [bytearray(skin[o_batch + i * BATCH_SIZE:o_batch + (i + 1) * BATCH_SIZE]) for i in range(n_batch)]
    ranges = []
    for sub in submeshes:
        geoset, level, _, _, start, count = struct.unpack_from("<6H", sub)
        start += level << 16
        if count % 3 or start + count > n_index:
            raise ValueError("plage d'indices de sous-maillage invalide")
        ranges.append((start, count))
    if any(v >= n_lookup for v in indices):
        raise ValueError("indice de sommet skin hors limites")

    points = _positions(m2)
    if any(v >= len(points) for v in lookup):
        raise ValueError("sommet skin absent du M2")
    key = [tuple(round(c, 3) for c in points[v]) for v in lookup]
    geosets = [struct.unpack_from("<H", sub)[0] for sub in submeshes]
    sections = [(geoset, [indices[t:t + 3] for t in range(start, start + count, 3)])
                for geoset, (start, count) in zip(geosets, ranges)]
    original = list(geosets)
    if any(geoset == NO_EYEGLOW and tris for geoset, tris in sections):
        # 1701 is drawn on every 3.3.5 character; a mesh there is the death knight glow
        # misnumbered by newer models (Mechagnome), which whitens the eyes. It moves to
        # 1703 like native models, and the other modern glows are dropped.
        for i, geoset in enumerate(geosets):
            if geoset // 100 == EYEGLOW_GROUP and geoset != NO_EYEGLOW:
                geosets[i] = DROPPED
        for i, geoset in enumerate(geosets):
            if geoset == NO_EYEGLOW:
                geosets[i] = DK_EYEGLOW
                struct.pack_into("<H", submeshes[i], 0, DK_EYEGLOW)
        report["eyeglow_moved"] = True
    choices = _consistent_choices(choices or {}, geosets)
    unreachable = {group for group in CUSTOMIZED_GROUPS[1:] if group in choices and not choices[group] - {0}}
    variants = {}
    for geoset, tris in sections:
        if tris and geoset // 100 in unreachable:
            variants.setdefault(geoset // 100, set()).add(geoset)
    # A single variant no DBC row selects is a default body part (Mechagnome arms 301),
    # not an option; such pieces may overlap the body instead of sealing it.
    defaults = sorted(next(iter(v)) for v in variants.values() if len(v) == 1)
    promoted = [(geoset, [i for i, other in enumerate(geosets) if other == geoset]) for geoset in defaults]
    promoted += _body_parts(sections, key, lambda g: g >= MAX_CLIENT_GEOSET
                            or (g // 100 in unreachable and g not in defaults))
    for _, members in promoted:
        for i in members:
            geosets[i] = 0
            struct.pack_into("<H", submeshes[i], 0, 0)
    report["promoted_geosets"] = sorted(geoset for geoset, _ in promoted)
    keep = [i for i, geoset in enumerate(geosets) if geoset < MAX_CLIENT_GEOSET and _selectable(geoset, choices)]
    kept = set(keep)
    report["removed_geosets"] = sorted({original[i] for i in range(n_sub) if i not in kept})
    triangles, owners = [], []
    for i in keep:
        triangles.extend(sections[i][1])
        owners.extend([i] * len(sections[i][1]))
    if len(triangles) * 3 > limit:
        before = len(triangles)
        protected = _eye_sections(m2, batches) | {
            i for i in keep if len(sections[i][1]) < min(SMALL_PART_TRIANGLES, before / 100)}
        triangles, owners = _simplify(triangles, owners, [points[v] for v in lookup], limit // 3, protected)
        report["protected_sections"] = len(protected & kept)
        report["simplified"] = before - len(triangles)

    by_owner = {i: [] for i in keep}
    for tri, owner in zip(triangles, owners):
        by_owner[owner].extend(tri)
    new_indices, new_subs, remap = [], [], {}
    for i in keep:
        sub = submeshes[i]
        struct.pack_into("<H", sub, 2, 0)
        struct.pack_into("<2H", sub, 8, len(new_indices), len(by_owner[i]))
        remap[i] = len(new_subs)
        new_subs.append(sub)
        new_indices.extend(by_owner[i])
    new_batches = []
    for batch in batches:
        section, geoset = struct.unpack_from("<2H", batch, 4)
        if section in remap:
            struct.pack_into("<2H", batch, 4, remap[section], remap.get(geoset, remap[section]))
            new_batches.append(batch)
    bone_max = max((struct.unpack_from("<H", s, 12)[0] for s in new_subs), default=0)
    original_bone_max = struct.unpack_from("<I", skin, 44)[0]
    if bone_max <= original_bone_max <= 64:
        bone_max = original_bone_max
    report["indices_after"] = len(new_indices)
    report["bone_count_max"] = bone_max

    body = bytearray()
    offsets = []
    for blob in (skin[o_lookup:o_lookup + n_lookup * 2], struct.pack(f"<{len(new_indices)}H", *new_indices),
                 skin[o_props:o_props + n_props * 4], b"".join(new_subs), b"".join(new_batches)):
        offsets.append(SKIN_HEADER + len(body))
        body += blob
        body += b"\0" * (-len(body) % 16)
    header = b"SKIN" + struct.pack("<10I", n_lookup, offsets[0], len(new_indices), offsets[1], n_props, offsets[2],
                                   len(new_subs), offsets[3], len(new_batches), offsets[4])
    return header + struct.pack("<I", bone_max) + bytes(body), report


def remap_geoset_groups(skin, groups):
    """Renumber geoset groups ``{source: target}`` (2401 -> 301); returns (skin, submeshes changed)."""
    data = bytearray(skin)
    count, offset = struct.unpack_from("<II", data, 28)
    ids = [struct.unpack_from("<H", data, offset + i * SUBMESH_SIZE)[0] for i in range(count)]
    for source, target in groups.items():
        if any(g // 100 == target for g in ids) and any(g // 100 == source for g in ids):
            raise ValueError(f"groupe de géosets {target} déjà utilisé, impossible d'y placer le groupe {source}")
    changed = 0
    for i, geoset in enumerate(ids):
        if geoset // 100 in groups:
            struct.pack_into("<H", data, offset + i * SUBMESH_SIZE, groups[geoset // 100] * 100 + geoset % 100)
            changed += 1
    return bytes(data), changed


def fit_skin_file(path, choices=None, groups=None):
    """Fit an external ``<model>NN.skin`` using the positions of its sibling M2.

    ``groups`` renumbers geoset groups first (see ``remap_geoset_groups``).
    """
    model = path.name[:-len("00.skin")].lower() + ".m2"
    m2 = next((p for p in path.parent.iterdir() if p.name.lower() == model), None)
    skin = path.read_bytes()
    if groups:
        skin, _ = remap_geoset_groups(skin, groups)
    if len(skin) < 16 or struct.unpack_from("<I", skin, 12)[0] <= INDEX_LIMIT:
        return skin, None
    if m2 is None:
        raise FileNotFoundError(f"{path}: modèle {model} absent pour adapter le skin")
    try:
        return fit_skin(skin, m2.read_bytes(), choices=choices)
    except ValueError as e:
        raise ValueError(f"{path}: {e}") from e


# Modern eye reflection overlay; build 12340 renders this shader as opaque white.
EYE_REFLECT_SHADER = 144


def strip_shader_batches(skin, shader):
    """Remove the batches using ``shader``; return ``(skin, removed)``."""
    if len(skin) < SKIN_HEADER or skin[:4] != b"SKIN":
        raise ValueError("en-tête SKIN invalide")
    n_batch, o_batch = _array(skin, 36, BATCH_SIZE, "batches")
    batches = [skin[o_batch + i * BATCH_SIZE:o_batch + (i + 1) * BATCH_SIZE] for i in range(n_batch)]
    kept = [b for b in batches if struct.unpack_from("<H", b, 2)[0] != shader]
    if len(kept) == n_batch:
        return skin, 0
    data = bytearray(skin)
    data[o_batch:o_batch + n_batch * BATCH_SIZE] = b"".join(kept) + bytes((n_batch - len(kept)) * BATCH_SIZE)
    struct.pack_into("<I", data, 36, len(kept))
    return bytes(data), n_batch - len(kept)
