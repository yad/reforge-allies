"""
Patch binaire de Wow.exe 3.3.5a (build 12340) pour les races d'ID 22 à 32.

En création de personnage, le client mémorise la personnalisation de chaque
couple race/sexe dans un tableau statique de 22 races (0x00B6B0D0, index
raceID * 2 + sexe, sans contrôle de borne). Une race d'ID >= 22 lit et écrit
donc dans les variables globales voisines, ce qui fait planter le client
(ACCESS_VIOLATION en 0x004F3C22 en passant d'Humain à Kul Tiran).

Le patch déplace ce tableau dans la fin de page libre et mise à zéro qui suit
la section .data (0x00DD0510), l'agrandit à 34 races et étend la VirtualSize de
.data pour la couvrir. Chaque octet est vérifié avant écriture ; une copie
Wow.exe.bak est conservée et --restore remet les octets d'origine.

Usage : python patch_wow_exe.py [chemin\\Wow.exe] [--check | --restore]
Sans chemin : <dossier parent de Data de mpq_output (merge-config.json)>\\Wow.exe,
sinon .\\Wow.exe.
"""
import argparse
import json
import os
import shutil
import struct
import sys
import tempfile
from pathlib import Path

from execution_log import run_logged

ROOT = Path(__file__).resolve().parent
OLD_TABLE = 0x00B6B0D0
NEW_TABLE = 0x00DD0510
OLD_RACES = 22
# Race IDs 0..32, plus the sex value 2 that SetSelectedSex accepts unchecked for race 32.
NEW_RACES = 34
DATA_VA, DATA_OLD_VSIZE = 0x00AB6000, 0x0031A508
DATA_NEW_VSIZE = NEW_TABLE + NEW_RACES * 8 - DATA_VA


def _u32(value):
    return struct.pack("<I", value)


# (adresse de l'instruction, octets d'opcode inchangés, immédiat d'origine, immédiat patché)
CODE_PATCHES = [
    *((va, opcode, _u32(OLD_TABLE), _u32(NEW_TABLE)) for va, opcode in (
        (0x004E157A, b"\x8b\x04\x85"),  # SetSelectedSex : lecture du slot
        (0x004E15B2, b"\x89\x04\x95"),  # SetSelectedSex : allocation du slot
        (0x004E16A0, b"\x8b\x04\x8d"),  # SetSelectedSex : restauration
        (0x004E1C39, b"\x68"),          # initialisation : memset(tableau, 0, taille)
        (0x004E1E93, b"\xbe"),          # libération des slots
        (0x004E20EB, b"\x8b\x04\x95"),  # SetSelectedRace : lecture du slot
        (0x004E2124, b"\x89\x04\x95"),  # SetSelectedRace : allocation du slot
        (0x004E2227, b"\x8b\x0c\x8d"),  # SetSelectedRace : restauration (crash)
    )),
    (0x004E1C33, b"\x68", _u32(OLD_RACES * 8), _u32(NEW_RACES * 8)),         # taille du memset
    (0x004E1E98, b"\xc7\x45\xfc", _u32(OLD_RACES), _u32(NEW_RACES)),        # boucle de libération
]


class PatchError(Exception):
    pass


def sections(data):
    if data[:2] != b"MZ":
        raise PatchError("pas un exécutable Windows (signature MZ absente)")
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe:pe + 4] != b"PE\0\0" or struct.unpack_from("<H", data, pe + 4)[0] != 0x14C:
        raise PatchError("pas un exécutable PE 32 bits x86")
    count = struct.unpack_from("<H", data, pe + 6)[0]
    optional = struct.unpack_from("<H", data, pe + 20)[0]
    image_base = struct.unpack_from("<I", data, pe + 52)[0]
    table = pe + 24 + optional
    result = []
    for i in range(count):
        header = table + i * 40
        name, vsize, va, raw_size, raw_ptr = struct.unpack_from("<8sIIII", data, header)
        result.append({"name": name.rstrip(b"\0"), "header": header, "vsize": vsize,
                       "va": image_base + va, "raw_size": raw_size, "raw_ptr": raw_ptr})
    return result


