# 3. Solve

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../.gitbook/assets/icons/CM_Problem_solve.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Problem_solve</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Problem_solve.py"><code>CM_Problem_solve.py</code></a></p> |

Solves the active problem with its solver. Every load and displacement group on the problem is solved; to solve a different set, duplicate the problem.

Solving draws **nothing**. Each solve stores one result set in the session under a key naming the solver and the time it ran (for example `RBE_2026-08-04T15-30-12`), so a re-solve after changing a material or a contact law is kept next to the earlier run. Use [4. Results](4-results/README.md) to draw or print it.

{% hint style="warning" %}
CRA and RBE are refused for a problem with prescribed displacements, because they would ignore them without a message. Loads are applied. Every solver needs contacts, supports, a contact law, and a material with a density on every block; the command names what is missing.
{% endhint %}

## 3DEC stages

With 3DEC, each load and displacement group runs as a sequential stage after gravity. The command asks whether to use the current stage order or change it, and how to group consecutive loads.

Gravity always comes first, and every displacement group is a stage of its own. The command asks at most three things:

1. **3DEC execution plan** — only if the problem was solved before with the same groups: `Use saved plan` or `Edit plan`.
2. **3DEC analysis-stage order** — only with two or more groups after gravity: `Use current order`, or `Change order` to pick the stages one by one.
3. **3DEC load grouping** — only with two or more load groups: `Combine consecutive loads` in one stage, `Separate every load group`, or `Define phase breaks` to decide for each group whether it continues the current load phase or starts a new one.

<figure><img src="../.gitbook/assets/examples_arch_8_log.png" alt=""><figcaption><p>The Command History after solving the arch with LMGC90 (macOS)</p></figcaption></figure>

{% hint style="info" %}
**Under the hood** — calls `solve` on the [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html) and stores a [Results](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Results.html) object (**compas_dem**) in the session.
{% endhint %}
