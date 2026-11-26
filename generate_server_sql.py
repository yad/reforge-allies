#!/usr/bin/env python3
"""Generate AzerothCore race setup SQL from existing race data."""

import argparse
import json
import re
import struct
from pathlib import Path


CLASS_IDS = {
    "Warrior": 1,
    "Paladin": 2,
    "Hunter": 3,
    "Rogue": 4,
    "Priest": 5,
    "Death Knight": 6,
    "Shaman": 7,
    "Mage": 8,
    "Warlock": 9,
    "Druid": 11,
}

BASE_RACE_CLASSES = {
    1: {1, 2, 4, 5, 6, 8, 9},
    2: {1, 3, 4, 6, 7, 9},
    3: {1, 2, 3, 4, 5, 6},
    4: {1, 3, 4, 5, 6, 11},
    5: {1, 4, 5, 6, 8, 9},
    6: {1, 3, 6, 7, 11},
    7: {1, 4, 6, 8, 9},
    8: {1, 3, 4, 5, 6, 7, 8},
    10: {2, 3, 4, 5, 6, 8, 9},
    11: {1, 2, 3, 5, 6, 7, 8},
}

BASE_RACE_IDS = {
    "Human": 1,
    "Orc": 2,
    "Dwarf": 3,
    "Night Elf": 4,
    "Undead": 5,
    "Tauren": 6,
    "Gnome": 7,
    "Troll": 8,
    "Blood Elf": 10,
    "Draenei": 11,
}

BASE_RACE_NAMES = {race_id: name for name, race_id in BASE_RACE_IDS.items()}

# (skill_id, spell_id) des langues par race de base WotLK (3.3.5a)
BASE_RACE_LANGUAGES = {
    1: [(98, 668)],                 # Human: Common
    2: [(109, 669)],                # Orc: Orcish
    3: [(98, 668), (111, 672)],     # Dwarf: Common, Dwarvish
    4: [(98, 668), (113, 671)],     # Night Elf: Common, Darnassian
    5: [(109, 669), (673, 17737)],  # Undead: Orcish, Gutterspeak
    6: [(109, 669), (115, 670)],    # Tauren: Orcish, Taurahe
    7: [(98, 668), (313, 7340)],    # Gnome: Common, Gnomish
    8: [(109, 669), (315, 7341)],   # Troll: Orcish, Troll
    10: [(109, 669), (137, 813)],   # Blood Elf: Orcish, Thalassian
    11: [(98, 668), (759, 29932)],  # Draenei: Common, Draenei
}

ALL_LANGUAGE_SKILLS = {
    skill for langs in BASE_RACE_LANGUAGES.values() for skill, _ in langs
}
ALL_LANGUAGE_SPELLS = {
    spell for langs in BASE_RACE_LANGUAGES.values() for _, spell in langs
}
# Langue de faction -> race de base qui ne parle qu'elle (Human / Orc).
FACTION_LANGUAGE_DONORS = {(98, 668): 1, (109, 669): 2}

MAX_RACE_ID = 32

# (table, column, signed): world tables restricting content to a race mask.
# Extended races get the bit of their reference (starting) race so they can
# take the same quests, gossip, items and area auras.
RACE_MASK_COLUMNS = (
    ("quest_template", "AllowableRaces", False),
    ("item_template", "AllowableRace", True),
    ("spell_area", "racemask", False),
    ("mail_level_reward", "raceMask", False),
)
CONDITION_RACE_TYPE = 16

# Skills, languages and racial spells are not in SQL: the server reads them from
# SkillRaceClassInfo/SkillLineAbility, whose race masks must include the new race.
# The *_dbc world tables override DBC rows by ID.
SERVER_SQL_DIR = Path(__file__).with_name("server-sql")
DEFAULT_DBC_DIR = "04-Merge/patch-Z.mpq/DBFilesClient"
SKILL_TABLES = (
    # (dbc file, world table, race mask column index, skill/spell column index, language id set)
    ("SkillRaceClassInfo", "skillraceclassinfo_dbc", 2, 1, ALL_LANGUAGE_SKILLS),
    ("SkillLineAbility", "skilllineability_dbc", 3, 2, ALL_LANGUAGE_SPELLS),
)
ALL_RACES = {0, -1}


def _table_columns(table):
    text = (SERVER_SQL_DIR / f"{table}.sql").read_text(encoding="utf-8")
    body = text.split(f"CREATE TABLE `{table}` (", 1)[1].split(
        "\n) ENGINE", 1
    )[0]
    return re.findall(r"^\s*`(\w+)` int", body, re.M)


