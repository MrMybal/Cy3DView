---
id: uv-atlas
title: UV atlas with xatlas
description: Generate UVs on an independent scene copy.
section: Conversion and tools
order: 21
revision: 2
parent: export
kind: guide
previous: animation
next: export
---

## Generate an atlas {#generate}

**Goal:** generate a second UV channel and save it without replacing UV0. Open a triangle model, such as `samples/studio.obj`, and keep its dependencies alongside it. For your first attempt, leave the destination at **UV1**.

```steps
{"items":[{"title":"Choose the atlas settings","body":"Open **Tools → UV atlas (xatlas)**. Set the resolution, padding in pixels and packing quality. Select **UV1**, the default destination channel.","result":"The panel shows the settings that will be applied to a separate scene copy.","troubleshooting":"If the tool is missing, check the [extension installation](doc:plugins#install). Read any warning about textures already using the selected channel."},{"title":"Generate on a copy","body":"Choose **Apply to copy** and wait for the operation to finish. You can cancel while it runs.","result":"The atlas appears and the toolbar marks the scene as **Modified copy**.","troubleshooting":"On failure, read the diagnostic and retry with a smaller triangle model. No result is saved merely by displaying the preview."},{"title":"Inspect and save","body":"Check the model, then [export](doc:export#convert) to GLB/glTF to keep both UV channels. Use **Undo** if the result is unsuitable.","result":"The exported copy retains the generated channel; the original model remains intact.","troubleshooting":"If the appearance changed, check whether textures used the replaced channel. OBJ/PLY keep only UV0; STL has no UVs."}]}
```

Geometry, vertex colors and skin weights are preserved, while seams can duplicate vertices. The preview draws at most 20,000 triangles to stay responsive.

```image
{"id":"atlas","src":"assets/uv-atlas.webp","alt":"The xatlas panel showing resolution, padding, quality, UV1 and the generated knot atlas","controls":"minimal"}
```

## Keep or undo the changes {#save}

If textures already use the selected channel, the panel warns you. Replacing that channel can change their appearance. Review the model before saving.

**Undo** restores one previous scene state. Edits stay in memory; opening another model discards them. Use [Export](doc:export#convert) to keep your result. GLB/glTF and FBX can retain both UV channels, while OBJ and PLY use UV0 and STL has no UVs.

This tool generates UV coordinates; it does not bake lightmaps, paint textures or provide a manual UV vertex editor. Other small editing panels can be added through the [extension system](doc:plugins#developers).
