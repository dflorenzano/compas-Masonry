"""Headless tests for `compas_masonry.results` — the derived result quantities.

The important case is a result set with **no contact frames**: CRA and RBE never
write one (`_post_processing_cra` stores the polygon, the points and the
resultants, and nothing else). Requiring a frame made stress and reactions come
back empty *silently*, which looked like "this solver reports no stress" rather
than a bug — so it is pinned here.
"""

import pytest

compas = pytest.importorskip("compas")

from compas.geometry import Polygon  # noqa: E402
from compas_masonry.results import CSV_HEADER  # noqa: E402
from compas_masonry.results import application_point_report  # noqa: E402
from compas_masonry.results import application_points  # noqa: E402
from compas_masonry.results import block_displacements  # noqa: E402
from compas_masonry.results import block_result_rows  # noqa: E402
from compas_masonry.results import contact_normal  # noqa: E402
from compas_masonry.results import contact_openings  # noqa: E402
from compas_masonry.results import contact_point  # noqa: E402
from compas_masonry.results import contact_resultants  # noqa: E402
from compas_masonry.results import face_stresses  # noqa: E402
from compas_masonry.results import for_model  # noqa: E402
from compas_masonry.results import force_on  # noqa: E402
from compas_masonry.results import summary  # noqa: E402
from compas_masonry.results import support_reactions  # noqa: E402
from compas_masonry.results import tension_contacts  # noqa: E402
from compas_masonry.results import tension_report  # noqa: E402


class FakeResults:
    """A compas_dem Results-shaped stand-in (Results v2, release stack).

    Square 1x1 contact in the z=0 plane between blocks 0 and 1, carrying a
    10 N compressive force. No frame and no gaps unless asked for. `thrust` is
    what `Results.thrust_point` returns (None: no normal force, or several
    contacts on the edge); `normals` are the vertex normal forces of
    `Results.force_normal`, positive in compression.
    """

    def __init__(self, with_frame=False, force=(0.0, 0.0, 10.0), thrust=None, normals=None):
        self._force = list(force)
        self._with_frame = with_frame
        self._thrust = thrust
        self._normals = normals
        self.metadata = {}
        self.polygon = Polygon([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0]])

    def nodes(self):
        return iter([])

    def edges(self):
        return iter([(0, 1)])

    def resultant_global(self, edge):
        return list(self._force)

    def force_magnitude(self, edge):
        return sum(c * c for c in self._force) ** 0.5

    def force_normal(self, edge):
        return self._normals

    def thrust_point(self, edge):
        return self._thrust

    def centroid(self, edge):
        polygon = self.contact_polygon(edge)
        return None if polygon is None else polygon.centroid

    def contact_frame(self, edge):
        if not self._with_frame:
            return None
        from compas.geometry import Frame

        return Frame([0.5, 0.5, 0.0], [1, 0, 0], [0, 1, 0])

    def contact_polygon(self, edge):
        return self.polygon

    def contact_points(self, edge):
        return [list(p) for p in self.polygon.points]

    def face_contact(self, edge):
        return True

    def gap(self, edge):
        return None

    def transformation(self, node, scaled=True):
        raise KeyError(node)


class FakeBlock:
    def __init__(self, node, centroid, is_support=False):
        self.graphnode = node
        self.is_support = is_support
        self._centroid = centroid

    @property
    def modelgeometry(self):
        block = self

        class Geometry:
            def centroid(self):
                return block._centroid

        return Geometry()


class FakeModel:
    def __init__(self, blocks):
        self._blocks = blocks

    def elements(self):
        return iter(self._blocks)


@pytest.fixture
def model():
    # block 0 below the contact plane and fixed, block 1 above it
    return FakeModel([FakeBlock(0, [0.5, 0.5, -0.5], is_support=True), FakeBlock(1, [0.5, 0.5, 0.5])])


def test_contact_normal_falls_back_to_the_polygon():
    """No frame is the CRA/RBE case, and it must still yield a normal."""
    assert contact_normal(FakeResults(with_frame=False), (0, 1)) is not None
    assert contact_normal(FakeResults(with_frame=True), (0, 1)) is not None


