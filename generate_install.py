#!/usr/bin/env python3
"""Generate INSTALL.md from the merge configuration and effective client DBCs."""
import argparse
import json
import re
from pathlib import Path

from execution_log import run_logged
from merge_races import CLASS_IDS, Dbc, SIDE_VAL, ci_find, race_classes, race_name_ids


ROOT = Path(__file__).resolve().parent
NATIVE_SYMBOLS = {
    1: "HUMAN", 2: "ORC", 3: "DWARF", 4: "NIGHTELF", 5: "UNDEAD_PLAYER",
    6: "TAUREN", 7: "GNOME", 8: "TROLL", 9: "GOBLIN", 10: "BLOODELF",
    11: "DRAENEI", 12: "FEL_ORC", 13: "NAGA", 14: "BROKEN", 15: "SKELETON",
    16: "VRYKUL", 17: "TUSKARR", 18: "FOREST_TROLL", 19: "TAUNKA",
    20: "NORTHREND_SKELETON", 21: "ICE_TROLL",
}


def load_races(cfg, root):
    if "allowed_classes" in cfg:
        raise ValueError("allowed_classes doit etre defini par race, pas globalement")
    ceiling = cfg.get("max_race_id", 32)
    if type(ceiling) is not int or not 1 <= ceiling <= 32:
        raise ValueError("max_race_id doit etre compris entre 1 et 32")
    dbs = {}
    for name in ("ChrRaces", "CharBaseInfo"):
        rel = f"DBFilesClient/{name}.dbc"
        path = ci_find(root / cfg["output"], rel) or ci_find(root / cfg["base"], rel)
        if path is None:
            raise FileNotFoundError(f"{rel} absent ; executer merge_races.py avant la generation")
        dbs[name] = Dbc(path)
    chr_db = dbs["ChrRaces"]
    if chr_db.rs < 14 * 4 or dbs["CharBaseInfo"].rs < 2:
        raise ValueError("Format des DBC de races incompatible")
    classes = {}
    for row in dbs["CharBaseInfo"].recs:
        rid, cid = row[:2]
        if not 1 <= rid <= ceiling or cid not in CLASS_IDS.values():
            raise ValueError(f"CharBaseInfo : combinaison race/classe invalide {rid}/{cid}")
        classes.setdefault(rid, set()).add(cid)
    if not classes:
        raise ValueError("CharBaseInfo ne contient aucune race jouable")
    imported = {}
    for rc in cfg["races"]:
        rid = rc["target"]
        if type(rid) is not int or rid in imported or rid not in classes:
            raise ValueError(f"ID cible absent ou duplique : {rid!r} ; regenerer la fusion")
        if set(race_classes(rc, sorted(classes[rid]))) != classes[rid]:
            raise ValueError(f"{rc['name']} : classes differentes des DBC ; regenerer la fusion")
        imported[rid] = rc
    races = []
    for row in chr_db.recs:
        rid = chr_db.u32(row, 0)
        if rid not in classes:
            continue
        token = chr_db.s(chr_db.u32(row, 11))
        rc = imported.get(rid, {})
        side = chr_db.u32(row, 13)
        faction = next((name for name, value in SIDE_VAL.items() if value == side), None)
        if faction is None or ("faction" in rc and rc["faction"] != faction):
            raise ValueError(f"Race {rid} : faction invalide ou differente ; regenerer la fusion")
        name = rc.get("name", token)
        symbol = (None if rc else NATIVE_SYMBOLS.get(rid)) or re.sub(
            r"[^A-Z0-9_]+", "_", name.replace("'", "").upper()).strip("_")
        if not symbol or not re.fullmatch(r"[A-Z][A-Z0-9_]*", symbol):
            raise ValueError(f"Race {rid} : nom C++ invalide {name!r}")
        races.append({"id": rid, "name": name, "symbol": f"RACE_{symbol}",
                      "faction": faction, "classes": sorted(classes[rid]),
                      "donor": rc.get("outfit_from"), "parent": None})
    if len(races) != len(classes) or len({r["id"] for r in races}) != len(races):
        raise ValueError("ChrRaces : races jouables absentes ou dupliquees")
    if len({r["symbol"] for r in races}) != len(races):
        raise ValueError("Noms de constantes C++ en collision")
    names = {r["id"]: r["name"] for r in races}
    by_id = {r["id"]: r for r in races}
    for index, group in enumerate(cfg.get("glue", {}).get("race_variants", [])):
        ids = race_name_ids(classes, names, group, f"glue.race_variants[{index}]")
        if len(ids) < 2 or len({by_id[rid]["faction"] for rid in ids}) != 1:
            raise ValueError("Un groupe de variantes doit contenir au moins deux races de meme faction")
        for rid in ids[1:]:
            if by_id[rid]["parent"] is not None:
                raise ValueError(f"Race {rid} : variante declaree plusieurs fois")
            by_id[rid]["parent"] = ids[0]
    return sorted(races, key=lambda r: r["id"])


