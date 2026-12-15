# 4b. Print Results

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Results_print.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Results_print</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Results_print.py"><code>CM_Results_print.py</code></a></p> |

Prints a stored result set in the command window, without drawing anything.

## Sub-commands

| Sub-command | Prints |
| --- | --- |
| Summary | the maximum of every quantity, with the contact, block or support where it occurs, plus the contact count and total force |
| Contacts | one row per contact: magnitude, Fx, Fy, Fz, stress, opening, e/e_max |
| Blocks | one row per moved block: displacement vector and magnitude (empty for RBE, which returns no displacements) |
| Reactions | the total contact force on each support, and their sum |
| All | all of the above |

## Reading the tables

* **Fx, Fy, Fz** are the force on the first block of the contact label from the second: for `3-4`, the force that block 4 puts on block 3. The same convention holds for every solver.
* **e/e_max** says where the resultant crosses the contact face: 0 at the centre of the face, 1 at its edge. At 1 the joint can open like a hinge. The point itself is drawn by `CM_Results_show` (Show Contact Points in [5. Settings](../5-settings.md)).
* **Reactions** are the forces the supports put on the structure; their vertical parts add up to the weight of the free blocks and the vertical loads.
* **Blocks**: LMGC90 displacements are the state at the last time step of the dynamic run, not a converged static state. CRA displacements are virtual: the shape of the mechanism, not deformations.

The tables also open in a window with a monospace font, which widens to fit them.

{% hint style="info" %}
**Under the hood** — reads a [Results](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Results.html) object (**compas_dem**).
{% endhint %}