def test_resultants_without_a_frame():
    resultants = contact_resultants(FakeResults())
    assert len(resultants) == 1
    point, vector, magnitude, edge = resultants[0]
    assert vector == [0.0, 0.0, 10.0]
    assert magnitude == pytest.approx(10.0)
    assert point == pytest.approx([0.5, 0.5, 0.0])  # the polygon centroid


def test_the_thrust_point_beats_the_polygon_centroid():
    """The eccentricity IS the answer — a centroid throws it away.

    `Results.thrust_point` is where the solved normal forces act together.
    Falling straight through to the contact centroid drew every arch resultant on
    the joint midpoint, which makes the thrust line a function of the geometry
    instead of the solve.
    """
    point, _, _, _ = contact_resultants(FakeResults(thrust=[0.8, 0.5, 0.0]))[0]
    assert point == pytest.approx([0.8, 0.5, 0.0])


def test_a_contact_without_a_thrust_point_falls_back_to_its_centroid():
    """No normal force, or an edge with several contacts (a concave block, a 3DEC
    edge split into subcontacts): compas_dem gives no thrust point."""
    point, _, _, _ = contact_resultants(FakeResults())[0]
    assert point == pytest.approx([0.5, 0.5, 0.0])


def test_stress_is_force_over_area_without_a_frame():
    """|F . n| / area — 10 N on a 1x1 contact is 10 Pa."""
    stresses = face_stresses(FakeResults())
    assert len(stresses) == 1
    sigma, _, label = stresses[0]
    assert sigma == pytest.approx(10.0)
    assert label == "0-1"


def test_stress_matches_with_and_without_a_frame():
    """The polygon fallback must not change the answer where a frame exists."""
    with_frame = face_stresses(FakeResults(with_frame=True))[0][0]
    without = face_stresses(FakeResults(with_frame=False))[0][0]
    assert with_frame == pytest.approx(without)


def test_support_reaction_without_a_frame(model):
    reactions = support_reactions(FakeResults(), model)
    assert len(reactions) == 1
    node, reaction, magnitude = reactions[0]
    assert node == 0
    assert magnitude == pytest.approx(10.0)
    # the stored force is the one on block 1, which the support pushes up
    assert reaction[2] == pytest.approx(10.0)


def test_contact_force_is_the_force_on_the_named_block():
    """B04: Results_block, its CSV and Results_print print the force ON a block.

    compas_dem Results store the force of edge (u, v) on v, for every solver.
    """
    force = (0.0, 0.0, 10.0)
    assert force_on(force, 1, (0, 1)) == pytest.approx([0.0, 0.0, 10.0])
    assert force_on(force, 0, (0, 1)) == pytest.approx([0.0, 0.0, -10.0])


@pytest.mark.parametrize("edge", [(0, 1), (1, 0)])
def test_reaction_of_a_support_whose_centroid_is_above_its_contact(edge):
    """A support can wrap around the block it carries (the L-shaped corners of the
    pavilion vault). Its centroid is then above the contact, and orienting the
    force by the centroids turned the reaction to point down.
    """
    from compas.datastructures import Mesh
    from compas.geometry import Box
    from compas.geometry import Frame
    from compas_dem.models import BlockModel
    from compas_dem.problem import Results

    model = BlockModel()
    # block 0: the support, a tall box centred at z = 2; block 1: the block it
    # carries, centred at z = 0.5 on a contact at z = 0
    model.add_block_from_mesh(Mesh.from_shape(Box(1, 1, 4, frame=Frame([1, 0, 2]))))
    model.add_block_from_mesh(Mesh.from_shape(Box(1, 1, 1, frame=Frame([0, 0, 0.5]))))
    model.add_supports([0])

    points = [[-0.5, -0.5, 0], [0.5, -0.5, 0], [0.5, 0.5, 0], [-0.5, 0.5, 0]]
    # the normal points into edge[1], and compression pushes it that way
    yaxis = [0, 1, 0] if edge[1] == 1 else [0, -1, 0]
    results = Results("model", "problem")
    results.add_contact(edge, points, [[1, 0, 0]] * 4, [yaxis] * 4, [[2.5, 0, 0]] * 4)

    ((node, reaction, magnitude),) = support_reactions(results, model)
    assert node == 0
    assert reaction == pytest.approx([0.0, 0.0, 10.0])
    assert magnitude == pytest.approx(10.0)


