---
name: matlab
description: Use MATLAB and the MathWorks MATLAB Agentic Toolkit to write, review, debug, and test MATLAB code, solve engineering problems, and find workflows for installed toolboxes.
---

# MATLAB

Use [the workflow catalog](references/catalog.md) to select the closest MathWorks guide. Start with the task, such as reviewing a function, running tests, solving a PDE, or converting aerospace coordinates. Follow that guide and its linked examples. Eight guides are bundled for offline use. For another workflow, open its pinned GitHub link and resolve supporting files against that same revision. The [upstream manifest](references/upstream/manifest.yaml) identifies the skill groups and server dependencies.

## Run and verify

- With a connected MATLAB MCP server, use `detect_matlab_toolboxes` for release and products. Use `check_matlab_code`, `run_matlab_file`, or `run_matlab_test_file` for the corresponding task. Check the connected tool list before calling a tool mentioned by a guide.
- With the MATLAB executable, run `matlab -wait -batch` on Windows from the working directory for the task. For example, the following checks the release, lists products, and verifies a linear solve using base MATLAB.

```powershell
matlab -wait -batch "disp(version('-release')); ver; A=[4 1;1 3]; b=[1;2]; x=A\b; assert(norm(A*x-b,inf)<1e-12); disp('Linear solve passed')"
```

- For an existing MATLAB test file, use `results = runtests('path/to/testFile.m'); assertSuccess(results)` in the batch expression. Check the exit status and MATLAB's output. For a toolbox-specific result, verify the required product is available in the running session.
- For a source-only check on this Windows installation, run `& 'C:\Program Files\MATLAB\R2026a\bin\win64\mlint.exe' -id '.\file.m'`. Read its diagnostics even when the exit code is zero. A clean analyzer result establishes only that the analyzer reported no findings.
- If MATLAB reports an unwritable preferences directory, set `MATLAB_PREFDIR` for that process to a writable work folder and retry. If startup or licensing fails, give the returned error and distinguish source review from executed checks.

The upstream catalog and bundled guides come from [MathWorks](https://github.com/matlab/matlab-agentic-toolkit). The [upstream license](references/upstream/LICENSE.md) accompanies the bundled files.
