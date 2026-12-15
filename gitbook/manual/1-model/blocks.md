# 1a. Blocks

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Model_blocks.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Model_blocks</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Model_blocks.py"><code>CM_Model_blocks.py</code></a></p> |

Creates the block model: the set of rigid blocks that represents the structure. A block model can be generated from a template, built from Rhino geometry, or loaded from a JSON file.

{% hint style="warning" %}
**To do:** figure of a generated arch; explain when to use templates vs. Rhino geometry.
{% endhint %}

## Sub-commands

### Arch

| Option | Default |
| --- | --- |
| Rise | 3.0 |
| Span | 6.0 |
| Thickness | 0.5 |
| Depth | 0.5 |
| Blocks | 15 |

### Dome

| Option | Default | Unit |
| --- | --- | --- |
| Meridians | 20 |  |
| Hoops | 10 |  |
| OculusAngle | π/30 | rad |
| SpringingAngle | π/2 | rad |
| InnerRadiusSpringing | 3.9 |  |
| InnerRadiusOculus | 3.2 |  |
| OuterRadiusSpringing | 4.0 |  |
| OuterRadiusOculus | 3.5 |  |

{% hint style="warning" %}
With the current compas_dem, the joints between the rings of the `Dome` template do not lie on a common plane, so `CM_Model_contacts` finds no contacts between the rings and the dome cannot be solved. Use a dome from Rhino geometry until this is fixed in compas_dem.
{% endhint %}

### BarrelVault

| Option | Default |
| --- | --- |
| Span | 6.0 |
| Length | 6.0 |
| Rise | 3.0 |
| Thickness | 0.5 |
| SpanBlocks | 9 |
| LengthBlocks | 4 |

The defaults give 40 blocks, which CRA, RBE and LMGC90 each solve in about a second. The solve time grows fast with the number of blocks: 20 × 20 (410 blocks) took 95 s with LMGC90.

### RhinoMeshes

Select Rhino meshes; each mesh becomes a block.

### RhinoPolysurfaces

Select closed polysurfaces; each polysurface becomes a block.

### Json

| Option | Default |
| --- | --- |
| Path | `~/blockmodel.json` |

{% hint style="warning" %}
**To do:** confirm the one-line descriptions of RhinoMeshes / RhinoPolysurfaces / Json, and the length units of the template options.
{% endhint %}

{% hint style="info" %}
**Under the hood** — creates a [BlockModel](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.models.BlockModel.html) from **compas_dem**, using the compas_dem templates for Arch, Dome and BarrelVault.
{% endhint %}
