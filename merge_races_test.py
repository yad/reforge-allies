import json
import re
import shutil
import struct
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from execution_log import run_logged
from merge_races import (EYE_TEXTURE_TYPE, STR_COLS, hardcode_model_texture, install_eye_texture, available_races_markdown, ci_find, customization_label_lines,
                         extracted_portrait, install_appearance_textures,
                         inject_race_variant_controls, load_tables,
                         merge_dbc_and_files, patch_atlas, patch_death_knight_creation, patch_glue, patch_runtime_race_layout,
                         recolor_orc_eye_textures, recolor_skin_textures, remap_model_texture_paths, remove_non_playable_race,
                         select_skin_colors, variant_model_sexes)
from race_assets import HIGH_ELF_EYE_TEXTURES, model_dependencies, model_path, player_rows
from race_images import load_blp, recolor_character_skin, recolor_orc_eyes, save_blp_argb
from skin_limits import EYE_REFLECT_SHADER, fit_skin, strip_shader_batches

try:
    from lupa.lua51 import LuaRuntime
except ImportError:
    LuaRuntime = None


NS = {"ui": "http://www.blizzard.com/wow/ui/"}
SOURCE = (Path(__file__).parent
          / "02-HD-Clean/patch-X.mpq/Interface/GlueXML/CharacterCreate.xml")


@unittest.skipIf(LuaRuntime is None, "Install lupa to execute the generated Lua 5.1 behavior tests")
class BackgroundAmbienceRuntimeTests(unittest.TestCase):
    def test_scaled_background_keeps_source_ambience_and_lighting(self):
        cfg = json.loads((SOURCE.parents[4] / "merge-config.json").read_text(encoding="utf-8"))
        original = next(r for r in cfg["races"] if r["name"] == "Kul Tiran")
        dbs = load_tables(SOURCE.parents[4] / "01-HD/DBFilesClient")
        framed = {"factor": 1.25, "fov": (1.0, 1.2), "aim": (1.0, 1.25), "shrink": 1.0}
        for zoom_background in ("Human", "Dwarf"):
            with self.subTest(zoom_background=zoom_background), tempfile.TemporaryDirectory() as tmp, \
                    patch("merge_races.make_framed_background", return_value=framed), \
                    patch("merge_races.race_camera_size", side_effect=lambda _dbs, rid, _roots:
                          {"height": 2.5 if rid == 16 else 2, "head": 1.8}), \
                    patch("merge_races.log"):
                root = Path(tmp)
                out = root / "out"
                glue = out / "Interface/GlueXML"
                glue.mkdir(parents=True)
                parent = glue / "GlueParent.lua"
                parent.write_text(SOURCE.with_name("GlueParent.lua").read_text(encoding="utf-8-sig"))
                race = {**original, "zoom_background": zoom_background}
                config = {"races": [race]}
                result = {"name": race["name"], "token": race["client_file"], "target": race["source"]}
                previous = None
                for _ in range(2):
                    patch_glue(config, root, out, [result], dbs)
                    text = parent.read_text()
                    if previous is not None:
                        self.assertEqual(text, previous)
                    previous = text
                    lua = LuaRuntime()
                    lua.execute("""
                        strupper = string.upper
                        CharacterCreate, CharacterSelect = {}, {}
                        GlueAmbienceTracks = {HUMAN = "human", DWARF = "dwarf", ORC = "orc"}
                        ambienceCalls = 0
                        function PlayGlueAmbience(name, fade)
                            assert(type(name) == "string", "PlayGlueAmbience requires a sound name")
                            assert(fade == 4)
                            ambience, ambienceCalls = name, ambienceCalls + 1
                        end
                        function SetCharCustomizeBackground(path) customizePath = path end
                        function SetCharSelectBackground(path) selectPath = path end
                        function SetLighting(model, name) lighting = name end
                    """)
                    lua.execute(text[text.index("-- [merge_races] fonds"):text.index("function SecondsToTime")])
                    lua.globals().zoomLighting = zoom_background.upper()
                    lua.execute(r"""
                        for _, model in ipairs({CharacterCreate, CharacterSelect}) do
                            SetBackgroundModel(model, "KUL_TIRAN")
                            assert(ambience == "human")
                            assert(lighting == "HUMAN")
                            local path = model == CharacterCreate and customizePath or selectPath
                            assert(path == "Interface\\Glues\\Models\\UI_KUL_TIRAN\\UI_KUL_TIRAN.m2")
                            local calls = ambienceCalls
                            SetBackgroundModel(model, "KUL_TIRAN_ZOOM")
                            assert(ambienceCalls == calls)
                            assert(lighting == zoomLighting)
                            path = model == CharacterCreate and customizePath or selectPath
                            assert(path == "Interface\\Glues\\Models\\UI_KUL_TIRAN_ZOOM\\UI_KUL_TIRAN_ZOOM.m2")
                            SetBackgroundModel(model, "ORC")
                            assert(ambience == "orc")
                            assert(lighting == "ORC")
                        end
                    """)


class DeathKnightConfigTests(unittest.TestCase):
    def test_flag_is_optional_reversible_and_idempotent(self):
        source = SOURCE.with_suffix(".lua").read_text(encoding="utf-8-sig")
        self.assertEqual(patch_death_knight_creation(source, False), source)
        patched = patch_death_knight_creation(source, True)
        self.assertEqual(patch_death_knight_creation(patched, True), patched)
        self.assertEqual(patch_death_knight_creation(patched, False).rstrip(), source.rstrip())
        for value in ("false", 0, None):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "booléen"):
                patch_death_knight_creation(source, value)
        with self.assertRaisesRegex(ValueError, "CharacterCreateEnumerateClasses"):
            patch_death_knight_creation("", True)

    def test_merge_wires_optional_flag_into_generated_glue(self):
        dbs = load_tables(SOURCE.parents[2] / "DBFilesClient")
        for glue_config in ({}, {"disable_death_knight": False}, {"disable_death_knight": True}):
            with self.subTest(glue_config=glue_config), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                out = root / "out"
                glue = out / "Interface/GlueXML"
                glue.mkdir(parents=True)
                target = glue / "CharacterCreate.lua"
                shutil.copy2(SOURCE.with_suffix(".lua"), target)
                with patch("merge_races.log"):
                    patch_glue({"races": [], "glue": glue_config}, root, out, [], dbs)
                text = target.read_text(encoding="utf-8-sig")
                self.assertEqual("death knight creation begin" in text,
                                 glue_config.get("disable_death_knight", False))


