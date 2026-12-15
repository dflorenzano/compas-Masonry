from compas.plugins import plugin
from compas.scene.context import register

from compas_dem.elements import Block
from compas_dem.interactions import FrictionContact
from compas_model.models import InteractionGraph
from .blockobject import RhinoBlockObject
from .contactobject import RhinoContactObject
from .igraphobject import RhinoInteractionGraphObject

# `Block`, `FrictionContact` and `InteractionGraph` have no other registrant under
# "Rhino". (compas_model registers `Element -> ElementObject` with NO context, which
# lands in a different dict; Rhino lookups only search ITEM_SCENEOBJECT["Rhino"].)
#
# The compas_tna `FormDiagram` registration and its scene object went with the TNA
# commands (release v1.0.0): TNA ships with RhinoVAULT.


@plugin(category="factories", pluggable_name="register_scene_objects", requires=["Rhino"])
def register_scene_objects_rhino():
    register(Block, RhinoBlockObject, context="Rhino")
    register(InteractionGraph, RhinoInteractionGraphObject, context="Rhino")
    register(FrictionContact, RhinoContactObject, context="Rhino")
