# Optimization notebooks

[Estimating two loads from end displacements](elasticity_load_calibration.ipynb)
uses a plane-stress cantilever to solve the state and adjoint equations,
check the adjoint gradient, and estimate the traction. The notebook
implements gradient descent with step halving directly. The observations are synthetic.
The [optional reading slides](../../lectures/slides/pde-constrained-optimization/chapter13_pde_optimization_reading.pdf)
develop the equations used in the notebook.

Use the **Python (Finite Elements)** kernel and run the cells in order.
See the [environment setup](../../environment/README.md) if needed.