@unittest.skipIf(LuaRuntime is None, "Install lupa to execute the generated Lua 5.1 behavior tests")
class DeathKnightRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.lua = LuaRuntime()
        self.lua.execute("""
            strupper = string.upper
            MAX_CLASSES_PER_RACE = 10
            CharacterCreate = {selectedRace = 1}
            selectedClass = 2
            validClasses = {[3] = true}
            function GetSelectedRace() return CharacterCreate.selectedRace end
            function GetAvailableClasses()
                return "Warrior", "WARRIOR", 1, "Death Knight", "DEATHKNIGHT", 1,
                       "Mage", "MAGE", 1, "Priest", "PRIEST", 0
            end
            function GetSelectedClass()
                local classes = {GetAvailableClasses()}
                return classes[selectedClass * 3 - 2], classes[selectedClass * 3 - 1], selectedClass
            end
            function SetSelectedClass(index) selectedClass = index end
            function ResetCharCustomize() selectedClass = 2 end
            function IsRaceClassValid(race, index)
                assert(race == GetSelectedRace())
                return validClasses[index] or false
            end
            function message(text) error(text) end
            function SetButtonDesaturated() end
            function GetFlavorText() return "" end
            function frame()
                local f = {shown = true}
                function f:Hide() self.shown = false end
                function f:Show() self.shown = true end
                function f:SetPoint(...) self.anchor = {...} end
                function f:GetPoint() return unpack(self.anchor) end
                function f:GetWidth() return 52 end
                function f:ClearAllPoints() self.anchor = nil end
                function f:Enable() self.enabled = true end
                function f:Disable() self.enabled = false end
                function f:SetText() end
                function f:SetTexCoord() end
                function f:SetDrawLayer() end
                f.nameFrame = {text = f}
                return f
            end
            classParent = {}
            CharCreateClassFrame = classParent
            for i = 1, MAX_CLASSES_PER_RACE do
                local name = "CharCreateClassButton"..i
                local button = frame()
                _G[name] = button
                if i == 1 then
                    button:SetPoint("TOPLEFT", classParent, "BOTTOMLEFT", 48, 64)
                else
                    button:SetPoint("TOPLEFT", _G["CharCreateClassButton"..(i-1)], "TOPRIGHT", 22, 0)
                end
                for _, suffix in ipairs({"NormalTexture", "PushedTexture", "DisableTexture"}) do
                    _G[name..suffix] = frame()
                end
            end
            CLASS_ICON_TCOORDS = {}
            for _, token in ipairs({"WARRIOR", "DEATHKNIGHT", "MAGE", "PRIEST"}) do
                CLASS_ICON_TCOORDS[token] = {0, 1, 0, 1}
            end
        """)
        source = SOURCE.with_suffix(".lua").read_text(encoding="utf-8-sig")
        source = source[source.index("function CharacterCreateEnumerateClasses(...)"):
                        source.index("function SetCharacterRace(")]
        self.lua.execute(patch_death_knight_creation(source, True))

    def test_initial_random_selection_is_replaced_with_valid_enabled_class(self):
        self.lua.execute("""
            ResetCharCustomize()
            assert(selectedClass == 3)
            CharacterCreateEnumerateClasses(GetAvailableClasses())
            assert(not CharCreateClassButton2.shown)
            assert(CharCreateClassButton3.shown and CharCreateClassButton3.enabled)
            selectedClass = 1
            CharacterCreateEnumerateClasses(GetAvailableClasses())
            assert(selectedClass == 1, "Non-DK selections must remain unchanged")
        """)

    def test_reenumeration_closes_gap_without_changing_native_class_indices(self):
        self.lua.execute("""
            for i = 1, 3 do
                selectedClass = 2
                CharacterCreate.selectedRace = i
                CharacterCreateEnumerateClasses(GetAvailableClasses())
                assert(selectedClass == 3)
                assert(CharacterCreate.numClasses == 4)
                assert(not CharCreateClassButton2.shown)
                assert(CharCreateClassButton1.anchor[2] == classParent)
                assert(CharCreateClassButton1.anchor[3] == "BOTTOM")
                assert(CharCreateClassButton1.anchor[4] == -100)
                assert(CharCreateClassButton1.anchor[5] == 64)
                assert(CharCreateClassButton3.anchor[2] == CharCreateClassButton1)
                assert(CharCreateClassButton3.anchor[4] == 22)
                assert(CharCreateClassButton4.anchor[2] == CharCreateClassButton3)
                for j = 5, MAX_CLASSES_PER_RACE do
                    assert(not _G["CharCreateClassButton"..j].shown)
                end
            end
            SetSelectedClass(3)
            local _, token = GetSelectedClass()
            assert(token == "MAGE")
        """)

    def test_paid_services_keep_existing_death_knights_and_restore_layout(self):
        self.lua.execute("""
            CharacterCreateEnumerateClasses(GetAvailableClasses())
            PAID_SERVICE_TYPE = "CUSTOMIZE"
            ResetCharCustomize()
            CharacterCreateEnumerateClasses(GetAvailableClasses())
            assert(selectedClass == 2)
            assert(CharCreateClassButton2.shown)
            assert(CharCreateClassButton1.anchor[3] == "BOTTOMLEFT")
            assert(CharCreateClassButton1.anchor[4] == 48)
            assert(CharCreateClassButton3.anchor[2] == CharCreateClassButton2)
            PAID_SERVICE_TYPE = nil
            CharacterCreateEnumerateClasses(GetAvailableClasses())
            assert(selectedClass == 3)
            assert(not CharCreateClassButton2.shown)
            assert(CharCreateClassButton3.anchor[2] == CharCreateClassButton1)
        """)

    def test_visible_row_is_centered_for_different_counts_and_death_knight_slots(self):
        self.lua.execute("""
            for _, case in ipairs({{10, 6}, {10, 1}, {4, 4}, {1, 0}}) do
                local classes = {}
                for i = 1, case[1] do
                    classes[#classes + 1] = "Class "..i
                    classes[#classes + 1] = i == case[2] and "DEATHKNIGHT" or "WARRIOR"
                    classes[#classes + 1] = 1
                end
                GetAvailableClasses = function() return unpack(classes) end
                selectedClass = case[2] == 1 and 2 or 1
                CharacterCreateEnumerateClasses(GetAvailableClasses())
                local first, lastRight, previous, visible
                visible = 0
                for i = 1, MAX_CLASSES_PER_RACE do
                    local button = _G["CharCreateClassButton"..i]
                    if button.shown then
                        visible = visible + 1
                        if not first then
                            first = button
                            assert(button.anchor[2] == CharCreateClassFrame)
                            assert(button.anchor[3] == "BOTTOM")
                            lastRight = button.anchor[4] + button:GetWidth()
                        else
                            assert(button.anchor[2] == previous)
                            lastRight = lastRight + button.anchor[4] + button:GetWidth()
                        end
                        previous = button
                    end
                end
                assert(visible == case[1] - (case[2] > 0 and 1 or 0))
                assert(first.anchor[4] + lastRight == 0, "Row edges must be symmetric")
            end
        """)

    def test_no_valid_replacement_reports_an_error(self):
        self.lua.execute("validClasses = {}")
        with self.assertRaisesRegex(Exception, "Aucune classe disponible"):
            self.lua.execute("ResetCharCustomize()")


class RaceVariantControlsTests(unittest.TestCase):
    def setUp(self):
        self.source = SOURCE.read_text(encoding="utf-8-sig")
        self.patched = inject_race_variant_controls(self.source)
        self.root = ET.fromstring(self.patched)

    def named(self, name):
        return self.root.find(f".//*[@name='{name}']")

    def test_text_regions_belong_to_layers_not_frames(self):
        parents = {child: parent for parent in self.root.iter() for child in parent}
        label = self.named("CharCreateRaceVariantLabel")
        self.assertEqual(parents[label].tag, f"{{{NS['ui']}}}Layer")
        for frames in self.root.findall(".//ui:Frames", NS):
            self.assertEqual(frames.findall("ui:FontString", NS), [])

    def test_arrows_match_existing_customization_controls(self):
        template = self.named("CharCreateCustomizationButtonTemplate")
        for suffix, original_name in (("Previous", "$parentLeftButton"),
                                      ("Next", "$parentRightButton")):
            with self.subTest(suffix=suffix):
                button = self.named(f"CharCreateRaceVariant{suffix}")
                original = template.find(f".//*[@name='{original_name}']")
                for tag in ("Size", "NormalTexture", "PushedTexture", "HighlightTexture"):
                    self.assertEqual(button.find(f"ui:{tag}", NS).attrib,
                                     original.find(f"ui:{tag}", NS).attrib)

    def test_selector_is_above_skin_without_moving_existing_controls(self):
        row = self.named("CharCreateRaceVariantRow")
        self.assertIsNotNone(row)
        anchor = row.find("ui:Anchors/ui:Anchor", NS)
        self.assertEqual(anchor.get("point"), "BOTTOM")
        self.assertEqual(anchor.get("relativeTo"), "CharCreateCustomizationButton1")
        self.assertEqual(anchor.get("relativePoint"), "TOP")
        self.assertGreaterEqual(float(anchor.get("y", "0")), 0)
        source_root = ET.fromstring(self.source)
        for name in ("CharCreateRandomizeButton", "CharCreateClassFrame"):
            self.assertEqual(ET.tostring(self.named(name)),
                             ET.tostring(source_root.find(f".//*[@name='{name}']")))
        self.assertEqual(inject_race_variant_controls(self.patched), self.patched)


class VariantModelSexesTests(unittest.TestCase):
    def test_missing_female_model_is_not_offered(self):
        races = SOURCE.parents[4] / "03-Races"
        for folder, expected in (("24-Forest-Troll", [0]), ("25-Ice-Troll", [0]),
                                 ("12-Zandalari-Troll", [0, 1]), ("28-Drakkari-Troll", [0, 1]),
                                 ("23-Fel-Orc", [0, 1]), ("49-Mag-har-Orc", [0, 1]),
                                 ("16-Kul-Tiran", [0, 1]), ("48-Dark-Iron-Dwarf", [0, 1]),
                                 ("66-Highmountain-Tauren", [0, 1])):
            with self.subTest(folder=folder):
                root = races / folder
                dbs = load_tables(root / "DBFilesClient")
                self.assertEqual(variant_model_sexes(dbs, int(folder.split("-")[0]), root), expected)


