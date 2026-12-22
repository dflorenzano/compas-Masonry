# Tutorial

In this tutorial we build a simple stone masonry arch as a discrete element model, define a problem for it,
and compute the contact forces needed to establish equilibrium under self-weight.
It is a "quick start" through the main steps of the workflow. Options are left at their defaults; see the [Manual](../manual/workflow-and-ui.md) for details.

The same model is described with every dialog, value and session file in the [Arch](../examples/basic/arch.md) example.

***

## 1. Model

### 1a. Blocks

From the toolbar, click the Blocks button or type `CM_Model_blocks`, then choose `Arch`.
Accept the defaults (rise 3, span 6, thickness 0.5, depth 0.5, 15 blocks). See [1a. Blocks](../manual/1-model/blocks.md).

<figure><img src="../.gitbook/assets/examples_arch_1.png" alt=""><figcaption><p>The 15 blocks of the arch (macOS)</p></figcaption></figure>

### 1b. Contacts

Run `CM_Model_contacts` and accept the default tolerance and minimum contact area. The command reports 14 contacts. See [1b. Contacts](../manual/1-model/contacts.md).

<figure><img src="../.gitbook/assets/examples_arch_2.png" alt=""><figcaption><p>The contacts, drawn when Show Contacts is on in the settings (macOS)</p></figcaption></figure>

### 1c. Supports

Run `CM_Model_supports`, choose `Add` and select the two blocks at the springings of the arch. See [1c. Supports](../manual/1-model/supports.md).

<figure><img src="../.gitbook/assets/examples_arch_4.png" alt=""><figcaption><p>The two supports, drawn in red (macOS)</p></figcaption></figure>

### 1d. Materials

Run `CM_Model_material`, choose `Create` and pick a predefined `Stone`, for example `LIMESTONE`.
Then run `CM_Model_materialassign` and assign it to `All` blocks. See [1d. Materials](../manual/1-model/materials.md).

***

## 2. Problem

Run `CM_Problem_create` and choose `New` (the problem is named `Problem_1` by default). See [2a. Create Problem](../manual/2-problem/create.md).

Run `CM_Problem_contactlaw` and accept the default Mohr-Coulomb friction angle. See [2b. Contact Law](../manual/2-problem/contact-law.md).

Run `CM_Problem_setsolver`, select `LMGC90` and accept its defaults. See [2c. Solver](../manual/2-problem/solver.md).

{% hint style="info" %}
This problem carries the self-weight of the arch only: no loads and no prescribed displacements.
{% endhint %}

***

## 3. Solve

Run `CM_Problem_solve`. Solving draws nothing: the result is stored in the session. See [3. Solve](../manual/3-solve.md).

***

## 4. Results

Run `CM_Results_show` and choose `Forces` to draw the contact forces.

<figure><img src="../.gitbook/assets/examples_arch_9.png" alt=""><figcaption><p>Contact forces (green) and support reactions (red) of the arch (macOS)</p></figcaption></figure>

Run `CM_Results_print` and choose `Summary` to print the maximum values. See [4. Results](../manual/4-results/README.md).

The two reactions are 26.25 kN each. Their vertical parts add up to 47.40 kN, the weight of the 13 free blocks, and their horizontal part is the thrust of the arch, 11.30 kN.

***

## Next

* Put a load on the arch and move one of its supports: [Loads and displacements](../examples/basic/arch.md#loads-and-displacements).
* Solve the same problem with `CRA` or `RBE` and compare the thrust: [Discrete Element Analysis](../background/dea.md).
* Start from your own geometry: [Wall](../examples/basic/wall.md) and [Stack of Blocks](../examples/basic/stack.md).
