# Stack of Blocks

<figure><img src="../../.gitbook/assets/examples_stack_9.png" alt="Three blocks on a base plate with their contact forces"><figcaption><p>Contact forces of the three blocks under self-weight, solved with LMGC90 (macOS)</p></figcaption></figure>

In this example we import three 1 m stone cubes on a base plate: two stand next to each other with a gap of 0.1 m, and the third bridges the gap. It is the smallest model with a load path that splits, so every number can be checked by hand. The session file after each step is attached; open it with [`CM_Session_import`](../../manual/6-utilities.md).

{% file src="../../.gitbook/assets/examples_stack.3dm" %}

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `RhinoPolysurfaces`

Open `examples_stack.3dm`, run the command and select the four closed polysurfaces: each becomes a block. Then hide the layer `Blocks` of the file, because the imported model lies in the same place. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_stack_1_input1.png" alt=""><figcaption><p>Choose RhinoPolysurfaces in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_stack_1_input2.png" alt=""><figcaption><p>Select the four polysurfaces, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_stack_1.png" alt=""><figcaption><p>The three blocks and the base plate (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts with the default tolerance (0.001) and minimum area (0.01). There are four: each lower block touches the plate and the top block. The two lower blocks do not touch each other. Switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_arch_2_input1.png" alt=""><figcaption><p>Contact detection with the default tolerance and minimum area (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_stack_2.png" alt=""><figcaption><p>The four contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_2.json" %}

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_3.json" %}

## 4. Supports

**Command:** `CM_Model_supports` > `Add`

Select the base plate. See [1c. Supports](../../manual/1-model/supports.md).

<figure><img src="../../.gitbook/assets/examples_stack_4_input.png" alt=""><figcaption><p>Select the base plate, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_stack_4.png" alt=""><figcaption><p>The support, drawn in red (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_4.json" %}

## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. The structure carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_5.json" %}

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_6.json" %}

## 7. Solver

**Command:** `CM_Problem_setsolver` > `LMGC90`

Choose LMGC90 with its defaults (duration 1 s, 100 steps). CRA and RBE solve this stack too and give the same reaction. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>Choose LMGC90 and keep its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. The result set is stored on the problem; nothing is drawn yet. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_stack_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_8.json" %}

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

Draw the contact forces. The red arrow is the reaction of the plate, 64.75 kN: the weight of three blocks of 1 m³ (3 × 2200 kg/m³ × 9.81 m/s² = 64.75 kN). See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_stack_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_stack_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The top block (21.58 kN) puts half of its weight on each lower block (10.88 kN and 10.70 kN), and each lower block adds its own weight on the plate (32.46 kN and 32.29 kN). All resultants cross the faces near their centre: `e/e_max` is at most 0.08. See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_stack_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/stack.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/stack.py), which also checks that the reactions balance the weight. The same three blocks are in compas_dem, `examples/DEM_Analysis_Workflow/3_Blocks`; its documented example [DEM of a Stack of Blocks](https://blockresearchgroup.github.io/compas_dem/latest/examples/dem_stack.html) stacks ten.
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
