# FAQ

## Frequently Asked Questions

### Why does Rhino's Undo not undo a COMPAS Masonry command?

COMPAS Masonry keeps its own history. Use `CM_Session_undo` and `CM_Session_redo`; see [6. Utilities](../manual/6-utilities.md).

### Why is my problem refused by CRA or RBE?

CRA and RBE apply self-weight and loads, but not prescribed displacements. A problem with prescribed displacements must be solved with LMGC90 or 3DEC; see [2c. Solver](../manual/2-problem/solver.md).

### Why do I see no displacements?

RBE computes none, and CRA only virtual ones, which are not drawn. With LMGC90 or 3DEC, choose `Displaced` or `Both` in `CM_Results_show`. Under self-weight alone the blocks hardly move; add a load or a support displacement and raise `Scale Result Displacements` in [5. Settings](../manual/5-settings.md). See the [Arch with Loads and Displacements](../examples/basic/arch-loads.md) example.

### Why do two solvers give a different thrust?

A masonry arch or vault has many possible states of equilibrium, and each solver finds one of them. The vertical reactions must agree. See [Discrete Element Analysis](../background/dea.md).

### How do I know that an LMGC90 result is at rest?

Run `CM_Results_print > Reactions` and compare the sum of the vertical reactions with the weight of the free blocks and the vertical loads. If they differ, the structure is still moving or has collapsed. The plugin does not warn about this.

### The solve takes very long. What can I do?

The solve time grows fast with the number of blocks and contacts. Start with fewer, larger blocks, and use LMGC90 for vaults with hundreds of blocks: CRA can take many minutes on them.

### No contacts are found between blocks that touch

The faces must lie on the same plane within the tolerance. See [1b. Contacts](../manual/1-model/contacts.md).

### Nothing happens the first time I run a command

Rhino installs the COMPAS packages first, which can take a few minutes. See [Getting Started](../introduction/getting-started.md).

### Does COMPAS Masonry work in Rhino 7 or Rhino 9?

Not in this version: it is available for Rhino 8 only.

### Where can I report a bug or request a feature?

Use the [issue tracker](https://github.com/BlockResearchGroup/compas-Masonry/issues) or the [COMPAS forum](https://forum.compas-framework.org/).

