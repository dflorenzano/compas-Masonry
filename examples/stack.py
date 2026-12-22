"""Stack of three blocks on a base plate (GitBook: Examples > Basic Assemblies > Stack of Blocks).

The geometry of compas_dem `examples/DEM_Analysis_Workflow/3_Blocks`. Run from
the repo root: `python examples/stack.py`.
"""

from _example import main
from _example import page_model

if __name__ == "__main__":
    main("Stack", page_model("stack"))
