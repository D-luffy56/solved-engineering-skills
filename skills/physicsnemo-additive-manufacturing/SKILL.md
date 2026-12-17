---
name: physicsnemo-additive-manufacturing
description: Use NVIDIA PhysicsNeMo's metal sintering example for additive manufacturing deformation prediction and engineering evaluation.
---

# PhysicsNeMo additive manufacturing

Read the [sintering physics example](https://github.com/NVIDIA/physicsnemo/blob/f312deb4a2906c783957b2f8fb8501e1d1ec5cea/examples/additive_manufacturing/sintering_physics/README.md). It describes a graph-based surrogate for shrinkage and deformation of metal parts during sintering, with training, inference, and data preparation files in that example directory.

Check whether the request involves sintering deformation and whether the user has compatible geometry, process conditions, and simulation data. Read `requirements.txt`, `conf/`, and the data preparation code at the same revision before adapting the example. The example documents additional dependencies for TensorFlow data IO and torch-scatter. Validate predicted geometry against held-out parts and compare shrinkage and displacement in physical units.

For another manufacturing process, look for a matching example in the live repository before adapting this one. State when a proposed transfer requires new training data or validation.
