---
id: uv-atlas
title: Atlas UV avec xatlas
description: Générer des UV sur une copie indépendante de la scène.
section: Conversion et outils
order: 21
sourceRevision: 1
---

## Générer un atlas {#generate}

Ouvrez un modèle triangulé, puis choisissez **Outils → Atlas UV (xatlas)**. Réglez la résolution de l'atlas, la marge en pixels, la qualité d'empaquetage et le canal UV de destination. **UV1** est choisi par défaut pour préserver les textures utilisant UV0.

Choisissez **Appliquer à la copie**. La génération s'effectue en arrière-plan avec possibilité d'annulation. Le panneau affiche ensuite l'atlas et la barre indique **Copie modifiée**. Géométrie, couleurs de sommets et poids du squelette sont conservés ; les coutures peuvent dupliquer des sommets. L'aperçu affiche au maximum 20 000 triangles pour rester réactif.

```image
{"id":"atlas","src":"assets/uv-atlas.webp","alt":"Le panneau xatlas montre la résolution, la marge, la qualité, UV1 et l'atlas généré du nœud","controls":"minimal"}
```

## Conserver ou annuler les modifications {#save}

Le panneau vous avertit si des textures utilisent déjà le canal choisi. Remplacer ce canal peut modifier leur apparence. Examinez le modèle avant d'enregistrer.

**Annuler** restaure un état précédent de la scène. Les modifications restent en mémoire ; ouvrir un autre modèle les abandonne. Utilisez [Exporter](doc:export#convert) pour conserver le résultat. GLB/glTF et FBX peuvent garder les deux canaux UV, tandis qu'OBJ et PLY utilisent UV0 et que STL ne possède pas d'UV.

Cet outil génère des coordonnées UV ; il ne cuit pas de lightmaps, ne peint pas de textures et ne permet pas de déplacer manuellement les sommets UV. D'autres petits panneaux d'édition peuvent être ajoutés par le [système d'extensions](doc:plugins#developers).