def race_mask(races):
    return sum(1 << (r["id"] - 1) for r in races)


def render_install(races):
    symbols = {rid: f"RACE_{name}" for rid, name in NATIVE_SYMBOLS.items()}
    symbols.update({r["id"]: r["symbol"] for r in races})
    maximum = max(symbols) + 1
    playable_ids = {r["id"] for r in races}
    unused_native_slots = [
        (rid, f"RACE_{name}") for rid, name in sorted(NATIVE_SYMBOLS.items())
        if rid not in playable_ids
    ]
    unused_native_ids = {rid for rid, _ in unused_native_slots}
    alliance = [r for r in races if r["faction"] == "Alliance"]
    horde = [r for r in races if r["faction"] == "Horde"]
    class_names = {cid: name for name, cid in CLASS_IDS.items()}
    enum = ["enum Races", "{", "    RACE_NONE = 0,"]
    enum += [
        f"    {symbol:<26} = {rid},"
        + (" // slot libre, non jouable" if rid in unused_native_ids else "")
        for rid, symbol in sorted(symbols.items())
    ]
    enum += ["};", "", f"#define MAX_RACES {maximum}"]
    masks = []
    for key, group in (("ALL_PLAYABLE", races), ("ALLIANCE", alliance), ("HORDE", horde)):
        masks.append(f"#define RACEMASK_{key} 0x{race_mask(group):08X}u")
    masks += [
        "",
        'static_assert(MAX_RACES <= 33, "Race masks support IDs 1..32 only");',
        'static_assert((RACEMASK_ALLIANCE & RACEMASK_HORDE) == 0u, "Overlapping factions");',
        'static_assert((RACEMASK_ALLIANCE | RACEMASK_HORDE) == RACEMASK_ALL_PLAYABLE,',
        '              "Incomplete faction masks");',
    ]
    helpers = [
        "inline bool IsReforgePlayableRace(uint32 race)",
        "{",
        "    if (race == 0u || race >= MAX_RACES)",
        "        return false;",
        "    return (RACEMASK_ALL_PLAYABLE & (uint32(1) << (race - 1u))) != 0u;",
        "}",
        "",
        "inline bool IsReforgeRaceClassAllowed(uint32 race, uint32 classId)",
        "{",
        "    if (!IsReforgePlayableRace(race) || classId == 0u || classId > 11u)",
        "        return false;",
        "    uint32 classMask = 0u;",
        "    switch (race)",
        "    {",
    ]
    for r in races:
        mask = sum(1 << (cid - 1) for cid in r["classes"])
        helpers.append(f"        case {r['symbol']}: classMask = 0x{mask:08X}u; break;")
    helpers += [
        "        default: return false;",
        "    }",
        "    return (classMask & (uint32(1) << (classId - 1u))) != 0u;",
        "}",
    ]
    lines = [
        "# Integration serveur des races", "",
        "> Genere par `generate_install.py`. Ne pas modifier a la main.", "",
        "Base : [README.md](README.md), [merge-config.json](merge-config.json) et DBC "
        "effectifs de la fusion (patch differentiel, puis base HD pour les fichiers herites).",
        "Les DBC doivent etre regeneres apres toute modification de configuration.", "",
        "```powershell", "python generate_install.py", "```", "",
        "La pipeline `run_extract.bat` regenere ce guide apres la fusion. "
        "Le generateur ne modifie ni le serveur, ni ses bases SQL, ni Wow.exe.", "",
        "## 1. Perimetre et IDs", "",
        f"**{len(races)} races/variantes jouables : {len(alliance)} Alliance, "
        f"{len(horde)} Horde.** Les variantes utilisent une vraie race serveur, "
        "pas un simple morph de leur race parente. Conserver leur ID dans les personnages ; "
        "le ramener a celui du parent perdrait le choix de modele.", "",
        "Le code ci-dessous cible les concepts TrinityCore 3.3.5 du README. "
        "Le core cible (notamment ezrothcore/AzerothCore) n'est pas present ici : "
        "adapter les emplacements et API a sa revision. Ce guide n'est pas un patch "
        "serveur automatiquement applicable, ni une certification de compatibilite.", "",
        "| ID final | Constante | Faction | Variante de | Classes (IDs) | Donneur de tenue client |",
        "|---|---|---|---|---|---|",
    ]
    for r in races:
        lines.append(f"| {r['id']} | `{r['symbol']}` | {r['faction']} | "
                     f"{r['parent'] or '-'} | {', '.join(map(str, r['classes']))} | "
                     f"{r['donor'] or '-'} |")
    if unused_native_slots:
        slots = ", ".join(f"ID {rid} (`{symbol}`)" for rid, symbol in unused_native_slots)
        lines += [
            "",
            "**Slots natifs non utilisés et remplaçables :** " + slots + ".",
            "Ils restent dans l'enum comme constantes non jouables ; une nouvelle race "
            "peut réutiliser ces IDs après remplacement de toutes les références client "
            "et serveur correspondantes.",
        ]
    lines += [
        "", "Classes : " + ", ".join(f"{cid} = {name}" for cid, name in sorted(class_names.items())) + ".",
        "", "Le donneur `outfit_from` ne definit QUE la tenue client. `server_data_from` "
        "choisit la race WotLK dont sont copies les statistiques et les competences/sorts "
        "raciaux. `server_start_from` choisit la race dont sont copies les lieux de depart. "
        "Si cette race ne possede pas la classe, ses coordonnees de depart Warrior sont "
        "utilisees pour cette classe. `server_actions_from` choisit la race dont sont "
        "copiees les barres d'actions initiales et utilise par defaut le donneur de depart "
        "effectif. Ces donneurs acceptent les noms anglais, les anciens IDs numeriques et "
        "des remplacements par classe. Le donneur d'actions doit posseder la classe. Ce SQL "
        "ne cree pas les entrees Spell.dbc manquantes.", "",
        "## 2. SharedDefines.h : enum et bornes", "",
        "Fusionner cette definition avec `enum Races` et remplacer l'ancien `MAX_RACES` "
        "(ne pas ajouter une seconde definition). Conserver les annotations EnumUtils "
        "requises par votre core et regenerer ses metadonnees d'enum si necessaire. "
        "Les constantes PNJ natives sont conservees ; elles ne deviennent pas jouables.", "",
        "```cpp", *enum, "```", "",
        "`MAX_RACES` est une borne exclusive pour les tableaux indexes par ID, "
        "pas le nombre de portraits ni de races jouables. Auditer tableaux, boucles, "
        "validations et conversions qui conservaient la borne 12/22.", "",
        "## 3. Masques de races et factions", "",
        "Remplacer les definitions existantes, en conservant imperativement le suffixe "
        "`u` : l'ID 32 occupe le bit 31. Ne pas utiliser `1 << 32`, "
        "`(1 << MAX_RACES) - 1`, ni des masques stockes dans un entier signe 32 bits.", "",
        "```cpp", *masks, "```", "",
        "Dans les chemins qui construisent encore un masque a partir d'un ID, utiliser "
        "`uint32(1) << (race - 1u)` seulement apres validation de l'ID entre 1 et 32. "
        "Une colonne SQL signee peut representer -1 comme sentinelle « toutes races » : "
        "auditer sa conversion sans remplacer aveuglement cette sentinelle.", "",
        "Si votre core calcule la faction par masques, ces definitions suffisent a ce "
        "calcul. S'il utilise un switch (par exemple `Player::TeamForRace`), ajouter "
        "chaque constante au groupe Alliance/Horde correspondant au tableau. "
        "Ne pas deduire la faction de l'ID ou de la race donneuse du modele.", "",
        "## 4. Validation race/classe", "",
        "Placer ces fonctions dans un header serveur, apres les definitions ci-dessus. "
        "`uint32` est le type entier non signe 32 bits du core.", "",
        "```cpp", *helpers, "```", "",
        "Dans le gestionnaire de creation de personnage, avant toute indexation par race "
        "ou classe, refuser une requete si "
        "`!IsReforgeRaceClassAllowed(race, classId)`, avec le code d'erreur et la "
        "journalisation habituels du core. Adapter les noms de variables a sa signature. "
        "Ce controle complete, sans les supprimer, les controles existants : "
        "DBC, PlayerInfo/SQL, extension du compte, classes heroique, limites de compte, "
        "noms, sexe et options de personnalisation.", "",
        "Auditer aussi les validations a la connexion, les changements de race/faction "
        "et les restrictions de creation. Les classes activees cote client ne creent "
        "pas automatiquement les donnees ni les capacites correspondantes cote serveur.", "",
        "## 5. DBC, SQL et donnees de jeu indispensables", "",
        "1. Deployer les DBC effectifs de la meme generation dans le repertoire DBC "
        "du serveur. Le patch est differentiel : un DBC absent du patch doit venir "
        "de la base HD configuree, pas d'une ancienne extraction. Voir la liste des "
        "tables dans le README et le `race-mapping.json` du dossier de sortie.",
        "2. `python generate_server_sql.py` genere le SQL AzerothCore configure dans "
        "`server_sql_output`. Il copie statistiques et competences/sorts raciaux depuis "
        "`server_data_from`, positions depuis `server_start_from` et barres d'actions depuis "
        "`server_actions_from` (ou le donneur de depart effectif par defaut). Verifier le "
        "SQL, sauvegarder la base, puis l'appliquer a la base world. Le script "
        "`server-races-cleanup.sql` genere a cote supprime ces lignes pour revenir en arriere. "
        "Le generateur ne remplit pas `player_levelstats` et ne cree aucun sort absent "
        "des DBC serveur.",
        "3. Completer explicitement `player_levelstats`, les classes Death Knight "
        "(zone, niveau, sorts et progression de depart), les langues Commun/Orc, "
        "les donnees DBC de sorts raciaux et les autres adaptations propres au core. "
        "Les descriptions `abilities` du client ne donnent aucun sort.",
        "4. Verifier les masques de race des sorts, objets, quetes, reputations et "
        "competences. Ne pas elargir tous les masques globalement : chaque restriction "
        "a une intention de gameplay. Les nouvelles races druides/chamanes/paladins "
        "necessitent aussi les formes, totems et montures appropries dans le core.",
        "5. Coordonner la migration des anciens IDs avec les personnages existants. "
        "Ne pas renumeroter une base de personnages en production sans sauvegarde "
        "et plan de migration ; le generateur n'en effectue aucune.", "",
        "## 6. Compilation et recette", "",
        "- Recompiler le core et ses outils/generateurs requis par la revision ; "
        "resoudre les switch exhaustifs et les tableaux a taille fixe.",
        "- Installer la base HD et le MPQ differentiel correspondant, fermer le client "
        "puis appliquer `patch_wow_exe.py` au build compatible. L'extension du cache "
        "client est distincte du `MAX_RACES` serveur ; ne pas modifier la limite "
        "de masque 32 bits pour les confondre.",
        "- Verifier les logs de chargement DBC/PlayerInfo et creer chaque combinaison "
        "race/classe autorisee, dans les deux sexes disponibles. Tester les variantes, "
        "deconnexion/reconnexion et sauvegarde de la personnalisation.",
        "- Tester aussi des requetes invalides (race 0, PNJ, ID > 32, classe 10 ou "
        "interdite) : rejet propre, sans acces hors limites.",
        "- Verifier faction, langues, depart, equipement, raciaux, transformations, "
        "montures, selection de personnage et changements de race/faction.", "",
        "**Limite de validation :** les blocs generes peuvent etre compiles de facon "
        "isolee, mais seul un build et un test sur votre core avec ses DBC/SQL "
        "peuvent valider l'integration serveur complete.", "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ROOT / "merge-config.json")
    args = parser.parse_args()
    cfg_path = args.config.resolve()
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    races = load_races(cfg, cfg_path.parent)
    destination = ROOT / "INSTALL.md"
    destination.write_text(render_install(races), encoding="utf-8")
    print(f"Guide genere : {destination} ({len(races)} races et variantes)")


if __name__ == "__main__":
    run_logged(main, __file__)
