# 1a. Blocks

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../../.gitbook/assets/icons/CM_Model_blocks.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Model_blocks</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Model_blocks.py"><code>CM_Model_blocks.py</code></a></p> |

Creates the block model: the set of rigid blocks that represents the structure. A block model can be generated from a template, built from Rhino geometry, or loaded from a JSON file.

<figure><img src="../../.gitbook/assets/examples_arch_1.png" alt=""><figcaption><p>The blocks of the Arch template with its defaults (macOS)</p></figcaption></figure>

**Template or Rhino geometry?** Use a template to learn the plugin or to study a regular shape by its parameters. Use Rhino geometry for a surveyed or designed structure: model each block as a closed mesh or polysurface, with neighbouring blocks sharing planar faces, so that the contacts can be found.

{% hint style="info" %}
All lengths are in metres, and Rhino geometry is read as metres too. Densities are in kg/m³ and forces in N, so a model drawn in millimetres gives wrong weights.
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
With the current compas_dem, the joints between the rings of the `Dome` template do not lie on a common plane, so `CM_Model_contacts` finds no contacts between the rings and the dome cannot be solved. Use a dome from Rhino geometry until this is fixed in compas_dem, as in the [Dome](../../examples/historical-typologies/dome.md) example.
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

Select Rhino meshes; each mesh becomes a block. The meshes must be closed; vertices that lie at the same point are welded first. Hide the original meshes afterwards, because the block model is drawn in the same place. Used in the [Wall](../../examples/basic/wall.md), [Cross Vault](../../examples/historical-typologies/cross-vault.md), [Dome](../../examples/historical-typologies/dome.md) and [Pavilion Vault](../../examples/historical-typologies/pavilion-vault.md) examples.

### RhinoPolysurfaces

Select closed polysurfaces; each polysurface becomes a block. Used in the [Stack of Blocks](../../examples/basic/stack.md) example.

### Json

| Option | Default |
| --- | --- |
| Path | `~/blockmodel.json` |

Reads a compas_dem `BlockModel` from a JSON file, with its supports. Use it for blocks whose faces have more than four sides, which Rhino meshes split. Used in the [Armadillo Vault](../../examples/case-studies/armadillo-vault.md) example.

{% hint style="info" %}
**Under the hood** — creates a [BlockModel](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.models.BlockModel.html) from **compas_dem**, using the compas_dem templates for Arch, Dome and BarrelVault.
{% endhint %}