def faction_donor(reference_race):
    """Human ou Orc, selon la faction de la race de départ."""
    return next(
        donor
        for language, donor in FACTION_LANGUAGE_DONORS.items()
        if language in BASE_RACE_LANGUAGES[reference_race]
    )


def race_languages(racial_source, reference_race):
    """Langue de faction (server_start_from) + langue raciale (server_data_from)."""
    faction = BASE_RACE_LANGUAGES[faction_donor(reference_race)]
    racial = [
        language
        for language in BASE_RACE_LANGUAGES[racial_source]
        if language not in FACTION_LANGUAGE_DONORS
    ]
    return faction + racial


def read_dbc_rows(path):
    data = Path(path).read_bytes()
    if len(data) < 20:
        raise ValueError(f"{path}: fichier DBC trop court")

    magic, count, fields, record_size, _ = struct.unpack("<4s4I", data[:20])
    if magic != b"WDBC" or record_size != fields * 4:
        raise ValueError(f"{path}: DBC inattendu")

    expected_size = 20 + count * record_size
    if len(data) < expected_size:
        raise ValueError(f"{path}: fichier DBC tronqué")

    return [
        struct.unpack(
            f"<{fields}i",
            data[20 + i * record_size:20 + (i + 1) * record_size],
        )
        for i in range(count)
    ]


def _signed(mask):
    return mask - (1 << 32) if mask >= 1 << 31 else mask


def compute_skill_overrides(races, dbc_dir):
    """Rows (with the final race mask) whose mask must gain the new races' bits."""
    result = {}
    # Toutes les lignes de langue : leurs anciens overrides doivent être purgés.
    language_ids = {}

    for dbc_name, table, mask_col, id_col, lang_ids in SKILL_TABLES:
        path = Path(dbc_dir) / f"{dbc_name}.dbc"
        rows = read_dbc_rows(path)
        columns = _table_columns(table)

        if rows and len(columns) != len(rows[0]):
            raise ValueError(
                f"{table}: {len(columns)} colonnes SQL pour "
                f"{len(rows[0])} champs DBC"
            )

        changed = []
        for row in rows:
            mask = row[mask_col]
            if mask in ALL_RACES:
                continue

            is_language = row[id_col] in lang_ids
            if is_language:
                language_ids.setdefault(table, []).append(row[0])
            new_mask = mask & 0xFFFFFFFF

            for race in races:
                donor = race["racial_source"]
                if is_language:
                    # La race copie un donneur qui parle la langue, ou à
                    # défaut celui de sa faction (qui ne la parle pas).
                    spoken = {
                        language[id_col == 2]
                        for language in BASE_RACE_LANGUAGES[donor]
                        if language not in FACTION_LANGUAGE_DONORS
                    }
                    if row[id_col] not in spoken:
                        donor = faction_donor(race["reference_race"])

                bit = 1 << (race["target"] - 1)
                if (mask >> (donor - 1)) & 1:
                    new_mask |= bit
                elif is_language:
                    new_mask &= ~bit

            if new_mask != (mask & 0xFFFFFFFF):
                changed.append(
                    (
                        row[0],
                        row[:mask_col]
                        + (_signed(new_mask),)
                        + row[mask_col + 1:],
                    )
                )

        result[table] = (columns, changed, language_ids.get(table, []))

    return result


def _skill_override_sql(overrides):
    lines = []

    for table, (columns, rows, language_ids) in overrides.items():
        purged = sorted({*language_ids, *(row_id for row_id, _ in rows)})
        if not purged:
            continue

        names = ", ".join(f"`{column}`" for column in columns)
        ids = ", ".join(str(row_id) for row_id in purged)

        lines.append(
            f"-- {table}: race masks extended with the donor races "
            "(skills, languages, racial spells)."
        )
        lines.append(f"DELETE FROM `{table}` WHERE `ID` IN ({ids});")
        if not rows:
            lines.append("")
            continue
        lines.append(f"INSERT INTO `{table}` ({names}) VALUES")
        lines.append(
            ",\n".join(
                "(" + ", ".join(str(value) for value in row) + ")"
                for _, row in rows
            )
            + ";"
        )
        lines.append("")

    return lines