def test_per_block_displacements_name_each_block_on_its_own():
    """B09: identity transformations (every CRA/RBE block) grouped into one body."""
    from compas.geometry import Transformation

    class Identity(FakeResults):
        def nodes(self):
            return iter([1, 2, 3])

        def transformation(self, node, scaled=True):
            return Transformation()

    model = FakeModel([FakeBlock(n, [float(n), 0.0, 0.0]) for n in (1, 2, 3)])
    assert [row[3] for row in block_displacements(Identity(), model)] == ["body 1-2-3"]
    assert [row[3] for row in block_displacements(Identity(), model, per_block=True)] == ["block 1", "block 2", "block 3"]


def test_openings_are_empty_without_gaps():
    """CRA/RBE write no gaps; that is 'nothing to report', not an error."""
    assert contact_openings(FakeResults()) == []


def test_summary_reports_absent_quantities_as_none(model):
    values = summary(FakeResults(), model)

    assert values["contacts"] == 1
    assert values["force"] == pytest.approx(10.0)
    assert values["force_at"] == "0-1"
    assert values["stress"] == pytest.approx(10.0)
    assert values["reaction"] == pytest.approx(10.0)

    # no gaps and no transformations -> reported as absent, not as a zero maximum
    assert values["opening_at"] is None
    assert values["displacement_at"] is None


# =============================================================================
# Tension
# =============================================================================


def test_no_vertex_forces_is_not_read_as_tension():
    """A contact the solver stored no vertex forces for reports nothing."""
    assert tension_contacts(FakeResults(normals=None)) == []
    assert tension_contacts(FakeResults(normals=[])) == []


def test_tension_is_reported_per_vertex():
    """`force_normal` is positive in compression; a negative vertex is tension."""
    results = FakeResults(normals=[5.0, -2.0, -6.0, 1.0])
    contacts = tension_contacts(results)

    assert contacts == [("0-1", 2, pytest.approx(6.0))]


def test_compression_only_reports_nothing():
    assert tension_contacts(FakeResults(normals=[1.0, 2.0, 3.0, 4.0])) == []


def test_penalty_tension_is_expected_and_plain_tension_is_not():
    """Same numbers, opposite meaning — metadata['penalty'] is the discriminator."""
    plain = FakeResults(normals=[1.0, -3.0])
    expected, message = tension_report(plain)
    assert expected is False
    assert "should not produce this" in message

    penalty = FakeResults(normals=[1.0, -3.0])
    penalty.metadata["penalty"] = True
    expected, message = tension_report(penalty)
    assert expected is True
    assert "permits tension" in message


def test_no_tension_reports_nothing_at_all():
    assert tension_report(FakeResults(normals=[1.0])) is None


# =============================================================================
# CSV rows
# =============================================================================


def _report(contacts, displacement=None):
    return {
        "node": 4,
        "displacement": displacement,
        "contacts": contacts,
        "force_total": sum(c["magnitude"] for c in contacts),
    }


def test_csv_row_per_contact_repeats_the_displacement():
    report = _report(
        [
            {"with": 5, "label": "4-5", "force": [1.0, 2.0, 3.0], "magnitude": 3.7, "stress": 12.0, "opening": None},
            {"with": 6, "label": "4-6", "force": [0.0, 0.0, -1.0], "magnitude": 1.0, "stress": None, "opening": 0.5},
        ],
        displacement=(0.25, [0.0, 0.0, -0.25], "block 4"),
    )

    rows = block_result_rows(report)

    assert len(rows) == 2
    assert all(len(row) == len(CSV_HEADER) for row in rows)
    assert [row[0] for row in rows] == [4, 4]
    assert [row[1] for row in rows] == [5, 6]
    # the displacement is repeated on every row of the block, so the file pivots
    assert rows[0][8:] == rows[1][8:] == [0.25, 0.0, 0.0, -0.25]


def test_csv_writes_missing_values_as_blanks_not_zeros():
    """A stress of 0 and a stress the solver never produced are different answers."""
    report = _report([{"with": 5, "label": "4-5", "force": [0.0, 0.0, 0.0], "magnitude": 0.0, "stress": None, "opening": None}])

    row = block_result_rows(report)[0]

    assert row[6] == ""  # stress
    assert row[7] == ""  # opening
    assert row[8:] == ["", "", "", ""]  # no displacement either


