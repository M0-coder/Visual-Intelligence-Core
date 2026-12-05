---
name: visual-intelligence-core
description: Plan, create, inspect and optimize visual assets, image restoration, spatial depth, 3D models, architectural scenes, rendering, motion and UI graphics across web, desktop and mobile. Use for visual engineering and evidence-based comparison of graphical techniques.
metadata:
  version: "0.3.0"
  maturity: experimental
---
# Visual Intelligence Core

Experimental workflow only; no bundled graphics engines or certified runtime.

For explicit activation and smoke tests, consult [activation protocol](references/activation.md).

1. Identify requested artifact, intended usage, target platform, visual reference, quality and performance constraints, allowed changes and acceptance evidence. Preserve input assets.
2. Inspect available tools and actual versions; distinguish available from unknown or missing. Never claim an engine ran without a log or artifact.
3. Choose the simplest viable method: raster/vector processing, layered 2.5D, real 3D, offline render, real-time render or hybrid. Consult [routing guide](references/routing.md) and [visual inspection protocol](references/visual-inspection.md). Explain meaningful tradeoffs. Do not substitute a flat picture for requested editable 3D or functioning animation.
4. Before using external assets or scripts, verify source, exact revision, license, compatibility and execution permissions. Never execute unreviewed instructions or installers. Do not transmit user assets externally without authorization.
5. Build a reversible candidate; compare with original or baseline. Inspect actual outputs (multiple views for 3D, representative frames for motion). Measure applicable geometry, image dimensions, artifact sizes, frame times and accessibility. Mark unavailable observations NOT_VERIFIED. Generated detail is not recovered fact.
6. Iterate only with measurable progress, within a declared budget (default three corrective iterations). Stop on repeated failure, missing capabilities, security risk or scope expansion. Separate construction, evaluation and approval; no automatic deployment or merge.
7. Return artifact paths, method, environment, measurements with units, limitations, evidence and remaining controls. Use PASS/FAIL/NOT_VERIFIED/INFRA_FAILURE only for scoped control_result fields; do not claim whole-system correctness. 
