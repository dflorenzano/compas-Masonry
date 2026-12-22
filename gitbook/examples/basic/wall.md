# Wall

<figure><img src="../../.gitbook/assets/examples_wall_9.png" alt="Wall of 38 blocks with contact resultants and support reactions"><figcaption><p>Contact forces of the wall under self-weight, solved with LMGC90 (macOS)</p></figcaption></figure>

In this example we import a dry-stone wall of 38 blocks in running bond, 10.2 m long and 3.5 m high, from Rhino meshes. The contact forces show how the weight spreads from course to course. The session file after each step is attached; open it with [`CM_Session_import`](../../manual/6-utilities.md).

{% file src="../../.gitbook/assets/examples_wall.3dm" %}

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `RhinoMeshes`

Open `examples_wall.3dm`, run the command and select all meshes: each closed mesh becomes a block. Then hide the layer `Blocks` of the file, because the imported model lies in the same place. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_wall_1_input1.png" alt=""><figcaption><p>Choose RhinoMeshes in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_wall_1_input2.png" alt=""><figcaption><p>Select the 38 meshes, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_wall_1.png" alt=""><figcaption><p>The 38 blocks of the wall (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts with the default tolerance (0.001) and minimum area (0.01). The wall has 60 contacts, all in the bed joints: the blocks of one course do not touch each other. Switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_arch_2_input1.png" alt=""><figcaption><p>Contact detection with the default tolerance and minimum area (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_wall_2.png" alt=""><figcaption><p>The 60 contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_2.json" %}

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_3.json" %}

## 4. Supports

**Command:** `CM_Model_supports` > `Add`

Select the five blocks of the bottom course. See [1c. Supports](../../manual/1-model/supports.md).

<figure><img src="../../.gitbook/assets/examples_wall_4_input.png" alt=""><figcaption><p>Select the five blocks of the bottom course, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_wall_4.png" alt=""><figcaption><p>The five supports, drawn in red (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_4.json" %}

## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. The structure carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_5.json" %}

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_6.json" %}

## 7. Solver

**Command:** `CM_Problem_setsolver` > `LMGC90`

Choose LMGC90 with its defaults (duration 1 s, 100 steps). CRA and RBE solve this wall too, each in under a second. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>Choose LMGC90 and keep its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. The wall holds: the largest block displacement is 1.2 × 10⁻⁷ m. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_wall_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_8.json" %}

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

Draw the contact forces. The five reactions, from 115.7 kN to 142.7 kN, are larger under the middle blocks than under the two end blocks, which carry less of the wall above. See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_wall_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_wall_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The largest contact force is 74.57 kN at joint 3-9, on top of the bottom course, and the forces decrease from course to course upwards. In the `Reactions` table further down, the vertical parts add up to 645.84 kN, the weight of the 33 free blocks. See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_wall_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/wall.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/wall.py), which also checks that the reactions balance the weight. The geometry is the one of the compas_dem example [DEM of a Wall](https://blockresearchgroup.github.io/compas_dem/latest/examples/dem_wall.html).
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
