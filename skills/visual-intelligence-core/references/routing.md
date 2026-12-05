# Routing guide — 0.3.1 experimental

| Intent | Prefer first | Alternative | Evidence |
|---|---|---|---|
| Restore image | Non-destructive image filters | Audited restoration model | Before/after, dimensions, artifacts, no fabricated detail claims |
| Add depth or parallax | Layered 2.5D | Depth estimation or geometry | Occlusion review and movement test |
| Editable 3D model | Procedural or manual geometry | Licensed asset | Source file, dimensions, normals, multi-view renders |
| Architecture visualization | Scene scale, camera, PBR lighting | Offline render or hybrid | Multiple views, scale, light/material checks |
| Interactive graphics | CSS/SVG/canvas for simple motion | WebGL/WebGPU or native engine | Real interaction, frame timing, fallback and reduced motion |
| Cinematic animation | Offline sequence if no interaction | Real-time scene if interactive | Frame sequence, duration, cadence, resource cost |
| Optimize | Measure baseline first | LOD, compression, batching, resolution scaling | Same workload before/after, visual quality and resource metrics |

Engine examples are candidates, not installed capabilities. Browser support and local execution must be probed. Technical architectural visualization is not structural engineering certification.

Use scripts/runtime.py for conservative route suggestions. Discovery is not operational verification. Any route remains a plan until the requested operation has executed in the target context. An unavailable browser GPU is not proof of universal GPU incompatibility.
