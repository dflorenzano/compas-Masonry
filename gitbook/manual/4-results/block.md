# 4c. Block Results

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Results_block.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Results_block</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Results_block.py"><code>CM_Results_block.py</code></a></p> |

Shows the results of the blocks you select: the displacement of each block, and every contact it takes part in, with the force, stress and opening at each and the neighbour on the other side.

## Options

All outputs are chosen together; any combination is allowed.

| Option | Default | Effect |
| --- | --- | --- |
| Print | Print | a table per selected block in the command window |
| Tag | NoTag | write the values onto the block's Rhino object as User Text |
| Csv | NoCsv | write one row per (block, contact) to a CSV file |
| View | KeepAll | Isolate: hide every other block and every force that does not touch a selected block |

Forces are given as the force on the selected block from its neighbour, for every solver. For LMGC90 the displacement is the one at the last time step of the dynamic run; for CRA it is a virtual displacement (the shape of the mechanism), not a deformation.

{% hint style="info" %}
After `Isolate`, run `CM_Session_redraw` or `CM_Session_settings` to bring the rest of the model back.
{% endhint %}

{% hint style="info" %}
**Under the hood** — reads a [Results](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Results.html) object (**compas_dem**).
{% endhint %}
