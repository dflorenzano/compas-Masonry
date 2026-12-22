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

## Types of load

* **Point** — a force in N at a vertex or at the centre of a face of a block.
* **Surface** — a load in N/m² on a face; the force is the load times the area of the face.
* **Moment** — a moment in Nm on a block.
* **BodyForce** — an acceleration in m/s² on all blocks, for example a horizontal one for an equivalent static earthquake load.

<figure><img src="../../.gitbook/assets/examples_arch_loads_1.png" alt=""><figcaption><p>A point load on the crown of the arch (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/manual_surface_load.png" alt=""><figcaption><p>A vertical surface load on five blocks (macOS)</p></figcaption></figure>

**Direction** decides how you give the vector. `Type` asks for its components, in world axes: a downward load has a negative z. `Draw` lets you pick two points in the viewport for the direction and asks for the magnitude; the length of the drawn line has no meaning.

<figure><img src="../../.gitbook/assets/examples_arch_loads_input1.png" alt=""><figcaption><p>A typed point load of 10 kN on a face (macOS)</p></figcaption></figure>

**Loading** says how the load is applied over time in LMGC90. `Ramp` grows the load from zero to its full value, which it keeps at the end: use it for a static load.

{% hint style="warning" %}
With LMGC90, an `Instantaneous` load is removed again at the very end of the run, so the stored result does not carry the full load: a 10 kN load on the example arch leaves only 2.5 kN in the reactions. Use `Ramp`.
{% endhint %}

{% hint style="info" %}
**Under the hood** — adds load boundary conditions to the [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html); see the [compas_dem problem module](https://blockresearchgroup.github.io/compas_dem/latest/api/compas_dem.problem.html).
{% endhint %}
