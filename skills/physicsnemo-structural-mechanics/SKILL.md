---
name: physicsnemo-structural-mechanics
description: Use NVIDIA PhysicsNeMo structural mechanics examples to develop and evaluate mesh-based deformation and crash simulation surrogate models.
---

# PhysicsNeMo structural mechanics

For irregular mesh deformation, read the [deforming plate MeshGraphNet example](https://github.com/NVIDIA/physicsnemo/blob/f312deb4a2906c783957b2f8fb8501e1d1ec5cea/examples/structural_mechanics/deforming_plate/README.md). It covers dataset preparation, training, and inference on changing meshes. For automotive crash data, read the [crash dynamics recipe](https://github.com/NVIDIA/physicsnemo/blob/f312deb4a2906c783957b2f8fb8501e1d1ec5cea/examples/structural_mechanics/crash/README.md). It describes VTP and Zarr inputs, model families, rollout options, and evaluation.

Identify the user's mesh topology, time history, loads, boundary conditions, material inputs, and prediction targets. Choose a recipe whose input and rollout assumptions fit those data. Follow that example's `requirements.txt`, data preparation steps, and configuration from the same source revision. Evaluate displacement and stress-related quantities with a held-out simulation set and check physical constraints relevant to the task.

Search the live repository before naming current modules or commands. Cite the specific example and revision used when reporting a result.
