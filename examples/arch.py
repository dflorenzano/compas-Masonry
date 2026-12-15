"""Arch: 15 voussoirs on two springing blocks (GitBook: Examples > Basic Assemblies > Arch).

Model_blocks > Arch with its defaults: rise 3 m, span 6 m, thickness 0.5 m,
depth 0.5 m, 15 blocks. Run from the repo root: `python examples/arch.py`.
"""

from _example import main

from compas_dem.models import BlockModel
from compas_dem.templates import ArchTemplate

if __name__ == "__main__":
    main("Arch", BlockModel.from_template(ArchTemplate(rise=3.0, span=6.0, thickness=0.5, depth=0.5, n=15)))
