# Discrete Element Analysis

Masonry is an assembly of units that are stiff and strong compared with the joints between them. A discrete element model keeps that picture: every stone or brick is a **block** with its own geometry and weight, and blocks touch at **contacts**. In COMPAS Masonry the blocks are rigid. A contact can push but not pull, and it can resist sliding up to a friction limit, so a joint can open, close or slide. The structure is stable under its loads when a set of contact forces exists that keeps every block in equilibrium and respects those limits.

An arch or a vault is usually statically indeterminate: many such sets exist. That is why two solvers can both be right and still give a different thrust for the same structure, as in the [Arch](../examples/basic/arch.md) example, where the vertical reactions agree and the thrust varies between 9.9 and 11.3 kN. It is also why small movements of the supports matter: they decide which of the possible states the structure is in.

## Solvers

COMPAS Masonry gives access to four solvers. They differ in what they compute and in what a problem may contain.
How each is configured in Rhino is described in [2c. Solver](../manual/2-problem/solver.md).

| Solver | Package | Computes | Problem may contain |
| --- | --- | --- | --- |
| RBE (rigid block equilibrium) | [compas_cra](https://blockresearchgroup.github.io/compas_cra/reference/compas_cra.equilibrium/) | contact forces, no displacements | self-weight and loads |
| CRA (coupled rigid-block analysis) | [compas_cra](https://blockresearchgroup.github.io/compas_cra/reference/compas_cra.equilibrium/) | contact forces and virtual displacements (the shape of a mechanism) | self-weight and loads |
| LMGC90 (non-smooth contact dynamics) | [compas_lmgc90](https://github.com/BlockResearchGroup/compas_lmgc90) + [LMGC90](https://lmgc90.pages-git-xen.lmgc.univ-montp2.fr/lmgc90_dev/) | displacements and contact forces | loads and prescribed displacements |
| 3DEC (distinct element method) | [compas_3dec](https://github.com/BlockResearchGroup/compas_3dec) + [Itasca 3DEC](https://www.itascacg.com/software/3dec) | displacements and contact forces | loads and prescribed displacements, solved as stages |

### When to use which

* **RBE** — a quick check that a state of equilibrium exists for the self-weight and the loads. No displacements.
* **CRA** — as RBE, with the additional condition that the contact forces are compatible with the way blocks can move. It rejects states of equilibrium that rely on contact forces the geometry cannot develop. Its displacements are virtual: they show the shape of a mechanism, not a deformation. Best for models with a moderate number of blocks; large vaults can take very long.
* **LMGC90** — when you need displacements, a support settlement, or a larger model. It is a dynamic calculation over a short time: check in the results that the reactions balance the weight and the loads, which shows that the structure has come to rest.
* **3DEC** — when you have a licence and need the staged loading, the joint stiffnesses, the cohesion or the tensile strength of the joints.

## References

1. Kao, G. T. C., Iannuzzo, A., Thomaszewski, B., Coros, S., Van Mele, T., & Block, P. (2022). Coupled Rigid-Block Analysis: Stability-Aware Design of Complex Discrete-Element Assemblies. *Computer-Aided Design*, 103216. [link](https://www.sciencedirect.com/science/article/pii/S0010448522000161)
2. Kao, G. T. C., Iannuzzo, A., Coros, S., Van Mele, T., & Block, P. (2021). Understanding the rigid-block equilibrium method by way of mathematical programming. *Proceedings of the Institution of Civil Engineers - Engineering and Computational Mechanics*, 174(4), 178-192. [link](https://www.icevirtuallibrary.com/doi/abs/10.1680/jencm.20.00036)

{% hint style="info" %}
**Under the hood** — the data model and the solver interfaces are documented in compas_dem: [models](https://blockresearchgroup.github.io/compas_dem/latest/api/compas_dem.models.html), [problem](https://blockresearchgroup.github.io/compas_dem/latest/api/compas_dem.problem.html), [analysis](https://blockresearchgroup.github.io/compas_dem/latest/api/compas_dem.analysis.html), and the [compas_dem tutorial](https://blockresearchgroup.github.io/compas_dem/latest/tutorial.html).
{% endhint %}
