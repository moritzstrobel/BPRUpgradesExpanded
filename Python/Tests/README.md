# BPRUE live CFG checks (UE-013)

Run from the BPRUpgradesExpanded repository root with Python 3 and the standard library.

```sh
python -B -m unittest discover -s Python/Tests -v
```

The tests read the working tree, including uncommitted CFG edits. Use the same command with `-k IsolatedCFG` for the in-memory examples only. No generator, Zone Kit session, package, report or installed game is needed. The repository snapshots and localization JSON must be present for live tests. The command writes no reports and `-B` suppresses bytecode caches.

## What a pass covers

- Strictly match the current line-based CFG subset, including nested blocks, comments, indexed references and `[*]` appends. Reject malformed or unbalanced structures. The historical GameData upgrade compaction file contains comments only. Reuse the lexical patterns and mode splitter in [analyze_oxa_conflicts.py](../Analysis/analyze_oxa_conflicts.py). Its tolerant parser omits line numbers and can ignore unmatched endings. The reporting entry point stays inactive.
- Read GameLite and Editions for Main, Armor/GameLite and Compat/OXA/GameLite for the optional downloads. Check the existing DLC1, Deluxe, PreOrder and Ultimate directory roles. Scope definitions by prototype family and pack. Explicit bpatch blocks reference existing targets for upgrades, effects, setups and technicians. Patches do not declare new prototypes.
- Check typed references for upgrade effects, prerequisites, blockers, setup and armor arrays, technician lists and their upgrade entries, upgrade/effect parents and managed BPRUE localization keys. Check that concrete upgrades are registered in their product area. Armor defines upgrades centrally for multiple apparel packs. Pistol conversions can swap prototypes through quests without effect arrays.
- Main must work without either option. Armor and OXA cannot require each other. OXA can refer to matching Main packs. Base and Editions technician lists span their own packs. Vanilla keys come from the checked-in 2.1.0 reference. Only OXA may use additional OxaData setup names. The five inherited armor SIDs without standalone definitions are accepted only in the matching Vanilla owner and pack array.
- Isolated examples cover broken nesting and indices, SID conflicts, missing references, cross-pack and optional dependencies, patches and legitimate Vanilla targets.

## Reading the result

Exit status zero means the static checks passed against the documented baseline. Review every warning. On the UE-013 input revision `179beb0`, 66 live CFGs yielded 16 passing tests and one known warning.

- **Open conflict (UE-007).** `BPRUE_DurabilityPerShotNeg15Effect` inherits from `DurabilityPerShotTemplate` in [BPRUE_EffectPrototypes.cfg](../../GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_EffectPrototypes.cfg#L245) and from `[0]` in [BPRUE_SniperEffectPrototypes.cfg](../../GameLite/ModGameData/BPRUpgradesExpanded/EffectPrototypes/BPRUE_SniperEffectPrototypes.cfg#L327). Only the two recorded normalized blocks produce a warning instead of failure. Changes to a conflicting pair require investigation. Do not refresh fingerprints to silence a failure. Remove this exception after an approved resolution.
- Fourteen shared effect duplicates and two Main/OXA module templates have matching bodies. The checks require equality for these file pairs. Runtime precedence remains unverified.
- **Review separately.** 56 Armor upgrades have no direct technician entry at this revision. Existing assignment is selective. Verify intended availability before treating an absence as a defect. The tests check stated references and links to lists, without assuming every upgrade must be sold.

The suite checks names and structure, without resolving complete engine inheritance, effective array merges, matching each technician to an intended loadout, or validating every asset and translation. It cannot certify DLC ownership, OXA version compatibility, cooked mount paths, UI, old saves or gameplay. Keep the 2.1.5 extraction and conflict review (UE-014), Zone Kit asset checks, cook and in-game acceptance separate. Passing these tests alone does not authorize removal of legacy tooling.
