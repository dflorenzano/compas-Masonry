"""Reproduce the open points of the solvers on the arch of `arch.py`.

Run from the repo root: `python examples/solver_checks.py`, or one check with
`python examples/solver_checks.py <name>`. Each check prints what it obtained, what
the release stack gave when the point was written down, and what a correct answer
would be. OPEN = the point is still there; FIXED = the correct answer came out;
CHANGED = neither, look at it. Every check runs in its own process, because LMGC90
keeps its state for the lifetime of a process.
"""

import math
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from _example import FRICTION_ANGLE
from _example import prepare

from compas_dem.analysis.resolve import _element_mass
from compas_dem.material import Stone
from compas_dem.models import BlockModel
from compas_dem.problem import Problem
from compas_dem.problem.solvers import Solver
from compas_dem.templates import ArchTemplate
from compas_dem.templates import DomeTemplate
from compas_masonry.results import stored_transformation
from compas_masonry.results import support_reactions

CROWN = 7
SUPPORT = 0


def arch():
    return prepare(BlockModel.from_template(ArchTemplate(rise=3.0, span=6.0, thickness=0.5, depth=0.5, n=15)))


def weight(model):
    """The weight of the free blocks, each with its own density [kN]."""
    return sum(_element_mass(block) * 9.81 for block in model.elements() if not block.is_support) / 1000


def solve(model, solver, load=0.0, loading="ramp", spread=0.0, cohesion=0.0, steps=100):
    """Solve the model; `load` is a downward force on the crown [N], `spread` an outward support movement [m]."""
    problem = Problem(model, name="Problem_1")
    problem.set_contact_model("MohrCoulomb", mu=math.tan(math.radians(FRICTION_ANGLE)), c=cohesion, t_c=cohesion)
    if load:
        mesh = next(block.modelgeometry for block in model.elements() if block.graphnode == CROWN)
        face = max(mesh.faces(), key=lambda f: mesh.face_centroid(f)[2])
        group = problem.add_boundary_condition("Load_1")
        problem.add_point_load_at_face(block_index=CROWN, face_index=face, force=[0.0, 0.0, -load], loading_type=loading, boundary_condition=group)
    if spread:
        group = problem.add_boundary_condition("Displacement_1")
        problem.add_displacement(block_index=SUPPORT, displacement=[spread, 0.0, 0.0], boundary_condition=group)
    problem.set_solver(Solver.LMGC90(duration=1.0, n_steps=steps) if solver == "LMGC90" else getattr(Solver, solver)())
    return problem.solve()


def vertical(results, model):
    return sum(force[2] for _, force, _ in support_reactions(results, model)) / 1000


def thrust(results, model):
    return max(math.hypot(force[0], force[1]) for _, force, _ in support_reactions(results, model)) / 1000


def gravity(solver):
    model = arch()
    return vertical(solve(model, solver), model)


def movement_ignored():
    still, moved = arch(), arch()
    return abs(thrust(solve(still, "CRA"), still) - thrust(solve(moved, "CRA", spread=0.02), moved))


def loaded(load, loading="ramp", cohesion=0.0):
    model = arch()
    return vertical(solve(model, "LMGC90", load=load, loading=loading, cohesion=cohesion), model)


def cohesion_effect():
    """The difference a cohesion and tensile strength of 1 MPa makes under a load that breaks the dry arch."""
    return abs(loaded(1e5, cohesion=1e6) - loaded(1e5))


def failure_reported():
    """1 if the results of a collapsed arch say in any way that it failed or did not converge."""
    model = arch()
    metadata = solve(model, "LMGC90", load=1e5).metadata
    return float(any(word in key.lower() for key in metadata for word in ("converged", "failed", "status", "collapse")))


def support_travel(steps):
    model = arch()
    return stored_transformation(solve(model, "LMGC90", spread=0.02, steps=steps), SUPPORT).matrix[0][3] * 1000


