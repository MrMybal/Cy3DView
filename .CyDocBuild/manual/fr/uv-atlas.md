---
id: uv-atlas
title: Atlas UV avec xatlas
description: Générer des UV sur une copie indépendante de la scène.
section: Conversion et outils
order: 21
sourceRevision: 2
parent: export
kind: guide
previous: animation
next: export
---

## Générer un atlas {#generate}

**Objectif :** générer un second canal UV et le conserver sans remplacer UV0. Ouvrez un modèle triangulé, par exemple `samples/studio.obj`, en gardant ses dépendances à côté. Pour le premier essai, laissez **UV1** comme canal de destination.

```steps
{"items":[{"title":"Choisir les réglages de l'atlas","body":"Ouvrez **Outils → Atlas UV (xatlas)**. Réglez la résolution, la marge en pixels et la qualité d'empaquetage. Choisissez **UV1**, le canal de destination par défaut.","result":"Le panneau présente les réglages qui seront appliqués à une copie indépendante de la scène.","troubleshooting":"Si l'outil manque, vérifiez l'[installation des extensions](doc:plugins#install). Lisez tout avertissement concernant les textures utilisant déjà le canal choisi."},{"title":"Générer sur une copie","body":"Choisissez **Appliquer à la copie** et attendez la fin de l'opération. Vous pouvez l'annuler pendant son exécution.","result":"L'atlas apparaît et la barre indique **Copie modifiée**.","troubleshooting":"En cas d'échec, lisez le diagnostic et essayez un modèle triangulé plus petit. L'aperçu seul n'enregistre aucun résultat."},{"title":"Examiner et enregistrer","body":"Vérifiez le modèle, puis [exportez](doc:export#convert) en GLB/glTF pour conserver les deux canaux UV. Utilisez **Annuler** si le résultat ne convient pas.","result":"La copie exportée conserve le canal généré ; le modèle original reste intact.","troubleshooting":"Si l'apparence a changé, vérifiez si des textures utilisaient le canal remplacé. OBJ/PLY ne gardent qu'UV0 ; STL ne possède pas d'UV."}]}
```

Géométrie, couleurs de sommets et poids du squelette sont conservés ; les coutures peuvent dupliquer des sommets. L'aperçu affiche au maximum 20 000 triangles pour rester réactif.

```image
{"id":"atlas","src":"assets/uv-atlas.webp","alt":"Le panneau xatlas montre la résolution, la marge, la qualité, UV1 et l'atlas généré du nœud","controls":"minimal"}
```

## Conserver ou annuler les modifications {#save}

Le panneau vous avertit si des textures utilisent déjà le canal choisi. Remplacer ce canal peut modifier leur apparence. Examinez le modèle avant d'enregistrer.

**Annuler** restaure un état précédent de la scène. Les modifications restent en mémoire ; ouvrir un autre modèle les abandonne. Utilisez [Exporter](doc:export#convert) pour conserver le résultat. GLB/glTF et FBX peuvent garder les deux canaux UV, tandis qu'OBJ et PLY utilisent UV0 et que STL ne possède pas d'UV.

Cet outil génère des coordonnées UV ; il ne cuit pas de lightmaps, ne peint pas de textures et ne permet pas de déplacer manuellement les sommets UV. D'autres petits panneaux d'édition peuvent être ajoutés par le [système d'extensions](doc:plugins#developers).