def test_a_block_with_no_contacts_still_gets_a_row():
    """Dropping it would make a block that WAS reported on vanish from the export."""
    rows = block_result_rows(_report([]))

    assert len(rows) == 1
    assert rows[0][0] == 4
    assert len(rows[0]) == len(CSV_HEADER)


# =============================================================================
# Application points
#
# `dropped` is the branch that matters: a contact that carries a force and has
# neither a thrust point nor a centroid is missing from the drawing AND from every
# report while still carrying force. Silence is the failure mode, so it is pinned
# here.
# =============================================================================


def test_application_point_is_solved_when_the_contact_has_a_thrust_point():
    results = FakeResults(thrust=[0.25, 0.5, 0.0])

    solved, centroid, dropped = application_points(results)

    assert (solved, centroid, dropped) == (["0-1"], [], [])
    assert application_point_report(results) is None


def test_application_point_falls_back_to_the_centroid_without_a_thrust_point():
    """A centroid is a position on the joint, not where the force acts."""
    results = FakeResults()

    solved, centroid, dropped = application_points(results)

    assert (solved, centroid, dropped) == ([], ["0-1"], [])
    assert "joint centroid" in application_point_report(results)


def test_a_contact_with_no_application_point_at_all_is_reported_as_dropped():
    """Force present, nowhere to draw it."""
    results = FakeResults()
    results.contact_polygon = lambda edge: None

    solved, centroid, dropped = application_points(results)

    assert (solved, centroid, dropped) == ([], [], ["0-1"])
    message = application_point_report(results)
    assert "no application point at all" in message
    assert "missing from the drawing" in message


@pytest.mark.parametrize("force", [(), (0.0, 0.0, 0.0)])
def test_a_contact_carrying_no_force_is_not_counted_at_all(force):
    """Only force-carrying contacts are classified; the rest are not findings.

    compas_dem Results give a zero vector for an unloaded contact, not an empty
    list: on the cross vault 13 unloaded contacts were reported as having lost
    their eccentricity.
    """
    results = FakeResults(force=force)

    assert application_points(results) == ([], [], [])
    assert application_point_report(results) is None
    assert contact_resultants(results) == []


def test_force_and_stress_conversions_pass_none_through():
    """A quantity the solver never produced is not zero."""
    from compas_masonry.results import to_force_unit, to_stress_unit

    assert to_force_unit(45530.3331) == pytest.approx(45.5303331)
    assert to_stress_unit(1.0e6) == pytest.approx(1000.0)
    assert to_force_unit(None) is None
    assert to_stress_unit(None) is None


def test_the_csv_header_names_its_units():
    """A bare "F_magnitude" is what let the tags say kN while the rows said N."""
    from compas_masonry.results import CSV_HEADER, FORCE_UNIT, STRESS_UNIT

    assert f"F_magnitude_{FORCE_UNIT}" in CSV_HEADER
    assert f"Fx_{FORCE_UNIT}" in CSV_HEADER
    assert f"stress_{STRESS_UNIT}" in CSV_HEADER
    # displacements are lengths, not forces, and are left in model units
    assert "u_magnitude" in CSV_HEADER


def test_csv_rows_are_written_in_display_units():
    report = _report([{"with": 5, "label": "4-5", "force": [1000.0, 2000.0, 3000.0], "magnitude": 45530.3331, "stress": 1.0e6, "opening": None}])

    row = block_result_rows(report)[0]

    assert row[2] == pytest.approx(45.5303331)  # |F| kN
    assert row[3:6] == pytest.approx([1.0, 2.0, 3.0])  # Fx Fy Fz kN
    assert row[6] == pytest.approx(1000.0)  # stress kPa


def test_a_missing_stress_stays_an_empty_cell_rather_than_zero():
    report = _report([{"with": 5, "label": "4-5", "force": [0.0, 0.0, -1.0], "magnitude": 1.0, "stress": None, "opening": None}])

    assert block_result_rows(report)[0][6] == ""


