---
id: plugins
title: Plugins et extensions
description: Installer des lecteurs, exporteurs et petits outils d'édition.
section: Référence
order: 30
sourceRevision: 2
kind: guide
previous: export
next: updates
---

## Installer un plugin {#install}

Fermez Cy3DView. Placez la bibliothèque du plugin et son manifeste dans le dossier `plugins` à côté de l'application, puis redémarrez. Utilisez une compilation correspondant au système et à l'architecture du processeur. **Plugins** présente les lecteurs et leurs formats ; les actions des extensions apparaissent sous **Exporter** et **Outils**.

Les lecteurs utilisent l'ABI **3** et les manifestes `.cy3d`. Les exporteurs et outils utilisent l'ABI d'extension **1** et les manifestes `.cy3dx`. Une bibliothèque peut implémenter les deux interfaces. Les modules ne sont chargés que lorsque leurs fonctions sont nécessaires. Un nom de format ne garantit pas la prise en charge de toutes ses variantes.

Les plugins natifs s'exécutent dans Cy3DView, sans sandbox. Installez des modules provenant de sources de confiance. Les passerelles Blender et Unreal nécessitent aussi leurs applications externes ; installer la passerelle n'installe pas ces logiciels.

## Pour les auteurs d'extensions {#developers}

La distribution contient les en-têtes du SDK dans `sdk/`. Dans les sources, `include/cy3d_plugin.h` définit les imports et `include/cy3d_extension.h` les exports/outils. Les scènes appartiennent au plugin avec une fonction de libération correspondante ; ne transférez pas de conteneurs C++ ni d'objets ImGui entre modules.

Les traitements d'export et d'outil utilisent un thread de travail avec progression et annulation. Les panneaux utilisent les contrôles fournis par l'hôte et reçoivent la langue active. Les implémentations `plugins/export` et `plugins/xatlas` illustrent les deux rôles. Les contrats détaillés sont maintenus dans `docs/PLUGIN_API.md` et `docs/PLUGIN_EXTENSIONS.md`, dans les sources et le paquet ; ces références développeur sont séparées de ce manuel utilisateur.
