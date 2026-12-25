---
name: bprue-production
description: Maintain BPRUpgradesExpanded (BPRUE) when reviewing or editing live CFGs, tracing upgrade SIDs, comparing Vanilla versions, updating localization, checking compatibility, or preparing packages and release evidence.
---

# BPRUE maintenance

Use paths from the [repository root](../../../README.md). Historical generation instructions and CFG banners describe provenance. The approved maintenance policy in [AGENTS.md](../../../AGENTS.md) governs current work.

## Start with the assignment and checkout

1. Identify the requested outcome, affected download, approval limits and whether the session is read-only. A ticket alone grants no production authority. In a multi-root workspace operate in BPRUpgradesExpanded. Check any nested instructions.
2. Run `git rev-parse --show-toplevel`, `git status -sb`, `git branch -vv`, `git diff` and `git diff --cached`. Include untracked files in the scope check. Verify the remote and assigned branch. Fetch the tracked remote and compare with `git rev-list --left-right --count 'HEAD...@{upstream}'`. For read-only reviews keep the requested revision fixed.
3. Before editing, fast-forward only if solely behind and local work is safe, using `git merge --ff-only '@{upstream}'`. Recheck status and reread targets. Stop affected work on failed sync, unclear base, divergence, conflicts or endangered edits. No automatic stash, reset, forced push or unilateral conflict resolution. Preserve unrelated staged work. Check local-only commits before pushing.

## Choose the live sources

| Download | Paths and boundaries |
| --- | --- |
| Main | `GameLite/GameData` patches Vanilla, `GameLite/ModGameData/BPRUpgradesExpanded` owns prototypes. Keep `GameLite/DLCGameData/DLC1`, `Editions/GameLite/DLCGameData/{Deluxe,PreOrder,Ultimate}` and the Editions NPC patch in their load scopes. |
| Armor | `Armor/GameLite` holds optional armor patches including DLC overrides. Trace shared resources and technicians without making Main require Armor. |
| OXA | `Compat/OXA/GameLite` holds the optional patch. Record the OXA version and load order. Check base arrays and Edition projections separately. Keep OXA-only references out of Main and Armor. |

[Edition inventory](../../../UE-006-Editionsanalyse.md) and [architecture inventory](../../../UE-010-Architekturanalyse.md) describe earlier states. Confirm every path and count against the checkout. The three downloads are fixed. Internal PAK count is technical.

## Trace and change one definition

1. Search for the exact identifier, for example `git grep -n -F 'BPRUE_Shared_RecoilPenalty8Effect' -- GameLite Editions Armor Compat/OXA`. Inspect the matching CFG blocks and any relevant local files. Record file, load scope, SID, parent via refurl/refkey, patch operations, inherited values and effective value. Separate definitions from references. Check duplicate definitions across modules before assuming a winner.
2. Trace the affected upgrade through GeneralSetup arrays, weapon or armor, technician, blockers, prerequisites, UI section, effects, localization and applicable conversion/quest references. Follow reverse references into optional modules. Inspect indexed array edits against the actual parent and preserve order and unrelated entries. See [SMG compatibility](../../../Python/CFGGenerators/SMGs/README.md) for inherited setups and aliases. Stop for unresolved identities, incompatible inheritance or unapproved gameplay decisions.
3. For an authorized edit change only the necessary live CFG fields. Preserve exact SID spelling, player items, installed upgrades, tree positions, DLC ownership and save compatibility. Record the before/after values and intended consumers. Never edit Vanilla to hide a conflict. In a read-only task stop at the proposed diff and checks.
4. Recheck affected blocks, balanced structures, references, duplicate SIDs, array indices, patch targets and load scopes. Compare changes to the recorded baseline including unchanged consumers. Report any ambiguous resolution. Text search alone cannot demonstrate engine behavior.

## Compare Vanilla versions

Treat `Python/VanillaReference` as protected 2.1.0 input per Moritz. Exclude its `OxaData` mod snapshot from Vanilla comparisons. Preserve the original tree. The 2.1.5 extraction and version verification are pending on the main machine. Require a separate verified snapshot for each version, with origin, build, extraction date, scope and checksums. Never overwrite or merge the trees. If either is missing or uncertain, document the gap and stop the comparison.

Compare equivalent relative paths and scopes, then added, removed and changed SIDs, inherited fields and array order. Trace changes into live patches and consumers across all downloads. Record old/new values, affected paths, conflict, proposed action and unresolved risks. Existing [analysis tools](../../../Python/Analysis/README.md) assist inspection. The OXA three-way analysis targets a mod snapshot. It cannot certify a game-version migration. UE-014 covers the planned repeatable version comparison. Require completed conflict assessment and verified extraction before 2.1.5 acceptance.

## Maintain localization

- Follow [Localization](../../../Python/Localization/README.md). Edit only the assigned SID and languages in `Python/Localization/*_Localization.json`. Check uniqueness, exact case, English, Russian and ChineseSimplified, aliases, placeholders and formatting. Preserve all unrelated translations and unmanaged asset entries. Review the JSON diff. Contributor import writes source files.
- On the main machine obtain specific approval before Zone Kit import, asset saves or snapshot export. Verify the target asset and existing template entry. Use the documented upsert, verify saved values after reload, refresh the snapshot and compare it with the JSON. Run the existing validator only within authorized write scope. It writes an audit and still uses parts of the old model. Inspect live CFG references independently, including OXA. Investigate discrepancies without regenerating CFGs. Without fresh evidence mark asset and in-game text checks pending.

## Evidence and tools

- **Available today.** Git diff and direct inspection, JSON checks, existing [OXA diagnostics](../../../Python/OXA/README.md), localization tooling and [packaging scripts](../../../Packaging/). Inspect inputs and side effects first. Model-based audits can disagree with maintained CFGs and overwrite reports. Stored reports are dated evidence. Do not run writing tools during read-only work.
- **Legacy.** Keep CFG generators, catalogs and their inputs intact. Do not run `generate_all_cfg.py`, `generate_all_oxa.py`, individual renderers or cleanup as maintenance shortcuts. Even skipping base generation writes OXA. Never roll back valid CFG edits to satisfy an old model.
- **Planned.** UE-013 will establish direct CFG validation and automated tests. Prove coverage before final generator retirement in UE-012. UE-014 modernization is pending. No new test or migration command is assumed available.
- **Cook and packaging.** With specific approval verify plugin, tool versions, staging and output paths. Existing PowerShell scripts for DLC1, Editions, Armor and OXA can clear staging and replace PAKs. Compare actual mount paths and packaged files against the approved download contents, including Core cook, assets, unexpected extras and duplicates. Keep cook logs and package versions separate from static results.
- **In game.** Check Main with and without Armor, each without OXA and with the agreed OXA version plus patch. Exercise old saves, existing items, installed upgrades, technician UI, text, save/reload and relevant DLC access. Record build, files, observations and pending tests. Require Moritz’s explicit release approval for the tested artifacts before publication.
- **Handoff.** Report evidence, remaining risks and approvals per stage. For authorized commits stage only owned changes, inspect staged diff and `git diff --cached --check`, limit commit paths, then verify commit and status. Push only when requested and verify upstream parity.
