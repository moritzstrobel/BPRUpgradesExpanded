"""Run from the repository root with python -B -m unittest discover -s Python/Tests -v."""

import hashlib
import json
from pathlib import Path
import unittest
import warnings

from Python.Tests.cfg_checks import (
    EFFECT, NPC, PACKS, ROOT, ROOTS, SETUP, UPGRADE, Inventory, external, source,
)


# UE-006 / UE-007: known inheritance difference. Pin both exact normalized
# bodies so that any new variant fails, even if it reuses these filenames.
DURABILITY = {
    "BPRUE_EffectPrototypes.cfg": "a81da5ece7efb05b8a0f1ed24c9d126d90e1984bc2aa47fd3071802d49c7d8bc",
    "BPRUE_SniperEffectPrototypes.cfg": "9be34d217bdaa5ae31efa9e7ba81ff8ae6bbeec01f0597eea7aff8f3a4412f52",
}


class LiveCFG(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = Inventory()
        for area, folder in ROOTS.items():
            root = ROOT / folder
            for path in sorted(root.rglob("*.cfg")):
                cls.data.add(source(area, path.relative_to(root)), path.read_text(encoding="utf-8-sig"))
        cls.index = external()

    def check_area(self, area):
        fields = {key for src, _, _, _, key, _ in self.data.references if src.area == area}
        for field in ("UpgradePrototypeSIDs", "UpgradePrototypeSID", "ref:Upgrades", "EffectPrototypeSIDs"):
            self.assertIn(field, fields, area)
        self.assertIn((area, "", NPC), self.data.scopes)

    def test_main(self):
        self.check_area("Main")
        self.check_area("Editions")

    def test_armor(self):
        self.check_area("Armor")

    def test_oxa(self):
        self.check_area("OXA")

    def test_dlc_load_paths(self):
        for area, packs in PACKS.items():
            required = {
                "Main": {UPGRADE, EFFECT, SETUP, "ItemPrototypes"},
                "Editions": {UPGRADE, SETUP, "ItemPrototypes"},
                "Armor": {"ItemPrototypes"},
                "OXA": {SETUP},
            }[area]
            for pack in packs:
                kinds = {k for a, p, k in self.data.scopes if (a, p) == (area, pack)}
                self.assertEqual(kinds, required, (area, pack))

    def test_references(self):
        localization = set()
        for path in (ROOT / "Python/Localization").glob("*_Localization.json"):
            for entry in json.loads(path.read_text(encoding="utf-8-sig"))["entries"]:
                self.assertFalse(entry["sid"] in localization, f"{path}: duplicate {entry['sid']}")
                localization.add(entry["sid"])
        errors = sorted(set(self.data.errors(self.index, localization)))
        self.assertFalse(errors, "\n".join(errors[:20]))

    def test_registrations(self):
        # OXA overlays cannot supply a missing Main registration.
        registered = {(src.area, "" if src.area == "Armor" else src.pack, sid) for src, _, _, sid, key, _ in self.data.references
                      if key == "UpgradePrototypeSIDs" and src.kind in (SETUP, "ArmorPrototypes", "ItemPrototypes")}
        lists = {(src.area, sid) for src, _, _, sid, key, _ in self.data.references if key == "ref:Upgrades"}
        effects = {(src.area, src.pack, owner) for src, _, _, _, key, owner in self.data.references
                   if key == "EffectPrototypeSIDs"}
        for (kind, sid), entries in self.data.definitions.items():
            for src, line, _ in entries:
                where = f"{src.path}:{line} {sid}"
                if kind == UPGRADE and not sid.endswith("Template"):
                    self.assertTrue((src.area, src.pack, sid) in registered, "Missing setup: " + where)
                    # Pistol conversions swap prototypes through quests.
                    if not sid.endswith("_BPRUE_PistolConversion"):
                        self.assertTrue((src.area, src.pack, sid) in effects, "Missing effects: " + where)
                if kind == NPC:
                    self.assertTrue((src.area, sid) in lists, "Unused list: " + where)

    def test_same_scope_definitions(self):
        for kind, pack, sid, group in self.data.collisions():
            locations = ", ".join(f"{path}:{line}" for path, line, _ in group)
            with self.subTest(sid=sid, scope=pack or "base"):
                files = {Path(path).name for path, _, _ in group}
                if (kind == UPGRADE and not pack and len(group) == 2
                        and sid in {"BPRUE_ModuleTemplate", "BPRUE_PistolModuleTemplate"}
                        and files == {"BPRUE_UpgradePrototypes.cfg", "UpgradePrototypes_patch_BPRUE_OXA_Weapons.cfg"}):
                    self.assertEqual(group[0][2], group[1][2], locations)
                    continue
                if kind == EFFECT and not pack and len(group) == 2:
                    if files == {"BPRUE_SharedEffectPrototypes.cfg", "BPRUE_SharedSpecializationEffectPrototypes.cfg"}:
                        self.assertEqual(group[0][2], group[1][2], locations)
                        continue
                    if sid == "BPRUE_DurabilityPerShotNeg15Effect":
                        actual = {Path(p).name: hashlib.sha256(body.encode()).hexdigest() for p, _, body in group}
                        self.assertEqual(actual, DURABILITY, locations)
                        warnings.warn(f"UE-007 unresolved inheritance: {sid} in {locations}")
                        continue
                self.fail(f"duplicate {kind} {sid}: {locations}")


# All negative examples are strings in memory. No temporary production copies.
def definition(sid, extra=""):
    return f"{sid} : struct.begin\n SID = {sid}\n{extra}\nstruct.end\n"


def sample(kind, area="Main", pack=""):
    base = f"DLCGameData/{pack}" if pack else "GameData"
    return source(area, Path(base, kind, "fixture.cfg"))


class IsolatedCFG(unittest.TestCase):
    def setUp(self):
        self.data = Inventory()

    def test_structure(self):
        for text in ("struct.end", "X : struct.begin\nY : struct.begin\nstruct.end",
                     "X : struct.begin {bpatch", "SID = loose", definition("X", "SID = Y")):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.data.add(sample(EFFECT), text)

    def test_bad_index(self):
        with self.assertRaisesRegex(ValueError, "invalid index"):
            self.data.add(sample(SETUP), definition("S", "UpgradePrototypeSIDs : struct.begin\n[x] = U\nstruct.end"))

    def test_patch_and_vanilla(self):
        patch = "Setup : struct.begin {bpatch}\nUpgradePrototypeSIDs : struct.begin\n[0] = Vanilla\nstruct.end\nstruct.end"
        self.data.add(sample(SETUP), patch + "\n" + patch)
        self.assertFalse(list(self.data.collisions()))
        vanilla = {("", SETUP): {"Setup"}, ("", UPGRADE): {"Vanilla"}}
        self.assertFalse(list(self.data.errors(vanilla, set())))

    def test_missing_references(self):
        self.data.add(sample(UPGRADE), definition("U", "EffectPrototypeSIDs : struct.begin\n[0] = Gone\nstruct.end"))
        self.data.add(sample(NPC), "List : struct.begin\nUpgradePrototypeSID = Missing\nstruct.end")
        self.data.add(sample(SETUP), definition("S", "UpgradePrototypeSIDs : struct.begin\n[0] = Unknown\nstruct.end"))
        self.data.add(sample(NPC), "Tech : struct.begin\nUpgrades : struct.begin {bpatch;refkey=Lost}\nstruct.end\nstruct.end")
        errors = list(self.data.errors({}, set()))
        self.assertEqual({e.split()[-1] for e in errors}, {"Gone", "Missing", "Unknown", "Lost"})

    def test_missing_localization_and_template(self):
        block = definition("U", "Text = sid_bprue_missing").replace("struct.begin", "struct.begin {refkey=BadParent}")
        self.data.add(sample(UPGRADE), block)
        errors = list(self.data.errors({}, set()))
        self.assertEqual({e.split()[-1] for e in errors}, {"BadParent", "sid_bprue_missing"})

    def test_conflicting_sid(self):
        self.data.add(sample(EFFECT), definition("E", "ValueMin = 1") + definition("E", "ValueMin = 2"))
        self.assertEqual([sid for _, _, sid, _ in self.data.collisions()], ["E"])

    def test_separate_packs(self):
        for pack in ("Deluxe", "Ultimate"):
            self.data.add(sample(UPGRADE, "Editions", pack), definition("U"))
        self.assertFalse(list(self.data.collisions()))

    def test_wrong_pack(self):
        with self.assertRaisesRegex(ValueError, "unexpected DLC"):
            sample(UPGRADE, "Editions", "DLC1")
        self.data.add(sample(UPGRADE, "Editions", "Deluxe"), definition("Other"))
        self.data.add(sample(SETUP, "Editions", "Ultimate"),
                      definition("S", "UpgradePrototypeSIDs : struct.begin\n[0] = Other\nstruct.end"))
        self.assertIn("outside scope", next(self.data.errors({}, set())))

    def test_optional_dependencies(self):
        for area, optional in (("Main", "Armor"), ("Main", "OXA"), ("Armor", "OXA"), ("OXA", "Armor")):
            with self.subTest(area=area, optional=optional):
                data = Inventory()
                data.add(sample(UPGRADE, optional), definition("Optional"))
                data.add(sample(NPC, area), "List : struct.begin\nUpgradePrototypeSID = Optional\nstruct.end")
                self.assertIn("outside scope", next(data.errors({}, set())))
