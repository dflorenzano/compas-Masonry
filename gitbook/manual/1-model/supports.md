# 1c. Supports

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Model_supports.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Model_supports</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Model_supports.py"><code>CM_Model_supports.py</code></a></p> |

Defines which blocks are supports.

## Sub-commands

### Add

Select blocks to make them supports.

### Remove

Select supports to turn them back into free blocks.

### Clear

Remove all supports.

{% hint style="info" %}
Supports belong to the model, not to a problem: all problems use the same supports, and a solver reads them when it starts. After you change the supports, solve again; stored results are not updated.
{% endhint %}

A support is fixed: it does not move unless a problem prescribes a [displacement](../2-problem/displacements.md) on it. Supports are drawn in red on the layer `Masonry::Model::Supports`, the other blocks on `Masonry::Model::Blocks`.

<figure><img src="../../.gitbook/assets/examples_arch_4.png" alt=""><figcaption><p>The two springing blocks of the arch as supports (macOS)</p></figcaption></figure>

{% hint style="info" %}
**Under the hood** — sets `is_support` on the blocks of the [BlockModel](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.models.BlockModel.html) (**compas_dem**).
{% endhint %}
