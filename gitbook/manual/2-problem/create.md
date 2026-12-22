# 2a. Create Problem

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Problem_create.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Problem_create</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Problem_create.py"><code>CM_Problem_create.py</code></a></p> |

Creates, duplicates, activates or deletes a problem. A problem is one analysis case on the model: one contact law, one solver, and a set of loads and prescribed displacements. The other Problem commands act on the **active** problem.

## Sub-commands

| Sub-command | Effect |
| --- | --- |
| New | create a problem (named `Problem_<n>` by default) |
| Duplicate | copy an existing problem |
| SetActive | make a problem the active one |
| Delete | delete a problem |

Each problem gets its own layer, `Masonry::<index>_<name>`. Its boundary conditions are drawn under `…::BoundaryConditions::<group>` and its results under `…::Results::<key>`.

`Duplicate` copies the contact law, the solver, the loads and the displacements, so it is the quick way to compare cases: duplicate a problem, change one thing, and solve both.

<figure><img src="../../.gitbook/assets/manual_layers.png" alt=""><figcaption><p>Five problems in the layer panel; only the layer of the last one is on (macOS)</p></figcaption></figure>

{% hint style="info" %}
**Under the hood** — creates a [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html) from **compas_dem**.
{% endhint %}