def file_offset(secs, va, size):
    for s in secs:
        if s["va"] <= va and va + size <= s["va"] + min(s["vsize"], s["raw_size"]):
            return s["raw_ptr"] + va - s["va"]
    raise PatchError(f"adresse 0x{va:08X} absente du fichier")


def patch_sites(data):
    """Liste (offset fichier, octets d'origine, octets patchés) ; vérifie la disposition du build 12340."""
    secs = sections(data)
    data_sec = next((s for s in secs if s["name"] == b".data"), None)
    if data_sec is None or data_sec["va"] != DATA_VA:
        raise PatchError("section .data inattendue : ce n'est pas Wow.exe 3.3.5a build 12340")
    following = min((s["va"] for s in secs if s["va"] > DATA_VA), default=None)
    if following is None or DATA_VA + DATA_NEW_VSIZE > following:
        raise PatchError("pas de place libre après .data pour le nouveau tableau")
    sites = [(data_sec["header"] + 8, _u32(DATA_OLD_VSIZE), _u32(DATA_NEW_VSIZE))]
    for va, opcode, old, new in CODE_PATCHES:
        offset = file_offset(secs, va, len(opcode) + 4)
        if data[offset:offset + len(opcode)] != opcode:
            raise PatchError(f"instruction inattendue en 0x{va:08X} : ce n'est pas Wow.exe 3.3.5a build 12340")
        sites.append((offset + len(opcode), old, new))
    return sites


def state(data):
    sites = patch_sites(data)
    original = sum(data[o:o + len(old)] == old for o, old, _ in sites)
    patched = sum(data[o:o + len(new)] == new for o, _, new in sites)
    if original == len(sites):
        return "original", sites
    if patched == len(sites):
        return "patched", sites
    raise PatchError(f"état partiel ou inconnu ({original} sites d'origine, {patched} patchés sur "
                     f"{len(sites)}) : restaurer Wow.exe.bak ou un Wow.exe 3.3.5a d'origine")


def write_atomic(path, data):
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        shutil.copymode(path, tmp)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def apply(path, restore=False, check=False):
    """Retourne l'état final ("original"/"patched")."""
    data = bytearray(path.read_bytes())
    current, sites = state(data)
    wanted = "original" if restore else "patched"
    if check or current == wanted:
        return current
    if not restore:
        backup = path.with_name(path.name + ".bak")
        if not backup.exists():
            shutil.copy2(path, backup)
            print(f"Sauvegarde : {backup}")
    for offset, old, new in sites:
        data[offset:offset + 4] = old if restore else new
    write_atomic(path, bytes(data))
    if state(path.read_bytes())[0] != wanted:
        raise PatchError("vérification après écriture échouée")
    return wanted


def default_exe():
    try:
        cfg = json.loads((ROOT / "merge-config.json").read_text(encoding="utf-8"))
        candidate = Path(cfg["mpq_output"]).parent.parent / "Wow.exe"
        if candidate.is_file():
            return candidate
    except (OSError, KeyError, TypeError, ValueError):
        pass
    return Path("Wow.exe")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("exe", nargs="?", type=Path, help="chemin de Wow.exe")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="affiche l'état sans modifier le fichier")
    mode.add_argument("--restore", action="store_true", help="remet les octets d'origine")
    args = ap.parse_args()
    exe = args.exe or default_exe()
    if not exe.is_file():
        sys.exit(f"Wow.exe introuvable : {exe}")
    try:
        before = state(exe.read_bytes())[0]
        after = apply(exe, restore=args.restore, check=args.check)
    except PatchError as exc:
        sys.exit(f"{exe} : {exc}")
    except PermissionError as exc:
        sys.exit(f"{exe} : écriture refusée ({exc}) ; fermer World of Warcraft puis relancer")
    labels = {"original": "d'origine (tableau limité à 22 races)",
              "patched": f"patché (tableau de {NEW_RACES} races en 0x{NEW_TABLE:08X})"}
    if before == after:
        print(f"{exe} : déjà {labels[after]}")
    else:
        print(f"{exe} : {labels[before]} -> {labels[after]}")


if __name__ == "__main__":
    run_logged(main, __file__)
