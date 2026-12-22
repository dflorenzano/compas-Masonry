# Arch with Loads and Displacements

<figure><img src="../../.gitbook/assets/examples_arch_loads_6.png" alt="Arch with a point load and a moved support: contact forces and displaced blocks"><figcaption><p>A point load on the crown and a support moved 20 mm outwards, solved with LMGC90; displacements 10 times larger (macOS)</p></figcaption></figure>

The [Arch](arch.md) example carries its own weight only, and its blocks move by about a micrometre. This example adds three problems to the same model and compares them: a **point load** on the crown, a **support displacement**, and **both together**. All four are solved with LMGC90, which returns forces and displacements.

The session file holds the four problems and their results:

{% file src="../../.gitbook/assets/examples_arch_loads.json" %}

| Problem | Sum of vertical reactions | Thrust | Moved support | Crown, vertical |
| --- | --- | --- | --- | --- |
| `Problem_1`: self-weight | 47.40 kN | 11.30 kN | 0 | 0.00 mm |
| `Point_load`: 10 kN on the crown | 57.40 kN | 16.90 kN | 0 | -0.01 mm |
| `Displacement`: one support 20 mm outwards | 47.40 kN | 9.56 kN | 19.8 mm | -11.98 mm |
| `Combined`: both | 57.40 kN | 15.63 kN | 19.8 mm | -11.98 mm |

To make each problem, run `CM_Problem_create` > `Duplicate` on `Problem_1`: the copy keeps the contact law and the solver. Displaced blocks are drawn 10 times larger here: `CM_Session_settings` > `BlockModel` > `Scale Result Displacements` = 10.

## Point load

**Command:** `CM_Problem_loads` > `Add`

Add a point load on the top face of the crown block: `At` = `Face`, `Fz` = -10000 N. Then pick the face. See [2d. Loads](../../manual/2-problem/loads.md).

<figure><img src="../../.gitbook/assets/examples_arch_loads_input1.png" alt=""><figcaption><p>A point load of 10 kN on a face (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_1.png" alt=""><figcaption><p>The point load on the crown (macOS)</p></figcaption></figure>

Solve, then run `CM_Results_show` > `Both`. The reactions grow by the 10 kN of the load, and the thrust from 11.30 to 16.90 kN. The line of thrust now has a kink at the crown, where the load acts. The arch stands, and its blocks move by about a hundredth of a millimetre: a masonry arch responds to a load by changing its line of thrust, not by deforming.

<figure><img src="../../.gitbook/assets/examples_arch_loads_input3.png" alt=""><figcaption><p>Choose Both to draw forces and displaced blocks (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_2.png" alt=""><figcaption><p>Point load: contact forces, contact points and reactions (macOS)</p></figcaption></figure>

## Support displacement

**Command:** `CM_Problem_displacements` > `Add`

Move the right support 20 mm outwards: `DX` = 0.02 m, all axes `Fixed`. See [2e. Displacements](../../manual/2-problem/displacements.md).

<figure><img src="../../.gitbook/assets/examples_arch_loads_input2.png" alt=""><figcaption><p>A translation of 0.02 m along x, all axes fixed (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_3.png" alt=""><figcaption><p>The prescribed displacement of the right support (macOS)</p></figcaption></figure>

Now `Displaced` shows how the arch adapts: three joints open and act as hinges, and the crown goes down by 12 mm. The joint at the crown opens on the inside of the arch and stays closed on the outside; the joints at the two haunches open on the outside and stay closed on the inside. The weight is the same, but the thrust drops from 11.30 to 9.56 kN: as the supports spread, an arch moves towards the state with the smallest thrust that can carry it.

<figure><img src="../../.gitbook/assets/examples_arch_loads_4.png" alt=""><figcaption><p>Support displacement: the displaced blocks, 10 times larger (macOS)</p></figcaption></figure>

{% hint style="info" %}
The support moves 19.8 mm in the results and not 20 mm, because the displacements of LMGC90 are counted from the end of the first of the 100 steps. With more steps the difference gets smaller.
{% endhint %}

## Both together

Duplicate `Point_load` and add the same displacement to the copy.

<figure><img src="../../.gitbook/assets/examples_arch_loads_5.png" alt=""><figcaption><p>The load and the displacement of the combined problem (macOS)</p></figcaption></figure>

The displaced shape is that of the support displacement, and the forces are those of the loaded arch with a smaller thrust, 15.63 instead of 16.90 kN. The load does not make the crown go down further, because the hinges are where they were.

<figure><img src="../../.gitbook/assets/examples_arch_loads_6.png" alt=""><figcaption><p>Combined: forces and displaced blocks, 10 times larger (macOS)</p></figcaption></figure>

{% hint style="warning" %}
Check that the arch has come to rest before you read a result: the sum of the vertical reactions must equal the weight plus the load. With 100 kN on the crown this arch collapses, and the reactions add up to 21.7 kN instead of 147.4 kN. No message tells you so.
{% endhint %}

***

{% hint style="info" %}
**Python version** — the same four problems run headless in [`examples/arch_loads.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/arch_loads.py), which also checks the reactions and the displacements.
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
