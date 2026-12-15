#! python3
# venv: brg-csd
# r: compas_masonry>=0.4.1

"""Results_print — print a stored result set in the command window.

Reading the numbers without drawing anything, which is what you want when
comparing runs or checking an order of magnitude.

Scopes:

- **Summary** — the maximum of every quantity, each tagged with the contact,
  block or support it occurs at, plus the contact count and total force.
- **Contacts** — one row per contact: resultant, magnitude, stress, opening.
- **Blocks** — one row per moved rigid body: displacement vector and magnitude.
  CRA and RBE move nothing, so this is empty for their results by design.
- **Reactions** — the total contact force on each support, and their sum.

Every quantity is derived by `compas_masonry.results`, the same module the force
drawing uses, so a printed number and a drawn arrow cannot disagree.
"""

import contextlib
import io
import pathlib

import rhinoscriptsyntax as rs  # type: ignore

from compas_dem.models import BlockModel
from compas_masonry.forms.report import show_report
from compas_masonry.inputs import choose
from compas_masonry.results import FORCE_UNIT
from compas_masonry.results import STRESS_UNIT
from compas_masonry.results import application_point_report
from compas_masonry.results import block_centroids
from compas_masonry.results import block_displacements
from compas_masonry.results import contact_openings
from compas_masonry.results import contact_resultants
from compas_masonry.results import face_stresses
from compas_masonry.results import for_model
from compas_masonry.results import force_on
from compas_masonry.results import summary
from compas_masonry.results import support_reactions
from compas_masonry.results import to_force_unit
from compas_masonry.results import to_stress_unit
from compas_masonry.session import MasonrySession as Session
from compas_rui.feedback import warn


def choose_result(session, problem_name, model):
    """Pick one stored result set solved on `model`. Returns (key, results) or None."""
    stored, other = for_model((session.get("results") or {}).get(problem_name) or {}, model)
    if other:
        print(f"Skipped {len(other)} result set(s) solved on another model: {', '.join(other)}.")
    if not stored:
        warn(f"No results stored for {problem_name} on this model. Run Problem_solve first.")
        return None

    keys = sorted(stored)
    if len(keys) == 1:
        return keys[0], stored[keys[0]]

    key = rs.ListBox(keys, message="Result set", title="Results")
    if not key:
        return None
    return key, stored[key]


def print_summary(key, results, model) -> None:
    values = summary(results, model)
    meta = results.metadata or {}

    print(f"\n=== {key} ===")
    solver = meta.get("solver")
    if solver:
        print(f"solver     : {solver}")
    if meta.get("solved_at"):
        print(f"solved     : {meta['solved_at']}  ({meta.get('duration_s', '?')} s)")
    if meta.get("mu") is not None:
        print(f"friction mu: {meta['mu']:.4f}")

    print(f"contacts   : {values['contacts']} carrying force, total |F| = {to_force_unit(values['force_total']):.6g} {FORCE_UNIT}")

    # Same display units as the tables below (triage B38): these were raw N / Pa.
    rows = [
        (f"max |F| [{FORCE_UNIT}]", to_force_unit(values["force"]), values["force_at"]),
        (f"max stress [{STRESS_UNIT}]", to_stress_unit(values["stress"]), values["stress_at"]),
        ("max opening", values["opening"], values["opening_at"]),
        (f"max reaction [{FORCE_UNIT}]", to_force_unit(values["reaction"]), values["reaction_at"]),
        ("max displacement", values["displacement"], values["displacement_at"]),
    ]
    for label, value, at in rows:
        print(f"{label:<22}: -" if at is None else f"{label:<22}: {value:.6g}   at {at}")


def eccentricity_ratio(results, edge):
    """`Results.eccentricity_ratio`, or None where compas_dem has none (no normal
    force, several contacts on one edge)."""
    try:
        return results.eccentricity_ratio(edge)
    except Exception:
        return None


def print_contacts(results, model) -> None:
    resultants = contact_resultants(results)
    if not resultants:
        return warn("This result set carries no contact forces.")

    # The table below has no column for "where on the joint", so a contact whose
    # point was guessed is indistinguishable from one that was solved. Say so.
    misplaced = application_point_report(results)
    if misplaced:
        warn(misplaced)

    stresses = {label: value for value, _, label in face_stresses(results)}
    openings = {label: value for value, _, label in contact_openings(results)}

    # Units in the column heads: a bare "|F|" was newtons here while the Rhino
    # tag on the same contact said kN, which reads as two different answers.
    header = (
        f"{'contact':<12}{'|F| [' + FORCE_UNIT + ']':>14}{'Fx [' + FORCE_UNIT + ']':>14}"
        f"{'Fy [' + FORCE_UNIT + ']':>14}{'Fz [' + FORCE_UNIT + ']':>14}"
        f"{'stress [' + STRESS_UNIT + ']':>16}{'opening':>14}{'e/e_max':>10}"
    )
    # Fx/Fy/Fz: the force ON the first block of the label, from the second. The
    # stored vector belongs to either block, depending on the solver (triage B04).
    centroids = block_centroids(model)
    print("\nFx, Fy, Fz: force on the first block of the contact, from the second.")
    print("e/e_max: where the resultant crosses the contact face, 0 at its centre, 1 at its edge.")
    print(header)
    print("-" * len(header))
    for _, vector, magnitude, edge in sorted(resultants, key=lambda row: -row[2]):
        vector = force_on(vector, edge[0], edge[1], centroids)
        label = f"{edge[0]}-{edge[1]}"
        stress = stresses.get(label)
        opening = openings.get(label)
        ratio = eccentricity_ratio(results, edge)
        print(
            f"{label:<12}{to_force_unit(magnitude):>14.6g}{to_force_unit(vector[0]):>14.6g}"
            f"{to_force_unit(vector[1]):>14.6g}{to_force_unit(vector[2]):>14.6g}"
            f"{('-' if stress is None else format(to_stress_unit(stress), '.6g')):>16}"
            f"{('-' if opening is None else format(opening, '.6g')):>14}"
            f"{('-' if ratio is None else format(ratio, '.3f')):>10}"
        )
    print(f"{len(resultants)} contact(s).")


