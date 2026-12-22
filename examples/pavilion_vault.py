"""Pavilion vault of 387 blocks (GitBook: Examples > Historical Typologies > Pavilion Vault).

The geometry of compas_dem `data/pavillionvault`. CRA is left out: it does not
finish in a minute on this vault. LMGC90 takes about 100 s. The blocks do not meet
exactly, so RBE balances to 1e-5, not 1e-6. Run from the repo root:
`python examples/pavilion_vault.py`.
"""

from _example import main
from _example import page_model

if __name__ == "__main__":
    main("Pavilion vault", page_model("pavilion_vault"), solvers=("RBE", "LMGC90"), tolerance={"RBE": 1e-4, "LMGC90": 1e-3})
