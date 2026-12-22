# Pavilion Vault

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_9.png" alt="Pavilion vault of 387 blocks with its support reactions"><figcaption><p>Contact forces of the pavilion vault under self-weight, solved with LMGC90 (macOS)</p></figcaption></figure>

In this example we import a pavilion vault of 387 blocks, 7.5 m × 7.5 m, from Rhino meshes. Unlike the [Cross Vault](cross-vault.md), it is supported along its whole perimeter, so the reactions spread over ten long base blocks. This model is large, so session files are attached after steps 1, 7 and 9 only. Open a session file with [`CM_Session_import`](../../manual/6-utilities.md).

{% file src="../../.gitbook/assets/examples_pavilion_vault.3dm" %}

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `RhinoMeshes`

Open `examples_pavilion_vault.3dm`, run the command and select all meshes: each closed mesh becomes a block. Then hide the layer `Blocks` of the file. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_wall_1_input1.png" alt=""><figcaption><p>Choose RhinoMeshes in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_1_input2.png" alt=""><figcaption><p>Select the 387 meshes, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_1.png" alt=""><figcaption><p>The 387 blocks of the pavilion vault (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_pavilion_vault_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts with the default tolerance (0.001) and minimum area (0.01). The vault has 1489 contacts between 1102 pairs of blocks. Switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_arch_2_input1.png" alt=""><figcaption><p>Contact detection with the default tolerance and minimum area (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_2.png" alt=""><figcaption><p>The 1489 contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

## 4. Supports

**Command:** `CM_Model_supports` > `Add`

Select the ten base blocks that stand on the ground. See [1c. Supports](../../manual/1-model/supports.md).

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_4_input.png" alt=""><figcaption><p>Select the ten base blocks, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_4.png" alt=""><figcaption><p>The ten supports, drawn in red (macOS)</p></figcaption></figure>

## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. The structure carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

## 7. Solver

**Command:** `CM_Problem_setsolver` > `LMGC90`

Choose LMGC90 with its defaults (duration 1 s, 100 steps). RBE is the fast alternative for this vault: it takes a few seconds. CRA did not finish in a minute. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>Choose LMGC90 and keep its defaults (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_pavilion_vault_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. This takes about two minutes. The vault holds: the largest block displacement is 0.19 mm. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

`Scale Result Forces` is set to 0.1 (`CM_Session_settings` > `BlockModel`) and the `Contacts` layer is off, so the arrows do not cover the vault. The reactions, from 6.8 kN to 113.2 kN, follow the length of the base blocks: the two longest carry the most. See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_pavilion_vault_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The largest contact force is only 18.67 kN, because the load is spread along the perimeter. The vertical parts of the reactions add up to 398.85 kN, the weight of the 377 free blocks. See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_pavilion_vault_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/pavilion_vault.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/pavilion_vault.py), which also checks that the reactions balance the weight. The geometry is in compas_dem, `data/pavillionvault`; there is no documented compas_dem example for it yet.
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
