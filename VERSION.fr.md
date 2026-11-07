# Cy3DView 0.6.0

[English](VERSION.md) · [README](README.fr.md) · [Version publiée](https://github.com/MrMybal/Cy3DView/releases/tag/v0.6.0)

La version 0.6.0 a été publiée le **3 octobre 2026**. Un installeur et une archive portable Windows x64 sont disponibles. Cette indication décrit la disponibilité d'une version, sans affirmer que tous les formats et fonctions sont finalisés. L'export FBX et l'import USD restent expérimentaux.

## Changements de la version 0.6.0

- Export GLB, glTF + BIN, FBX binaire/ASCII, OBJ + MTL, STL et PLY.
- Conservation du PBR glTF, des textures, UV, clips et skin pris en charge ; indication des limites du format de destination.
- Ajout de l'ABI d'exporteurs/outils 1, sans changement de l'ABI d'import 3.
- Génération d'atlas UV avec xatlas : réglages, aperçu, arrière-plan, annulation et restauration d'une étape sur une copie de la scène.
- Protection des dépendances source, examen des remplacements et inclusion des en-têtes SDK et références développeur.

## Documentation dans les sources actuelles

Le manuel CyDoc bilingue, la présentation statique et les README anglais/français sont maintenus dans les sources. Générez-les avec `node website/build.mjs` après installation des dépendances `.CyDocBuild`. Ils sont distincts des binaires 0.6.0 déjà publiés ; ces anciens téléchargements ne doivent pas être présentés comme contenant ce nouveau manuel.

## Limites documentées

- FBX simplifie les matériaux en Phong et transforme STEP en interpolation linéaire. Préférez GLB pour le PBR métal/rugosité.
- Composition, variantes, matériaux et animations USD ne sont pris en charge que partiellement.
- Un `.blend` récent nécessite Blender ; les meshes `.uasset` non cuits demandent l'Unreal Editor correspondant, le projet et ses dépendances.
- Morph targets, tangentes CUBICSPLINE exactes, SH directionnelles avancées et scènes dépassant la mémoire disponible ne sont pas pris en charge.
- Clearcoat, transmission et autres lobes PBR avancés ne sont pas fidèles ; la transparence trie les instances, pas chaque triangle.
- OBJ/STL/PLY omettent l'animation ; l'export utilise la pose de repos et ne récupère pas les données perdues à l'import.
- Linux/macOS sont compilables depuis les sources ; la version ne propose pas d'installeur natif pour ces systèmes.

## Problèmes et historique

Aucune liste exhaustive de bugs n'accompagne cette version. Ces limites sont distinctes des tickets confirmés ; consultez le [véritable suivi des problèmes](https://github.com/MrMybal/Cy3DView/issues). Le [changelog existant](docs/CHANGELOG.md) conserve l'historique des versions précédentes en français.
