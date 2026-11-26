import json
import unittest
from pathlib import Path

from generate_server_sql import (
    _table_columns, compute_skill_overrides, generate_cleanup_sql, generate_sql, resolve_races)


ROOT = Path(__file__).resolve().parent


class ServerSqlGeneratorTests(unittest.TestCase):
    def test_merge_config_races_have_valid_existing_data_sources(self):
        config = json.loads((ROOT / "merge-config.json").read_text(encoding="utf-8"))

        races = resolve_races(config)

        self.assertEqual(len(races), 20)
        worgen = next(race for race in races if race["target"] == 22)
        self.assertEqual(worgen["racial_source"], 4)
        self.assertEqual(
            {entry["id"]: entry["source"] for entry in worgen["classes"]},
            {1: 4, 3: 4, 4: 4, 5: 4, 6: 4, 8: 4, 9: 4, 11: 4},
        )
        self.assertEqual(
            {entry["id"]: entry["action_source"] for entry in worgen["classes"]},
            {1: 4, 3: 4, 4: 4, 5: 4, 6: 4, 8: 1, 9: 1, 11: 4},
        )
        broken = next(race for race in races if race["target"] == 14)
        self.assertEqual(
            {entry["id"]: entry["source"] for entry in broken["classes"]},
            {1: 6, 2: 6, 3: 6, 5: 6, 6: 6, 7: 6, 8: 6},
        )
        self.assertEqual(
            {entry["id"]: entry["action_source"] for entry in broken["classes"]},
            {1: 6, 2: 10, 3: 6, 5: 10, 6: 6, 7: 6, 8: 10},
        )
        goblin = next(race for race in races if race["target"] == 9)
        self.assertEqual(goblin["racial_source"], 8)
        goblin_warlock = next(entry for entry in goblin["classes"] if entry["id"] == 9)
        self.assertEqual((goblin_warlock["source"], goblin_warlock["action_source"]), (8, 2))

    def test_sql_copies_stats_start_data_and_racial_spell_data_with_unsigned_bit_32(self):
        races = resolve_races({
            "max_race_id": 32,
            "races": [{
                "name": "Kul Tiran",
                "target": 32,
                "allowed_classes": ["Warrior"],
                "server_data_from": "Human",
                "server_start_from": "Orc",
            }],
        })

        sql = generate_sql(races)

        self.assertIn("WHERE `Race` = 1;", sql)
        self.assertIn("FROM `playercreateinfo`\nWHERE `race` = 2 AND `class` = 1;", sql)
        self.assertIn("FROM `playercreateinfo_action`\nWHERE `race` = 2 AND `class` = 1;", sql)
        self.assertIn("2147483648, `classMask`, `skill`, `rank`, `comment`", sql)
        self.assertIn("WHERE (`raceMask` & 1) <> 0;", sql)
        self.assertIn("INSERT INTO `playercreateinfo_spell_custom`", sql)
        self.assertIn("INSERT INTO `playercreateinfo_cast_spell`", sql)

    def test_race_names_and_legacy_ids_resolve_to_the_same_source(self):
        config = {
            "races": [{
                "name": "Example",
                "target": 12,
                "allowed_classes": ["Druid"],
                "server_data_from": "Night Elf",
            }],
        }

        by_name = resolve_races(config)
        config["races"][0]["server_data_from"] = 4
        by_legacy_id = resolve_races(config)

        self.assertEqual(by_name, by_legacy_id)
        self.assertEqual(by_name[0]["racial_source"], 4)

    def test_legacy_class_donors_in_server_data_from_still_set_start_data(self):
        races = resolve_races({
            "races": [{
                "name": "Example",
                "target": 32,
                "allowed_classes": ["Mage"],
                "server_data_from": {
                    "race": "Orc",
                    "classes": {"Mage": "Troll"},
                },
            }],
        })

        self.assertEqual(races[0]["racial_source"], 2)
        self.assertEqual(
            races[0]["classes"],
            [{"id": 8, "source": 8, "action_source": 8}],
        )

    def test_source_override_must_support_the_configured_class(self):
        config = {
            "races": [{
                "name": "Example",
                "target": 32,
                "allowed_classes": ["Mage"],
                "server_data_from": "Blood Elf",
                "server_start_from": "Orc",
            }],
        }

        with self.assertRaisesRegex(ValueError, "ne permet pas Mage"):
            resolve_races(config)

    def test_start_donor_can_fall_back_per_class_without_changing_racial_donor(self):
        races = resolve_races({
            "races": [{
                "name": "Example",
                "target": 32,
                "allowed_classes": ["Mage"],
                "server_data_from": "Draenei",
                "server_start_from": {
                    "race": "Night Elf",
                    "classes": {"Mage": "Human"},
                },
            }],
        })

        self.assertEqual(races[0]["racial_source"], 11)
        self.assertEqual(
            races[0]["classes"],
            [{"id": 8, "source": 1, "action_source": 1}],
        )

    def test_start_location_and_action_bar_can_use_different_races(self):
        races = resolve_races({
            "races": [{
                "name": "Example",
                "target": 32,
                "allowed_classes": ["Mage"],
                "server_data_from": "Night Elf",
                "server_start_from": "Night Elf",
                "server_actions_from": {
                    "race": "Night Elf",
                    "classes": {"Mage": "Human"},
                },
            }],
        })

        self.assertEqual(races[0]["racial_source"], 4)
        self.assertEqual(
            races[0]["classes"],
            [{"id": 8, "source": 4, "action_source": 1}],
        )

        sql = generate_sql(races)

        self.assertIn(
            "SELECT\n    32, 8, `map`, `zone`, `position_x`, `position_y`, "
            "`position_z`, `orientation`\nFROM `playercreateinfo`\n"
            "WHERE `race` = 4 AND `class` = 1;",
            sql,
        )
        self.assertIn(
            "FROM `playercreateinfo_action`\nWHERE `race` = 1 AND `class` = 8;",
            sql,
        )

    def test_class_source_override_must_be_for_an_allowed_class(self):
        config = {
            "races": [{
                "name": "Example",
                "target": 32,
                "allowed_classes": ["Warrior"],
                "server_data_from": {
                    "race": "Orc",
                    # Legacy class overrides in server_data_from remain supported.
                    "classes": {"Mage": "Human"},
                },
            }],
        }

        with self.assertRaisesRegex(ValueError, "classes non autorisées"):
            resolve_races(config)


    def test_cleanup_sql_removes_only_generated_race_rows(self):
        races = resolve_races({
            "max_race_id": 32,
            "races": [{
                "name": "Kul Tiran",
                "target": 32,
                "allowed_classes": ["Warrior"],
                "server_data_from": "Human",
            }],
        })

        sql = generate_cleanup_sql(races)

        self.assertIn("DELETE FROM `player_race_stats` WHERE `Race` = 32;", sql)
        self.assertIn("DELETE FROM `playercreateinfo_action` WHERE `race` = 32;", sql)
        self.assertIn("DELETE FROM `playercreateinfo_skills` WHERE `raceMask` = 2147483648;", sql)
        self.assertIn("DELETE FROM `playercreateinfo_cast_spell` WHERE `raceMask` = 2147483648;", sql)
        self.assertNotIn("INSERT", sql)

    def test_race_restricted_content_follows_the_starting_race(self):
        races = resolve_races({
            "max_race_id": 32,
            "races": [{
                "name": "Kul Tiran",
                "target": 32,
                "allowed_classes": ["Warrior"],
                "server_data_from": "Human",
                "server_start_from": "Dwarf",
            }],
        })

        sql = generate_sql(races)
        cleanup = generate_cleanup_sql(races)

        self.assertIn("UPDATE IGNORE `quest_template` SET `AllowableRaces` = "
                      "((`AllowableRaces` & 4294967295) | 2147483648)\n"
                      "WHERE (`AllowableRaces` & 4) <> 0 AND (`AllowableRaces` & 2147483648) = 0;", sql)
        self.assertIn("`AllowableRace` <> -1 AND (`AllowableRace` & 4) <> 0", sql)
        self.assertIn("`ConditionTypeOrReference` = 16 AND (`ConditionValue1` & 4) <> 0", sql)
        self.assertIn("FROM `playercreateinfo_item`\nWHERE `race` = 3 AND `class` = 1;", sql)
        self.assertIn("`AllowableRaces` & 4294967295 & ~2147483648", cleanup)


    def test_skill_override_rows_add_the_target_bit_for_donor_race_rows(self):
        races = resolve_races({
            "max_race_id": 32,
            "races": [{
                "name": "Kul Tiran",
                "target": 32,
                "allowed_classes": ["Warrior"],
                "server_data_from": "Human",
            }],
        })
        overrides = compute_skill_overrides(races, ROOT / "04-Merge/patch-Z.mpq/DBFilesClient")

        for table, (columns, rows) in overrides.items():
            self.assertEqual(columns, _table_columns(table))
            self.assertTrue(rows)
            for _, row in rows:
                mask = row[columns.index("RaceMask")] & 0xFFFFFFFF
                self.assertTrue(mask & 1 and mask & 2147483648)

        sql = generate_sql(races, overrides)
        self.assertIn("INSERT INTO `skillraceclassinfo_dbc`", sql)
        self.assertIn("DELETE FROM `skilllineability_dbc` WHERE `ID` IN", generate_cleanup_sql(races, overrides))


if __name__ == "__main__":
    unittest.main()
