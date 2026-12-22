# Armadillo Vault

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_9.png" alt="Armadillo Vault of 399 blocks with contact resultants and support reactions"><figcaption><p>Contact forces of the Armadillo Vault under self-weight, solved with RBE (macOS)</p></figcaption></figure>

In this example we import the 399 stone blocks of the Armadillo Vault, 15.4 m × 12.8 m, as a compas_dem block model in a JSON file. The blocks have faces with up to eight sides, which a JSON file keeps and a Rhino mesh does not. This model is large, so session files are attached after steps 1, 7 and 9 only. Open a session file with [`CM_Session_import`](../../manual/6-utilities.md).

{% file src="../../.gitbook/assets/examples_armadillo_vault.json" %}

***

## 1. Blocks

**Command:** `CM_Model_blocks` > `Json`

Download `examples_armadillo_vault.json`, run the command and give the path to the file. The file holds the blocks and their supports, so the supports are red from the start. See [1a. Blocks](../../manual/1-model/blocks.md).

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_1_input1.png" alt=""><figcaption><p>Choose Json in the BlockModel list (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_1_input2.png" alt=""><figcaption><p>The path to the file (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_1.png" alt=""><figcaption><p>The 399 blocks of the vault; the 33 supports are red (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_armadillo_vault_1.json" %}

## 2. Contacts

**Command:** `CM_Model_contacts`

Find the contacts with a tolerance of **0.01** instead of 0.001: the faces of these blocks are not planar and do not meet exactly, and with the default tolerance about half of the contacts are missed. The vault then has 1006 contacts. Switch on `CM_Session_settings` > `BlockModel` > `Show Contacts` to see them, as here. See [1b. Contacts](../../manual/1-model/contacts.md).

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_2_input1.png" alt=""><figcaption><p>Contact detection with a tolerance of 0.01 (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p><code>CM_Session_settings</code> &gt; <code>BlockModel</code>: Show Contacts ticked (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_2.png" alt=""><figcaption><p>The 1006 contact faces, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

## 3. Materials

**Command:** `CM_Model_material` > `Create` > `Stone` > `Predefined` > `LIMESTONE`, then `CM_Model_materialassign` > `All`

Create a limestone material (density 2200 kg/m³) and assign it to all blocks. See [1d. Materials](../../manual/1-model/materials.md).

<figure><img src="../../.gitbook/assets/examples_arch_3_input1.png" alt=""><figcaption><p>New material: Stone, Predefined (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input2.png" alt=""><figcaption><p>Choose LIMESTONE (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_arch_3_input3.png" alt=""><figcaption><p>Assign the material to all blocks (macOS)</p></figcaption></figure>

## 4. Supports

**Command:** none (`CM_Model_supports` for other models)

Nothing to do: the 33 supports, the blocks along the four footings, came with the file. To set them yourself, use `CM_Model_supports` > `Add`. See [1c. Supports](../../manual/1-model/supports.md).


## 5. Problem

**Command:** `CM_Problem_create` > `New`

Create a problem, `Problem_1`. The structure carries its self-weight only, so no loads are added. See [2a. Create Problem](../../manual/2-problem/create.md).

<figure><img src="../../.gitbook/assets/examples_arch_5_input.png" alt=""><figcaption><p>Name the problem (macOS)</p></figcaption></figure>

## 6. Contact law

**Command:** `CM_Problem_contactlaw`

Keep the defaults: Mohr-Coulomb friction with a friction angle of 35° (μ = 0.70), no cohesion, no tensile strength, and the joint stiffnesses kn = 1 × 10¹¹ Pa and kt = 7 × 10¹⁰ Pa. See [2b. Contact Law](../../manual/2-problem/contact-law.md).

<figure><img src="../../.gitbook/assets/examples_arch_6_input.png" alt=""><figcaption><p>The contact law with its defaults (macOS)</p></figcaption></figure>

## 7. Solver

**Command:** `CM_Problem_setsolver` > `RBE`

Choose RBE, which has no parameters to set. Do not use LMGC90 for this model: with these inexact contacts the vault collapses in the simulation. CRA did not finish in a minute. See [2c. Solver](../../manual/2-problem/solver.md).

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_7_input.png" alt=""><figcaption><p>Choose RBE (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_armadillo_vault_7.json" %}

## 8. Solve

**Command:** `CM_Problem_solve`

Solve the problem. RBE takes about three seconds. The command warns that 10 contacts carry tension, at most 22 N. This is the numerical tolerance of the solver: the largest contact force is 9 kN. See [3. Solve](../../manual/3-solve.md).

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_8_log.png" alt=""><figcaption><p>The Command History after the solve (macOS)</p></figcaption></figure>

## 9. Show results

**Command:** `CM_Results_show` > `Forces`

`Scale Result Forces` is set to 0.3 (`CM_Session_settings` > `BlockModel`) and the `Contacts` layer is off, so the arrows do not cover the vault. The `Values` layer is off too, because the tags of 33 supports overlap. The reactions are between 2.9 kN and 14.7 kN. See [4a. Show Results](../../manual/4-results/show.md).

<figure><img src="../../.gitbook/assets/examples_arch_9_input.png" alt=""><figcaption><p>Choose Forces (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_9.png" alt=""><figcaption><p>Contact resultants, contact points and support reactions (macOS)</p></figcaption></figure>

{% file src="../../.gitbook/assets/examples_armadillo_vault_9.json" %}

## 10. Print results

**Command:** `CM_Results_print` > `All`

Print the result set. The largest contact force is 8.97 kN at contact 45-60 and the largest reaction 14.70 kN at support 331. The vertical parts of the reactions add up to 210.08 kN; the 366 free blocks weigh 210.28 kN. The difference of 0.1 % also comes from the inexact contacts. RBE returns no displacements, and the command says so. See [4b. Print Results](../../manual/4-results/print.md).

<figure><img src="../../.gitbook/assets/examples_arch_10_input.png" alt=""><figcaption><p>Choose All (macOS)</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/examples_armadillo_vault_10.png" alt=""><figcaption><p>The summary and the contacts table of the result set (macOS)</p></figcaption></figure>

***

{% hint style="info" %}
**Python version** — the same steps run headless in [`examples/armadillo_vault.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/armadillo_vault.py), which also checks that the reactions balance the weight. The geometry is the one of the compas_dem example [DEM of an Armadillo Vault](https://blockresearchgroup.github.io/compas_dem/latest/examples/dem_armadillo.html).
{% endhint %}

Reproduced with COMPAS Masonry v1.0.0 (macOS).