@unittest.skipIf(LuaRuntime is None, "Install lupa to execute the generated Lua 5.1 behavior tests")
class RaceVariantRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.lua = LuaRuntime()
        parent = SOURCE.with_name("GlueParent.lua").read_text(encoding="utf-8-sig")
        self.lua.execute("\n".join(re.findall(r"^SEX_(?:MALE|FEMALE)\s*=\s*\d+;", parent, re.M)))
        self.lua.execute("""
            table.getn = table.getn or function(t) return #t end
            strupper = string.upper
            NUM_CHAR_CUSTOMIZATIONS = 5
            MAX_RACES = 14
            selectedRace, selectedSex = 1, SEX_MALE
            hair, facial = "NORMAL", "NORMAL"
            HAIR_NORMAL_STYLE, HAIR_NORMAL_COLOR, FACIAL_HAIR_NORMAL = "Style", "Color", "Tusks"
            function GetHairCustomization() return hair end
            function GetFacialHairCustomization() return facial end
            function GetSelectedRace() return selectedRace end
            function GetSelectedSex() return selectedSex end
            function GetNameForRace()
                return select(selectedRace * 3 - 2, GetAvailableRaces())
            end
            CharacterCreate = {}
            function SetBackgroundModel(model, name)
                assert(model == CharacterCreate)
                background = name
                backgroundRace = GetSelectedRace()
                backgroundCalls = (backgroundCalls or 0) + 1
            end
            function SetSelectedRace(index) selectedRace = index end
            function GetFactionForRace(index) return "Faction", index <= 5 and "Alliance" or "Horde" end
            MERGE_CREATE_BACKGROUND = "ALLIANCE"
            function message(text) error(text) end
            function frame(name)
                local f = {name = name, shown = true, height = 64}
                function f:Hide() self.shown = false end
                function f:Show() self.shown = true end
                function f:IsShown() return self.shown end
                function f:IsEnabled() return true end
                function f:GetName() return self.name end
                function f:GetHeight() return self.height end
                function f:ClearAllPoints() self.anchor = nil end
                function f:SetPoint(point, target, relative, x, y)
                    self.anchor = {point, target, relative, x or 0, y or 0}
                end
                function f:SetText(text) self.textValue = text end
                function f:SetSize() end
                function f:SetTexCoord() end
                f.text = {SetText = function() end}
                return f
            end
            CharacterCreateFrame = {customizationType = 1}
            CharCreateCustomizationFrame = frame("customization")
            CharCreateCustomizationFrameBanner = frame("banner")
            CharCreateRaceButtonsFrame = frame("races")
            CharCreateRandomizeButton = frame("random")
            BANNER_DEFAULT_SIZE = {200, 308}
            BANNER_DEFAULT_TEXTURE_COORDS = {0, 1, 0, 1}
            for i = 1, 14 do
                local name = "CharCreateCustomizationButton"..i
                _G[name] = frame(name)
                _G[name.."RightButton"] = frame(name.."RightButton")
                _G["CharCreateRaceButton"..i] = frame("race"..i)
            end
            CharCreateRaceVariantPrevious = frame("previous")
            CharCreateRaceVariantNext = frame("next")
            CharCreateRaceVariantLabel = frame("label")
            function CharacterCreateEnumerateRaces(...) end
            function CharacterCreate_OnShow() end
            function CharacterRace_OnClick(self, index) selectedRace = index end
            function CharacterCreate_Forward() end
            function CharacterCreate_Back() end
            randomizeCalls, resetFeatureCalls = 0, 0
            function PlaySound() end
            function RandomizeCharCustomization()
                randomizeCalls = randomizeCalls + 1
                randomizedRace = GetSelectedRace()
            end
            function CharCreate_ResetFeaturesDisplay()
                resetFeatureCalls = resetFeatureCalls + 1
            end
            function SetCharacterGender(sex)
                selectedSex = sex
                CharacterCreateEnumerateRaces(GetAvailableRaces())
            end
            function GetAvailableRaces()
                return "Troll", "TROLL", 1, "Zandalari", "ZANDALARI", 1,
                       "Forest", "FOREST", 1, "Ice", "ICE", 1, "Drakkari", "DRAKKARI", 1,
                       "Human", "HUMAN", 1, "Kul Tiran", "KUL_TIRAN", 1,
                       "Orc", "ORC", 1, "Fel Orc", "FEL_ORC", 1, "Mag'har", "MAGHAR_ORC", 1,
                       "Dwarf", "DWARF", 1, "Dark Iron", "DARK_IRON_DWARF", 1,
                       "Tauren", "TAUREN", 1, "Highmountain", "HIGHMOUNTAIN_TAUREN", 1
            end
        """)
        source = SOURCE.with_suffix(".lua").read_text(encoding="utf-8-sig")
        for start, end in (("function CharacterCreate_Randomize()",
                            "function CharacterCreateRotateRight_OnUpdate"),
                           ("function CharacterCreate_UpdateHairCustomization()",
                            "function CharacterCreate_Forward()"),
                           ("function CharCreateCustomizationFrame_OnShow ()",
                            "function CharacterClass_OnClick")):
            self.lua.execute(source[source.index(start):source.index(end)])
        self.lua.execute(patch_runtime_race_layout(
            "function CharacterCreateEnumerateRaces(...) end",
            [["HUMAN", "DWARF"], ["ORC", "TROLL", "TAUREN"]], -75, -22, 32,
            ["ZANDALARI", "FOREST", "ICE", "DRAKKARI", "KUL_TIRAN", "FEL_ORC", "MAGHAR_ORC",
             "DARK_IRON_DWARF", "HIGHMOUNTAIN_TAUREN"],
            [["TROLL", "ZANDALARI", "FOREST", "ICE", "DRAKKARI"],
             ["HUMAN", "KUL_TIRAN"], ["ORC", "FEL_ORC", "MAGHAR_ORC"],
             ["DWARF", "DARK_IRON_DWARF"], ["TAUREN", "HIGHMOUNTAIN_TAUREN"]],
            {"ZANDALARI": [0, 1], "FOREST": [0], "ICE": [0], "DRAKKARI": [0, 1],
             "KUL_TIRAN": [0, 1], "FEL_ORC": [0, 1], "MAGHAR_ORC": [0, 1],
             "DARK_IRON_DWARF": [0, 1], "HIGHMOUNTAIN_TAUREN": [0, 1]},
            {"HIGHMOUNTAIN_TAUREN": {0: [108, 5, 8, 1, 9], 1: [108, 1, 7, 1, 1]},
             "TAUREN": {0: [25, 10, 13, 4, 7], 1: [17, 8, 12, 4, 5]}}))

    def test_single_choice_customizations_are_hidden_per_race_and_sex(self):
        self.lua.execute("""
            CharacterCreateEnumerateRaces(GetAvailableRaces())
            for _, case in ipairs({{14, SEX_MALE, {true, true, true, false, true}},
                                   {14, SEX_FEMALE, {true, false, true, false, false}},
                                   {13, SEX_FEMALE, {true, true, true, true, true}}}) do
                selectedRace, selectedSex = case[1], case[2]
                CharCreateCustomizationFrame_OnShow()
                local previous
                for i = 1, 5 do
                    local button = _G["CharCreateCustomizationButton"..i]
                    assert(button:IsShown() == case[3][i], "race "..case[1].." button "..i)
                    if button:IsShown() then
                        assert(button.anchor[2] == (previous or CharCreateCustomizationFrame))
                        previous = button
                    end
                end
            end
        """)

    def test_selectors_are_visible_with_native_glue_sex_constants(self):
        self.lua.execute("""
            for _, sex in ipairs({SEX_MALE, SEX_FEMALE}) do
                SetCharacterGender(sex)
                for _, pair in ipairs({{1, 2}, {6, 7}, {8, 9}, {11, 12}, {13, 14}}) do
                    selectedRace = pair[1]
                    CharCreateCustomizationFrame_OnShow()
                    assert(CharCreateRaceVariantPrevious:IsShown())
                    assert(CharCreateRaceVariantNext:IsShown())
                    assert(CharCreateRaceVariantLabel:IsShown())
                    local base = selectedRace
                    MergeRaceVariantStep(1)
                    assert(selectedRace == pair[2])
                    MergeRaceVariantStep(-1)
                    assert(selectedRace == base)
                end
            end
        """)

    def test_layout_recovers_after_options_are_hidden_then_shown(self):
        self.lua.execute("""
            for _, value in ipairs({"NORMAL", "NONE", "NORMAL"}) do
                hair = value
                CharCreateCustomizationFrame_OnShow()
                local previous
                for i = 1, 5 do
                    local button = _G["CharCreateCustomizationButton"..i]
                    if button:IsShown() then
                        assert(button.anchor[2] == (previous or CharCreateCustomizationFrame))
                        assert(button.anchor[3] == (previous and "BOTTOM" or "TOP"))
                        assert(button.anchor[5] == (previous and 0 or -15))
                        previous = button
                    end
                end
                assert(CharCreateRandomizeButton.anchor[2] == _G[previous:GetName().."RightButton"])
                assert(CharCreateCustomizationButton3:IsShown() == (value == "NORMAL"))
                assert(CharCreateCustomizationButton4:IsShown() == (value == "NORMAL"))
            end
        """)

    def test_female_cycle_skips_missing_models_and_gender_change_returns_to_base(self):
        self.lua.execute("""
            CharacterCreateEnumerateRaces(GetAvailableRaces())
            MergeRaceVariantStep(1); assert(selectedRace == 2)
            MergeRaceVariantStep(1); assert(selectedRace == 3)
            SetCharacterGender(SEX_FEMALE); assert(selectedRace == 1)
            MergeRaceVariantStep(1); assert(selectedRace == 2)
            MergeRaceVariantStep(1); assert(selectedRace == 5)
            MergeRaceVariantStep(1); assert(selectedRace == 1)
            MergeRaceVariantStep(-1); assert(selectedRace == 5)
            SetCharacterGender(SEX_MALE)
            MergeRaceVariantStep(-1); assert(selectedRace == 4)
        """)

    def test_randomize_preserves_selected_variant_and_randomizes_customization(self):
        self.lua.execute("""
            math.random = function() return 1 end
            for _, sex in ipairs({SEX_MALE, SEX_FEMALE}) do
                SetCharacterGender(sex)
                for index = 1, 14 do
                    if sex == SEX_MALE or (index ~= 3 and index ~= 4) then
                        selectedRace = index
                        for click = 1, 3 do
                            local calls = randomizeCalls
                            CharacterCreate_Randomize()
                            assert(selectedRace == index, "Randomize changed the selected variant")
                            assert(randomizedRace == index)
                            assert(randomizeCalls == calls + 1)
                            assert(resetFeatureCalls == randomizeCalls)
                            local name = select(index * 3 - 2, GetAvailableRaces())
                            assert(CharCreateRaceVariantLabel.textValue == name)
                        end
                    end
                end
            end
        """)

    def test_variant_switch_reloads_camera_for_current_zoom_mode(self):
        self.lua.execute("""
            CharacterCreateEnumerateRaces(GetAvailableRaces())
            for _, zoomed in ipairs({false, true}) do
                for _, sex in ipairs({SEX_MALE, SEX_FEMALE}) do
                    SetCharacterGender(sex)
                    selectedRace = 6
                    IS_ZOOMED = zoomed
                    for _, expected in ipairs({7, 6, 7}) do
                        MergeRaceVariantStep(1)
                        local _, token = GetNameForRace()
                        assert(background == token..(zoomed and "_ZOOM" or ""),
                               "Variant switch did not reload its camera")
                        assert(backgroundRace == expected)
                        assert(IS_ZOOMED == zoomed)
                    end
                end
            end
            CharCreateCustomizationFrame:Hide()
            local calls = backgroundCalls
            CharacterRace_OnClick(CharCreateRaceButton1, 1, true)
            assert(backgroundCalls == calls, "Race selection replaced the faction background")
            local token = strupper(select(7 * 3 - 1, GetAvailableRaces()))
            RACE_FACTION_BACKGROUND_MAP = {[token] = "HORDE"}
            MERGE_CREATE_BACKGROUND = "HORDE"
            CharacterRace_OnClick(CharCreateRaceButton7, 7, true)
            assert(backgroundCalls == calls + 1 and background == "HORDE",
                   "Race with its own faction background did not reload it")
            assert(MergeRaceFactionBackground("Horde") == token.."_HORDE")
            selectedRace = 6
            assert(MergeRaceFactionBackground("Horde") == "Horde")
        """)

    def test_nine_portraits_fit_within_the_previous_eight_portrait_height(self):
        cfg = json.loads((SOURCE.parents[4] / "merge-config.json").read_text(encoding="utf-8"))
        gl = cfg["glue"]
        template = ET.fromstring(SOURCE.read_text(encoding="utf-8-sig")).find(
            ".//*[@name='CharCreateRaceButtonTemplate']/ui:Size", NS)
        height = float(template.get("y"))
        columns = [[f"{faction}{i}" for i in range(9)] for faction in ("ALLIANCE", "HORDE")]
        self.lua.execute("""
            MAX_RACES = 18
            for i = 1, MAX_RACES do
                _G["CharCreateRaceButton"..i] = frame("race"..i)
            end
        """)
        for i in range(1, 19):
            self.lua.globals()[f"CharCreateRaceButton{i}"].height = height
        self.lua.execute(patch_runtime_race_layout(
            "function CharacterCreateEnumerateRaces(...) end",
            columns, gl["top_y"], gl["gap"], gl["x"]))
        args = [value for column in columns for token in column for value in (token, token, 1)]
        self.lua.globals().CharacterCreateEnumerateRaces(*args)
        previous_height = 8 * height + 7 * 22
        for start in (1, 10):
            positions = [self.lua.globals()[f"CharCreateRaceButton{i}"].anchor[5]
                         for i in range(start, start + 9)]
            self.assertEqual(positions[0], gl["top_y"])
            self.assertTrue(all(a - b >= height for a, b in zip(positions, positions[1:])))
            self.assertLessEqual(positions[0] - positions[-1] + height, previous_height)


