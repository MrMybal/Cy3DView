---
id: export
title: Convert a model
description: Choose an export format and understand what is retained.
section: Conversion and tools
order: 20
revision: 2
kind: guide
previous: uv-atlas
next: plugins
---

## Convert a loaded scene {#convert}

**Goal:** save a copy in a format your destination software accepts. Start with a loaded scene and a writable destination. For a first attempt, use the [guided PBR example](doc:quickstart#convert).

```steps
{"items":[{"title":"Choose the data you need","body":"Read the import warnings and the [format table](doc:export#formats). Choose **Export**, a format and a destination.","result":"The selected format can retain the features you need; use GLB for supported PBR and animation.","troubleshooting":"If the format is absent, check [plugins](doc:plugins#install). A static format cannot retain animation."},{"title":"Write the converted copy","body":"Read the format limitations, start the export and review any proposed file replacements. The operation runs in the background and can be cancelled.","result":"The export finishes and shows the destination. Keep related BIN, MTL and image files together.","troubleshooting":"If writing fails, read the diagnostic and choose a writable folder or a new filename. Do not move only the main file of a multi-file export."},{"title":"Verify the saved scene","body":"Reopen the exported file, then inspect it in the destination software. Compare geometry, materials and supported animation.","result":"The saved file opens with the data supported by both import and export.","troubleshooting":"For differences, use the [rendering and conversion checklist](doc:troubleshooting#rendering)."}]}
```

The source model and its known dependencies are protected. The exporter writes into a staging directory, then installs the generated files with backups and rollback for replacement failures. Unrelated files are left in place. Keep relative sidecars such as BIN, MTL and image folders with the exported model.

## How conversion works {#workflow}

```diagram
{"type":"flow","title":"From source to converted copy","description":"Import creates a scene in memory. Optional tools modify a copy of that scene. Export writes the supported data to a destination file; it cannot recover data lost on import.","nodes":[{"id":"source","label":"Source and dependencies","x":20,"y":20,"width":240},{"id":"scene","label":"Scene in memory","x":20,"y":155,"width":240},{"id":"copy","label":"Exported copy","x":20,"y":290,"width":240}],"edges":[{"from":"source","to":"scene","label":"Import"},{"from":"scene","to":"copy","label":"Export"}]}
```

Opening a file leaves the source intact. UV edits stay in memory until you export them. Exporting is a conversion of the imported scene, so check the warnings at both stages.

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
