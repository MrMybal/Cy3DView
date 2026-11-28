---
id: overview
title: Cy3DView
description: Examiner, convertir et préparer des modèles 3D.
section: Pour commencer
order: 0
sourceRevision: 4
kind: guide
previous:
next: installation
---

Cy3DView ouvre vos modèles 3D pour examiner leur géométrie, leurs matériaux et leurs animations, puis exporter une copie convertie. Il affiche aussi les nuages de points et les splats gaussiens. L'outil xatlas génère des coordonnées UV sur une copie indépendante de la scène.

```callout
{"type": "note", "title": "Cy3DView 0.8.0", "body": "Windows et Linux x64 proposent des éditions installées et portables autonomes. Consultez l'[installation](doc:installation#install) ou la [migration](doc:updates#access). Les mises à jour passent par le moteur CyInstaller local avec GitHub, HTTPS et SHA-256, sans signature de release."}
```

## Votre premier modèle {#first-model}

Choisissez **Ouvrir** ou déposez un modèle sur la fenêtre. Faites glisser le bouton gauche pour orbiter, utilisez la molette pour zoomer et **Home** pour recadrer. Le panneau droit présente la géométrie et les réglages des matériaux.

Suivez le tutoriel [examiner et convertir votre premier modèle](doc:quickstart#open) avec l'exemple PBR fourni. Chaque étape précise le résultat attendu et l'aide utile en cas de difficulté. La visualisation ne modifie pas le fichier source ; utilisez **Exporter** pour conserver une copie convertie ou modifiée.

```image
{"id":"workspace","src":"assets/overview.webp","alt":"Cy3DView affiche le nœud turquoise fourni, l'explorateur et les informations du modèle","controls":"minimal"}
```

## Trouver votre tâche {#tasks}

- [Installer et démarrer](doc:installation#install).
- [Suivre le tutoriel du premier modèle](doc:quickstart#open).
- [Naviguer et utiliser les raccourcis](doc:navigation#camera).
- [Choisir un format pris en charge](doc:formats#mesh).
- [Examiner les matériaux PBR](doc:materials#studio) et [lire les animations](doc:animation#playback).
- [Convertir un modèle](doc:export#convert) ou [générer des UV avec xatlas](doc:uv-atlas#generate).
- [Installer des plugins](doc:plugins#install), [chercher des mises à jour](doc:updates#check) ou [résoudre un problème d'ouverture](doc:troubleshooting#opening).

L'interface démarre en anglais. Choisissez **English / Français** dans la barre supérieure pour la changer immédiatement. Les exemples et captures utilisent les modèles de démonstration fournis.

## Utiliser ce manuel {#manual}

L'arbre regroupe les pages par sujet ; les liens **Précédent / Suivant** proposent un parcours de lecture. Recherchez une tâche dans l'en-tête ou avec **Ctrl+K** : un résultat peut mener directement à une rubrique. La langue du manuel se choisit dans son en-tête, indépendamment de celle du logiciel.

Images et schémas s'agrandissent dans cette fenêtre ; **Échap** les referme. Le [graphe de diagnostic](doc:troubleshooting#diagnostic) possède aussi une vue textuelle avec recherche. Les favoris et notes sont accessibles dans **Mon espace** et nécessitent que le navigateur autorise le stockage local.