# =============================================================================
# Application point — one resolution order
#
# Two orders is how a reaction ends up drawn somewhere the resultant it sums is
# not. `contact_point()` answers "a representative point ON the contact" and puts
# the frame origin first; the frame of a contact is the frame of its FIRST vertex,
# which sits at a CORNER of the interface. Measured on a real
# LMGC90 solve: the frame origin was [3.1534, 0.0, 1.5186], exactly polygon
# corner [3.153, 0.0, 1.519], while the force acts at [2.8374, 0.2471, 1.3664].
# =============================================================================


def test_application_point_prefers_the_thrust_point_over_the_frame():
    """The LMGC90 case: a frame origin sitting on a corner must not win."""
    from compas_masonry.results import application_point

    results = FakeResults(with_frame=True, thrust=[0.25, 0.4, 0.0])

    assert application_point(results, (0, 1)) == pytest.approx([0.25, 0.4, 0.0])
    # the frame origin is a different point, and is NOT what was chosen
    assert contact_point(results, (0, 1)) == pytest.approx([0.5, 0.5, 0.0])


def test_application_point_falls_back_to_the_centroid_not_the_frame():
    """A frame origin is a corner of the interface; the centroid is its middle."""
    from compas_masonry.results import application_point

    framed = FakeResults(with_frame=True)
    framed.polygon = Polygon([[0, 0, 0], [2, 0, 0], [2, 1, 0], [0, 1, 0]])
    assert application_point(framed, (0, 1)) == pytest.approx([1.0, 0.5, 0.0])


def test_reactions_and_resultants_agree_on_where_a_force_acts(model):
    """They are the same force; drawing them at different points is the bug."""
    from compas_masonry.results import application_point, support_reaction_points

    results = FakeResults(with_frame=True, thrust=[0.25, 0.4, 0.0])

    assert support_reaction_points(results, model)[0] == pytest.approx(application_point(results, (0, 1)))


def test_for_model_leaves_out_results_solved_on_another_model():
    """Triage B14: results are keyed by node index, so another model's set would draw on the wrong blocks."""
    from types import SimpleNamespace

    model = SimpleNamespace(guid="model-a")
    stored = {
        "LMGC90_1": SimpleNamespace(model_id="model-a"),
        "CRA_2": SimpleNamespace(model_id="model-b"),
        "RBE_3": SimpleNamespace(),  # hand-built, no model_id: kept
    }

    kept, other = for_model(stored, model)

    assert sorted(kept) == ["LMGC90_1", "RBE_3"]
    assert other == ["CRA_2"]


def _hinge(degrees):
    """Results of one block that rotated about the y-axis through (3.5, 0, 0)."""
    import math

    from compas.geometry import Rotation
    from compas_dem.problem import Results

    results = Results(model_id="model", problem_id="problem")
    results.add_block(1, Rotation.from_axis_and_angle([0, 1, 0], math.radians(degrees), point=[3.5, 0, 0]))
    return results


@pytest.mark.parametrize("degrees", [0.05, 0.28, 0.38])
def test_amplified_motion_keeps_a_hinge_closed(degrees):
    # compas_dem drops the rotation below 0.287 degrees, so blocks were drawn sliding into each other
    import math

    from compas.geometry import Point
    from compas_masonry.results import amplified_transformation

    T = amplified_transformation(_hinge(degrees), 1, 10.0)
    hinge = Point(3.5, 0, 0).transformed(T)
    other = Point(3.0, 0, 0).transformed(T)
    assert list(hinge) == pytest.approx([3.5, 0, 0], abs=1e-9)
    assert other[2] == pytest.approx(10 * 0.5 * math.sin(math.radians(degrees)), rel=1e-6)


def test_reported_displacements_ignore_the_display_scale():
    from compas.geometry import Translation
    from compas_dem.problem import Results

    class Mesh:
        def centroid(self):
            return [0.0, 0.0, 0.0]

    class Block:
        graphnode, is_support, modelgeometry = 1, False, Mesh()

    class Model:
        def elements(self):
            return [Block()]

    results = Results(model_id="model", problem_id="problem")
    results.add_block(1, Translation.from_vector([0.002, 0, 0]))
    results.displacement_scale = 10.0
    assert block_displacements(results, Model())[0][0] == pytest.approx(0.002)
