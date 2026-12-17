# solveD Engineering Skills: Installation and Usage Manual

> **Mixed-license collection for noncommercial learning and research.** The bundled CAE Agent Hub imports are subject to the [included noncommercial license](LICENSE-CAE-Agent-Hub); commercial use requires separate written permission unless a component has its own terms. The BaratiLab imports retain their [MIT license](LICENSE-BaratiLab). This full collection is not a single open-source release. For the separate 32-skill MIT edition, see [CAE Skills](https://github.com/D-luffy56/cae-skills).

This manual covers the **98 skill folders in the packaged collection**. A skill is a set of instructions. Installing it does not install a solver, grant a license, or establish that its scripts run on your computer. The dependencies below identify the main tools; use the skill's own README, dependency files, and version notes for exact setup. No full cross-agent installation or solver matrix was tested for this manual.

## Install all 98 skills from one repository link

You need Git and Python 3. No GitHub account is required to download this public repository.

### Paste into your coding agent

> Clone https://github.com/D-luffy56/solved-engineering-skills.git from `main`. Use its `install_skills.py` to install all 98 skills into my current project for the coding agent I’m using. Run with `--dry-run` first, then install if there are no conflicts. Don’t overwrite existing skills.

### Install from a terminal

Run these two commands from the root of the project where you want the skills:

```sh
git clone https://github.com/D-luffy56/solved-engineering-skills.git
python solved-engineering-skills/install_skills.py --agent both
```

- Use `--agent codex` for [Codex](https://developers.openai.com/codex/skills), or `--agent claude` for [Claude Code](https://code.claude.com/docs/en/skills).
- For another agent that supports [Agent Skills](https://agentskills.io/specification), use `--agent custom --skills-dir <project-relative-path>` with that agent’s documented project skill folder.
- Append `--dry-run` to preview. If your Python command is `python3` or `py -3`, use that instead of `python`.
- This copies skill folders and preserves upstream notices without overwriting existing skills. It does not install solver software or an MCP server, execute skill code, or change your agent’s settings. Follow the license notices before sharing or reusing imported material.

## Install and activate a skill

1. **Choose one skill below.** Copy its full folder, not just `SKILL.md`. Keep its supporting scripts, references and assets beside it.
2. **Follow your agent's skill-loading instructions.** For [Codex](https://developers.openai.com/codex/skills), use the supported skill folder or install the supplied Codex plugin where that feature is available. For [Claude Code](https://code.claude.com/docs/en/skills), use its project or personal skill folder. Other agents can load it if they support the [Agent Skills format](https://agentskills.io/specification); otherwise, read `SKILL.md` manually as a procedure. Do not assume the Codex plugin manifest works in another agent.
3. **Install the listed software separately.** Use official distributions. Common open-source choices include OpenFOAM, Gmsh, FreeCAD, CadQuery, CalculiX, ParaView, Elmer FEM, FEniCSx and LAMMPS. Abaqus/Tosca, Ansys products, CST, COMSOL, MATLAB and MSC Adams are commercial. Python packages, datasets, model weights and vendor modules may have separate terms. Match the solver release to the skill and input files.
4. **Configure the bridge only if the skill calls for one.** An MCP connection is separate from a desktop app and a skill. Install a compatible bridge, verify it can read a scratch project, and inspect what it can execute. Do not expose local bridges publicly or let unreviewed scripts run with broad permissions.
5. **Verify one small run.** Ask the agent to name the skill it loaded, report its tool versions and missing prerequisites, and explain what it will read or write. Run on a copy of the input. Compare one result against a trusted reference before relying on it.

**Suggested first prompt:** “Use `<skill-id>`. Inspect the inputs, list the tools you can actually access and any missing prerequisites, then tell me what you would check before running it. Do not modify inputs or launch a solver until I confirm.”

## Abaqus skills (25)

| Skill | Software or dependency | How to use |
| --- | --- | --- |
| `abaqus` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Route a finite-element request to the matching Abaqus workflow; retain units and versions. |
| `abaqus-amplitude` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give the time history and unit convention; save the amplitude definition before attaching it to a load. |
| `abaqus-bc` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give regions, constrained degrees of freedom and step; inspect the boundary-condition set. |
| `abaqus-contact-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give mating surfaces, loads and friction assumptions; review penetrations and reactions. |
| `abaqus-coupled-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give thermal and mechanical inputs, coupling direction and reference state; inspect temperature and deformation separately. |
| `abaqus-docs` | Version-matched abqpy/API reference; Abaqus only to execute code | Use the API reference matching your Abaqus release; look up signatures before running scripts. |
| `abaqus-dynamic-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give the load history and time scale; request an implicit/explicit choice and review time-step and energy checks. |
| `abaqus-export` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Specify the source model or result and target format; check scale and exported fields. |
| `abaqus-fatigue-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Provide stress histories and material fatigue data; confirm cycle-counting assumptions before estimating life. |
| `abaqus-field` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Identify regions, initial values and units; check fields at the start of the step. |
| `abaqus-geometry` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Provide dimensions or supported CAD and units; inspect resulting parts and named sets. |
| `abaqus-interaction` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Name interfaces and tie/contact/connector behavior; check assignments before solving. |
| `abaqus-job` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Supply an existing model or input deck; validate the deck, then submit and inspect status logs. |
| `abaqus-load` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give load magnitude, direction and region; compare applied loading with reactions. |
| `abaqus-material` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Supply source-backed material data and units; check consistency with the analysis procedure. |
| `abaqus-mesh` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Specify regions, element family and target size; check mesh quality and document refinement. |
| `abaqus-modal-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give a constrained model with mass properties; review frequencies and mode shapes. |
| `abaqus-odb` | Abaqus Python/ODB API compatible with the file | Provide an ODB and requested fields or history; record step, frame and output units. |
| `abaqus-optimization` | Abaqus with licensed Tosca optimization; verify edition | Define objective, response, constraints and baseline; validate the setup before launching Tosca. |
| `abaqus-output` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Choose fields, history locations and frequency; check that required variables are recorded. |
| `abaqus-shape-optimization` | Abaqus with licensed Tosca optimization; verify edition | Define design surfaces and fixed regions; compare baseline and changed geometry within constraints. |
| `abaqus-static-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give geometry, material, loads and constraints; review reactions and displacement before stress. |
| `abaqus-step` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Select procedure, load sequence and increments; check which conditions carry into each step. |
| `abaqus-thermal-analysis` | Abaqus/CAE or the corresponding Abaqus solver (commercial) | Give conductivity, loads, thermal boundaries and transient data if needed; verify the heat balance. |
| `abaqus-topology-optimization` | Abaqus with licensed Tosca optimization; verify edition | Define the design domain, fixed regions and allowable targets; rerun the selected result for verification. |

## Other engineering skills (73)

| Skill | Software or dependency | How to use |
| --- | --- | --- |
| `adams-evidence-mbd` | MSC Adams / Adams View (commercial) + compatible Adams MCP | Provide bodies, joints and motion. Request a bounded batch run and numeric reaction histories. |
| `aedt-evidence-electromagnetics` | Ansys Electronics Desktop (commercial) + compatible PyAEDT | Select the AEDT solver and supply geometry, materials and excitations; confirm licensing and save the project and reports. |
| `agentscad-fdm-dfam` | A Python environment and the CAD kernel/toolchain specified by the skill | Provide a STEP file and manufacturing assumptions; inspect face references and reported overhangs before geometry edits. |
| `am-alloy-screening` | Python; Thermo-Calc/TC-Python only for that licensed CALPHAD path | Supply composition and process bounds; record property sources and treat rankings as screening. |
| `am-literature-rag` | Python, a PDF reader/indexing dependencies specified by the skill; optional embedding backend | Index only rights-cleared papers, then request answers with page-level evidence. |
| `ansys-mechanical-evidence-structural` | Ansys Mechanical/Workbench (commercial); matching scripting or PyMechanical backend | Select journal, scripting or gRPC mode; supply an input model and require solver logs and numeric evidence. |
| `ansys-structural-workbench` | Ansys Workbench Mechanical (commercial) + configured Workbench MCP | Open the intended model; check materials, mesh and loads before solving or editing. |
| `cad-to-mesh` | Gmsh / Python API; FreeCAD optional for CAD inspection | Provide STEP, IGES or BREP with declared units; inspect dimensions, named selections and mesh-quality report. |
| `cadsmith-text-to-cad` | Python + CadQuery/OpenCascade; optional vision backend for image review | Supply dimensions; review the plan, sandbox execution, and check geometry metrics before export. |
| `calculix-fem` | CalculiX ccx (open source) + CalculiX MCP for the agent route | Provide an INP deck; inspect inputs, run a permitted case, and extract DAT results. |
| `calculix-modal-analysis` | CalculiX ccx + CalculiX MCP | Provide a supported frequency deck; compare reported modes and frequency table. |
| `calculix-sizing-optimization` | CalculiX ccx + CalculiX MCP with optimization support | Provide design variables, bounds and constraints; check the baseline and verify the selected result. |
| `cfd-simulation-setup` | OpenFOAM + skill-specific case runner and mesher | State geometry, regime and required outputs; confirm acceptance checks before running the case. |
| `composite-curing` | Abaqus/CAE and Abaqus/Standard (commercial); socket bridge and compiler when UMAT is used | Gather the material, thermal cycle and tooling data; follow the curing subskills in sequence. |
| `composite-curing-simulation` | Abaqus/CAE and Abaqus/Standard (commercial); UMAT compiler/bridge if required | Review cycle, contact and material assumptions; run and inspect staged results and springback. |
| `composite-layup` | Abaqus/CAE or its Python interface | Specify ply order, thickness, angle, reference orientation and regions; review the layup. |
| `composite-mesh` | Abaqus/CAE or Abaqus Python | Give thickness and regional element targets; check layer count and element orientation. |
| `comsol-motor-nvh-evidence` | COMSOL Multiphysics (commercial), required modules, Java API/batch tools | Provide motor model and excitation; record module availability and the force/vibration outputs actually generated. |
| `cst-simulation-workflow` | CST Studio Suite (commercial) + compatible CST MCP | Provide or open a project; confirm materials, units and solver selection before accepting a reported run. |
| `csv-export` | Abaqus ODB access and Python; CSV viewer optional | Select the ODB, frame and node quantities; check CSV units, headings and row count. |
| `curing-bc` | Abaqus/CAE or Abaqus Python | Identify tooling, mould and composite sets; confirm restraints per step. |
| `curing-contact` | Abaqus/CAE or Abaqus Python | Identify interfaces and measured friction inputs; record assumptions and inspect assigned contacts. |
| `curing-job` | Abaqus/Standard + socket bridge; compatible compiler for UMAT | Check the UMAT and input files, submit the deck, and review job status and logs. |
| `curing-load` | Abaqus/CAE or Abaqus Python | Provide surface, pressure units, sign and schedule; review region and load assignment. |
| `curing-material` | Abaqus/Standard; compatible compiler if using UMAT | Provide source-backed constants and user-material code; verify units and expected argument order. |
| `curing-parameters` | No solver for reference review; Abaqus for application | Read the parameter references; replace example values with material- and process-specific inputs. |
| `curing-steps` | Abaqus/CAE or Abaqus Python | Provide the process timeline; review step types, limits and state changes before execution. |
| `curing-temperature` | Abaqus/CAE or Abaqus Python | Provide initial temperature and measured time history; check region and interpolation. |
| `cylinder-o-grid` | No solver for planning; selected mesher for execution | Specify geometry and quality objectives; audit the proposed blocking in a supported mesher. |
| `design-review-package` | No solver; optional spreadsheet or document editor | Gather requirements, BOM and evidence; ask the agent to assemble traceability and flag missing sign-offs. |
| `dfm-review` | No solver for document review; CAD viewer for STEP inspection | Supply process, tolerances and geometry; review findings against actual shop constraints. |
| `drawing-gdt-review` | PDF/image/DXF viewer as needed; use the governing standard separately | Supply drawings and chosen standard; request an annotated list of issues, not manufacturing certification. |
| `engineering-calc-report` | No solver required; Python optional to repeat numeric checks | Supply calculations, inputs and sources; ask for unit-checked results and assumptions. |
| `equation-discovery` | Python + scientific fitting dependencies specified by the skill | Supply clean traces and units; fit simple baselines and reserve unseen data to check proposed equations. |
| `fea-structural` | A compatible structural solver selected for the job; confirm adapter | Specify inputs and analysis type; require baseline verification before interpreting fields. |
| `fenics-fem` | FEniCSx/DOLFINx, MPI and PETSc; Gmsh/PyVista when needed | Confirm the Python environment, identify boundary tags and weak form, then check convergence. |
| `fep-agent-hub` | FreeCAD, Elmer FEM and ParaView; install the MCP servers you use | Check available servers, run one stage at a time, and verify each exported artifact. |
| `image2gcode` | Python with image-processing dependencies; printer tooling only for separate human review | Provide a rights-cleared image; inspect the silhouette and preview before considering a machine run. |
| `lammps-evidence-md` | LAMMPS + required packages/potential files; OVITO optional | Provide units, potential provenance and input deck; inspect thermo and trajectory evidence. |
| `lattice-inverse-design` | Python numerical/geometry environment; follow the skill for optional homogenization solver | Specify material and target stiffness; validate connectivity and effective properties before export. |
| `linkage-synthesis` | Python numerical stack and the skill’s linkage assets | Provide target path and geometric constraints; check motion continuity and linkage feasibility. |
| `llm-3d-print-monitor` | Klipper, Moonraker and cameras; configured access if used | Review images and propose interventions; get human approval before sending commands or resuming a printer. |
| `llm-mechanical-designer` | Python with the skill’s numerical and FEM dependencies | Give loads, supports and design bounds; cross-check stiffness and reactions before accepting a proposal. |
| `lpbf-defect-prediction` | Python with the model dependencies and verified material/process data | Supply documented process inputs; review validity range and uncertainty before using predictions. |
| `lpbf-superres` | Python image/ML environment; model weights and paired images where required | Supply calibrated images and split training/test data by build; compare against an interpolation baseline. |
| `machine-element-sizing` | No solver required; spreadsheet/Python optional | Supply design loads and standards; request calculations with units, assumptions and safety margins. |
| `material-selection` | No solver required; verified material-property data; plotting optional | State function, constraints and objective; review the shortlist against sourced properties. |
| `matlab` | MATLAB and relevant toolboxes (commercial); MathWorks MATLAB Agentic Toolkit for the integration | Check release and toolbox availability; request a reproducible script and test on a small input. |
| `mechanical-teardown` | No solver; photographs and spreadsheet optional | Provide component observations; separate evidence from inferred materials or manufacturing steps. |
| `mechanics-visuals` | Python plotting environment if rendering locally | Provide diagram type, units and values; check labels, sign conventions and scale before export. |
| `meltpool-geometry` | Python and sourced material properties; installed model dependencies if required | Supply process inputs and property sources; compare predictions only within the documented calibration range. |
| `mold-geometry` | Abaqus/CAE or Abaqus Python; CAD export optional | Provide tooling dimensions and contact surfaces; inspect scale, surfaces and named sets. |
| `odb-extraction` | Abaqus Python/ODB API matching the database release | Choose result variables, sets and frames; verify extraction count and units. |
| `openfoam-simulation` | OpenFOAM; matching mesher and optional ParaView | State civilian case assumptions, solver distribution/version and target quantities; check mesh, balance and convergence. |
| `ovito-evidence-postprocessing` | OVITO or its Python module; feature availability depends on edition | Load the trajectory, confirm atom/field mapping, and save the modifier pipeline and exported results. |
| `parametric-part-cad` | Python + CadQuery/OpenCascade; viewer optional | Give dimensions and desired parameters; inspect the generated model and exchange file dimensions. |
| `paraview` | ParaView; pvpython for scripted processing | Load a case, select the correct time and fields, apply known filters, and save state plus numeric exports. |
| `peridigm-evidence-fracture` | Peridigm build and required inputs; MPI or MCP as configured | Provide model, material and verification target; inspect run evidence and check the benchmark before interpretation. |
| `physicsnemo-additive-manufacturing` | NVIDIA PhysicsNeMo, PyTorch and example dependencies; supported CUDA environment when needed | Select the documented sintering example; verify data format, baseline and validation split before training. |
| `physicsnemo-aerodynamics` | NVIDIA PhysicsNeMo, PyTorch, matching example/data and compatible GPU stack as needed | Use a documented civilian benchmark; compare held-out force and field errors against a baseline. |
| `physicsnemo-structural-mechanics` | NVIDIA PhysicsNeMo, PyTorch and matching example dependencies; GPU as required | Provide mesh, load and deformation data; split by configuration and compare against reference fields. |
| `query2cad-freecad` | FreeCAD with working Python macro support; optional preview capture | Provide dimensions and desired editable outputs; inspect the macro, resulting solid and exported dimensions. |
| `quick-fea` | Python, Gmsh and scikit-fem; visualization optional | Provide STEP, material, loads and reference calculation; verify deflection/reaction balance and mesh sensitivity. |
| `run-fluent-autoclave` | Ansys Fluent (commercial) + compatible Fluent MCP or PyFluent | Supply model and thermal/flow inputs; verify version, reports, temperature trends and convergence. |
| `sketch-to-cad` | A CAD backend supported by the skill, such as CadQuery; viewer optional | Provide a legible sketch and scale; label inferred dimensions, then inspect the editable model. |
| `sls-process-optimization` | Python or spreadsheet tools; measured build/test data and material datasheet | Record build and coupon results; compare against baselines and stay within documented process bounds. |
| `socket-bridge` | Abaqus/CAE and the matching local bridge + Python | Use only a trusted local endpoint; confirm connectivity with a read-only query before authorized edits. |
| `springback-analysis` | Abaqus/Standard or compatible workflow specified by the skill | Provide residual state and demoulding sequence; compare pre/post geometry and capture assumptions. |
| `stress-field-surrogate` | Python ML stack such as PyTorch; verified training/checkpoint data | Supply geometry, load and support encoding; compare held-out predictions against known solver outputs. |
| `thermal-fluids-calc` | No solver for manual calculations; Python/CoolProp for property lookup if used | Supply fluids, temperatures, flow rates and geometries; show assumptions and verify units and correlations. |
| `thermal-porosity` | Python, matching ML/image dependencies and registered thermal/CT data | Confirm calibration and data pairing; quantify held-out error rather than treating estimates as inspection. |
| `tolerance-stackup` | No solver for worst-case calculation; Python or spreadsheet for sampling | Provide dimension chain, tolerance distributions and acceptance gap; distinguish worst-case, RSS and Monte Carlo. |
| `worked-problem-generator` | No solver required; optional plotting or numeric verification tools | Set topic, difficulty and constraints; ask for a checkable derivation, final units and independent answer check. |

## Redistribution

This manual is not a license grant for the skill implementations. The local collection includes separately licensed BaratiLab and CAE Agent Hub imports. Keep their notices and verify rights against the exact source version before redistributing any files. The packaged collection does not include RocketSmith.
