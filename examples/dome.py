"""Dome of 60 bricks on its lowest ring (GitBook: Examples > Historical Typologies > Dome).

The geometry of the compas_dem example `dem_dome` with 20 x 6 cells instead of
32 x 12, and without the two faces `Mesh.join` leaves inside each brick. CRA takes
about 30 s. Run from the repo root: `python examples/dome.py`.
"""

from _example import main
from _example import page_model

if __name__ == "__main__":
    main("Dome", page_model("dome"))
