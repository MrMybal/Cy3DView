---
id: export
title: Convert a model
description: Choose an export format and understand what is retained.
section: Conversion and tools
order: 20
revision: 1
---

## Convert a loaded scene {#convert}

1. Open a model and read its import warnings.
2. Choose **Export**, select a format and a destination.
3. Read the format limitations before starting. The conversion runs in the background and can be cancelled.
4. Review the list of existing destination files if replacement is requested.
5. Open the result in the destination software and check its geometry, materials and animation.

The source model and its known dependencies are protected. The exporter writes into a staging directory, then installs the generated files with backups and rollback for replacement failures. Unrelated files are left in place. Keep relative sidecars such as BIN, MTL and image folders with the exported model.

## Choose a format {#formats}

| Format | Retained data |
| --- | --- |
| GLB / glTF 2 | Geometry, instances, PBR, textures, UV0/UV1 and transforms, vertex colors, supported clips and skin |
| FBX binary / ASCII | Geometry, instances, UVs, colors, clips and skin; simplified Phong materials; STEP becomes linear |
| OBJ + MTL | Transformed geometry, UV0, simple materials and textures; no animation or skin |
| STL binary | Transformed rest-pose triangles; no materials, UVs or animation |
| PLY binary | Transformed triangles or points, normals, UV0 and vertex colors; no materials or animation |

**FBX export is experimental.** Prefer GLB for PBR exchange. Export can only retain data that the importer preserved: it cannot reconstruct discarded morphs or procedural materials. Gaussian splats need a specialized exporter. The current exporters use the rest pose, not a baked timeline frame.

For glTF ORM packing, metal and roughness maps must share UV settings. Shear/projective texture transforms are unsupported. OBJ/FBX textures sharing a UV channel must use the same transform. PLY does not bake material color into vertex colors.

[Generate an additional UV channel](doc:uv-atlas#generate) before exporting, or [install a trusted export plugin](doc:plugins#install) for another format.
