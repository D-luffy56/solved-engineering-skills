---
name: physicsnemo-aerodynamics
description: Use NVIDIA PhysicsNeMo examples for external aerodynamics surrogate modeling, including surface and volume flow fields, AirfRANS, and transformer models.
---

# PhysicsNeMo aerodynamics

Start with the [unified external aerodynamics recipe](https://github.com/NVIDIA/physicsnemo/blob/f312deb4a2906c783957b2f8fb8501e1d1ec5cea/examples/cfd/external_aerodynamics/unified_external_aero_recipe/README.md). It describes training and inference across supported models and datasets, including AirfRANS, DrivAerML, and ShiftSUV. For focused transformer workflows, read the [Transolver and GeoTransolver example](https://github.com/NVIDIA/physicsnemo/blob/f312deb4a2906c783957b2f8fb8501e1d1ec5cea/examples/cfd/external_aerodynamics/transformer_models/README.md).

Match the user's mesh and target to the available surface or volume recipe. Inspect its dataset configuration, required fields, normalization, and output definitions before adapting it. For airfoil work, follow the unified recipe's AirfRANS conversion and metadata instructions, then check whether the user's airfoil data can meet that input contract. Read the example's `requirements.txt` and configurations at the same revision before attempting installation or training.

Search the live PhysicsNeMo repository when identifying current class names and example paths. Report the source revision used and verify model metrics against held-out flow cases and aerodynamic quantities relevant to the user's problem.
