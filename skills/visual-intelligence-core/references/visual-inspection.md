# Visual inspection protocol — 0.3.1 experimental

Original project-specific workflow, not a bundled external engine. Reference-only research: see the pinned source register in the development repository. No external scripts are copied or installed.

## Editable 3D and architectural scenes
- Specify units, scale, bounds, object inventory, tolerances, camera and intended deliverable before modeling.
- Maintain one editable source; use targeted, reversible patches. Separate layout, topology, materials, lighting and final render stages.
- Review fixed front/back/left/right orthographic views and four perspective views where appropriate. Check bounds, unexpected intersections, disconnected parts, normals and nonmanifold edges where the topology requires closure. Do not conflate visual plausibility with engineering validation.
- Record geometric checks separately from visual critique. No claim about structural safety.
## Image restoration and depth
- Preserve source bytes and record dimensions/color profile. Compare against a simple baseline and use controlled degraded fixtures with known originals.
- Distinguish estimated detail and relative depth from observed facts; inspect halos, seams, occlusion and temporal consistency. Never infer metric distance without calibration.
## Motion and rendering
- Define intended camera motion, easing, interaction, duration, target platform and fallback. Keep deterministic seeds and fixed test paths when supported.
- Probe runtime support and use static or reduced-motion fallback when appropriate. Do not assume WebGPU availability. Record frame timing distribution, load time, memory if observable and artifact size; compare equal workloads.
## Admission
- Pin external revision and license evidence. Check all transitive code, models, assets, network and execution permissions before enabling any adapter. Noncommercial weights are excluded from commercial candidates. Copyleft components remain on hold until obligations and architecture are reviewed.
- Record control_result per claim. Missing runtime, missing measured output or unknown provenance stays NOT_VERIFIED. A successful render is not proof of performance or cross-platform support.

For implementation tests, deliver the actual editable artifact, source, test cases, raw logs and SHA-256 manifest. Report unique control IDs and do not count a compound check twice. Measure performance in a defined environment and workload; a frame interval percentile is not average FPS. Report infrastructure errors separately.
