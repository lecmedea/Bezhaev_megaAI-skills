# Portable Blender workflow

1. Resolve the requested output: still, video, editable scene or real-time page. Establish the actual camera and target device before choosing geometry detail.
2. Discover the installed Blender executable and print `bpy.app.version_string` with `--background --factory-startup --python-expr`. On macOS the standard path is `/Applications/Blender.app/Contents/MacOS/Blender`. Do not overwrite the user's live session.
3. Pick a catalog guide for the current phase, inspect the script before executing it, and use only options supported by the actual Blender version. Upstream assets and scripts retain their original licenses.
4. Keep a scene root and stable names. Save the editable .blend separately from the runtime GLB. Use a fixed seed for procedural geometry.
5. Export the intended root only. Reload the GLB in a clean scene or viewer, then inspect material roles, scale, clips, bounds and named pivots. `tools/inspect_glb.py` is a structural check, not a visual proof.
6. Render a useful still and compare the real browser. A Cycles beauty render and an AI concept are not screenshots of the web implementation.
7. Publish only when the user's task includes publication. Do not package unrelated client documents, credentials or private references into an example repository.

For Blender 4.x adapt newer APIs; for 5.x inspect changed Principled inputs, action slots, Eevee properties and exporter enums. Do not silence a missing property and call the result equivalent.