class AddedRacesTests(unittest.TestCase):
    def test_ogre_swap_keeps_models_customizations_and_portraits_together(self):
        root = SOURCE.parents[4]
        cfg = json.loads((root / "merge-config.json").read_text(encoding="utf-8"))
        cfg["races"] = [r for r in cfg["races"] if r["name"] in ("Ogre", "Murloc")]
        source = root / "03-Races/53-Ogre"
        original = load_tables(source / "DBFilesClient")
        with tempfile.TemporaryDirectory() as tmp, patch("merge_races.log"):
            out = Path(tmp)
            shutil.copytree(root / cfg["base"] / "DBFilesClient", out / "DBFilesClient")
            dbs = load_tables(out / "DBFilesClient")
            results, _, _ = merge_dbc_and_files(cfg, root, out, dbs)
            dbs = load_tables(out / "DBFilesClient")
            races = dbs["ChrRaces"]
            ogre = next(x for x in results if x["name"] == "Ogre")
            target = ogre["target"]
            row = next(r for r in races.recs if races.u32(r, 0) == target)
            original_race = original["ChrRaces"].recs[0]
            self.assertEqual(races.u32(row, 13), 1)
            displays, models, _ = player_rows(dbs, races.u32(row, 4), races.u32(row, 5))
            cdi, cmd = dbs["CreatureDisplayInfo"], dbs["CreatureModelData"]
            for sex, expected in ((0, "OgreMagePC"), (1, "OgrePC")):
                display = next(r for r in displays if cdi.u32(r, 0) == races.u32(row, 4 + sex))
                model = next(r for r in models if cmd.u32(r, 0) == cdi.u32(display, 1))
                path = model_path(cmd.s(cmd.u32(model, 2)))
                self.assertEqual(Path(path).stem, expected)
                self.assertEqual(ci_find(out, path).read_bytes(), ci_find(source, path).read_bytes())
                for dep in model_dependencies(ci_find(out, path), path):
                    self.assertIsNotNone(ci_find(out, dep), dep)
                self.assertEqual(races.s(races.u32(row, 65 + sex)),
                                 original["ChrRaces"].s(
                                     original["ChrRaces"].u32(original_race, 66 - sex)))
                for name, race_col, pk in (("CharSections", 1, True),
                                           ("CharHairGeosets", 1, True),
                                           ("CharacterFacialHairStyles", 0, False)):
                    db, src = dbs[name], original[name]
                    expected_rows = []
                    for r in src.recs:
                        if src.u32(r, race_col) == 53 and src.u32(r, race_col + 1) == 1 - sex:
                            r = bytearray(r)
                            src.set_u32(r, race_col, target)
                            src.set_u32(r, race_col + 1, sex)
                            expected_rows.append(src.sig(r, STR_COLS.get(name, []))[int(pk):])
                    actual_rows = [db.sig(r, STR_COLS.get(name, []))[int(pk):] for r in db.recs
                                   if db.u32(r, race_col) == target
                                   and db.u32(r, race_col + 1) == sex]
                    self.assertCountEqual(actual_rows, expected_rows)
                portrait = extracted_portrait(cfg, root, ogre, "MALE" if sex == 0 else "FEMALE")
                self.assertEqual(portrait, source / "Portraits" / ("female.png" if sex == 0 else "male.png"))
                outfits = dbs["CharStartOutfit"]
                outfit = next(r for r in outfits.recs if r[4:7] == bytes((target, 1, sex)))
                donor = next(r for r in outfits.recs if r[4:7] == bytes((2, 1, sex)))
                self.assertEqual(outfit[5:], donor[5:])
            murloc = next(x for x in results if x["name"] == "Murloc")
            row = next(r for r in races.recs if races.u32(r, 0) == murloc["target"])
            self.assertEqual(races.u32(row, 13), 0)
            player_rows(dbs, races.u32(row, 4), races.u32(row, 5))
            for sex in ("MALE", "FEMALE"):
                self.assertTrue(extracted_portrait(cfg, root, murloc, sex).is_file())