def _skill_cleanup_sql(overrides):
    lines = []

    for table, (_, rows, language_ids) in overrides.items():
        purged = sorted({*language_ids, *(row_id for row_id, _ in rows)})
        if purged:
            ids = ", ".join(str(row_id) for row_id in purged)
            lines.append(f"DELETE FROM `{table}` WHERE `ID` IN ({ids});")

    return lines


def _validate_race_id(value, label, max_race_id=MAX_RACE_ID):
    if type(value) is not int or not 1 <= value <= max_race_id:
        raise ValueError(
            f"{label} doit être un entier entre 1 et {max_race_id}"
        )
    return value


def _validate_source_race(value, label):
    if isinstance(value, str):
        if value not in BASE_RACE_IDS:
            raise ValueError(
                f"{label} doit être un nom de race WotLK reconnu: "
                f"{', '.join(BASE_RACE_IDS)}"
            )
        return BASE_RACE_IDS[value]

    if type(value) is int and value in BASE_RACE_CLASSES:
        return value

    raise ValueError(
        f"{label} doit être un nom de race WotLK reconnu "
        "(ou un ancien ID valide: 1–8, 10 ou 11)"
    )


def resolve_races(config):
    configured_races = config.get("races")
    if not isinstance(configured_races, list) or not configured_races:
        raise ValueError("races doit être une liste non vide")

    max_race_id = config.get("max_race_id", MAX_RACE_ID)
    if type(max_race_id) is not int or not 1 <= max_race_id <= MAX_RACE_ID:
        raise ValueError(
            f"max_race_id doit être un entier entre 1 et {MAX_RACE_ID}"
        )

    resolved = []
    seen_targets = set()

    for race in configured_races:
        if not isinstance(race, dict):
            raise ValueError("chaque entrée de races doit être un objet")

        name = race.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("chaque race doit avoir un nom non vide")

        target = _validate_race_id(
            race.get("target"), f"{name}.target", max_race_id
        )
        if target in seen_targets:
            raise ValueError(f"{name}: ID cible {target} déjà utilisé")
        seen_targets.add(target)

        configured_classes = race.get("allowed_classes")
        if not isinstance(configured_classes, list) or not configured_classes:
            raise ValueError(
                f"{name}.allowed_classes doit être une liste non vide"
            )
        if any(
            not isinstance(class_name, str) or class_name not in CLASS_IDS
            for class_name in configured_classes
        ):
            raise ValueError(
                f"{name}.allowed_classes contient une classe inconnue"
            )
        if len(set(configured_classes)) != len(configured_classes):
            raise ValueError(
                f"{name}.allowed_classes contient des doublons"
            )

        data_source = race.get("server_data_from")
        legacy_start_sources = {}

        if type(data_source) is int or isinstance(data_source, str):
            racial_source = _validate_source_race(
                data_source, f"{name}.server_data_from"
            )
        elif isinstance(data_source, dict):
            unexpected_keys = set(data_source) - {"race", "classes"}
            if unexpected_keys:
                raise ValueError(
                    f"{name}.server_data_from contient des clés inconnues: "
                    f"{sorted(unexpected_keys)}"
                )

            racial_source = _validate_source_race(
                data_source.get("race"),
                f"{name}.server_data_from.race",
            )
            legacy_start_sources = data_source.get("classes", {})
            if not isinstance(legacy_start_sources, dict):
                raise ValueError(
                    f"{name}.server_data_from.classes doit être un objet"
                )
        else:
            raise ValueError(
                f"{name}.server_data_from doit être un nom de race "
                "ou un ancien ID"
            )

        if "server_start_from" not in race:
            starting_source = racial_source
            starting_sources = legacy_start_sources
        else:
            if legacy_start_sources:
                raise ValueError(
                    f"{name}: déplacer les anciens donneurs de classes de "
                    "server_data_from vers server_start_from.classes"
                )

            start_data = race["server_start_from"]
            if type(start_data) is int or isinstance(start_data, str):
                starting_source = _validate_source_race(
                    start_data, f"{name}.server_start_from"
                )
                starting_sources = {}
            elif isinstance(start_data, dict):
                unexpected_keys = set(start_data) - {"race", "classes"}
                if unexpected_keys:
                    raise ValueError(
                        f"{name}.server_start_from contient des clés "
                        f"inconnues: {sorted(unexpected_keys)}"
                    )

                starting_source = _validate_source_race(
                    start_data.get("race"),
                    f"{name}.server_start_from.race",
                )
                starting_sources = start_data.get("classes", {})
                if not isinstance(starting_sources, dict):
                    raise ValueError(
                        f"{name}.server_start_from.classes doit être un objet"
                    )
            else:
                raise ValueError(
                    f"{name}.server_start_from doit être un nom de race, "
                    "un ancien ID ou un objet race/classes"
                )

        action_default_source = None
        action_sources = {}

        if "server_actions_from" in race:
            action_data = race["server_actions_from"]

            if type(action_data) is int or isinstance(action_data, str):
                action_default_source = _validate_source_race(
                    action_data, f"{name}.server_actions_from"
                )
            elif isinstance(action_data, dict):
                unexpected_keys = set(action_data) - {"race", "classes"}
                if unexpected_keys:
                    raise ValueError(
                        f"{name}.server_actions_from contient des clés "
                        f"inconnues: {sorted(unexpected_keys)}"
                    )

                action_default_source = _validate_source_race(
                    action_data.get("race"),
                    f"{name}.server_actions_from.race",
                )
                action_sources = action_data.get("classes", {})
                if not isinstance(action_sources, dict):
                    raise ValueError(
                        f"{name}.server_actions_from.classes doit être un objet"
                    )
            else:
                raise ValueError(
                    f"{name}.server_actions_from doit être un nom de race, "
                    "un ancien ID ou un objet race/classes"
                )

        unknown_overrides = set(starting_sources) - set(configured_classes)
        if unknown_overrides:
            raise ValueError(
                f"{name}.server_start_from.classes référence des classes "
                f"non autorisées: {sorted(unknown_overrides)}"
            )

        unknown_action_overrides = (
            set(action_sources) - set(configured_classes)
        )
        if unknown_action_overrides:
            raise ValueError(
                f"{name}.server_actions_from.classes référence des classes "
                f"non autorisées: {sorted(unknown_action_overrides)}"
            )

        classes = []
        for class_name in sorted(configured_classes, key=CLASS_IDS.get):
            class_id = CLASS_IDS[class_name]

            source = _validate_source_race(
                starting_sources.get(class_name, starting_source),
                f"{name}.server_start_from.classes.{class_name}",
            )
            action_source = _validate_source_race(
                action_sources.get(
                    class_name,
                    action_default_source
                    if action_default_source is not None
                    else source,
                ),
                f"{name}.server_actions_from.classes.{class_name}",
            )

            if class_id not in BASE_RACE_CLASSES[action_source]:
                raise ValueError(
                    f"{name}: la race source "
                    f"{BASE_RACE_NAMES[action_source]} ne permet pas "
                    f"{class_name}; définir un remplacement dans "
                    "server_actions_from.classes"
                )

            classes.append(
                {
                    "id": class_id,
                    "source": source,
                    "action_source": action_source,
                }
            )

        resolved.append(
            {
                "name": name,
                "target": target,
                "racial_source": racial_source,
                "reference_race": starting_source,
                "classes": classes,
            }
        )

    return resolved


