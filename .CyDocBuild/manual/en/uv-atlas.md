---
id: uv-atlas
title: UV atlas with xatlas
description: Generate UVs on an independent scene copy.
section: Conversion and tools
order: 21
revision: 1
---

## Generate an atlas {#generate}

Open a triangle model, then choose **Tools → UV atlas (xatlas)**. Set the atlas resolution, padding in pixels, packing quality and destination UV channel. **UV1** is the default so textures using UV0 are preserved.

Choose **Apply to copy**. Generation runs in the background with cancellation. Once finished, the panel displays the atlas and the toolbar marks the scene as **Modified copy**. Geometry, vertex colors and skin weights are preserved, while seams can duplicate vertices. The preview draws at most 20,000 triangles to stay responsive.

```image
{"id":"atlas","src":"assets/uv-atlas.webp","alt":"The xatlas panel showing resolution, padding, quality, UV1 and the generated knot atlas","controls":"minimal"}
```

## Keep or undo the changes {#save}

If textures already use the selected channel, the panel warns you. Replacing that channel can change their appearance. Review the model before saving.

**Undo** restores one previous scene state. Edits stay in memory; opening another model discards them. Use [Export](doc:export#convert) to keep your result. GLB/glTF and FBX can retain both UV channels, while OBJ and PLY use UV0 and STL has no UVs.

This tool generates UV coordinates; it does not bake lightmaps, paint textures or provide a manual UV vertex editor. Other small editing panels can be added through the [extension system](doc:plugins#developers).
