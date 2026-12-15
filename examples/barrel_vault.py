"""Barrel vault on its two long edges (GitBook: Examples > Historical Typologies > Barrel Vault).

Model_blocks > BarrelVault with its defaults: span 6 m, length 6 m, rise 3 m,
thickness 0.5 m, 20 x 20 blocks. Run from the repo root:
`python examples/barrel_vault.py`.
"""

from _example import main

from compas_dem.models import BlockModel
from compas_dem.templates import BarrelVaultTemplate

if __name__ == "__main__":
    model = BlockModel.from_barrelvault(BarrelVaultTemplate(span=6.0, length=6.0, rise=3.0, thickness=0.5, vou_span=20, vou_length=20))
    model.clear_supports()  # as Model_blocks: the template marks rows the user did not pick (triage B03)
    # No CRA: on these 410 blocks it ran for more than 10 minutes with numerical
    # overflow warnings and did not finish (release stack, 2026-12-15).
    main("Barrel vault", model, solvers=("RBE", "LMGC90"))
