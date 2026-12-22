# 1b. Contacts

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Model_contacts.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Model_contacts</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Model_contacts.py"><code>CM_Model_contacts.py</code></a></p> |

Computes the contacts (interfaces) between the blocks of the model. Tolerance and minimum contact area are asked together as command line options.

## Options

| Option | Default | Meaning |
| --- | --- | --- |
| Contact Tolerance | 0.001 | geometric tolerance for detecting touching faces |
| Contact Minimum Area | 0.01 | contacts with a smaller area are ignored |

{% hint style="warning" %}
Recomputing the contacts deletes every stored result set (and anything drawn from it), because results refer to the contacts of the old model. The command asks for confirmation first.
{% endhint %}

A contact is found where two faces of neighbouring blocks lie on the same plane and overlap. The tolerance (in metres) is how far apart the faces may be; the minimum area (in m²) drops contacts that are too small to matter, such as a shared edge. If blocks that touch give no contact, their faces are not parallel or are further apart than the tolerance: correct the geometry before you raise the tolerance.

Contacts are not drawn by default. Switch on `Show Contacts` in [5. Settings](../5-settings.md).

<figure><img src="../../.gitbook/assets/examples_arch_2.png" alt=""><figcaption><p>The 14 contacts of the arch, drawn in the Ghosted display mode (macOS)</p></figcaption></figure>

{% hint style="info" %}
**Under the hood** — calls `compute_contacts` on the [BlockModel](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.models.BlockModel.html) (**compas_dem**). The defaults come from [5. Settings](../5-settings.md).
{% endhint %}
