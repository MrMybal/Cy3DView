---
id: formats
title: Formats and external adapters
description: Meshes, point clouds, splats, USD, Blender and Unreal.
section: Inspect a scene
order: 11
revision: 2
kind: guide
previous: navigation
next: materials
---

## Mesh formats {#mesh}

The bundled Assimp plugin imports OBJ/MTL, FBX, glTF/GLB, PLY, Collada/DAE, 3DS, 3MF, OFF, X, LWO, DXF, IFC and other formats declared by its compiled readers. **Plugins** lists the actual extensions. An extension does not guarantee every format variant. STL has a dedicated ASCII/binary importer. Draco compression and a general-purpose CAD kernel are not included.

USD, USDA, USDC and USDZ are experimental. Prefer self-contained, flattened scenes; advanced composition, variants, materials and animations may differ. USD is reread on opening because the upstream reader does not expose every dependency to the cache.

## Points and splats {#points}

The native point reader supports ASCII and little/big-endian PLY, XYZ and PTS. XYZ/PTS accept XYZ, XYZ RGB or XYZ intensity RGB; RGB ranges from 0 to 255. PTS starts with a point count. PLY files with faces use the mesh reader.

Gaussian input accepts 32-byte `.splat` records and Gaussian PLY properties. Rendering uses anisotropic covariance, transparency and depth sorting. Directional spherical harmonics beyond degree zero, `.ksplat`, `.spz` and out-of-core streaming are not supported.

```gallery
{"id":"clouds","controls":"minimal","items":[{"type":"image","src":"assets/points.webp","alt":"The supplied colored point cloud"},{"type":"image","src":"assets/splats.webp","alt":"The supplied Gaussian splat demonstration"}]}
```

## Blender and Unreal {#bridges}

Recent `.blend` files use an installed Blender to convert to GLB, with file scripts disabled. Set `CY3D_BLENDER` if detection fails. Procedural materials are not automatically baked. The source file is not saved by this conversion.

Unreal `.uasset` needs the matching Unreal Editor, its uncooked StaticMesh/SkeletalMesh, the containing `.uproject` and dependencies in their original Content layout. Set `CY3D_UNREAL_EDITOR` if necessary. Cooked game packages, Blueprints and worlds are not supported. Separate AnimationSequence clips are not attached automatically.

The first conversion can take several seconds; it runs in the background, can be cancelled and has a four-minute process limit. Converted GLBs use a bounded temporary cache. A format's [export options](doc:export#formats) may retain fewer features than its import reader.
