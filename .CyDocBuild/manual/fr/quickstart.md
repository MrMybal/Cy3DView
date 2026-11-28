---
id: quickstart
title: Examiner et convertir votre premier modèle
description: Ouvrir l'exemple PBR, examiner sa surface et exporter une copie GLB.
section: Pour commencer
parent: overview
order: 2
sourceRevision: 1
previous: installation#start
next: navigation#camera
kind: guide
---

L'objectif est d'examiner un modèle fourni et d'enregistrer une copie convertie que vous pourrez rouvrir. Il vous faut une [installation](doc:installation#install) fonctionnelle, son dossier `samples/` et un emplacement accessible en écriture pour l'export. L'exemple utilise `samples/pbr_studio.gltf` ; gardez votre propre modèle pour un second essai.

## Ouvrir et examiner l'exemple {#open}

```steps
{"items":[{"title":"Ouvrir la scène fournie","body":"Choisissez **Ouvrir**, puis `samples/pbr_studio.gltf` dans le dossier du logiciel. Attendez la fin du chargement.","result":"Un groupe de sphères apparaît. Le panneau droit indique géométrie et dimensions.","troubleshooting":"Si rien ne s'ouvre, lisez le diagnostic et suivez les [vérifications d'ouverture](doc:troubleshooting#opening). Conservez le dossier complet du logiciel, notamment `plugins/`."},{"title":"Cadrer et tourner autour du modèle","body":"Appuyez sur **Home**, faites glisser le bouton gauche pour orbiter et utilisez la molette pour zoomer.","result":"Les sphères restent cadrées pendant que vous les examinez sous un autre angle.","troubleshooting":"Appuyez de nouveau sur **Home** si vous perdez le modèle. Consultez les [commandes de caméra](doc:navigation#camera)."},{"title":"Comparer la réponse des matériaux","body":"Choisissez **Matériaux PBR** dans le panneau droit. Modifiez la rotation de l'éclairage du studio et comparez les sphères lisses, rugueuses, métalliques et non métalliques.","result":"Les reflets et les zones brillantes évoluent sur les surfaces lorsque l'éclairage tourne.","troubleshooting":"Vérifiez les [réglages et limites des matériaux](doc:materials#studio) si les surfaces semblent plates ou les textures absentes."}]}
```

## Exporter et rouvrir une copie {#convert}

```steps
{"items":[{"title":"Enregistrer une copie GLB","body":"Choisissez **Exporter**, le format **GLB** et une destination accessible en écriture hors de `samples/`, par exemple `my-pbr-copy.glb`. Lisez les avertissements et démarrez l'export.","result":"L'export se termine et le fichier GLB existe à destination. Le glTF source reste inchangé.","troubleshooting":"Si un remplacement est proposé, annulez et choisissez un autre nom pour conserver le fichier existant. Consultez la [conversion](doc:export#convert)."},{"title":"Rouvrir le fichier exporté","body":"Ouvrez `my-pbr-copy.glb`. Comparez géométrie et matériaux avec l'exemple.","result":"La scène convertie se charge avec les matériaux PBR pris en charge. Vous avez vérifié le fichier enregistré, pas seulement la scène en mémoire.","troubleshooting":"En cas de différence, comparez le [tableau des données conservées](doc:export#formats) avec les avertissements d'import. Vérifiez aussi le fichier dans le logiciel de destination."}]}
```

Poursuivez avec la [navigation](doc:navigation#camera), essayez `samples/animated_flag.glb` pour [lire une animation](doc:animation#playback), ou suivez le [tutoriel d'atlas UV](doc:uv-atlas#generate) sur un modèle triangulé.