def _mask_update(table, column, signed, add_mask, source_mask=None):
    """UPDATE that adds (source_mask given) or removes add_mask from a race mask column."""
    col = f"`{column}`"

    if source_mask is None:
        value = f"({col} & 4294967295 & ~{add_mask})"
        guard = f"({col} & {add_mask}) <> 0"
    else:
        value = f"(({col} & 4294967295) | {add_mask})"
        guard = (
            f"({col} & {source_mask}) <> 0 "
            f"AND ({col} & {add_mask}) = 0"
        )

    if signed:
        value = (
            f"IF({value} >= 2147483648, "
            f"{value} - 4294967296, {value})"
        )
        guard = f"{col} <> -1 AND {guard}"

    return [
        f"UPDATE IGNORE `{table}` SET {col} = {value}",
        f"WHERE {guard};",
        "",
    ]


def _condition_update(add_mask, source_mask=None):
    lines = _mask_update(
        "conditions", "ConditionValue1", False, add_mask, source_mask
    )
    lines[1] = (
        f"WHERE ConditionTypeOrReference = {CONDITION_RACE_TYPE} AND "
        + lines[1][len("WHERE "):]
    )
    return lines


def generate_sql(races, skill_overrides=None):
    lines = [
        "-- Generated by generate_server_sql.py from merge-config.json.",
        "-- Review the selected donor races and deploy matching server DBCs before applying.",
        "",
    ]

    excluded_skills_sql = ", ".join(
        str(skill) for skill in sorted(ALL_LANGUAGE_SKILLS)
    )
    excluded_spells_sql = ", ".join(
        str(spell) for spell in sorted(ALL_LANGUAGE_SPELLS)
    )

    for race in races:
        target = race["target"]
        racial_source = race["racial_source"]
        reference_race = race["reference_race"]
        target_mask = 1 << (target - 1)
        source_mask = 1 << (racial_source - 1)
        reference_mask = 1 << (reference_race - 1)
        languages = race_languages(racial_source, reference_race)
        sql_name = race["name"].replace("'", "''")

        lines.extend(
            [
                f"-- Race {target}: racial data from race {racial_source}; "
                f"starting data from race {reference_race}.",
                "DELETE FROM player_race_stats",
                f"WHERE Race = {target};",
                "",
                "INSERT INTO player_race_stats",
                "    (Race, Strength, Agility, Stamina, Intellect, Spirit)",
                "SELECT",
                f"    {target}, Strength, Agility, Stamina, Intellect, Spirit",
                "FROM player_race_stats",
                f"WHERE Race = {racial_source};",
                "",
                "DELETE FROM playercreateinfo",
                f"WHERE race = {target};",
                "",
            ]
        )

        for class_info in race["classes"]:
            class_id = class_info["id"]
            source = class_info["source"]
            position_class_id = (
                class_id
                if class_id in BASE_RACE_CLASSES[source]
                else CLASS_IDS["Warrior"]
            )

            lines.extend(
                [
                    "INSERT INTO playercreateinfo",
                    "    (race, class, map, zone, position_x, position_y, position_z, orientation)",
                    "SELECT",
                    f"    {target}, {class_id}, map, zone, position_x, position_y, position_z, orientation",
                    "FROM playercreateinfo",
                    f"WHERE race = {source} AND class = {position_class_id};",
                    "",
                ]
            )

        lines.extend(
            [
                "DELETE FROM playercreateinfo_action",
                f"WHERE race = {target};",
                "",
            ]
        )

        for class_info in race["classes"]:
            class_id = class_info["id"]
            source = class_info["action_source"]

            lines.extend(
                [
                    "INSERT INTO playercreateinfo_action",
                    "    (race, class, button, action, type)",
                    "SELECT",
                    f"    {target}, class, button, action, type",
                    "FROM playercreateinfo_action",
                    f"WHERE race = {source} AND class = {class_id};",
                    "",
                ]
            )

        lines.extend(
            [
                "DELETE FROM playercreateinfo_skills",
                f"WHERE raceMask = {target_mask};",
                "",
                "INSERT INTO playercreateinfo_skills",
                "    (raceMask, classMask, skill, rank, comment)",
                "SELECT",
                f"    {target_mask}, classMask, skill, rank, comment",
                "FROM playercreateinfo_skills",
                f"WHERE (raceMask & {source_mask}) <> 0 "
                f"AND skill NOT IN ({excluded_skills_sql});",
                "",
                "INSERT INTO playercreateinfo_skills",
                "    (raceMask, classMask, skill, rank, comment)",
                "VALUES",
                ",\n".join(
                    f"    ({target_mask}, 0, {skill_id}, 300, "
                    f"'{sql_name} - Language')"
                    for skill_id, _ in languages
                )
                + ";",
                "",
                "DELETE FROM playercreateinfo_spell_custom",
                f"WHERE racemask = {target_mask};",
                "",
                "INSERT INTO playercreateinfo_spell_custom",
                "    (racemask, classmask, Spell, Note)",
                "SELECT",
                f"    {target_mask}, classmask, Spell, Note",
                "FROM playercreateinfo_spell_custom",
                f"WHERE (racemask & {source_mask}) <> 0 "
                f"AND Spell NOT IN ({excluded_spells_sql});",
                "",
                "INSERT INTO playercreateinfo_spell_custom",
                "    (racemask, classmask, Spell, Note)",
                "VALUES",
                ",\n".join(
                    f"    ({target_mask}, 0, {spell_id}, "
                    f"'{sql_name} - Language Spell')"
                    for _, spell_id in languages
                )
                + ";",
                "",
                "DELETE FROM playercreateinfo_cast_spell",
                f"WHERE raceMask = {target_mask};",
                "",
                "INSERT INTO playercreateinfo_cast_spell",
                "    (raceMask, classMask, spell, note)",
                "SELECT",
                f"    {target_mask}, classMask, spell, note",
                "FROM playercreateinfo_cast_spell",
                f"WHERE (raceMask & {source_mask}) <> 0;",
                "",
                "DELETE FROM playercreateinfo_item",
                f"WHERE race = {target};",
                "",
            ]
        )

        for class_info in race["classes"]:
            class_id = class_info["id"]

            lines.extend(
                [
                    "INSERT INTO playercreateinfo_item",
                    "    (race, class, itemid, amount, Note)",
                    "SELECT",
                    f"    {target}, class, itemid, amount, Note",
                    "FROM playercreateinfo_item",
                    f"WHERE race = {class_info['source']} AND class = {class_id};",
                    "",
                ]
            )

        lines.append(
            f"-- Race {target}: race-restricted content follows race "
            f"{reference_race}."
        )

        for table, column, signed in RACE_MASK_COLUMNS:
            lines.extend(
                _mask_update(
                    table, column, signed, target_mask, reference_mask
                )
            )

        lines.extend(_condition_update(target_mask, reference_mask))

    if skill_overrides:
        lines.extend(_skill_override_sql(skill_overrides))

    return "\n".join(lines)


