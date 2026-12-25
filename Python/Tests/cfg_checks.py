"""Static checks for BPRUE's current CFG subset. No model or report I/O."""

from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import re

from Python.Analysis.analyze_oxa_conflicts import SCALAR, STRUCT_BEGIN, STRUCT_END, modes

ROOT = Path(__file__).resolve().parents[2]
VANILLA = ROOT / "Python/VanillaReference"
ROOTS = {"Main": "GameLite", "Editions": "Editions/GameLite",
         "Armor": "Armor/GameLite", "OXA": "Compat/OXA/GameLite"}
EDITIONS = {"Deluxe", "PreOrder", "Ultimate"}
PACKS = {"Main": {"DLC1"}, "Editions": EDITIONS, "Armor": EDITIONS,
         "OXA": EDITIONS | {"DLC1"}}
UPGRADE = "UpgradePrototypes"
EFFECT = "EffectPrototypes"
SETUP = "WeaponGeneralSetupPrototypes"
NPC = "NPCPrototypes"
TARGET = {
    "UpgradePrototypeSID": UPGRADE, "UpgradePrototypeSIDs": UPGRADE,
    "RequiredUpgradeIDs": UPGRADE, "RequiredUpgradePrototypeSIDs": UPGRADE,
    "BlockingUpgradePrototypeSIDs": UPGRADE, "EffectPrototypeSIDs": EFFECT,
    "ApplyExtraEffectPrototypeSIDs": EFFECT,
}


@dataclass(frozen=True)
class Source:
    area: str
    pack: str
    kind: str
    path: str

    def sees(self, other):
        # Base technicians register DLC1, the Editions list spans its three packs.
        if self.kind == NPC and other.kind == UPGRADE and not self.pack and self.area == other.area:
            return True
        if other.pack and other.pack != self.pack:
            return False
        return (self.area == other.area or other.area == "Main"
                or (self.area == "OXA" and other.area == "Editions"))


def source(area, path):
    parts = path.parts
    pack = ""
    if parts[0] == "DLCGameData":
        pack = parts[1]
        if pack not in PACKS[area]:
            raise ValueError(f"{area}/{path}: unexpected DLC {pack}")
    elif parts[0] not in {"GameData", "ModGameData"} or "DLCGameData" in parts:
        raise ValueError(f"{area}/{path}: invalid load path")
    if area == "Editions" and not pack and path.parent.name != NPC:
        raise ValueError(f"{path}: missing Edition scope")
    return Source(area, pack, path.parent.name, f"{ROOTS[area]}/{path.as_posix()}")


def blocks(text, path):
    """Yield a complete top-level block with numbered fields and nested refkeys."""
    stack = []
    count = 0
    for line, raw in enumerate(text.splitlines(), 1):
        code = raw.partition("//")[0].strip()
        if not code:
            continue
        if match := STRUCT_BEGIN.fullmatch(code):
            name, flags = match.groups()
            options = modes(flags)
            if not stack:
                start, header, fields, body = line, options, [], []
            stack.append(name)
            for flag in options:
                if flag.startswith("refkey="):
                    fields.append((line, "ref:" + name, flag[7:]))
        elif stack and STRUCT_END.fullmatch(code):
            name = stack.pop()
            if not stack:
                count += 1
                yield start, name, header, fields, "\n".join(body)
                continue
        elif stack and (match := SCALAR.fullmatch(code)):
            key, value = match.groups()
            if key == "SID" and len(stack) > 1:
                continue
            if key == "SID" and value != stack[0]:
                raise ValueError(f"{path}:{line}: SID {value} differs from {stack[0]}")
            if stack[-1] in TARGET and not re.fullmatch(r"\[(?:\d+|\*)\]", key):
                raise ValueError(f"{path}:{line}: invalid index {key}")
            fields.append((line, stack[-1] if key.startswith("[") else key, value))
        else:
            raise ValueError(f"{path}:{line}: unexpected CFG line {code}")
        body.append(code)
    if stack:
        raise ValueError(f"{path}:{start}: unclosed block {stack[-1]}")
    # Historical compaction patch contains a comment banner only.
    if not count and path != "GameLite/GameData/UpgradePrototypes/UpgradePrototypes_patch_BPRUE.cfg":
        raise ValueError(f"{path}: empty CFG")


