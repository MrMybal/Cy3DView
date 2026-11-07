---
id: export
title: Convertir un modèle
description: Choisir un format d'export et connaître les données conservées.
section: Conversion et outils
order: 20
sourceRevision: 1
---

## Convertir la scène chargée {#convert}

1. Ouvrez un modèle et lisez ses avertissements d'import.
2. Choisissez **Exporter**, puis un format et une destination.
3. Lisez les limites du format avant de démarrer. La conversion se déroule en arrière-plan et peut être annulée.
4. Examinez la liste des fichiers déjà présents si un remplacement est demandé.
5. Ouvrez le résultat dans le logiciel de destination et vérifiez géométrie, matériaux et animations.

Le modèle source et ses dépendances connues sont protégés. L'exporteur écrit dans un dossier de préparation, puis installe les fichiers générés avec sauvegardes et restauration en cas d'échec du remplacement. Les autres fichiers restent en place. Conservez les dépendances relatives BIN, MTL et dossiers d'images avec le modèle exporté.

## Choisir un format {#formats}

| Format | Données conservées |
| --- | --- |
| GLB / glTF 2 | Géométrie, instances, PBR, textures, UV0/UV1 et transformations, couleurs de sommets, clips et skin pris en charge |
| FBX binaire / ASCII | Géométrie, instances, UV, couleurs, clips et skin ; matériaux Phong simplifiés ; STEP devient linéaire |
| OBJ + MTL | Géométrie transformée, UV0, matériaux simples et textures ; sans animation ni skin |
| STL binaire | Triangles transformés en pose de repos ; sans matériaux, UV ni animation |
| PLY binaire | Triangles ou points transformés, normales, UV0 et couleurs de sommets ; sans matériaux ni animation |

**L'export FBX est expérimental.** Préférez GLB pour échanger du PBR. L'export ne conserve que les données préservées à l'import : il ne reconstitue pas les morphs écartés ni les matériaux procéduraux. Les splats gaussiens nécessitent un exporteur spécialisé. Les exporteurs actuels utilisent la pose de repos, sans figer une image de la timeline.

Pour regrouper les textures ORM glTF, métal et rugosité doivent partager leurs réglages UV. Les transformations avec cisaillement ou projection ne sont pas prises en charge. Les textures OBJ/FBX partageant un canal UV doivent utiliser la même transformation. PLY ne convertit pas les couleurs de matériaux en couleurs de sommets.

[Générez un canal UV supplémentaire](doc:uv-atlas#generate) avant l'export, ou [installez un plugin d'export de confiance](doc:plugins#install) pour un autre format.
