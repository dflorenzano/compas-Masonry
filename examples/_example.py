"""Shared steps of the headless examples.

Each example script builds its model from a compas_dem template with the same
defaults as `Model_blocks`, or reads the blocks imported in Rhino from the step 1
session file of its GitBook page (`page_model`), then runs the steps of its GitBook page in the order
the commands run them: material (`Model_material` + `Model_materialassign`),
contacts (`Model_contacts`), supports (`Model_supports`), problem and contact law
(`Problem_create`, `Problem_contactlaw`), and one solve per solver
(`Problem_setsolver`, `Problem_solve`). The numbers are read back through
`compas_masonry.results`, the module `Results_print` prints from, so a script and
a Rhino run of the same page print the same values.

Checks (PLAN_release_v1 D10):

- equilibrium: the sum of the support reactions equals the weight of the free
  blocks, to 1e-6 (CRA, RBE) or 1e-3 (LMGC90, a dynamic solve) relative;
- LMGC90 does not break: no block moves more than 1 % of the largest block
  diameter (D17: the example pages show LMGC90 results only when it holds);
- the largest support reaction of each solver is printed, as a report and not a
  pass/fail;
- force scale (PLAN D14): the largest support reaction over the weight of the
  heaviest block, the number `MasonrySession._force_scale` draws against.
"""

import pathlib
import sys

import compas
from compas_dem.analysis.resolve import _element_mass
from compas_dem.material import Stone
from compas_dem.problem import Problem
from compas_dem.problem.solvers import Solver
from compas_masonry.results import block_displacements
from compas_masonry.results import support_reactions

# The defaults of the commands, so a script and a Rhino run build the same problem.
CONTACT_TOLERANCE = 1e-3  # settings.blockmodel.contact_tolerance
CONTACT_MINIMUM_AREA = 1e-2  # settings.blockmodel.contact_minimum_area
MATERIAL = "LIMESTONE"  # Model_material > Stone > Predefined
FRICTION_ANGLE = 35.0  # Problem_contactlaw default phi [deg]
LMGC90 = {"duration": 1.0, "n_steps": 100}  # Problem_setsolver defaults

TOLERANCE = {"CRA": 1e-6, "RBE": 1e-6, "LMGC90": 1e-3}
BREAK_RATIO = 0.01

ASSETS = pathlib.Path(__file__).parent.parent / "gitbook" / ".gitbook" / "assets"


def page_model(name):
    """The blocks of an example page: the model of its step 1 session file.

    The geometry of these examples is imported in Rhino, so the session file is
    its only copy in the repository.
    """
    return compas.json_load(ASSETS / f"examples_{name}_1.json")["analysis"].model


def lowest_blocks(model, tolerance=1e-3):
    """The blocks that touch the ground plane: the ones a user picks in Model_supports."""
    zmin = {block.graphnode: min(z for _, _, z in block.modelgeometry.vertices_attributes("xyz")) for block in model.elements()}
    ground = min(zmin.values())
    return sorted(node for node, z in zmin.items() if z - ground < tolerance)


def block_diameter(model):
    largest = 0.0
    for block in model.elements():
        points = block.modelgeometry.vertices_attributes("xyz")
        for i, a in enumerate(points):
            for b in points[i + 1 :]:
                largest = max(largest, sum((p - q) ** 2 for p, q in zip(a, b)) ** 0.5)
    return largest


def prepare(model, contact_tolerance=CONTACT_TOLERANCE):
    """Material, contacts and supports: the Model_* steps of every example page.

    A model that already has supports (an imported BlockModel) keeps them."""
    material = Stone.from_predefined_material(MATERIAL)
    model.add_material(material)
    model.assign_material(material, elements=list(model.elements()))
    model.compute_contacts(tolerance=contact_tolerance, minimum_area=CONTACT_MINIMUM_AREA)
    if not any(block.is_support for block in model.elements()):
        model.add_supports(lowest_blocks(model))
    return model


def solve(model, solver):
    """One Problem_create + Problem_contactlaw + Problem_setsolver + Problem_solve."""
    import math

    problem = Problem(model, name="Problem_1")
    problem.set_contact_model("MohrCoulomb", mu=math.tan(math.radians(FRICTION_ANGLE)))
    problem.set_solver(solver)
    results = problem.solve()
    results.metadata["solver"] = solver.name
    return results


def run(name, model, solvers=("CRA", "RBE", "LMGC90"), contact_tolerance=CONTACT_TOLERANCE, tolerance=TOLERANCE):
    """Prepare, solve with each of `solvers`, check, print. Returns True if every check passes."""
    prepare(model, contact_tolerance)
    blocks = list(model.elements())
    supports = [block.graphnode for block in blocks if block.is_support]
    weight = sum(_element_mass(block) * 9.81 for block in blocks if not block.is_support)
    diameter = block_diameter(model)

    print(f"=== {name}: {len(blocks)} blocks, {len(supports)} supports, {len(list(model.contacts()))} contacts")
    print(f"weight of the free blocks: {weight / 1000:.4f} kN, largest block diameter {diameter:.4f} m")

    make = {"CRA": Solver.CRA, "RBE": Solver.RBE, "LMGC90": lambda: Solver.LMGC90(**LMGC90)}
    passed = True
    largest = {}
    for key in solvers:
        results = solve(model, make[key]())
        reactions = support_reactions(results, model)
        total = [sum(r[i] for _, r, _ in reactions) for i in range(3)]
        error = abs(total[2] - weight) / weight
        ok = error < tolerance[key]
        largest[key] = max(m for _, _, m in reactions)
        line = f"{key:<7} sum Rz {total[2] / 1000:10.4f} kN  rel. error {error:.1e}  {'PASS' if ok else 'FAIL'}"
        if key == "LMGC90":
            moved = max((row[0] for row in block_displacements(results, model, per_block=True)), default=0.0)
            holds = moved < BREAK_RATIO * diameter
            ok = ok and holds
            line += f"  max |u| {moved:.3e} m  {'holds' if holds else 'BREAKS'}"
        print(line)
        passed = passed and ok

    print("largest reaction: " + ", ".join(f"{key} {value / 1000:.4f} kN" for key, value in largest.items()) + " (reported only)")
    heaviest = max(_element_mass(block) * 9.81 for block in blocks)
    print(f"force scale: largest reaction / heaviest block weight = {largest[solvers[-1]] / heaviest:.2f}")
    print("ALL CHECKS PASS" if passed else "SOME CHECKS FAIL")
    return passed


def main(name, model, **options):
    sys.exit(0 if run(name, model, **options) else 1)
