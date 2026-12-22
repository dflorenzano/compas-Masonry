"""Arch under a point load and a support displacement (GitBook: Arch with Loads and Displacements).

The arch of `arch.py` solved with LMGC90 for four problems: self-weight, a 10 kN
point load on the crown, one support moved 20 mm outwards, and both together.
Run from the repo root: `python examples/arch_loads.py`.

Checks: the support reactions carry the weight and the load (1e-3 relative), the
moved support arrives where it was sent (2 %: LMGC90 results count the motion from
the end of the first of the 100 steps), the load raises the thrust, and spreading
the supports lowers it.
"""

import math
import sys

from _example import FRICTION_ANGLE
from _example import LMGC90
from _example import prepare

from compas_dem.analysis.resolve import _element_mass
from compas_dem.models import BlockModel
from compas_dem.problem import Problem
from compas_dem.problem.solvers import Solver
from compas_dem.templates import ArchTemplate
from compas_masonry.results import block_displacements
from compas_masonry.results import stored_transformation
from compas_masonry.results import support_reactions

CROWN = 7
SUPPORT = 0  # the springing block at +X
LOAD = -10000.0  # N, vertical
SPREAD = 0.02  # m, outwards


def top_face(model, node):
    """The face a user picks for a load from above."""
    mesh = next(block.modelgeometry for block in model.elements() if block.graphnode == node)
    return max(mesh.faces(), key=lambda face: mesh.face_centroid(face)[2])


def solve(model, load=0.0, spread=0.0):
    problem = Problem(model, name="Problem_1")
    problem.set_contact_model("MohrCoulomb", mu=math.tan(math.radians(FRICTION_ANGLE)))
    if load:
        group = problem.add_boundary_condition("Load_1")
        problem.add_point_load_at_face(block_index=CROWN, face_index=top_face(model, CROWN), force=[0.0, 0.0, load], boundary_condition=group)
    if spread:
        group = problem.add_boundary_condition("Displacement_1")
        problem.add_displacement(block_index=SUPPORT, displacement=[spread, 0.0, 0.0], boundary_condition=group)
    problem.set_solver(Solver.LMGC90(**LMGC90))
    return problem.solve()


def main():
    cases = [("self-weight", 0.0, 0.0), ("point load", LOAD, 0.0), ("displacement", 0.0, SPREAD), ("both", LOAD, SPREAD)]
    thrust = {}
    passed = True
    rows = []
    for name, load, spread in cases:
        model = prepare(BlockModel.from_template(ArchTemplate(rise=3.0, span=6.0, thickness=0.5, depth=0.5, n=15)))
        results = solve(model, load, spread)

        reactions = support_reactions(results, model)
        vertical = sum(force[2] for _, force, _ in reactions)
        expected = sum(_element_mass(block) * 9.81 for block in model.elements() if not block.is_support) - load
        thrust[name] = max(math.hypot(force[0], force[1]) for _, force, _ in reactions)

        moved = stored_transformation(results, SUPPORT).matrix[0][3]
        crown = next(u for _, u, _, label in block_displacements(results, model, per_block=True) if label == f"block {CROWN}")

        ok = abs(vertical - expected) / expected < 1e-3 and abs(moved - spread) <= 0.02 * abs(spread) + 1e-6
        passed = passed and ok
        rows.append(
            f"{name:<13} sum Rz {vertical / 1000:8.3f} kN  thrust {thrust[name] / 1000:7.3f} kN  "
            f"support ux {moved * 1000:7.3f} mm  crown uz {crown[2] * 1000:8.3f} mm  {'PASS' if ok else 'FAIL'}"
        )

    passed = passed and thrust["point load"] > thrust["self-weight"] > thrust["displacement"] and thrust["point load"] > thrust["both"] > thrust["displacement"]
    print("\n".join(rows))
    print("ALL CHECKS PASS" if passed else "SOME CHECKS FAIL")
    return passed


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
