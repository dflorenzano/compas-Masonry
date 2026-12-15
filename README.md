# COMPAS Masonry

![COMPAS Masonry](gitbook/.gitbook/assets/compas-masonry-hero.png)

COMPAS Masonry is a plugin for Rhino for the assessment of masonry structures,
and for the stability analysis of discrete element models in general.

The current version of this plugin is based on COMPAS 2 and is only available for Rhino 8.

## Installation

To install COMPAS-Masonry, use Rhino's package manager Yak.
To open Yak, type `PackageManager` on the Rhino command line.
Then search for "COMPAS Masonry" and install.

COMPAS Masonry 1.0.0 is tested on Rhino 8 for macOS. Windows is not tested yet.

### Development install

```bash
git clone https://github.com/BlockResearchGroup/compas-Masonry.git
cd compas-Masonry
conda env create -f environment-release.yml   # then the two manual steps in that file
conda activate masonry-next
pip install -e . -r requirements-dev.txt
invoke test
```

`environment-release.yml` pins the unreleased states of compas_dem, compas_cra and compas_lmgc90 by commit, until they are released on PyPI; read the notes in that file before you use it.
`python examples/arch.py` and `python examples/barrel_vault.py` run the GitBook examples headless and check equilibrium.

## COMPAS Packages

COMPAS-Masonry uses the following COMPAS packages:

* [compas](https://github.com/compas-dev/compas)
* [compas_cgal](https://github.com/compas-dev/compas_cgal)
* [compas_cra](https://github.com/blockresearchgroup/compas_cra)
* [compas_dem](https://github.com/blockresearchgroup/compas_dem)
* [compas_libigl](https://github.com/compas-dev/compas_libigl)
* [compas_lmgc90](https://github.com/blockresearchgroup/compas_lmgc90)
* [compas_model](https://github.com/blockresearchgroup/compas_model)
* [compas_rui](https://github.com/blockresearchgroup/compas_rui)
* [compas_session](https://github.com/blockresearchgroup/compas_session)

After installing COMPAS-Masonry with Yak, these requirements will be installed automatically if necessary.
The tool might be unresponsive during this process, which might take up to 1 or 2 mins.
The packages are installed in a separate virtual environment named `brg-csd`.

## Solvers

Equilibrium analysis runs through [compas_cra](https://github.com/blockresearchgroup/compas_cra):

* **RBE** — rigid block equilibrium
* **CRA** — coupled rigid block analysis, with an optional penalty formulation

Both return **contact forces**; CRA also returns virtual displacements, the shape of a mechanism, not deformations.

> [!IMPORTANT]
> These need **compas_cra >= 0.8.0**, which solves IPOPT **in-process** through a
> bundled native binding. There is no `ipopt` executable to install and nothing
> to put on `PATH`: wheels are published for CPython 3.9-3.13 on macOS (arm64 and
> x86_64), manylinux and Windows, each carrying the compiled solver, so a plain
> `pip install` is the whole setup. compas_cra 0.4.0 cannot be used in a NumPy 2
> environment, and 0.5.0-0.7.0 have been withdrawn from PyPI.
>
> CRA and RBE apply the self-weight and the loads of a problem: compas_dem resolves
> each load into a force and a moment at the centre of its block. They do not
> apply prescribed displacements (see below).

**LMGC90** provides contact dynamics and displacements in-process through
`compas_lmgc90`.

**3DEC** provides staged gravity, load, and prescribed-displacement analyses
through `compas_3dec` and a **licensed external Itasca 3DEC installation**. The
Python adapter ships as a base requirement, so a 3DEC solver can be configured
and saved on any machine — the parameters belong to the problem, not to the
computer that runs it. The 3DEC executable itself is discovered automatically,
or its path and run workspace can be set in `CM_Problem_setsolver`.

> [!NOTE]
> 3DEC is Windows software, and `compas_3dec` discovers it only under the Windows
> `Program Files\Itasca` locations. On macOS and Linux a 3DEC solve is refused up
> front, before any stage prompt, rather than failing inside a subprocess launch.
> An explicit executable path is honoured on every platform, so a reachable
> licensed install is used wherever it is found.

CRA and RBE exclude support blocks from the equilibrium system, so they have no
displacement degrees of freedom and refuse a problem carrying a prescribed
displacement. Use LMGC90 or 3DEC for those problems.

## User Interface

COMPAS-Masonry defines 28 Rhino commands, all prefixed `CM_` and grouped by the
stage they belong to:

| Group | Commands |
|---|---|
| **Session** | `CM_Masonry_start`, `CM_Session_undo`, `CM_Session_redo`, `CM_Session_import`, `CM_Session_save`, `CM_Session_redraw`, `CM_Session_clear`, `CM_Session_settings` |
| **Model** | `CM_Model_blocks`, `CM_Model_contacts`, `CM_Model_supports`, `CM_Model_material`, `CM_Model_materialassign` |
| **Problem** | `CM_Problem_create`, `CM_Problem_contactlaw`, `CM_Problem_setsolver`, `CM_Problem_loads`, `CM_Problem_displacements`, `CM_Problem_solve` |
| **Results** | `CM_Results_show`, `CM_Results_print`, `CM_Results_block` |

A typical run goes left to right through those groups: build the model, compute
its contacts, mark supports, assign a material, create a problem with a contact
law and a solver, add loads, solve, and draw the results.

**A problem is the load case.** Loads and prescribed movements are added straight
to a problem; solving applies all of them. To compare two load cases, duplicate
the problem in `CM_Problem_create`.

Saving works the way RhinoVAULT's does: `CM_Session_save` writes the whole
session to one JSON file and `CM_Session_import` opens it. There are no
per-artefact import/export commands. Results are left out deliberately — they are
re-derived by `CM_Problem_solve`.

These commands can be executed using the Rhino command line (simply start typing the command name),
or with the corresponding buttons of the COMPAS-Masonry toolbar.

If the toolbar is not visible after installing COMPAS-Masonry,
you can load it from the "Toolbars" page.
To open the "Toolbars" page, type `Toolbar` on the Rhino command line...

## Documentation

For further "getting started" instructions, a tutorial, examples, and an detailed description of the individual commands and the user interface, please check out the online documentation here: [COMPAS-Masonry Gitbook](https://blockresearchgroup.gitbook.io/compas-masonry)

## Citing

If you use COMPAS Masonry, please cite it: see [`CITATION.cff`](CITATION.cff), or *Cite this repository* on GitHub.

## Issues

Please report problems using the issue tracker of the github repo: <https://github.com/blockresearchgroup/compas-Masonry/issues>
