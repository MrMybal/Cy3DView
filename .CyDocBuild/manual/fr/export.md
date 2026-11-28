---
id: export
title: Convertir un modèle
description: Choisir un format d'export et connaître les données conservées.
section: Conversion et outils
order: 20
sourceRevision: 2
kind: guide
previous: uv-atlas
next: plugins
---

## Convertir la scène chargée {#convert}

**Objectif :** enregistrer une copie dans un format accepté par le logiciel de destination. Partez d'une scène chargée et d'un dossier accessible en écriture. Pour un premier essai, suivez l'[exemple PBR guidé](doc:quickstart#convert).

```steps
{"items":[{"title":"Choisir les données à conserver","body":"Lisez les avertissements d'import et le [tableau des formats](doc:export#formats). Choisissez **Exporter**, un format et une destination.","result":"Le format choisi conserve les fonctions nécessaires ; privilégiez GLB pour le PBR et les animations pris en charge.","troubleshooting":"Si le format manque, vérifiez les [plugins](doc:plugins#install). Un format statique ne conserve pas les animations."},{"title":"Écrire la copie convertie","body":"Lisez les limites du format, démarrez l'export et examinez les remplacements proposés. L'opération s'effectue en arrière-plan et peut être annulée.","result":"L'export se termine et indique la destination. Conservez ensemble les fichiers BIN, MTL et images associés.","troubleshooting":"En cas d'échec d'écriture, lisez le diagnostic et choisissez un dossier accessible ou un autre nom. Ne déplacez pas uniquement le fichier principal d'un export composé de plusieurs fichiers."},{"title":"Vérifier la scène enregistrée","body":"Rouvrez le fichier exporté, puis examinez-le dans le logiciel de destination. Comparez géométrie, matériaux et animations pris en charge.","result":"Le fichier enregistré s'ouvre avec les données prises en charge à l'import comme à l'export.","troubleshooting":"En cas de différence, suivez les [vérifications de rendu et conversion](doc:troubleshooting#rendering)."}]}
```

Le modèle source et ses dépendances connues sont protégés. L'exporteur écrit dans un dossier de préparation, puis installe les fichiers générés avec sauvegardes et restauration en cas d'échec du remplacement. Les autres fichiers restent en place. Conservez les dépendances relatives BIN, MTL et dossiers d'images avec le modèle exporté.

## Comprendre la conversion {#workflow}

```diagram
{"type":"flow","title":"De la source à la copie convertie","description":"L'import crée une scène en mémoire. Les outils facultatifs modifient une copie de cette scène. L'export écrit les données prises en charge à destination ; il ne récupère pas les données perdues à l'import.","nodes":[{"id":"source","label":"Source et dépendances","x":20,"y":20,"width":240},{"id":"scene","label":"Scène en mémoire","x":20,"y":155,"width":240},{"id":"copy","label":"Copie exportée","x":20,"y":290,"width":240}],"edges":[{"from":"source","to":"scene","label":"Import"},{"from":"scene","to":"copy","label":"Export"}]}
```

Ouvrir un fichier laisse sa source intacte. Les modifications UV restent en mémoire jusqu'à leur export. L'export convertit la scène importée : lisez donc les avertissements des deux étapes.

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
