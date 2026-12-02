# Assignments

- [Assignment 1: Mathematical Foundations](assignment-01/assignment-01.qmd) — [Solutions](assignment-01/assignment-01-solutions.ipynb)
- [Assignment 2: Mathematical Foundations](assignment-02/assignment-02.qmd) — [Solutions](assignment-02/assignment-02-solutions.ipynb)
- [Assignment 3: Variational Formulations and Energy Principles](assignment-03/assignment-03.qmd) — [Solutions](assignment-03/assignment-03-solutions.ipynb)
- [Assignment 4: Finite Element Computation in One and Two Dimensions](assignment-04/assignment-04.qmd) — Solutions: [Problem 1](assignment-04/notebooks/problem1-solution.ipynb), [Problem 2](assignment-04/notebooks/problem2-solution.ipynb)
- [Assignment 5: Adaptive Refinement of a Mounting Bracket](assignment-05/notebooks/problem1.ipynb) — [Solution](assignment-05/notebooks/problem1-solution.ipynb)
- [Assignment 6: Identify a Silicone Material by Indentation](assignment-06/notebooks/problem1.ipynb) — [Solution](assignment-06/notebooks/problem1-solution.ipynb)
- [Assignment 7: Transient FEM](assignment-07/assignment-07.qmd)

Assignment 7 develops the variational formulation, central-difference time
discretization, finite element equations, and time-stepping algorithm for
transient linear elasticity. In its second problem, students create their own
FEniCSx notebook to simulate a cantilever beam under a time-dependent end
traction. They construct a rectangular mesh, implement the forms and central
difference method, and report end displacements and a time-step comparison.
Submit the written theory solution and an executed notebook; no starter
notebook is supplied.

Assignment 6 is a notebook-only nonlinear finite element project. Students
write the residual and tangent in UFL, compare four and eight load steps,
select a material model and parameters from narrow-punch data, and predict a
wider-punch test without refitting. Submit the executed notebook with the results.

Assignment 5 is provided only as a notebook. It contains the complete problem,
tasks, marks, supplied routines and submission instructions. Students implement
marking and refinement studies for a two-dimensional plane-stress bracket,
compare adaptive and uniform refinement, and assess deflection and corner
stress. They submit the completed notebook; there is no separate handout or report.

The Assignment 4 notebooks are in
[`assignment-04/notebooks/`](assignment-04/notebooks/). They build on the
lecture notebooks
[`notebooks/assembly/assembly_demo.ipynb`](../notebooks/assembly/assembly_demo.ipynb)
and
[`notebooks/diffusion/diffusion_2d_demo.ipynb`](../notebooks/diffusion/diffusion_2d_demo.ipynb).
Create and activate the repository's Conda environment, register its Jupyter
kernel, and launch JupyterLab by following
[`environment/README.md`](../environment/README.md). Use the kernel
**Python (Finite Elements)** for the assignment notebooks.

## Quarto problem headings

For `.qmd` assignment sheets, write each problem as a level-one heading with
the `problem` class and a `marks` attribute:

```markdown
# Sequences and limits {.problem marks="10"}
```

The assignment filter numbers these headings in document order and displays
the example above as `Problem 1 (10 marks): Sequences and limits`. Move the
entire problem section when reordering problems; the displayed numbers update
automatically in both HTML and PDF.

Assignments 1-4 and 7 have their own folders holding a `.qmd` source, rendered PDF
and any notebooks. Assignments 5 and 6 are notebook-only and do not need Quarto
rendering. Render the `.qmd` assignments from the repository root with

```bash
quarto render assignments
```

or one assignment with `quarto render assignments/assignment-01/assignment-01.qmd`.
The PDF is written next to the `.qmd` file and is committed to git. After each
render, `filters/move-outputs.py` moves the HTML, `.tex`, and `_files/` folder
into `assignment-NN/_output/`, which git ignores.
