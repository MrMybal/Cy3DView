---
id: formats
title: Formats et passerelles externes
description: Maillages, points, splats, USD, Blender et Unreal.
section: Examiner une scène
order: 11
sourceRevision: 2
kind: guide
previous: navigation
next: materials
---

## Formats de maillage {#mesh}

Le plugin Assimp fourni importe OBJ/MTL, FBX, glTF/GLB, PLY, Collada/DAE, 3DS, 3MF, OFF, X, LWO, DXF, IFC et d'autres formats déclarés par ses lecteurs compilés. **Plugins** affiche les extensions disponibles. Une extension ne garantit pas toutes les variantes d'un format. STL possède un lecteur ASCII/binaire dédié. La compression Draco et un noyau CAD généraliste ne sont pas inclus.

USD, USDA, USDC et USDZ sont expérimentaux. Préférez des scènes autonomes et aplaties ; compositions avancées, variantes, matériaux et animations peuvent différer. USD est relu à chaque ouverture car le lecteur amont n'expose pas toutes ses dépendances au cache.

## Points et splats {#points}

Le lecteur natif de points accepte PLY ASCII et binaire little/big endian, XYZ et PTS. XYZ/PTS acceptent XYZ, XYZ RGB ou XYZ intensité RGB ; les couleurs RGB vont de 0 à 255. PTS commence par un nombre de points. Les PLY contenant des faces utilisent le lecteur de maillages.

Les splats gaussiens acceptent les enregistrements `.splat` de 32 octets et les propriétés PLY gaussiennes. Le rendu utilise une covariance anisotrope, la transparence et un tri en profondeur. Les harmoniques sphériques directionnelles au-delà du degré zéro, `.ksplat`, `.spz` et le chargement de scènes dépassant la mémoire disponible ne sont pas pris en charge.

```gallery
{"id":"clouds","controls":"minimal","items":[{"type":"image","src":"assets/points.webp","alt":"Le nuage de points colorés fourni"},{"type":"image","src":"assets/splats.webp","alt":"La démonstration de splats gaussiens fournie"}]}
```

## Blender et Unreal {#bridges}

Les `.blend` récents utilisent un Blender installé pour la conversion en GLB, avec les scripts du fichier désactivés. Définissez `CY3D_BLENDER` si la détection échoue. Les matériaux procéduraux ne sont pas cuits automatiquement. La conversion n'enregistre pas le fichier source.

Un `.uasset` Unreal nécessite l'Unreal Editor correspondant, un StaticMesh/SkeletalMesh non cuit, le `.uproject` et les dépendances dans leur organisation Content d'origine. Définissez `CY3D_UNREAL_EDITOR` si nécessaire. Les packages de jeux cuits, Blueprints et mondes ne sont pas acceptés. Les clips AnimationSequence séparés ne sont pas associés automatiquement.

La première conversion peut prendre plusieurs secondes ; elle s'effectue en arrière-plan, peut être annulée et possède une limite de quatre minutes par processus. Les GLB convertis utilisent un cache temporaire borné. Les [possibilités d'export](doc:export#formats) peuvent conserver moins d'informations que le lecteur d'import.
