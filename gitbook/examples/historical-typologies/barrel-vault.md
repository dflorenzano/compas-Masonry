# Barrel Vault

<figure><img src="../../.gitbook/assets/examples_barrel_vault_9.png" alt="Barrel vault of 40 blocks with its contact resultants, contact points and support reactions"><figcaption><p>Contact forces of the barrel vault under self-weight, solved with LMGC90 (macOS)</p></figcaption></figure>

In this example we build a barrel vault of 40 stone blocks from the `BarrelVault` template, find the contacts between the blocks, fix the blocks along its two long edges and solve the vault under its own weight with LMGC90. The steps are the same as in the [Arch](../basic/arch.md); the vault adds contacts between the courses along its length, so the forces also run along the vault, not only across it. Every step uses the default options. The session file after each step is attached; open it with [`CM_Session_import`](../../manual/6-utilities.md).

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `BarrelVault`

Create the blocks from the barrel vault template with its defaults: span 6 m, length 6 m, rise 3 m, thickness 0.5 m, 9 blocks across the span and 4 along the length. The joints of neighbouring courses are staggered, which gives 40 blocks. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_barrel_vault_1_input1.png" alt=""><figcaption><p>Choose BarrelVault in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_1_input2.png" alt=""><figcaption><p>The BarrelVault options with their defaults (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_1.png" alt=""><figcaption><p>The 40 blocks of the barrel vault (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts between the blocks with the default tolerance (0.001) and minimum area (0.01). The vault has 95 contacts: the joints across the span and the joints between the courses. Switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_arch_2_input1.png" alt=""><figcaption><p>Contact detection with the default tolerance and minimum area (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_2.png" alt=""><figcaption><p>The 95 contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_2.json" %}

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_3.png" alt=""><figcaption><p>All blocks carry the LIMESTONE material (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_3.json" %}

## 4. Supports

**Command:** `CM_Model_supports` > `Add`

Select the 8 blocks that stand on the ground, 4 along each long edge. The other 32 blocks weigh 465.03 kN together, and the supports must carry all of it. See [1c. Supports](../../manual/1-model/supports.md).

<figure><img src="../../.gitbook/assets/examples_barrel_vault_4_input.png" alt=""><figcaption><p>Select the 8 blocks on the ground, 4 along each long edge, then press Enter (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_4.png" alt=""><figcaption><p>The 8 supports, drawn in red (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_4.json" %}

## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. The vault carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_5.png" alt=""><figcaption><p>Problem_1 is created (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_5.json" %}

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_6.png" alt=""><figcaption><p>The contact law is set; the model does not change (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_6.json" %}

## 7. Solver

**Command:** `CM_Problem_setsolver` > `LMGC90`

Choose LMGC90 with its defaults (duration 1 s, 100 steps). CRA and RBE solve this vault too, each in about a second. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_arch_7_input.png" alt=""><figcaption><p>Choose LMGC90 and keep its defaults (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_7.png" alt=""><figcaption><p>LMGC90 is the solver of Problem_1 (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. The result set is stored on the problem; nothing is drawn yet. The vault holds: the largest block displacement is 2 × 10⁻⁸ m. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_barrel_vault_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_8.png" alt=""><figcaption><p>The vault after the solve: the result is stored, not drawn (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_8.json" %}

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

Draw the contact forces. The green lines are the contact resultants with their contact points; the red arrows are the 8 support reactions, from 62.16 kN to 68.40 kN. Each reaction leans inwards: its horizontal part is the thrust of the vault on that support. See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_barrel_vault_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The summary names the largest contact force (38.67 kN, at joint 7-8 next to support 8) and the largest reaction (68.40 kN, at support 9); 89 of the 95 contacts carry force. `e/e_max` reaches 1.00 at contact 24-30: there the resultant passes through the edge of the face, where the joint can open like a hinge. The `Reactions` table further down lists the force on each support: the vertical parts add up to the 465.03 kN weight of the free blocks. See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_barrel_vault_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/barrel_vault.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/barrel_vault.py), which also checks that the reactions balance the weight with CRA, RBE and LMGC90. The compas_dem example [DEM of a Barrel Vault](https://blockresearchgroup.github.io/compas_dem/latest/examples/dem_vault_barrel.html) builds the same structure in Python.
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
