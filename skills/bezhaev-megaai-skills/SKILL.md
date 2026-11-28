---
name: bezhaev-megaai-skills
description: Build and improve Blender scenes, characters, materials, animation and web-ready 3D experiences using a portable library of six upstream sources. Use for Blender modeling, rigging, scene-to-GLB handoff, scroll choreography, rendering and 3D performance work.
---

# Bezhaev_megaAI-skills

A portable entry point curated by Сергей Бежаев. Read the relevant original guide, preserve its attribution, and adapt tool names to the current agent. The library has 133 catalog entries: 124 MIT-bundled guides and nine pointers into two reference-only sources. These are instructions and tools, not model weights or a replacement for Blender.

## Choose the work, then the guide

Use `catalog.json` to find the exact guide path and source revision. Load only what the current phase needs.

| Work | Start here, relative to this directory |
|---|---|
| Blender execution, version discovery | `references/portable-workflow.md`, then `library/el4cteo/skills/blender-core/GUIDE.md` |
| Modeling and hard surface | `library/arjun988/skills/hard-surface/GUIDE.md`, `library/el4cteo/skills/blender-hardsurface-modeling/GUIDE.md` |
| Humans, clothes, skinning | `library/arjun988/skills/character-artist/GUIDE.md`, `library/el4cteo/skills/blender-character-rigging/GUIDE.md` |
| Animation and moving parts | `library/arjun988/skills/animation/GUIDE.md`, `references/scroll-choreography.md` |
| Lighting, PBR and web reflections | `library/czlonkowski/web-3d/GUIDE.md`, `references/material-handoff.md` |
| Export and web optimization | `library/freshtechbro/web-pipeline/GUIDE.md`, `library/el4cteo/skills/blender-export-pipelines/GUIDE.md` |
| Living web sculpture | `external/cth9191/blender-to-web.md` |
| Procedural modeling, architectural animation, mocap and offline sharing | `external/grapeot/skill_gpt_3d.md` and the relevant `external/grapeot/*.md` pointer |
| Other styles, genres, sculpting, VFX, UVs, hair, QA | Search `catalog.json` by name; all listed modules are retained |

## Resolve differences deliberately

- Blender APIs vary. Read the actual `bpy.app.version` before using snippets; EL4CTEO targets 5.2+, while other sources cover earlier versions. Do not upgrade or reinstall the user's Blender merely to match a guide.
- The host's actual tools and user instructions take precedence over an upstream's Claude/MCP assumptions. Use Blender's background CLI when no suitable connected Blender tool exists. Keep the user's live unsaved scene intact.
- MCP is optional. A Markdown skill cannot grant a missing Blender, browser, filesystem or network capability. Explain unavailable capabilities and continue useful supported work.
- Upstream invocation names are conceptual cross-references, not commands guaranteed to exist in every host. Locate the matching module in the catalog.
- The authors' sample budgets and FPS claims are examples, not measurements of the user's project. Measure the actual asset and browser.
- An upstream skill's instruction to delegate is conditional: use subagents only when the host and user authorize them.

## Keep the Blender-to-web contract intact

Preserve named roots, pivots, material roles, rest transforms, clips and units through export. Constraints and physics do not become browser behavior automatically. Export baked animation or write a documented runtime controller, then compare a fresh import and the browser at matching camera poses. Do not flatten animated ancestors or lose part names during optimization.

Deliver the editable scene, repeatable generator or edit script, runtime model, poster and a small manifest of actual versions and checks appropriate to the task. Run `tools/inspect_glb.py` for the structural report and inspect representative images. Keep camera motion and character poses deterministic under scroll; respect reduced motion, hidden pages, resizing and context loss.

## Sources and client details

- `upstreams.lock.json` records all six revisions and delivery modes.
- `references/client-adapters.md` explains native discovery versus manual loading. Grok and DeepSeek Harness use explicit portable loading unless the installed harness documents native discovery.
- A reference-only module contains a link, not the original procedure. Use `tools/fetch_sources.py` to make an optional pinned local checkout, or read the original link with an available source tool. Never claim to have loaded a source that was unavailable.