def print_blocks(results, model) -> None:
    moved = [row for row in block_displacements(results, model) if row[0] > 0]
    if not moved:
        return warn("No block moved in this result set — RBE returns contact forces, not displacements.")

    header = f"{'body':<20}{'|u|':>14}{'ux':>14}{'uy':>14}{'uz':>14}"
    print("\n" + header)
    print("-" * len(header))
    for magnitude, translation, _, label in sorted(moved, key=lambda row: -row[0]):
        print(f"{label:<20}{magnitude:>14.6g}{translation[0]:>14.6g}{translation[1]:>14.6g}{translation[2]:>14.6g}")
    print(f"{len(moved)} moved {'body' if len(moved) == 1 else 'bodies'}.")
    # Triage B40: LMGC90 is a dynamic solve and these are its LAST time step, not
    # a converged static state; a planar arch can show an out-of-plane uy there.
    if results.metadata.get("solver") == "LMGC90":
        print("LMGC90: displacements at the last time step of the dynamic run, not a converged static state.")
    # compas_dem stores the CRA kinematics as block motions: the shape of the
    # admissible mechanism, sized by the solver bound d_bnd (analysis/cra.py).
    if results.metadata.get("solver") == "CRA":
        print("CRA: virtual displacements (the shape of the admissible mechanism, sized by d_bnd), not deformations.")


def print_reactions(results, model) -> None:
    rows = support_reactions(results, model)
    if not rows:
        return warn("No support reaction could be resolved — the model has no supports, or no contact reaches them.")

    header = f"{'support':<12}{'|R| [' + FORCE_UNIT + ']':>14}{'Rx [' + FORCE_UNIT + ']':>14}{'Ry [' + FORCE_UNIT + ']':>14}{'Rz [' + FORCE_UNIT + ']':>14}"
    print("\n" + header)
    print("-" * len(header))
    total = [0.0, 0.0, 0.0]
    for node, reaction, magnitude in sorted(rows, key=lambda row: -row[2]):
        print(f"{node:<12}{to_force_unit(magnitude):>14.6g}{to_force_unit(reaction[0]):>14.6g}{to_force_unit(reaction[1]):>14.6g}{to_force_unit(reaction[2]):>14.6g}")
        total = [t + r for t, r in zip(total, reaction)]
    print(f"{'sum':<12}{'':>14}{to_force_unit(total[0]):>14.6g}{to_force_unit(total[1]):>14.6g}{to_force_unit(total[2]):>14.6g}")
    print("The sum should balance the applied loads; a large residual means the solve did not converge.")


def RunCommand():
    session = Session(basedir=pathlib.Path().home() / ".compas_session", name="COMPAS-Masonry")

    model: BlockModel = session.model
    if model is None:
        return warn("No existing BlockModel in session. Please create one first.")
    if not session.problems:
        return warn("No problem in session. Run Problem_create first.")

    name = session.choose_problem(message="Problem to print results for", keywords=True)
    if name is None:
        return

    picked = choose_result(session, name, model)
    if picked is None:
        return
    key, results = picked

    scope = choose("Print", ["Summary", "Contacts", "Blocks", "Reactions", "All"], default="Summary")
    if scope is None:
        return

    # Printed to the Command History and shown in a monospace window: the history
    # font is proportional, so the columns only line up in the window (triage B10).
    with contextlib.redirect_stdout(io.StringIO()) as buffer:
        if scope in ("Summary", "All"):
            print_summary(key, results, model)
        if scope in ("Contacts", "All"):
            print_contacts(results, model)
        if scope in ("Blocks", "All"):
            print_blocks(results, model)
        if scope in ("Reactions", "All"):
            print_reactions(results, model)
    table = buffer.getvalue()
    if table.strip():
        # line by line: the Command History drops one large write (a 5 kB print vanished in Rhino 8.37)
        for line in table.splitlines():
            print(line)
        show_report(table, title=f"Results_print — {key}")


# =============================================================================
# Run as main
# =============================================================================

if __name__ == "__main__":
    RunCommand()
