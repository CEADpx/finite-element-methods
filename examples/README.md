# Finite element examples

These notebooks use FEniCSx and the [course environment](../environment/README.md).
Open them in JupyterLab with the **Python (Finite Elements)** kernel and run the
cells in order. Each notebook includes the problem, the forms used in the
computation, and saved results.

- [Stress concentration around a circular hole](elasticity/plate_with_hole.ipynb):
  solve a plane-stress problem on one mesh and examine the axial stress beside
  the hole.
- [Steady diffusion with mixed boundary conditions](diffusion/mixed_boundary_diffusion.ipynb):
  apply different fluxes on two edges and measure the error against an exact
  solution.
- [Transient heat conduction in a plate](heat/heat_theta.ipynb):
  compute the temperature due to a localized heater and compare time-step sizes.
- [Identifying a hyperelastic model for silicone](hyperelasticity/silicone_indentation.ipynb):
  fit force data for one punch width and predict the force for a wider punch.
- [Ultrasonic inspection for a void](ultrasonic-inspection/ultrasonic_inspection.ipynb):
  compare the receiver signals from intact and voided specimens, then check
  how mesh size and time-step size affect the comparison. Open the notebook
  from its own folder so that it can find the supplied meshes.