def generate_cleanup_sql(races, skill_overrides=None):
    lines = [
        "-- Generated by generate_server_sql.py from merge-config.json.",
        "-- Removes the rows inserted by the matching server-races SQL; base races are untouched.",
        "",
    ]

    for race in races:
        target = race["target"]
        target_mask = 1 << (target - 1)

        lines.extend(
            [
                f"-- Race {target}",
                f"DELETE FROM player_race_stats WHERE Race = {target};",
                f"DELETE FROM playercreateinfo WHERE race = {target};",
                f"DELETE FROM playercreateinfo_action WHERE race = {target};",
                f"DELETE FROM playercreateinfo_skills WHERE raceMask = {target_mask};",
                f"DELETE FROM playercreateinfo_spell_custom WHERE racemask = {target_mask};",
                f"DELETE FROM playercreateinfo_cast_spell WHERE raceMask = {target_mask};",
                f"DELETE FROM playercreateinfo_item WHERE race = {target};",
                "",
            ]
        )

        for table, column, signed in RACE_MASK_COLUMNS:
            lines.extend(_mask_update(table, column, signed, target_mask))

        lines.extend(_condition_update(target_mask))

    if skill_overrides:
        lines.extend(_skill_cleanup_sql(skill_overrides))

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).with_name("merge-config.json"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Override server_sql_output (relative to config directory)",
    )
    args = parser.parse_args()

    config_path = args.config.resolve()
    config = json.loads(config_path.read_text(encoding="utf-8"))
    races = resolve_races(config)

    configured_output = args.output or Path(
        config.get("server_sql_output", "04-Merge/server-races.sql")
    )

    if "server_sql_cleanup_output" in config and not args.output:
        configured_cleanup = Path(config["server_sql_cleanup_output"])
    else:
        configured_cleanup = configured_output.with_name(
            f"{configured_output.stem}-cleanup{configured_output.suffix}"
        )

    root = config_path.parent.resolve()

    def resolve_output(configured):
        path = (
            configured
            if configured.is_absolute()
            else config_path.parent / configured
        ).resolve()

        if not path.is_relative_to(root):
            raise ValueError(
                f"Le fichier SQL doit rester dans le dossier de configuration: {root}"
            )
        if path == config_path:
            raise ValueError(
                "Le fichier SQL ne peut pas écraser le fichier de configuration"
            )
        return path

    output_path = resolve_output(configured_output)
    cleanup_path = resolve_output(configured_cleanup)

    if output_path == cleanup_path:
        raise ValueError("Le SQL de nettoyage doit différer du SQL principal")

    dbc_dir = Path(config.get("server_dbc_dir", DEFAULT_DBC_DIR))
    if not dbc_dir.is_absolute():
        dbc_dir = config_path.parent / dbc_dir

    overrides = compute_skill_overrides(races, dbc_dir)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        generate_sql(races, overrides),
        encoding="utf-8",
        newline="\n",
    )

    cleanup_path.parent.mkdir(parents=True, exist_ok=True)
    cleanup_path.write_text(
        generate_cleanup_sql(races, overrides),
        encoding="utf-8",
        newline="\n",
    )

    print(f"SQL serveur généré: {output_path} ({len(races)} races)")
    print(f"SQL de nettoyage généré: {cleanup_path}")


if __name__ == "__main__":
    main()
