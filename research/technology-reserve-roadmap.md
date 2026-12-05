# Technology reserve v1 — long-term research

Date: 2026-12-04. Scope: 57 newly catalogued repositories + 7 previously pinned candidates in source-register.json = 64 distinct repository candidates. Metadata observed for 53 new repositories, incomplete for 2, web discovery only for 2. This is neither a complete inventory of GitHub nor an admission list. No external code, weights or assets installed or copied. Research priority P0/P1/P2 is not ASI defect severity.

## First source-level observations (not full audits)

- alton47/threejs-skills, commit 7b8e25638cff83a6be4926d8f05001022cc80ac3; README blob 4d4bca12a380c5fa3f83a72a41ee4e85e218d28b; LICENSE blob 6fe455116fe2c52638fb02410dde323076623feb declares MIT. The README enumerates 14 subject modules, including profiling, asset loaders, physics, XR and audio. Study its domain partition; do not inherit its default renderer recommendation or assume official affiliation. Actual modules, dependency licenses and execution remain NOT_VERIFIED.
- podo/design-agent-skills, commit 509f37f0cce3d8e20ae3addb8a4873f1726dadf1; skills/motion-catalogue/SKILL.md blob caed3323affd3f94fbe5f4a32c4e2968b85cdf0d; LICENSE blob 7b60d46339e6070ee46df905ecb8284228718132 declares MIT. Study catalog-based discovery and motion-performance checks; linked skills/services have separate provenance, licensing and costs. No recursive installation.
- matinsizen/ai-3d-animator-skill, commit 48ab533d73dd52b87483abdfb843f6d270313970; README blob c7cb444445f5db664d968cb8e486c6c719ca15f6; LICENSE blob 6f3c598e70e985cc5a741548367047da777b23bc declares MIT. Study the declared dual Three.js/Blender pipelines, art direction, time-seekable animation and camera language. Example outputs are upstream claims; independent execution and asset rights NOT_VERIFIED.

## Architecture target

A capability registry and intent-to-deliverable router select isolated, versioned adapters. Every adapter declares input/output contract, platform, runtime prerequisites, license and dependency provenance, cost estimate, quality limits, fallback and evidence requirements. Preserve originals. Never degrade an editable 3D request into a flat image without explicit scope change. Prefer the least expensive method that meets the requested deliverable. Native tool absence is not a universal incompatibility.

## Research sequence and acceptance fixtures

| Stage | Research focus | Required fixture before admission |
|---|---|---|
| 0.3.1 | Activation/source identity, version consistency, raw evidence, runtime capability probe | Correct package verification; missing capability and origin cases; reconcile logs |
| 0.4.x | Raster processing, restoration, color | Known degraded images; compare baseline, PSNR/SSIM where appropriate, visual artifacts, memory; preserve originals |
| 0.5.x | Depth, masks, parallax | Synthetic ground truth, occlusion edges, temporal stability; explicit non-metric depth |
| 0.6.x | Editable mesh, materials, offline lighting | Unit-scale model, topology, bounds, multiview rendering, glTF validation |
| 0.7.x | Motion, camera, interactive UI | Deterministic seek, frame timing, pause/resume, reduced-motion and touch fallback |
| 0.8.x | Performance and platform adapters | Same workload before/after; download bytes vs decoded memory; CPU/GPU and thermal tests on actual targets |
| 0.9.x | Integration, QA and supply chain | Reproducible builds, security, coverage, mutation tests, independent audit; no release on missing required evidence |
| Future | Native rendering, BIM/CAD, reconstruction/splats, generative 3D/video | Separate risk profiles, exact model/asset licenses, compute and fidelity benchmarks; no structural certification |

No automatic integration. LGPL/GPL/AGPL and custom terms are evaluated by component, use and distribution model; metadata labels and root licenses do not clear dependencies or model checkpoints. Keep copyleft candidates isolated until review. Do not publish private doctrine. Admission requires pinned source, license text/notice, dependency inventory, security review, fixture results, documented limitations and owner decision. Maintain prior protected v0.3.0 candidate; no merge or release. Existing audit of VIC-001 requires original ZIP from test chat.
