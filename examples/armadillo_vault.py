"""Armadillo vault, 399 blocks (GitBook: Examples > Case Studies > Armadillo Vault).

The geometry of the compas_dem example `dem_armadillo`, with its 33 supports. The
faces of the blocks are not planar (up to 41 mm) and do not meet exactly, so the
contacts need a tolerance of 0.01 and RBE balances to 1e-3, not 1e-6. LMGC90 is
left out: with these contacts the vault collapses. Run from the repo root:
`python examples/armadillo_vault.py`.
"""

from _example import main
from _example import page_model

if __name__ == "__main__":
    main("Armadillo vault", page_model("armadillo_vault"), solvers=("RBE",), contact_tolerance=1e-2, tolerance={"RBE": 1e-3})
