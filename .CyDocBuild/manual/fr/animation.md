---
id: animation
title: Animations et squelettes
description: Choisir un clip, parcourir le temps et examiner le skinning.
section: Examiner une scène
order: 13
sourceRevision: 2
parent: formats
kind: guide
previous: materials
next: uv-atlas
---

## Lecture {#playback}

Pour essayer la lecture, ouvrez `samples/animated_flag.glb`. Lancez un clip, mettez-le en pause, puis déplacez **Temps** manuellement : le drapeau doit changer de pose. Revenez à votre modèle une fois ces commandes vérifiées avec l'exemple.

Lorsque la scène importée contient des clips, le panneau droit ajoute **Animations**. Choisissez un clip, activez **Lecture** et **Boucle**, déplacez **Temps** et modifiez **Vitesse**. **Afficher le squelette** superpose les nœuds d'os reconnus. Les transformations et sommets skinnés sont mis à jour pendant la lecture ; quatre influences d'os au maximum sont conservées par sommet.

```image
{"id":"timeline","src":"assets/animation.webp","alt":"Le drapeau animé de démonstration avec sélection du clip, lecture, temps et vitesse","controls":"minimal"}
```

Les pistes linéaires et STEP sont prises en charge ; les rotations utilisent une interpolation sphérique. Les tangentes glTF CUBICSPLINE exactes, morph targets, contraintes et simulations ne sont pas conservés. Les fonctions partielles produisent des avertissements d'import. Le cadrage initial utilise la pose importée : dézoomez si le modèle animé sort du champ.

## Enregistrer le résultat {#export}

L'[export GLB/glTF](doc:export#formats) conserve les clips et le skin pris en charge à l'import. FBX est expérimental et transforme STEP en interpolation linéaire. OBJ, STL et PLY ne conservent ni clips ni skin. Les exports de géométrie utilisent la pose de repos, sans figer la position actuelle de la timeline.

Le drapeau animé est une démonstration minimale, pas une simulation de tissu. Un AnimationSequence Unreal séparé n'est pas associé automatiquement à un SkeletalMesh importé.
