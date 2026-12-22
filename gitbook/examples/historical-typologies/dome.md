# Dome

<figure><img src="../../.gitbook/assets/examples_dome_9.png" alt="Dome of 60 bricks with its contact resultants and support reactions"><figcaption><p>Contact forces of the dome under self-weight, solved with LMGC90 (macOS)</p></figcaption></figure>

In this example we import a hemispherical dome with an oculus, 60 bricks in six rings with an inner radius of 5 m and a thickness of 0.3 m, from Rhino meshes. Each ring is turned by half a brick against the next. We import the dome because the `Dome` template of `CM_Model_blocks` cannot be solved yet; see [1a. Blocks](../../manual/1-model/blocks.md). The session file after each step is attached; open it with [`CM_Session_import`](../../manual/6-utilities.md).

{% file src="../../.gitbook/assets/examples_dome.3dm" %}

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `RhinoMeshes`

Open `examples_dome.3dm`, run the command and select all meshes: each closed mesh becomes a block. Then hide the layer `Blocks` of the file. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_wall_1_input1.png" alt=""><figcaption><p>Choose RhinoMeshes in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_dome_1_input2.png" alt=""><figcaption><p>Select the 60 meshes, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_dome_1.png" alt=""><figcaption><p>The 60 bricks of the dome (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts with the default tolerance (0.001) and minimum area (0.01). The dome has 160 contacts: 60 inside the rings and 100 between them, where each brick stands on two bricks of the ring below. Switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_arch_2_input1.png" alt=""><figcaption><p>Contact detection with the default tolerance and minimum area (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_dome_2.png" alt=""><figcaption><p>The 160 contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_2.json" %}

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_3.json" %}

## 4. Supports

**Command:** `CM_Model_supports` > `Add`

Select the ten bricks of the lowest ring. See [1c. Supports](../../manual/1-model/supports.md).

<figure><img src="../../.gitbook/assets/examples_dome_4_input.png" alt=""><figcaption><p>Select the ten bricks of the lowest ring, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_dome_4.png" alt=""><figcaption><p>The ten supports, drawn in red (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_4.json" %}

## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. The structure carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_5.json" %}

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_6.json" %}

## 7. Solver

**Command:** `CM_Problem_setsolver` > `LMGC90`

Choose LMGC90 with its defaults (duration 1 s, 100 steps). RBE solves this dome in under a second and CRA in about half a minute. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>Choose LMGC90 and keep its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. The dome holds: the largest block displacement is 6 × 10⁻⁸ m. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_dome_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_8.json" %}

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

Draw the contact forces; the `Contacts` layer is off here. The ten reactions are between 73.6 kN and 89.2 kN. They are not equal although the dome is symmetric, because the dome has many states of equilibrium and LMGC90 ends in one of them. See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_dome_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_dome_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The largest contact forces, about 45 kN, are in the joint above the supports. The vertical parts of the reactions add up to 780.31 kN, the weight of the 50 free bricks. See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_dome_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/dome.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/dome.py), which also checks that the reactions balance the weight. The geometry follows the compas_dem example [DEM of a Dome](https://blockresearchgroup.github.io/compas_dem/latest/examples/dem_dome.html). That example has 192 bricks; this page uses 60, so that LMGC90 solves in seconds.
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
