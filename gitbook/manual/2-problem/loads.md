# 2d. Loads

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Problem_loads.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Problem_loads</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Problem_loads.py"><code>CM_Problem_loads.py</code></a></p> |

Adds loads to, or removes loads from, the active problem. Loads are organised in groups; each group is drawn on its own layer.

{% hint style="info" %}
CRA and RBE apply the loads too: each load is resolved into a force and a moment at the centre of its block and added to the self-weight. LMGC90 and 3DEC apply them where they act.
{% endhint %}

Point load arrows are drawn to the same scale as the result forces (`Scale Result Forces` in [5. Settings](../5-settings.md)), so a load and a contact force of equal length are equal in newtons.

## Sub-commands

### Add

| Option | Default | Unit | Shown for |
| --- | --- | --- | --- |
| Group | new group |  | all |
| Name | next free group name |  | new group |
| LoadType | Point |  | Point / Surface / Moment / BodyForce |
| At | Vertex |  | Point (Vertex / Face) |
| Direction | Type |  | Point, Surface (Type / Draw) |
| Fx, Fy, Fz | 0, 0, -1000 | N | Point, typed |
| Magnitude | 1000.0 | N | Point, drawn |
| Tx, Ty, Tz | 0, 0, -1000 | N/m2 | Surface, typed |
| Magnitude | 1000.0 | N/m2 | Surface, drawn |
| Mx, My, Mz | 0, 0, 0 | Nm | Moment |
| Ax, Ay, Az | 0, 0, 0 | m/s2 | BodyForce |
| Loading | Ramp |  | Ramp / Instantaneous |

### Remove

`One` load, or a whole `Group`.

{% hint style="warning" %}
**To do:** explain point vs. surface loads and the Type / Draw direction input with figures.
{% endhint %}

{% hint style="info" %}
**Under the hood** — adds load boundary conditions to the [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html); see the [compas_dem problem module](https://blockresearchgroup.github.io/compas_dem/latest/api/compas_dem.problem.html).
{% endhint %}