def mixed_densities(solver):
    """Reactions over weight for an arch whose upper blocks are twice as heavy."""
    model = arch()
    heavy = Stone(density=4400.0, fck=30.0, name="Heavy")
    model.add_material(heavy)
    model.assign_material(heavy, elements=[block for block in model.elements() if 4 <= block.graphnode <= 10])
    return vertical(solve(model, solver), model) / weight(model)


def dome_ring_contacts():
    """Contacts between the rings of the dome template (the graph edges that leave a ring)."""
    model = prepare(BlockModel.from_template(DomeTemplate(meridians=20, hoops=10)))
    height = {block.graphnode: block.modelgeometry.centroid()[2] for block in model.elements()}
    return float(sum(abs(height[u] - height[v]) > 1e-3 for u, v in model.graph.edges()))


W = 47.396  # the free blocks of the arch [kN]

# name: (what is measured, function, value when written down, correct value, tolerance)
CHECKS = {}


def check(name, text, function, noted, correct, tolerance):
    CHECKS[name] = (text, function, noted, correct, tolerance)


check("gravity_rbe", "RBE, self-weight: sum of vertical reactions [kN]", lambda: gravity("RBE"), 9.81 * W, W, 0.05)
check("gravity_cra", "CRA, self-weight: sum of vertical reactions [kN]", lambda: gravity("CRA"), 9.81 * W, W, 0.05)
check("cra_movement", "CRA, support moved 20 mm: change of the thrust [kN]", movement_ignored, 0.0, None, 1e-3)
check("lmgc90_no_flag", "LMGC90, arch collapsed under 100 kN: failure reported in the results (0 = no, 1 = yes)", failure_reported, 0.0, 1.0, 0.0)
check("lmgc90_instantaneous", "LMGC90, 10 kN applied as 'instantaneous': sum of vertical reactions [kN]", lambda: loaded(1e4, "instantaneous"), 49.894, W + 10, 0.05)
check("lmgc90_cohesion", "LMGC90, 100 kN with 1 MPa cohesion and tension: change against dry joints [kN]", cohesion_effect, 0.0, None, 1e-3)
check("lmgc90_first_step", "LMGC90, support moved 20 mm in 100 steps: motion in the results [mm]", lambda: support_travel(100), 19.8, 20.0, 0.01)
check("density_rbe", "RBE, two densities: reactions over weight", lambda: mixed_densities("RBE"), 0.650, 1.0, 0.005)
check("density_lmgc90", "LMGC90, two densities: reactions over weight", lambda: mixed_densities("LMGC90"), 0.650, 1.0, 0.005)
check("dome_template", "Dome template (20 meridians, 10 hoops): contacts between its rings", dome_ring_contacts, 0.0, None, 0.0)


def run(name):
    text, function, noted, correct, tolerance = CHECKS[name]
    value = function()
    near = lambda target: target is not None and abs(value - target) <= tolerance  # noqa: E731
    # without a known correct value, any answer other than the noted one means that something was done about it
    status = "FIXED" if near(correct) else "OPEN" if near(noted) else "FIXED?" if correct is None else "CHANGED"
    shown = ["-" if v is None else f"{v:.3f}" for v in (value, noted, correct)]
    return f"{status:<8}{name:<22}{shown[0]:>10}{shown[1]:>10}{shown[2]:>10}  {text}"


def main():
    if len(sys.argv) > 1:
        print(run(sys.argv[1]))
        return
    print(f"{'status':<8}{'check':<22}{'obtained':>10}{'noted':>10}{'correct':>10}")
    with ThreadPoolExecutor(4) as pool:
        for name, done in zip(CHECKS, pool.map(lambda name: subprocess.run([sys.executable, __file__, name], capture_output=True, text=True), CHECKS)):
            lines = [line for line in done.stdout.splitlines() if name in line]
            print(lines[-1] if lines else f"{'ERROR':<8}{name:<22}{(done.stderr.strip().splitlines() or ['exit code ' + str(done.returncode)])[-1]}")


if __name__ == "__main__":
    main()
