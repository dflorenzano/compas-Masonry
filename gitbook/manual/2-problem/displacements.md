# 2e. Displacements

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Problem_displacements.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Problem_displacements</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Problem_displacements.py"><code>CM_Problem_displacements.py</code></a></p> |

Adds or removes prescribed displacements and rotations on the active problem, organised in groups.

{% hint style="warning" %}
CRA and RBE do not apply prescribed displacements, so `CM_Problem_solve` refuses a problem that has them for these two solvers. Solve it with LMGC90 or 3DEC.
{% endhint %}

## Sub-commands

### Add

| Option | Default | Unit | Shown for |
| --- | --- | --- | --- |
| Group | new group |  | all |
| Name | next free group name |  | new group |
| Type | Translation |  | Translation / Rotation |
| ConstrainX/Y/Z | Fixed |  | Translation (Free / Fixed) |
| DX, DY, DZ | 0.0 | m | Translation, fixed axes |
| ConstrainRX/RY/RZ | Fixed |  | Rotation (Free / Fixed) |
| RX, RY, RZ | 0.0 | rad | Rotation, fixed axes |

### Remove

`One` displacement, or a whole `Group`.

**Free or Fixed.** A `Fixed` axis moves by exactly the value you give; with 0 the block is held in place along that axis. A `Free` axis is left to the solver. To move a support 20 mm outwards and nowhere else, keep the three axes `Fixed` and enter 0.02 for one of them.

<figure><img src="../../.gitbook/assets/examples_arch_loads_input2.png" alt=""><figcaption><p>A translation of 0.02 m along x (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_3.png" alt=""><figcaption><p>The prescribed displacement is drawn as an arrow at the block (macOS)</p></figcaption></figure>

A displacement on a support replaces its fixity on the axes you give; its other axes stay fixed. With LMGC90 the displacement is applied at a constant speed over the duration of the run.

{% hint style="info" %}
**Under the hood** — adds displacement boundary conditions to the [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html); see the [compas_dem problem module](https://blockresearchgroup.github.io/compas_dem/latest/api/compas_dem.problem.html).
{% endhint %}
