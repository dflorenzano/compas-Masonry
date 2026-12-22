# COMPAS Integration

A COMPAS Masonry session file contains the block model and its problems as COMPAS data. It can be opened in a Python script, in the Rhino Script Editor or outside Rhino, and analysed further with compas_dem.

## Open a session file in Python

`CM_Session_save` writes a JSON file that COMPAS can read. It is a dictionary with these keys:

| Key | Content |
| --- | --- |
| `analysis` | the block model (`analysis.model`) and its problems (`analysis.problems`) |
| `active_problem` | the name of the active problem |
| `results` | the result sets you chose to export, by problem name and result key; only in files saved with results |
| `shown_results` | which result sets were drawn when the file was saved, if any |
| `settings` | the settings of the session |

Download the [Arch](../examples/basic/arch.md) example as it is before the solve, save the script below next to it, and run it:

{% file src="../.gitbook/assets/examples_arch_7.json" %}

```python
#! python3
# venv: brg-csd
# r: compas_masonry

import pathlib

import compas

HERE = pathlib.Path(__file__).parent

# a session file is a dictionary; "analysis" holds the block model and its problems
session = compas.json_load(HERE / "examples_arch_7.json")
analysis = session["analysis"]
model = analysis.model
problem = analysis.problems[0]

print("blocks:", model.graph.number_of_nodes(), "contacts:", model.graph.number_of_edges())
print("problem:", problem.name)
print("supports:", [block.graphnode for block in model.elements() if block.is_support])

# solve with the contact law and the solver stored in the problem
results = problem.solve()

# the largest contact force and where it acts
edge = max(results.edges(), key=results.force_magnitude)
print(f"largest contact force: {results.force_magnitude(edge) / 1000:.2f} kN between blocks {edge[0]} and {edge[1]}")
print("it crosses the joint at", results.thrust_point(edge))

compas.json_dump(results, HERE / "arch_results.json")
```

It prints:

```
blocks: 15 contacts: 14
problem: Problem_1
supports: [0, 14]
largest contact force: 26.25 kN between blocks 0 and 1
it crosses the joint at Point(x=3.208, y=0.248, z=0.682)
```

LMGC90 prints a few progress lines of its own in between.

## Where to run it

* **In Rhino 8**: open the script in the Script Editor. The first three lines select Python 3 and the environment of the plugin, `brg-csd`, so the packages the plugin installed are used.
* **Outside Rhino**: in a Python environment with the solvers installed; the three lines are then plain comments. The [README](https://github.com/BlockResearchGroup/compas-Masonry#development-install) describes how to create it.

## Go further

The scripts of the example pages build their models in Python and check the results; they are a good start for a parameter study:

* [`arch.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/arch.py): from a template to a checked result with three solvers.
* [`arch_loads.py`](https://github.com/BlockResearchGroup/compas-Masonry/blob/main/examples/arch_loads.py): a point load, a support displacement, and both.

## Read more

* [compas_dem tutorial](https://blockresearchgroup.github.io/compas_dem/latest/tutorial.html) (three blocks: model → problem → analysis)
* [compas_dem examples](https://blockresearchgroup.github.io/compas_dem/latest/examples.html)
* [BlockModel](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.models.BlockModel.html), [Problem](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Problem.html), [Results](https://blockresearchgroup.github.io/compas_dem/latest/api/generated/compas_dem.problem.Results.html)
