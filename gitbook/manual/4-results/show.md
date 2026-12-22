# 4a. Show Results

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Results_show.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Results_show</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Results_show.py"><code>CM_Results_show.py</code></a></p> |

Draws a stored result set. Results are drawn under the problem's layer, `Masonry::<index>_<problem>::Results::<key>`.

## Sub-commands

| Sub-command | Draws |
| --- | --- |
| Forces | contact resultants and contact geometry (CRA, RBE and others) |
| Displaced | a displaced copy of each block, exaggerated by the displacement scale (solvers that compute displacements, e.g. LMGC90) |
| Both | forces and displaced geometry |

What is drawn (resultants, contact points, normal and friction parts, horizontal and vertical parts, reactions, self-weight, corner forces) and how it is scaled is set in [5. Settings](../5-settings.md).

* A **contact resultant** is drawn as a line centred on its **contact point**, the point where it crosses the contact face. Together the contact points trace the line of thrust.
* A **reaction** is drawn as an arrow: the force the support puts on the structure.
* All forces, and the point loads of the problem, are drawn to one scale, so arrows of equal length are equal forces.

<figure><img src="../../.gitbook/assets/examples_arch_9.png" alt=""><figcaption><p>Forces of the <a href="../../examples/basic/arch.md">Arch</a> example: resultants with their contact points (green) and support reactions (red) (macOS)</p></figcaption></figure>

### Displaced geometry

`Displaced` and `Both` are offered for LMGC90 and 3DEC, the solvers that compute displacements. Under self-weight alone the blocks move by micrometres or less, so there is nothing to see; under a load or a support displacement the motion shows how the structure opens. Raise `Scale Result Displacements` in [5. Settings](../5-settings.md) to exaggerate it. The scale changes the drawing only, not the printed values.

<figure><img src="../../.gitbook/assets/examples_arch_loads_4.png" alt=""><figcaption><p>Displaced blocks of the arch after one support moved 20 mm outwards, drawn 10 times larger: the joints open as hinges (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_6.png" alt=""><figcaption><p>Both: forces and displaced blocks under a point load and a support displacement (macOS)</p></figcaption></figure>

{% hint style="info" %}
**Under the hood** — reads a [Results](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Results.html) object (**compas_dem**) from the session.
{% endhint %}
