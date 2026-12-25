# OXA tooling

Maintain `Compat/OXA/GameLite` directly under [maintenance rules](../../AGENTS.md). Check the OXA snapshot, target version, base arrays and projections. Existing diagnostics include [base validation](../Analysis/validate_oxa_compat.py) and [Edition validation](Analysis/validate_oxa_edition_compat.py). Inspect skipped groups and report freshness separately.

## Historical pipeline

Do not run `generate_all_oxa.py` during maintenance. Its stages were

1. Normal BPRUE generation (BaseGame, DLC and Editions).
2. OXA weapon discovery and upgrade-tree inventory.
3. Three-way BPRUE/Vanilla/OXA conflict analysis.
4. Base OXA compatibility CFG generation.
5. OXA-only weapon family integration (AKS-74N G2, Glock 17, P30L).
6. Edition compatibility projections based on the generated base compatibility arrays.
7. Base compatibility validation, then Edition validation.

Even `--skip-base` writes patch CFGs. `--no-validate` also suppresses checks.

## Directory layout

- `Analysis/`: discover OXA-only weapon prototypes and reconstruct effective upgrade/attachment structure.
- `CFGGenerators/`: OXA-specific BPRUE integration generators.
- `Reports/`: generated OXA inventory and tree reports, not hand-maintained data.

The shared Vanilla/OXA conflict analyzer and base compatibility generator
remain in `Python/Analysis` and `Python/CFGGenerators/Common`.
