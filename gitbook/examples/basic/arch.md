# Arch

<figure><img src="../../.gitbook/assets/examples_arch_9.png" alt="Arch of 15 blocks with its contact resultants, contact points and support reactions"><figcaption><p>Contact forces of the arch under self-weight, solved with LMGC90 (macOS)</p></figcaption></figure>

In this example we build a semicircular arch of 15 stone blocks from the `Arch` template, find the contacts between the blocks, fix the two springing blocks and solve the arch under its own weight with LMGC90. The result shows the line of thrust as the points where the contact forces cross the joints, and the reactions at the two supports. Every step uses the default options, so you can follow it without changing a value. The session file after each step is attached; open it with [`CM_Session_import`](../../manual/6-utilities.md).

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `Arch`

Create the blocks from the arch template with its defaults: rise 3 m, span 6 m, thickness 0.5 m, depth 0.5 m and 15 blocks. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_arch_1_input1.png" alt=""><figcaption><p>Choose Arch in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_1_input2.png" alt=""><figcaption><p>The Arch options with their defaults (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_1.png" alt=""><figcaption><p>The 15 blocks of the arch (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts between the blocks with the default tolerance (0.001) and minimum area (0.01). The arch has 14 contacts, one between each pair of neighbouring blocks. Contacts are not drawn by default: switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_arch_2_input1.png" alt=""><figcaption><p>Contact detection with the default tolerance and minimum area (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2.png" alt=""><figcaption><p>The 14 contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_2.json" %}

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. The solvers compute the weight of every block from its volume and density. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_3.json" %}

## 4. Supports

**Command:** `CM_Model_supports` > `Add`

Select the two springing blocks at the ends of the arch. Supports are fixed: they carry the arch and their own weight goes straight to the ground. See [1c. Supports](../../manual/1-model/supports.md).

<figure><img src="../../.gitbook/assets/examples_arch_4_input.png" alt=""><figcaption><p>Select the two springing blocks, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_4.png" alt=""><figcaption><p>The two supports, drawn in red (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_4.json" %}

## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. A problem holds what is asked of the model: the contact law, the solver and any loads. This arch carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_5.json" %}

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_6.json" %}

## 7. Solver

**Command:** `CM_Problem_setsolver` > `LMGC90`

Choose LMGC90 with its defaults (duration 1 s, 100 steps). LMGC90 returns contact forces and block displacements. CRA and RBE solve the same arch too: they give the same vertical reactions, but another thrust (CRA 9.93 kN, RBE 11.26 kN, LMGC90 11.30 kN), because an arch on two supports has many states of equilibrium and each solver finds a different one. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>Choose LMGC90 and keep its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. The result set is stored on the problem with the solver name and the time it ran (`LMGC90_<date>`); nothing is drawn yet. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_arch_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_8.json" %}

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

Draw the contact forces. Each green line is the resultant at a joint, centred on the point where it crosses the joint; these contact points trace the line of thrust. The red arrows are the support reactions, 26.25 kN each: their vertical parts carry the 47.40 kN weight of the free blocks and their horizontal parts are the 11.30 kN thrust. See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_arch_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The contacts table gives each force as the force on the first block of the contact from the second, and `e/e_max` says where the resultant crosses the joint: 0 at its centre, 1 at its edge. Here the thrust comes closest to the edge at the crown joints (0.76) and passes near the centre at joints 4-5 and 9-10 (0.01). See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

## Loads and displacements

The arch above carries its own weight only, and its blocks move by about a micrometre. This section adds three problems to the same model and compares them: a **point load** on the crown, a **support displacement**, and **both together**. All four are solved with LMGC90, which returns forces and displacements.

The session file holds the four problems and their results:

{% file src="../../.gitbook/assets/examples_arch_loads.json" %}

| Problem | Sum of vertical reactions | Thrust | Moved support | Crown, vertical |
| --- | --- | --- | --- | --- |
| `Problem_1`: self-weight | 47.40 kN | 11.30 kN | 0 | 0.00 mm |
| `Point_load`: 10 kN on the crown | 57.40 kN | 16.90 kN | 0 | -0.01 mm |
| `Displacement`: one support 20 mm outwards | 47.40 kN | 9.56 kN | 19.8 mm | -11.98 mm |
| `Combined`: both | 57.40 kN | 15.63 kN | 19.8 mm | -11.98 mm |