def names(path):
    return set(re.findall(r"^(\w+)\s*:\s*struct\.begin", path.read_text(encoding="utf-8-sig"), re.M))


def external():
    """Only indexed Vanilla types and the three OXA-only setup targets."""
    index = {("", kind): names(VANILLA / (kind + ".cfg")) for kind in (UPGRADE, EFFECT, SETUP, NPC)}
    for pack in PACKS["OXA"]:
        index[pack, SETUP] = names(VANILLA / "DLCGameData" / pack / "WeaponData" / (SETUP + ".cfg"))
    index["OXA", SETUP] = set()
    for path in (VANILLA / "OxaData").rglob("WeaponGeneralSetupPrototypes/*.cfg"):
        index["OXA", SETUP].update(names(path))
    # Some armor entries are carried forward from Vanilla arrays without a
    # matching definition in this snapshot. Only accept them in armor arrays.
    armor_files = {"": VANILLA / "ArmorPrototypes.cfg"}
    for pack in EDITIONS:
        armor_files[pack] = VANILLA / "DLCGameData" / pack / "ItemPrototypes.cfg"
    for pack, path in armor_files.items():
        armor = path.read_text(encoding="utf-8-sig")
        for owner, block in re.findall(r"(?ms)^(\w+)\s*:\s*struct\.begin(.*?)^struct\.end", armor):
            for array in re.findall(r"UpgradePrototypeSIDs\s*:\s*struct\.begin(.*?)struct\.end", block, re.S):
                index["Armor", pack, owner] = set(re.findall(r"^\s*\[\d+\]\s*=\s*(\w+)", array, re.M))
    return index


class Inventory:
    def __init__(self):
        self.definitions = defaultdict(list)
        self.references = []
        self.texts = []
        self.scopes = set()

    def add(self, src, text):
        self.scopes.add((src.area, src.pack, src.kind))
        for line, sid, flags, fields, body in blocks(text, src.path):
            if "bpatch" not in flags:
                if src.kind != NPC and sum(k == "SID" for _, k, _ in fields) != 1:
                    raise ValueError(f"{src.path}:{line}: expected one SID for {sid}")
                self.definitions[src.kind, sid].append((src, line, body))
            elif src.kind in (NPC, SETUP, EFFECT, UPGRADE):
                self.references.append((src, line, src.kind, sid, "patch", sid))
            for num, key, value in fields:
                if key in TARGET:
                    self.references.append((src, num, TARGET[key], value, key, sid))
                elif key == "ref:Upgrades" and src.kind == NPC:
                    self.references.append((src, num, NPC, value, key, sid))
                elif key == "ref:" + sid and src.kind in (UPGRADE, EFFECT) and value != "[0]":
                    self.references.append((src, num, src.kind, value, key, sid))
                elif key in ("Text", "Hint", "LocalizationSID") and "bprue" in value.lower():
                    if key == "LocalizationSID" and value.startswith("bprue_"):
                        value = f"sid_effects_{value}_name"
                    self.texts.append((src, num, value))

    def collisions(self):
        for (kind, sid), entries in self.definitions.items():
            scopes = defaultdict(list)
            for src, line, body in entries:
                scopes[src.pack].append((src.path, line, body))
            for pack, group in scopes.items():
                if len(group) > 1:
                    yield kind, pack, sid, group

    def errors(self, index, localization):
        for src, line, kind, sid, key, owner in self.references:
            holders = self.definitions.get((kind, sid), ())
            if any(src.sees(other) for other, _, _ in holders):
                continue
            if key != "ref:Upgrades" and sid in index.get((src.pack if kind == SETUP else "", kind), ()):
                continue
            if src.area == "OXA" and kind == SETUP and not src.pack and sid in index.get(("OXA", SETUP), ()):
                continue
            if (src.area == "Armor" and key == "UpgradePrototypeSIDs"
                    and sid in index.get(("Armor", src.pack, owner), ())):
                continue
            reason = "outside scope" if holders else "missing"
            yield f"{src.path}:{line}: {key} {reason} {kind} {sid}"
        for src, line, sid in self.texts:
            if sid not in localization:
                yield f"{src.path}:{line}: missing localization {sid}"
