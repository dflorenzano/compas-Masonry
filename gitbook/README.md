---
description: Equilibrium analysis of discrete-element structures and stability assessment of masonry, in Rhino 8
---

# About

<figure><img src=".gitbook/assets/compas-masonry-hero.png" alt="COMPAS Masonry"><figcaption></figcaption></figure>

## Welcome to COMPAS Masonry

COMPAS Masonry is a plugin for Rhino 8 for the equilibrium analysis of discrete-element structures,
and for the stability assessment of (historic) masonry structures.

The plugin is written entirely in Python using the [COMPAS framework](https://compas.dev),
and can be installed in Rhino 8 using Yak, the official package manager for Rhino.

It is made for engineers, architects, researchers and students who work with structures made of blocks:
arches, vaults, domes, walls and stone assemblies, historic or new. With COMPAS Masonry you can:

* build a block model from a template or from your own Rhino geometry, and find the contacts between the blocks;
* define several analysis problems on one model: self-weight, loads, support displacements, or a combination of them;
* solve them with different methods (RBE, CRA, LMGC90 or 3DEC) and compare the answers;
* read the results in the model: contact forces, the line of thrust, support reactions and displaced geometry.

New here? Follow the [Tutorial](introduction/tutorial.md), then open one of the [examples](examples/basic/README.md):
each comes with its session files, so you can start from any step.

If you use COMPAS Masonry in a project, a course or a publication, we would like to hear about it on the
[COMPAS forum](https://forum.compas-framework.org/).

## Open-source Research Platform

The source code of COMPAS Masonry is hosted on [GitHub](https://github.com/BlockResearchGroup/compas-Masonry).
Please use the [issue tracker](https://github.com/BlockResearchGroup/compas-Masonry/issues)
or the [COMPAS forum](https://forum.compas-framework.org/) to report bugs, technical problems or feature requests.

COMPAS Masonry uses the following COMPAS packages. Each link goes to the documentation of that package,
which is where its data structures, algorithms and API are documented.

* [compas](https://compas.dev/compas/latest/) — core geometry, data structures, JSON serialisation, Rhino scene
* [compas_model](https://blockresearchgroup.github.io/compas_model/) — model / element / interaction graph
* [compas_dem](https://blockresearchgroup.github.io/compas_dem/latest/) — block models, contacts, problems, solvers and results
* [compas_cra](https://blockresearchgroup.github.io/compas_cra/) — RBE and CRA equilibrium solvers
* [compas_lmgc90](https://github.com/BlockResearchGroup/compas_lmgc90) — LMGC90 contact-dynamics solver (no docs site yet: repository)
* [compas_3dec](https://github.com/BlockResearchGroup/compas_3dec) — adapter to Itasca 3DEC (no docs site yet: repository)
* [compas_session](https://blockresearchgroup.github.io/compas_session/latest/) — session, undo/redo, save/open
* [compas_rui](https://blockresearchgroup.github.io/compas_rui/latest/) — Rhino toolbars, forms and UI helpers
* [compas_cgal](https://compas.dev/compas_cgal/) — geometry operations (CGAL)
* [compas_libigl](https://compas.dev/compas_libigl/latest/) — geometry operations (libigl)

```mermaid
graph TD
    R["Rhino 8"] --> M["COMPAS Masonry"]
    M --> UI["compas_session, compas_rui<br/>session and user interface"]
    M --> D["compas_dem<br/>block models, problems, results"]
    D --> MO["compas_model"]
    D --> G["compas_cgal, compas_libigl<br/>geometry"]
    D --> S1["compas_cra<br/>RBE and CRA"]
    D --> S2["compas_lmgc90<br/>LMGC90"]
    D --> S3["compas_3dec<br/>Itasca 3DEC"]
    MO --> C["compas"]
    classDef app fill:#dbeafe,stroke:#2563eb,color:#0f172a
    classDef core fill:#f1f5f9,stroke:#64748b,color:#0f172a
    classDef solver fill:#ffedd5,stroke:#ea580c,color:#0f172a
    class R,M app
    class UI,D,MO,G,C core
    class S1,S2,S3 solver
    linkStyle default stroke:#64748b
```

## Citing COMPAS Masonry

If you use COMPAS Masonry for projects, publications or other applications, please cite it.
See [Citing COMPAS Masonry](additional-information/citing.md).

## Disclaimer

COMPAS Masonry is research software. It is developed and tested with care, but it can contain errors, and it comes without any warranty.
Its results depend on the geometry, the contacts, the material and the boundary conditions you give it, and on the assumptions of the solver you choose.
They support a structural assessment; they do not replace the judgement of a qualified engineer.
You use the software and its results at your own risk. See [Legal Terms](additional-information/legal.md).
