---
name: cad-to-mesh
description: "Turn STEP, IGES, or BREP CAD into a checked mesh candidate using Gmsh, and plan the remaining solid FEA or external/internal CFD meshing steps. Use when asked to mesh FreeCAD/STEP geometry, make a CalculiX solid mesh, prepare a surface for OpenFOAM snappyHexMesh, or assess mesh quality and boundary labels."
---

# CAD to mesh

Treat a **solid part mesh** and a **fluid-region mesh** as different artifacts. First ask whether the target is structural FEA, internal CFD, or external CFD. Never treat tetrahedra inside a wing as air around the wing.

## Establish the mesh contract

1. Identify the CAD file, actual units, bounding dimensions, smallest feature to retain, and expected connected solids. Use the `inspect_cad` tool for file provenance; it does **not** establish topology or watertightness.
2. For FEA: identify material regions and named load/contact/support faces, desired element order, target element size, and solver format. For CFD: identify the fluid region, inlet/outlet/far-field/wall patches, characteristic length, near-wall resolution, growth ratio, and whether the case is 2D or 3D.
3. Report the toolchain and mesh type before running anything. Check the native Gmsh/OpenFOAM executables with `check_environment`.

## Use the local tools

- `mesh_cad(source, case_name, target, mesh_size, units)` reads CAD under the configured CAD root, writes results beneath the case workspace, retains the Gmsh log and source hash, and reports element counts when available.
- Choose `target=solid-volume` only for a closed CAD solid that should be filled with 3D elements. The output `.msh` is a mesh candidate, **not** a ready CalculiX `.inp` with material, sections, loads, and boundary sets.
- Choose `target=surface-triangulation` to export an STL candidate from CAD surfaces. An STL alone is **not** an OpenFOAM volume mesh or a validated closed fluid boundary.
- Read the tool result and full log. Check the output file actually exists, size and Gmsh element counts, missing entities, non-manifold or open boundaries, and whether labels survived. When meshing fails, report the log instead of claiming success.

## Finish an FEA mesh

Review Gmsh volume elements, physical volume and face groups, element quality, scale, and local refinement at fillets and loaded faces. Convert to the target solver format with verified physical groups; inspect the resulting `.inp` node/element/section/set cards before running CalculiX. Run a mesh refinement comparison on an engineering output, not just a node count.

## Finish a CFD mesh

For OpenFOAM external flow, put the triangulated body in a fluid-domain case with named solid-wall and far-field boundaries. Choose domain extents from the geometry and flow direction; build and verify a background mesh. Configure `system/snappyHexMeshDict` for the actual surface name, location inside the *fluid*, refinement and feature resolution, and wall layers appropriate to the turbulence model. Then run `blockMesh`, `snappyHexMesh`, and `checkMesh` in order, inspecting each log and resulting patch list. Use `run_openfoam` only after the matching case dictionaries and surfaces exist. For internal flow, the fluid volume and inlet/outlet topology must be defined separately; do not reuse an external far-field setup.

Assess non-orthogonality, skewness, volume validity, patch coverage, retained leading/trailing edges, layer coverage, wall resolution/y+, and sensitivity to at least three mesh levels before claiming the mesh is simulation-ready. A 2D profile needs an explicit thin extrusion and front/back patch treatment; a 3D CAD solid does not become a 2D mesh by changing a command flag.

## Example request

"Read cad-to-mesh. Inspect `/home/dharaneesh/cad/wing.step` (CAD units: mm). Prepare a surface triangulation candidate at a 2 mm nominal maximum size for an external OpenFOAM case. Report the source hash, output path, and mesh limits. Stop before configuring the flow domain until I give the wind direction, chord, and required boundaries."

The upstream references for Gmsh CAD import and batch meshing are https://gmsh.info/doc/texinfo/ ; the OpenFOAM Foundation user guide is https://doc.cfd.direct/openfoam/user-guide-v14/ .
