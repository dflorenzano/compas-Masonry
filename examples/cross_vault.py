"""Cross vault of 184 blocks on four corners (GitBook: Examples > Historical Typologies > Cross Vault).

The geometry of the compas_dem example `dem_vault_cross`. CRA is left out: it does
not finish in a minute on this vault. LMGC90 takes about 75 s. Run from the repo
root: `python examples/cross_vault.py`.
"""

from _example import main
from _example import page_model

if __name__ == "__main__":
    main("Cross vault", page_model("cross_vault"), solvers=("RBE", "LMGC90"))
