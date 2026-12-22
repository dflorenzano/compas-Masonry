# 2c. Solver

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Problem_setsolver.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Problem_setsolver</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Problem_setsolver.py"><code>CM_Problem_setsolver.py</code></a></p> |

Selects and configures the solver of the active problem. A problem holds one solver; selecting a new one replaces it. Running it is a separate step, [3. Solve](../3-solve.md). Cycling the `Solver` option changes which parameters are shown.

## Sub-commands

### CRA

| Option | Default | Values |
| --- | --- | --- |
| Formulation | Plain | Plain / Penalty |
| Timer | NoTiming | NoTiming / Timing |

Installed with the plugin; no external solver is needed. Returns contact forces and virtual displacements: the shape of the mechanism the blocks would follow, not deformations. Applies self-weight and loads; a problem with prescribed displacements is refused. The plain formulation permits compression only. The penalty formulation also permits tension at the contacts, so it returns an answer where the plain one finds no equilibrium: use it to see where the structure would need tension (`Show Corner Forces` in [5. Settings](../5-settings.md)), not as proof that it stands.

<figure><img src="../../.gitbook/assets/manual_solver_cra.png" alt=""><figcaption><p>The options of CRA (macOS)</p></figcaption></figure>

### RBE

| Option | Default | Values |
| --- | --- | --- |
| Timer | NoTiming | NoTiming / Timing |

Installed with the plugin. Returns contact forces and no displacements. Applies self-weight and loads; a problem with prescribed displacements is refused.

### LMGC90

| Option | Default | Unit |
| --- | --- | --- |
| Duration | 1.0 | s |
| Steps | 100 |  |

Needs `compas_lmgc90`, which is installed in the Rhino environment. If it is missing, the option says so. Returns displacements and contact forces.

LMGC90 simulates the structure over `Duration`, divided into `Steps`. Loads and prescribed displacements grow during that time. The result is the last step, so it is a state of rest only if the structure has settled: compare the sum of the vertical reactions in `CM_Results_print` with the weight and the loads. If they differ, the structure is still moving or has collapsed; increase the duration and the steps to tell which.

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>The options of LMGC90 (macOS)</p></figcaption></figure>

### 3DEC

| Option | Default | Values / unit |
| --- | --- | --- |
| Version | 7.0 | 7.0 / 9.0 |
| Executable | (empty: found automatically) | path |
| Workspace | (empty) | directory for the 3DEC runs |
| Ratio | 1e-5 |  |
| GravitySteps | 10 |  |
| Timeout | 0.0 | s |
| Output | Quiet | Terminal / Quiet |

Needs a licensed installation of [Itasca 3DEC](https://www.itascacg.com/software/3dec). The executable is discovered automatically when no path is set.

* **Ratio** — the target of the local equilibrium ratio, the out-of-balance force relative to the forces in the model. A stage ends when it is reached; a smaller value is stricter and slower. The dialog shows three decimals, so the default appears as 0.000; it stays 1e-5 as long as you do not edit the field.
* **GravitySteps** — the number of increments in which the self-weight is applied.
* **Timeout** — stop the 3DEC run after this time; 0 means no limit.

<figure><img src="../../.gitbook/assets/manual_solver_3dec.png" alt=""><figcaption><p>The options of 3DEC (macOS)</p></figcaption></figure>

{% hint style="info" %}
**Under the hood** — sets a [Solver](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Solver.html) on the [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html) (**compas_dem**). CRA and RBE run through [compas_cra](https://blockresearchgroup.github.io/compas_cra/reference/compas_cra.equilibrium/); LMGC90 through [compas_lmgc90](https://github.com/BlockResearchGroup/compas_lmgc90); 3DEC through [compas_3dec](https://github.com/BlockResearchGroup/compas_3dec). See also [Discrete Element Analysis](../../background/dea.md).
{% endhint %}