To make each problem, run `CM_Problem_create` > `Duplicate` on `Problem_1`: the copy keeps the contact law and the solver. Displaced blocks are drawn 10 times larger here: `CM_Session_settings` > `BlockModel` > `Scale Result Displacements` = 10.

### Point load

**Command:** `CM_Problem_loads` > `Add`

Add a point load on the top face of the crown block: `At` = `Face`, `Fz` = -10000 N. Then pick the face. See [2d. Loads](../../manual/2-problem/loads.md).

<figure><img src="../../.gitbook/assets/examples_arch_loads_input1.png" alt=""><figcaption><p>A point load of 10 kN on a face (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_1.png" alt=""><figcaption><p>The point load on the crown (macOS)</p></figcaption></figure>

Solve, then run `CM_Results_show` > `Both`. The reactions grow by the 10 kN of the load, and the thrust from 11.30 to 16.90 kN. The line of thrust now has a kink at the crown, where the load acts. The arch stands, and its blocks move by about a hundredth of a millimetre: a masonry arch responds to a load by changing its line of thrust, not by deforming.

<figure><img src="../../.gitbook/assets/examples_arch_loads_input3.png" alt=""><figcaption><p>Choose Both to draw forces and displaced blocks (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_2.png" alt=""><figcaption><p>Point load: contact forces, contact points and reactions (macOS)</p></figcaption></figure>

### Support displacement

**Command:** `CM_Problem_displacements` > `Add`

Move the right support 20 mm outwards: `DX` = 0.02 m, all axes `Fixed`. See [2e. Displacements](../../manual/2-problem/displacements.md).

<figure><img src="../../.gitbook/assets/examples_arch_loads_input2.png" alt=""><figcaption><p>A translation of 0.02 m along x, all axes fixed (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_loads_3.png" alt=""><figcaption><p>The prescribed displacement of the right support (macOS)</p></figcaption></figure>

Now `Displaced` shows how the arch adapts: it opens at a few joints that act as hinges, and the crown goes down by 12 mm. The weight is the same, but the thrust drops from 11.30 to 9.56 kN: as the supports spread, an arch moves towards the state with the smallest thrust that can carry it.

<figure><img src="../../.gitbook/assets/examples_arch_loads_4.png" alt=""><figcaption><p>Support displacement: the displaced blocks, 10 times larger (macOS)</p></figcaption></figure>

{% hint style="info" %}
The support moves 19.8 mm in the results and not 20 mm, because the displacements of LMGC90 are counted from the end of the first of the 100 steps. With more steps the difference gets smaller.
{% endhint %}

### Both together

Duplicate `Point_load` and add the same displacement to the copy.

<figure><img src="../../.gitbook/assets/examples_arch_loads_5.png" alt=""><figcaption><p>The load and the displacement of the combined problem (macOS)</p></figcaption></figure>

The displaced shape is that of the support displacement, and the forces are those of the loaded arch with a smaller thrust, 15.63 instead of 16.90 kN. The load does not make the crown go down further, because the hinges are where they were.

<figure><img src="../../.gitbook/assets/examples_arch_loads_6.png" alt=""><figcaption><p>Combined: forces and displaced blocks, 10 times larger (macOS)</p></figcaption></figure>

{% hint style="warning" %}
Check that the arch has come to rest before you read a result: the sum of the vertical reactions must equal the weight plus the load. With 100 kN on the crown this arch collapses, and the reactions add up to 21.7 kN instead of 147.4 kN. No message tells you so.
{% endhint %}

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/arch.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/arch.py), which also checks that the reactions balance the weight, and in [`examples/arch_loads.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/arch_loads.py) for the loads and displacements. The compas_dem example [DEM of an Arch](https://blockresearchgroup.github.io/compas_dem/latest/examples/dem_arch.html) builds the same structure in Python.
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
