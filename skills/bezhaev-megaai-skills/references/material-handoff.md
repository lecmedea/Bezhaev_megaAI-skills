# Material and lighting handoff

Metal requires a meaningful environment, appropriate roughness and sufficient tonal contrast. A directional lamp alone does not reproduce a reflection studio. Keep a clear bright/dark structure in reflection cards and avoid washing metal with an almost uniform white environment.

The core glTF material carries base color, metallic, roughness, normal and related maps; arbitrary Blender procedural graphs need baking or a supported runtime reconstruction. Reflection of moving people and the tree in a floor requires runtime reflection (for example a planar reflection pass), not a static base-color texture. A camera-independent baked lightmap cannot encode a camera-dependent specular reflection.

Use the renderer's documented color-management path; pin versions before adapting older color-pipeline examples. Avoid calling a mesh grey or black a topology defect until separating environment, exposure and material factors.

For industrial workwear, separate cloth, retroreflective trim, helmet, skin, gloves, boots and tools into sensible roles. Geometry handles the silhouette; surface maps and shader detail handle stitching and small panel lines.
