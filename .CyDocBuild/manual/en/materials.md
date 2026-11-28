---
id: materials
title: Materials and lighting
description: Inspect PBR maps and control studio illumination.
section: Inspect a scene
order: 12
revision: 2
parent: formats
kind: guide
previous: formats
next: animation
---

## Studio and material controls {#studio}

Choose **PBR materials** in the right panel. Adjust exposure, studio-light intensity and rotation to inspect the surface. The built-in environment supplies diffuse illumination and roughness-dependent reflections. **Textures**, **Normal maps** and **Material occlusion** can be toggled independently. Clay, normal and wireframe views help examine geometry.

```image
{"id":"pbr","src":"assets/materials.webp","alt":"Eighteen sample spheres comparing metallic values and roughness under the built-in studio","controls":"minimal"}
```

glTF is the preferred exchange format for metallic/roughness PBR. Base color and emission use sRGB; normal, occlusion, roughness and metal maps use linear data. The viewer accepts UV0/UV1, texture transforms, alpha mask/blend and unlit materials. Missing textures produce diagnostics; keep external images alongside their model using the referenced paths.

## Current rendering limits {#limits}

Clearcoat, transmission, sheen, anisotropy and specular/glossiness are not reproduced faithfully. There is no user-supplied HDR environment, cast-shadow system or SSAO. Material occlusion comes from textures. Transparent instances are sorted by their centers, so intersecting surfaces can be incorrect. Custom tangents are not preserved; normal-map tangents are reconstructed from UV derivatives. UV2 and higher are rejected with a diagnostic.

Older diffuse materials receive zero metal and a roughness estimated from shininess when available. A different appearance after [FBX or OBJ conversion](doc:export#formats) can follow from the destination's simpler material model.