class RaceAtlasTests(unittest.TestCase):
    def test_expanded_atlas_preserves_original_cells_and_portrait_resolution(self):
        from PIL import Image, ImageChops

        root = SOURCE.parents[4]
        cfg = json.loads((root / "merge-config.json").read_text(encoding="utf-8"))
        relative = "Interface/Glues/CharacterCreate/UI-CharacterCreate-Races_Round.blp"
        original = ci_find(root / cfg["base"], relative)
        image = load_blp(original)
        race = {"name": "Murloc", "token": "MURLOC", "folder": "30-Murloc"}
        placements = [{"race": race, "gender": "MALE", "box": (1, 1.125, 0, .25)}]
        with tempfile.TemporaryDirectory() as tmp, patch("merge_races.log"):
            out = Path(tmp)
            atlas = out / relative
            atlas.parent.mkdir(parents=True)
            shutil.copy2(original, atlas)
            expanded = patch_atlas(
                cfg, root, out, placements, {"HUMAN_MALE": (0, .125, 0, .25)},
                out / "manual", relative, width_scale=2)
            self.assertEqual(expanded[0], relative)
            result = load_blp(out / expanded[1])
            self.assertEqual(result.size, (image.width * 2, image.height))
            self.assertEqual(atlas.read_bytes(), original.read_bytes())
            self.assertEqual(result.crop((0, 0, image.width, image.height)).tobytes(), image.tobytes())
            cell = result.crop((image.width, 0, image.width + image.width // 8, image.height // 4))
            mask = image.crop((0, 0, image.width // 8, image.height // 4)).getchannel("A")
            source = load_blp(root / cfg["races_dir"] / race["folder"] / "Portraits/male.png")
            expected = source.resize(mask.size, Image.LANCZOS)
            expected.putalpha(ImageChops.multiply(expected.getchannel("A"), mask))
            self.assertEqual(cell.tobytes(), expected.tobytes())


class RaceAssetIsolationTests(unittest.TestCase):
    def test_extensionless_murloc_texture_dependency_resolves_to_existing_blp(self):
        root = SOURCE.parents[4] / "03-Races/30-Murloc"
        relative = "Creature/WhimMurloc/WhimPlayer.m2"
        dependencies = model_dependencies(ci_find(root, relative), relative)
        reflection = "creature/whimmurloc/armorreflect4.blp"
        self.assertIn(reflection, dependencies)
        self.assertTrue(ci_find(root, reflection).is_file())
        self.assertNotIn(reflection.removesuffix(".blp"), dependencies)

    def test_model_texture_paths_are_relocated_without_changing_geometry(self):
        original = b"Character/Orc/Male/OrcMaleSkin.blp\0"
        data = bytearray(104) + original
        struct.pack_into("<II", data, 80, 1, 88)
        struct.pack_into("<4I", data, 88, 0, 0, len(original), 104)
        target = "Variants/Maghar/Character/Orc/Male/OrcMaleSkin.blp"
        changed = remap_model_texture_paths(data, {original[:-1].decode().lower(): target})
        self.assertEqual(changed[:96], data[:96])
        self.assertEqual(changed[104:len(data)], original)
        size, offset = struct.unpack_from("<II", changed, 96)
        self.assertEqual(changed[offset:offset + size], target.encode() + b"\0")

    def test_replacing_npc_clears_old_customizations_and_rejects_playable_races(self):
        dbs = load_tables(SOURCE.parents[2] / "DBFilesClient")
        sections = dbs["CharSections"]
        row = bytearray(sections.recs[0])
        sections.set_u32(row, 1, 16)
        sections.recs.append(row)
        skills = dbs["SkillRaceClassInfo"]
        for mask in (1 << 15, (1 << 15) | (1 << 7), 0):
            record = bytearray(skills.recs[0])
            skills.set_u32(record, 2, mask)
            skills.recs.append(record)
        displays = [bytes(r) for r in dbs["CreatureDisplayInfo"].recs]
        remove_non_playable_race(dbs, 16)
        self.assertFalse(any(sections.u32(r, 1) == 16 for r in sections.recs))
        self.assertNotIn(1 << 15, [skills.u32(r, 2) for r in skills.recs])
        self.assertEqual([skills.u32(r, 2) for r in skills.recs][-2:], [1 << 7, 0])
        self.assertEqual([bytes(r) for r in dbs["CreatureDisplayInfo"].recs], displays)
        with self.assertRaisesRegex(ValueError, "jouable"):
            remove_non_playable_race(dbs, 1)


class BLPTextureWriterTests(unittest.TestCase):
    def test_directly_sampled_atlases_have_complete_mip_chains(self):
        from PIL import Image
        for size in ((8, 8), (8, 4)):
            with self.subTest(size=size), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "extra.blp"
                save_blp_argb(Image.new("RGB", size, (100, 60, 30)), path)
                data = path.read_bytes()
                offsets = struct.unpack_from("<16I", data, 20)
                lengths = struct.unpack_from("<16I", data, 84)
                width, height = size
                level = 0
                while True:
                    self.assertEqual(lengths[level], width * height)
                    self.assertLessEqual(offsets[level] + lengths[level], len(data))
                    if width == height == 1:
                        break
                    width, height = max(1, width // 2), max(1, height // 2)
                    level += 1
                self.assertTrue(all(length == 0 for length in lengths[level + 1:]))

    def test_top_level_retains_close_palette_colors_exactly(self):
        from PIL import Image
        image = Image.new("RGB", (4, 4))
        image.putdata([(100, 60, 30), (101, 61, 31)] * 8)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "skin.blp"
            save_blp_argb(image, path)
            self.assertEqual(load_blp(path).convert("RGB").tobytes(), image.tobytes())


class OrcHDTextureTests(unittest.TestCase):
    def test_recolors_warm_and_glowing_eyes_without_changing_surroundings(self):
        from PIL import Image
        image = Image.new("RGBA", (256, 64), (40, 150, 30, 255))
        image.putpixel((215, 32), (255, 75, 0, 255))
        image.putpixel((213, 31), (255, 0, 45, 255))
        image.putpixel((220, 32), (0, 140, 255, 180))
        image.putpixel((215, 0), (0, 140, 255, 255))
        for color, expected_hue in (("red", 0), ("yellow", 45)):
            with self.subTest(color=color):
                recolored = recolor_orc_eyes(image, color)
                for point in ((215, 32), (213, 31), (220, 32)):
                    hue = recolored.convert("HSV").getpixel(point)[0] * 360 / 255
                    self.assertLess(min(abs(hue - expected_hue), 360 - abs(hue - expected_hue)), 12)
                self.assertEqual(recolored.getpixel((220, 32))[3], 180)
                self.assertEqual(recolored.getpixel((215, 0)), image.getpixel((215, 0)))
                self.assertEqual(recolored.getpixel((10, 32)), image.getpixel((10, 32)))

    def test_pupilless_red_eye_replaces_dark_pupil_with_a_glow(self):
        from PIL import Image
        for sex in (0, 1):
            with self.subTest(sex=sex):
                image = Image.new("RGBA", (256, 64), (30, 130, 20, 255))
                for y in range(20, 45):
                    for x in range(205, 250):
                        image.putpixel((x, y), (180, 20, 10, 255))
                pupil = [(x, y) for y in range(25, 34) for x in range(222, 229)]
                for point in pupil:
                    image.putpixel(point, (0, 0, 0, 255))
                recolored = recolor_orc_eyes(image, "red", pupilless=True, sex=sex)
                red, green, blue, _ = recolored.getpixel((225, 29))
                self.assertGreater(red, 200)
                self.assertGreater(green, 30)
                self.assertGreater(blue, 20)
                for point in pupil:
                    self.assertGreater(recolored.getpixel(point)[0], 150)
                self.assertEqual(recolor_orc_eyes(image, "yellow").getpixel((225, 29)), (0, 0, 0, 255))

    def test_writes_eye_color_overrides_without_changing_shared_hd_texture(self):
        base = SOURCE.parents[2]
        db = load_tables(base / "DBFilesClient")["CharSections"]
        row = bytearray(next(r for r in db.recs
                             if [db.u32(r, c) for c in (1, 2, 3, 9)] == [2, 0, 1, 0]))
        source = db.s(db.u32(row, 5)).replace("\\", "/")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            original = (base / source).read_bytes()
            toned_source = f"Variants/Orc/brown/{source}"
            target = out / toned_source
            target.parent.mkdir(parents=True)
            shutil.copy2(base / source, target)
            db.set_u32(row, 5, db.add_s(toned_source))
            created = recolor_orc_eye_textures(db, [row], out, "yellow", "brown", "Mag'har Orc")
            self.assertEqual(len(created), 1)
            output_path = db.s(db.u32(row, 5)).replace("\\", "/")
            self.assertEqual(output_path, f"Variants/Orc/brown/Eyes/yellow/{source}")
            self.assertTrue((out / output_path).is_file())
            self.assertEqual((base / source).read_bytes(), original)
            self.assertEqual(load_blp(out / output_path).size, load_blp(base / source).size)

    def test_remaps_body_face_and_ear_textures_without_changing_hair_or_shared_assets(self):
        base = SOURCE.parents[2]
        db = load_tables(base / "DBFilesClient")["CharSections"]
        rows = [bytearray(next(r for r in db.recs
                               if [db.u32(r, c) for c in (1, 2, 3)] == [2, 1, section]
                               and (section != 3 or db.s(db.u32(r, 6)))))
                for section in (0, 1, 3)]
        originals = {(i, c): db.s(db.u32(row, c)).replace("\\", "/")
                     for i, row in enumerate(rows) for c in (4, 5, 6)}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for path in set(originals.values()) - {""}:
                target = out / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(base / path, target)
            before = {p: (out / p).read_bytes() for p in set(originals.values()) - {""}}
            created = recolor_skin_textures(db, rows, out, "brown", "Mag'har Orc")
            for i, c in ((0, 4), (0, 5), (1, 4), (1, 5)):
                path = db.s(db.u32(rows[i], c))
                self.assertIn(path, created)
                self.assertEqual(load_blp(out / path).size, load_blp(out / originals[i, c]).size)
            for c in (4, 5, 6):
                self.assertEqual(db.s(db.u32(rows[2], c)).replace("\\", "/"), originals[2, c])
            self.assertTrue(all((out / p).read_bytes() == data for p, data in before.items()))

    def test_tints_skin_without_recoloring_eyes_teeth_or_transparency(self):
        from PIL import Image
        image = Image.new("RGBA", (4, 1))
        image.putdata([(100, 160, 50, 180), (40, 64, 20, 0),
                       (230, 110, 30, 255), (230, 225, 210, 255)])
        for tone in ("red", "brown"):
            with self.subTest(tone=tone):
                changed = recolor_character_skin(image, tone)
                self.assertEqual(changed.getchannel("A").tobytes(), image.getchannel("A").tobytes())
                for x in (2, 3):
                    self.assertEqual(changed.getpixel((x, 0)), image.getpixel((x, 0)))
                light, dark = changed.getpixel((0, 0)), changed.getpixel((1, 0))
                self.assertGreater(light[0], light[1])
                self.assertGreater(light[1], light[2])
                self.assertGreater(light[0], dark[0])

    def test_skin_colors_are_tinted_whole_or_not_at_all(self):
        from PIL import Image
        db = load_tables(SOURCE.parents[2] / "DBFilesClient")["CharSections"]
        template = next(r for r in db.recs if [db.u32(r, c) for c in (1, 2, 3)] == [2, 0, 0])
        textures = {  # olive body straddling the old 55° bound; grey color with a few greenish pixels
            "olive_body.png": [(150, 150, 40)] * 15 + [(140, 155, 45)],
            "olive_face.png": [(150, 150, 40)] * 16,
            "grey_body.png": [(120, 120, 125)] * 16,
            "grey_face.png": [(120, 120, 125)] * 15 + [(80, 140, 60)],
        }
        rows = []
        for color, section, texture in ((0, 0, "olive_body.png"), (0, 1, "olive_face.png"),
                                        (1, 0, "grey_body.png"), (1, 1, "grey_face.png")):
            row = bytearray(template)
            for col, value in ((3, section), (9, color)):
                db.set_u32(row, col, value)
            db.set_u32(row, 4, db.add_s(texture))
            db.set_u32(row, 5, db.add_s(""))
            db.set_u32(row, 6, db.add_s(""))
            rows.append(row)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for name, pixels in textures.items():
                image = Image.new("RGB", (4, 4))
                image.putdata(pixels)
                image.save(out / name)
            recolor_skin_textures(db, rows, out, "red", "Fel Orc")
            olive = [load_blp(out / db.s(db.u32(row, 4))).convert("HSV") for row in rows[:2]]
            self.assertTrue(all(h * 360 / 255 < 30 for image in olive for h, _, _ in image.getdata()))
            self.assertEqual([db.s(db.u32(row, 4)) for row in rows[2:]], ["grey_body.png", "grey_face.png"])

    def test_rejects_transparent_skin_instead_of_dropping_alpha(self):
        from PIL import Image
        db = load_tables(SOURCE.parents[2] / "DBFilesClient")["CharSections"]
        row = bytearray(next(r for r in db.recs
                             if [db.u32(r, c) for c in (1, 2, 3)] == [2, 0, 0]))
        db.set_u32(row, 4, db.add_s("skin.png"))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            Image.new("RGBA", (4, 4), (60, 110, 30, 127)).save(out / "skin.png")
            with self.assertRaisesRegex(ValueError, "transparente"):
                recolor_skin_textures(db, [row], out, "brown", "Mag'har Orc")


class TrollHDTextureTests(unittest.TestCase):
    def setUp(self):
        source = SOURCE.parents[4] / "03-Races/28-Drakkari-Troll"
        self.db = load_tables(source / "DBFilesClient")["CharSections"]
        self.rows = [bytearray(r) for r in self.db.recs if self.db.u32(r, 1) == 28]

    def test_imported_hair_labels_resolve_for_direct_and_inherited_troll_appearances(self):
        root = SOURCE.parents[4]
        cfg = json.loads((root / "merge-config.json").read_text(encoding="utf-8"))
        cfg["races"] = [r for r in cfg["races"] if r["name"] in ("Forest Troll", "Drakkari Troll")]
        strings = SOURCE.with_name("GlueStrings.lua").read_text(encoding="utf-8-sig")
        labels = set(re.findall(r"(?m)^((?:HAIR|FACIAL_HAIR)_\w+)\s*=", strings))
        with tempfile.TemporaryDirectory() as tmp, patch("merge_races.log"):
            out = Path(tmp)
            shutil.copytree(root / cfg["base"] / "DBFilesClient", out / "DBFilesClient")
            dbs = load_tables(out / "DBFilesClient")
            results, _, _ = merge_dbc_and_files(cfg, root, out, dbs)
            races = dbs["ChrRaces"]
            for result in results:
                row = next(r for r in races.recs if races.u32(r, 0) == result["target"])
                for col, prefix, suffix in ((67, "HAIR_", "_STYLE"), (67, "HAIR_", "_COLOR"),
                                             (65, "FACIAL_HAIR_", ""), (66, "FACIAL_HAIR_", "")):
                    with self.subTest(race=result["name"], col=col, suffix=suffix):
                        self.assertIn(prefix + races.s(races.u32(row, col)) + suffix, labels)

    def test_missing_customization_labels_are_defined_for_imported_races(self):
        root = SOURCE.parents[4]
        cfg = json.loads((root / "merge-config.json").read_text(encoding="utf-8"))
        cfg["races"] = [r for r in cfg["races"] if r["name"] == "Murloc"]
        strings = SOURCE.with_name("GlueStrings.lua").read_text(encoding="utf-8-sig")
        with tempfile.TemporaryDirectory() as tmp, patch("merge_races.log"):
            out = Path(tmp)
            shutil.copytree(root / cfg["base"] / "DBFilesClient", out / "DBFilesClient")
            dbs = load_tables(out / "DBFilesClient")
            results, _, _ = merge_dbc_and_files(cfg, root, out, dbs)
            races = dbs["ChrRaces"]
            self.assertEqual(customization_label_lines(cfg, strings, races, results),
                             ['HAIR_MURLOCARMOR_STYLE = "Armure";', 'HAIR_MURLOCARMOR_COLOR = "";'])

            row = next(r for r in races.recs if races.u32(r, 0) == results[0]["target"])
            races.set_u32(row, 67, races.add_s("TENTACLES"))
            races.set_u32(row, 66, races.add_s("NONE"))
            with patch("merge_races.log") as log:
                lines = customization_label_lines(cfg, strings, races, results)
            self.assertEqual(lines, ["HAIR_TENTACLES_STYLE = HAIR_NORMAL_STYLE;",
                                     "HAIR_TENTACLES_COLOR = HAIR_NORMAL_COLOR;"])
            self.assertEqual(log.call_count, 2)

    def test_model_scale_replaces_inherited_display_scales(self):
        root = SOURCE.parents[4]
        cfg = json.loads((root / "merge-config.json").read_text(encoding="utf-8"))
        cfg["races"] = [r for r in cfg["races"] if r["name"] == "Highmountain Tauren"]
        self.assertEqual(cfg["races"][0]["model_scale"], 1)
        with tempfile.TemporaryDirectory() as tmp, patch("merge_races.log"):
            out = Path(tmp)
            shutil.copytree(root / cfg["base"] / "DBFilesClient", out / "DBFilesClient")
            dbs = load_tables(out / "DBFilesClient")
            results, _, _ = merge_dbc_and_files(cfg, root, out, dbs)
            races, cdi, cmd = dbs["ChrRaces"], dbs["CreatureDisplayInfo"], dbs["CreatureModelData"]
            race = next(r for r in races.recs if races.u32(r, 0) == results[0]["target"])
            displays, models, _ = player_rows(dbs, races.u32(race, 4), races.u32(race, 5))
            for display in displays:
                model = next(m for m in models if cmd.u32(m, 0) == cdi.u32(display, 1))
                self.assertEqual(struct.unpack_from("<f", display, 16)[0] * struct.unpack_from("<f", model, 16)[0], 1)
            facial, sec = dbs["CharacterFacialHairStyles"], dbs["CharSections"]
            for sex, horns in ((0, 9), (1, 8)):
                rows = [r for r in facial.recs if facial.u32(r, 0) == results[0]["target"] and facial.u32(r, 1) == sex]
                self.assertEqual(len(rows) % horns, 0)
                self.assertEqual({facial.u32(r, 4) for r in rows}, set(range(1, horns + 1)))
                self.assertEqual(len({tuple(facial.u32(r, c) for c in (3, 4, 5)) for r in rows}), len(rows))
                styles = {sec.u32(r, 8) for r in sec.recs if sec.u32(r, 1) == results[0]["target"]
                          and sec.u32(r, 2) == sex and sec.u32(r, 3) == 2}
                self.assertLessEqual(styles, {facial.u32(r, 2) for r in rows})
            tauren = next(r for r in races.recs if races.u32(r, 0) == 6)
            display = next(r for r in cdi.recs if cdi.u32(r, 0) == races.u32(tauren, 4))
            self.assertAlmostEqual(struct.unpack_from("<f", display, 16)[0], 1.35, 5)

    def test_high_elf_eye_textures_come_from_the_hd_base_when_not_extracted(self):
        required = {p.lower() for p in HIGH_ELF_EYE_TEXTURES}
        with tempfile.TemporaryDirectory() as tmp:
            rdir, out = Path(tmp) / "14-High-Elf", Path(tmp) / "out"
            rdir.mkdir()
            meta = {"appearance_textures": []}
            with self.assertRaisesRegex(FileNotFoundError, "base HD"):
                install_appearance_textures(meta, rdir, out, required)
            for relative in HIGH_ELF_EYE_TEXTURES:
                (out / relative).parent.mkdir(parents=True, exist_ok=True)
                (out / relative).write_bytes(b"blue")
            self.assertEqual(install_appearance_textures(meta, rdir, out, required), (0, 0))
            self.assertEqual({(out / p).read_bytes() for p in HIGH_ELF_EYE_TEXTURES}, {b"blue"})

    def test_source_donor_supplies_hd_assets_even_when_not_imported_as_a_race(self):
        root = SOURCE.parents[4]
        cfg = json.loads((root / "merge-config.json").read_text(encoding="utf-8"))
        cfg["races"] = [next(r for r in cfg["races"] if r["name"] == "Forest Troll")]
        rid = cfg["races"][0]["target"]
        donor = root / "03-Races/28-Drakkari-Troll"
        with tempfile.TemporaryDirectory() as tmp, patch("merge_races.log"):
            out = Path(tmp)
            shutil.copytree(root / cfg["base"] / "DBFilesClient", out / "DBFilesClient")
            dbs = load_tables(out / "DBFilesClient")
            merge_dbc_and_files(cfg, root, out, dbs)
            races = dbs["ChrRaces"]
            race = next(r for r in races.recs if races.u32(r, 0) == rid)
            _, models, _ = player_rows(dbs, races.u32(race, 4), races.u32(race, 5))
            cmd = dbs["CreatureModelData"]
            for row in models:
                path = model_path(cmd.s(cmd.u32(row, 2)))
                self.assertIn("DrakkariTroll", path)
                self.assertEqual(ci_find(out, path).read_bytes(), ci_find(donor, path).read_bytes())
                for dep in model_dependencies(ci_find(out, path), path):
                    self.assertIsNotNone(ci_find(out, dep))
            self.assertEqual(variant_model_sexes(dbs, rid, out), [0, 1])
            self.assertFalse((out / "Character/ForestTroll").exists())
            sections = dbs["CharSections"]
            rows = [r for r in sections.recs if sections.u32(r, 1) == rid]
            self.assertTrue(any(sections.s(sections.u32(r, 4)).startswith("Variants/Troll/forest/")
                                for r in rows))
            for row in rows:
                for col in (4, 5, 6):
                    path = sections.s(sections.u32(row, col))
                    if path:
                        self.assertIsNotNone(ci_find(out, path), path)

    def test_selected_skin_colors_are_contiguous_without_changing_hair_colors(self):
        hair = [bytes(r) for r in self.rows if self.db.u32(r, 3) == 3]
        selected = select_skin_colors(self.db, self.rows, [0, 1, 2, 3, 4, 8], "Forest Troll")
        for sex in (0, 1):
            for section in (0, 1, 4):
                colors = {self.db.u32(r, 9) for r in selected
                          if self.db.u32(r, 2) == sex and self.db.u32(r, 3) == section}
                self.assertEqual(colors, set(range(6)))
        self.assertEqual([bytes(r) for r in selected if self.db.u32(r, 3) == 3], hair)
        with self.assertRaisesRegex(ValueError, "absentes"):
            select_skin_colors(self.db, self.rows, [99], "Ice Troll")

    def test_forest_and_ice_tints_preserve_warm_details_and_shading(self):
        from PIL import Image
        image = Image.new("RGBA", (4, 1))
        image.putdata([(50, 130, 190, 255), (20, 52, 76, 120),
                       (220, 100, 25, 255), (230, 225, 210, 255)])
        forest = recolor_character_skin(image, "forest")
        ice = recolor_character_skin(image, "ice")
        for changed in (forest, ice):
            self.assertEqual(changed.getchannel("A").tobytes(), image.getchannel("A").tobytes())
            for x in (2, 3):
                self.assertEqual(changed.getpixel((x, 0)), image.getpixel((x, 0)))
            self.assertGreater(max(changed.getpixel((0, 0))[:3]), max(changed.getpixel((1, 0))[:3]))
        green = forest.getpixel((0, 0))
        pale_blue = ice.getpixel((0, 0))
        self.assertGreater(green[1], max(green[0], green[2]))
        self.assertGreater(pale_blue[2], pale_blue[0])
        self.assertGreater(min(pale_blue[:3]), min(green[:3]))


class AvailableRacesReportTests(unittest.TestCase):
    def setUp(self):
        self.dbs = load_tables(SOURCE.parents[2] / "DBFilesClient")
        races = self.dbs["ChrRaces"]
        row = bytearray(next(r for r in races.recs if races.u32(r, 0) == 8))
        races.set_u32(row, 0, 29)
        races.set_u32(row, 16, races.add_s("Troll des forêts"))
        races.set_u32(row, 11, races.add_s("FOREST_TROLL"))
        races.recs.append(row)
        self.dbs["CharBaseInfo"].recs.append(bytearray([29, 1]))
        self.cfg = {"glue": {"race_variants": [["Troll", "Forest Troll"]]}}
        self.results = [{"target": 29, "name": "Forest Troll"}]

    def test_lists_native_and_imported_playable_races_with_final_ids(self):
        text = available_races_markdown(self.cfg, self.dbs, self.results)
        self.assertIn("| 1 | Humain | Alliance | Human | Race principale |", text)
        self.assertIn("| 2 | Orc | Horde | Orc | Race principale |", text)
        self.assertIn("| 29 | Troll des forêts | Horde | FOREST_TROLL | Variante de Troll (ID 8) |", text)
        listed = [int(r.split("|")[1]) for r in text.splitlines()
                  if re.match(r"\| \d+ \|", r)]
        self.assertCountEqual(listed, {r[0] for r in self.dbs["CharBaseInfo"].recs})
        self.assertNotIn(16, listed)

    def test_skip_glue_does_not_claim_variant_navigation(self):
        text = available_races_markdown(self.cfg, self.dbs, self.results, include_glue=False)
        self.assertIn("| 29 | Troll des forêts | Horde | FOREST_TROLL | Race principale |", text)
        self.assertNotIn("Variante de", text)


def grid_model(n):
    """Flat n x n vertex grid as a WotLK M2 and its triangle list."""
    vertices = b"".join(struct.pack("<3f", x, y, 0.0) + bytes(36) for y in range(n) for x in range(n))
    header = bytearray(88)
    header[:4] = b"MD20"
    struct.pack_into("<I", header, 4, 264)
    struct.pack_into("<2I", header, 60, n * n, 88)
    triangles = []
    for y in range(n - 1):
        for x in range(n - 1):
            a = y * n + x
            triangles += [(a, a + 1, a + n), (a + 1, a + n + 1, a + n)]
    return bytes(header) + vertices, triangles


def build_skin(vertex_count, sections, bone_max=53):
    """sections: (geoset, triangles, bone_count); starts above 65535 go into ``level`` like modern exports."""
    indices, subs, batches = [], b"", b""
    for i, (geoset, triangles, bones) in enumerate(sections):
        start = len(indices)
        indices += [v for tri in triangles for v in tri]
        subs += struct.pack("<10H", geoset, start >> 16, 0, vertex_count, start & 0xFFFF,
                            len(indices) - start, bones, 0, 1, 0) + bytes(28)
        batches += struct.pack("<BbH2H", 0, 0, 0, i, i) + bytes(16)
    blobs = [struct.pack(f"<{vertex_count}H", *range(vertex_count)), struct.pack(f"<{len(indices)}H", *indices),
             b"", subs, batches]
    counts = [vertex_count, len(indices), 0, len(sections), len(sections)]
    header, body = b"SKIN", b""
    for count, blob in zip(counts, blobs):
        header += struct.pack("<2I", count, 48 + len(body))
        body += blob
    return header + struct.pack("<I", bone_max) + body


def skin_sections(skin):
    n_index, o_index = struct.unpack_from("<2I", skin, 12)
    n_sub, o_sub = struct.unpack_from("<2I", skin, 28)
    n_batch, o_batch = struct.unpack_from("<2I", skin, 36)
    indices = struct.unpack_from(f"<{n_index}H", skin, o_index)
    sections = []
    for i in range(n_sub):
        geoset, level, _, _, start, count = struct.unpack_from("<6H", skin, o_sub + i * 48)
        sections.append((geoset, level, [indices[t:t + 3] for t in range(start, start + count, 3)]))
    batches = [struct.unpack_from("<2H", skin, o_batch + i * 24 + 4) for i in range(n_batch)]
    return n_index, sections, batches


class SkinIndexLimitTests(unittest.TestCase):
    def test_skin_within_limit_is_unchanged(self):
        model, triangles = grid_model(4)
        skin = build_skin(16, [(0, triangles, 4)])
        self.assertIs(fit_skin(skin, model)[0], skin)

    def test_drops_geosets_unknown_to_wotlk_and_clears_high_start_bits(self):
        model, triangles = grid_model(110)
        body, extra, glove = triangles[:9000], triangles[9000:], triangles[:3000]
        skin = build_skin(110 * 110, [(0, body, 10), (19601, extra, 75), (402, glove, 12)])
        self.assertEqual(skin_sections(skin)[1][2][1], 1)
        fitted, report = fit_skin(skin, model)
        count, sections, batches = skin_sections(fitted)
        self.assertEqual(report["removed_geosets"], [19601])
        self.assertEqual(report["simplified"], 0)
        self.assertEqual(count, (len(body) + len(glove)) * 3)
        self.assertEqual(sections, [(0, 0, body), (402, 0, glove)])
        self.assertEqual(batches, [(0, 0), (1, 1)])
        self.assertEqual(struct.unpack_from("<I", fitted, 44)[0], 53)

    def test_simplifies_interior_without_moving_or_detaching_borders(self):
        model, triangles = grid_model(12)
        skin = build_skin(144, [(0, triangles[:120], 4), (401, triangles[120:], 4)])
        fitted, report = fit_skin(skin, model, limit=300)
        count, sections, _ = skin_sections(fitted)
        self.assertLessEqual(count, 300)
        self.assertGreater(report["simplified"], 0)
        used = {v for _, _, tris in sections for tri in tris for v in tri}
        border = {y * 12 + x for y in range(12) for x in range(12) if x in (0, 11) or y in (0, 11)}
        shared = set(v for tri in triangles[:120] for v in tri) & set(v for tri in triangles[120:] for v in tri)
        self.assertLessEqual(border | shared, used)
        area = sum(abs((b % 12 - a % 12) * (c // 12 - a // 12) - (c % 12 - a % 12) * (b // 12 - a // 12)) / 2
                   for _, _, tris in sections for a, b, c in tris)
        self.assertAlmostEqual(area, 121)

    def test_simplification_keeps_eyes_and_small_pieces_intact(self):
        model, triangles = grid_model(40)
        eye = [t for t in triangles if all(v % 40 in (20, 21, 22) and v // 40 in (20, 21, 22) for v in t)]
        body = [t for t in triangles if t not in eye]
        fitted, report = fit_skin(build_skin(1600, [(0, body, 4), (0, eye, 4)]), model, limit=len(triangles) * 2)
        _, sections, _ = skin_sections(fitted)
        self.assertGreater(report["simplified"], 0)
        self.assertEqual(sections[1][2], eye)

    def test_promotes_modern_body_parts_closing_the_visible_body(self):
        model, triangles = grid_model(12)
        patch = [t for t in triangles if all(v % 12 in (5, 6, 7) and v // 12 in (5, 6, 7) for v in t)]
        body = [t for t in triangles if t not in patch]
        jewel = [t for t in body if all(v % 12 in (2, 3) and v // 12 in (2, 3) for v in t)]
        sections = [(0, body, 4), (2201, patch, 4), (2301, patch, 4), (2401, jewel, 4), (2202, patch, 4)]
        fitted, report = fit_skin(build_skin(144, sections), model, limit=len(triangles) * 3)
        _, kept, _ = skin_sections(fitted)
        self.assertEqual(report["promoted_geosets"], [2201])
        self.assertEqual([(geoset, tris) for geoset, _, tris in kept], [(0, body), (0, patch)])
        # An overlay redrawing visible geometry (eye reflection) is not a body part.
        sections.append((2501, body[:40] + patch[:4], 4))
        _, report = fit_skin(build_skin(144, sections), model, limit=len(triangles) * 3)
        self.assertEqual(report["promoted_geosets"], [2201])

    def test_single_unselectable_customization_variant_is_a_body_part(self):
        model, triangles = grid_model(12)
        sections = [(0, triangles, 4), (301, triangles[:6], 4), (302, [], 4), (102, triangles[:4], 4),
                    (103, triangles[4:8], 4)]
        fitted, report = fit_skin(build_skin(144, sections), model, limit=750,
                                  choices={0: {0}, 1: {0}, 2: {0}, 3: {0}})
        self.assertEqual(report["promoted_geosets"], [301])
        self.assertEqual([(g, tris) for g, _, tris in skin_sections(fitted)[1]],
                         [(0, triangles), (0, triangles[:6])])

    def test_glow_drawn_on_every_character_moves_to_death_knight_glow(self):
        model, triangles = grid_model(12)
        sections = [(0, triangles, 4), (1701, triangles[:4], 4), (1702, triangles[4:8], 4),
                    (1703, triangles[8:12], 4), (2201, triangles[:2], 4)]
        fitted, report = fit_skin(build_skin(144, sections), model, limit=740)
        self.assertTrue(report["eyeglow_moved"])
        self.assertEqual([(g, tris) for g, _, tris in skin_sections(fitted)[1]],
                         [(0, triangles), (1703, triangles[:4])])

    def test_eye_reflection_batches_are_stripped(self):
        model, triangles = grid_model(4)
        skin = bytearray(build_skin(16, [(0, triangles[:4], 4), (0, triangles[4:], 4)]))
        _, o_batch = struct.unpack_from("<2I", skin, 36)
        struct.pack_into("<H", skin, o_batch + 2, EYE_REFLECT_SHADER)
        stripped, removed = strip_shader_batches(bytes(skin), EYE_REFLECT_SHADER)
        self.assertEqual(removed, 1)
        self.assertEqual(skin_sections(stripped)[2], [(1, 1)])

    def test_eyes_texture_type_is_replaced_by_joined_iris_halves(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as tmp:
            src, out = Path(tmp, "src"), Path(tmp, "out")
            src.mkdir()
            for suffix, iris in (("_2", (1, 1)), ("_1", (6, 1))):
                image = Image.new("RGB", (8, 4), (90, 40, 30))
                image.putpixel(iris, (250, 160, 0))
                save_blp_argb(image, src / f"eyes3_0{suffix}.blp")
            eyes = install_eye_texture(src, out, "eyes3_0")
            joined = load_blp(eyes).convert("RGB")
            self.assertEqual([joined.getpixel(p)[1] > 100 for p in ((1, 1), (6, 1))], [True, True])
            # A ready-made texture with both irises takes precedence (Mechagnome).
            both = Image.new("RGB", (8, 4), (10, 90, 200))
            save_blp_argb(both, src / "eyes3_0_0.blp")
            self.assertEqual(load_blp(install_eye_texture(src, out, "eyes3_0")).convert("RGB").getpixel((4, 2))[2] > 150,
                             True)
        header = bytearray(88)
        header[:4] = b"MD20"
        struct.pack_into("<I", header, 4, 264)
        struct.pack_into("<2I", header, 80, 2, 88)
        model = bytes(header) + struct.pack("<4I", 1, 0, 0, 0) + struct.pack("<4I", 5, 0, 0, 0)
        data, count = hardcode_model_texture(model, EYE_TEXTURE_TYPE, "custom/eyes/eyes3_0.blp")
        self.assertEqual(count, 1)
        kind, _, size, start = struct.unpack_from("<4I", data, 104)
        self.assertEqual((kind, bytes(data[start:start + size])), (0, b"custom\\eyes\\eyes3_0.blp\0"))
        self.assertEqual(struct.unpack_from("<I", data, 88)[0], 1)

    def test_hair_and_facial_variants_follow_dbc_choices(self):
        model, triangles = grid_model(12)
        sections = [(0, triangles[:100], 4), (2, triangles[100:110], 4), (3, triangles[110:120], 4),
                    (101, triangles[120:130], 4), (102, triangles[140:150], 4), (301, triangles[130:140], 4),
                    (2201, triangles, 4)]
        skin = build_skin(144, sections)
        fitted, _ = fit_skin(skin, model, limit=500, choices={0: {0, 2}, 1: {0}, 2: {0}, 3: {1}})
        self.assertEqual([geoset for geoset, _, _ in skin_sections(fitted)[1]], [0, 2, 301])
        # Group 2 has no variant 4 in the skin: the facial columns are not trusted.
        fitted, _ = fit_skin(skin, model, limit=500, choices={0: {0, 2}, 1: {0}, 2: {4}, 3: {1}})
        self.assertEqual([geoset for geoset, _, _ in skin_sections(fitted)[1]], [0, 2, 101, 102, 301])


if __name__ == "__main__":
    run_logged(unittest.main, __file__)


class CustomizationRowsTests(unittest.TestCase):
    ROOT = Path(__file__).parent

    def test_model_variants_become_hair_and_facial_rows(self):
        from customization import facial_rows, hair_rows, skin_geoset_variants
        skin = (self.ROOT / "03-Races/66-Highmountain-Tauren/custom/highmountain/native/male"
                / "highmountaintaurenmale00.skin").read_bytes()
        variants = skin_geoset_variants(skin)
        ids = iter(range(100, 200))
        hair = hair_rows(variants, 28, 0, lambda: next(ids))
        self.assertEqual([struct.unpack("<6I", r)[4] for r in hair], list(range(1, 9)))
        facial = facial_rows(variants, 28, 0)
        self.assertEqual(struct.unpack("<8I", facial[0])[2:6], (0, 0, 0, 0))
        self.assertEqual(len(facial), 9)

    def test_dark_iron_skin_colors_are_deduplicated(self):
        from customization import SEC_COLOR, SEC_SEX, SEC_TYPE, dedupe_colors
        sec = load_tables(self.ROOT / "03-Races/48-Dark-Iron-Dwarf/DBFilesClient")["CharSections"]
        rows = [r for r in sec.recs if sec.u32(r, 1) == 48]
        kept = dedupe_colors(sec, rows)
        for sex in (0, 1):
            colors = {sec.u32(r, SEC_COLOR) for r in kept
                      if sec.u32(r, SEC_SEX) == sex and sec.u32(r, SEC_TYPE) == 0}
            self.assertEqual(colors, set(range(len(colors))))
            self.assertLess(len(colors), 8)

    def test_excluded_skin_colors_disappear_with_their_faces_and_others_are_renumbered(self):
        from customization import SEC_COLOR, SEC_SEX, catalog, exclude, parse_exclusions
        sec = load_tables(self.ROOT / "03-Races/20-Pandaren/DBFilesClient")["CharSections"]
        rows = [r for r in sec.recs if sec.u32(r, 1) == 20]
        options = catalog(sec, rows, None, [], None, [])
        exclusions = parse_exclusions({"skin_color": {"female": [16, 19]}}, "Pandaren")
        kept, _, _ = exclude(sec, rows, None, [], None, [], exclusions, options, "Pandaren")
        female = [r for r in kept if sec.u32(r, SEC_SEX) == 1]
        textures = {sec.s(sec.u32(r, 4)).lower() for r in female}
        self.assertFalse(any(t.endswith(("skin00_16.blp", "skin00_19.blp")) for t in textures))
        self.assertEqual({sec.u32(r, SEC_COLOR) for r in female}, set(range(18)))
        self.assertEqual(len([r for r in kept if sec.u32(r, SEC_SEX) == 0]),
                         len([r for r in rows if sec.u32(r, SEC_SEX) == 0]))
        with self.assertRaisesRegex(ValueError, "index absents"):
            exclude(sec, kept, None, [], None, [], parse_exclusions({"face": [99]}, "Pandaren"),
                    catalog(sec, kept, None, [], None, []), "Pandaren")
        with self.assertRaisesRegex(ValueError, "inconnu"):
            parse_exclusions({"skin": [1]}, "Pandaren")

    def test_mechagnome_beards_are_offered_but_its_default_arms_are_not(self):
        from customization import facial_rows, skin_geoset_variants
        native = self.ROOT / "03-Races/67-Mechagnome/custom/mechagnome/native"
        male = facial_rows(skin_geoset_variants((native / "male/mechagnomemale00.skin").read_bytes()), 27, 0)
        self.assertEqual([struct.unpack("<8I", r)[3:6] for r in male],
                         [(0, 0, 0)] + [(v, 0, 0) for v in range(2, 7)])
        female = facial_rows(skin_geoset_variants((native / "female/mechagnomefemale00.skin").read_bytes()), 27, 1)
        self.assertEqual([struct.unpack("<8I", r)[2:6] for r in female], [(0, 0, 0, 0)])

    def test_fixed_facial_group_keeps_goblin_ears_out_of_facial_styles(self):
        from customization import fix_facial_geosets, parse_fixed_facial
        table = load_tables(self.ROOT / "03-Races/09-Goblin/DBFilesClient")["CharacterFacialHairStyles"]
        rows = [r for r in table.recs if table.u32(r, 0) == 9]
        noses = [table.u32(r, 4) for r in rows]
        fix_facial_geosets(table, rows, parse_fixed_facial({"2": 2}, "Goblin"))
        self.assertEqual({table.u32(r, 5) for r in rows}, {2})
        self.assertEqual([table.u32(r, 4) for r in rows], noses)
        with self.assertRaisesRegex(ValueError, "groupes 1, 2 ou 3"):
            parse_fixed_facial({"7": 1}, "Goblin")
