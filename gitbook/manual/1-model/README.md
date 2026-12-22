# 1. Model

The model describes the structure itself, independent of how it is analysed. Build it in four steps:

* [1a. Blocks](blocks.md): create the blocks from a template, from Rhino geometry or from a file.
* [1b. Contacts](contacts.md): find the faces where blocks touch.
* [1c. Supports](supports.md): choose the blocks that are fixed.
* [1d. Materials](materials.md): give the blocks a density.

Changing the blocks or the contacts later makes the existing results invalid; changing supports or materials affects the next solve.
