---
id: troubleshooting
title: Dépannage et limites
description: Diagnostiquer les problèmes d'ouverture, rendu, conversion et plugins.
section: Référence
order: 32
sourceRevision: 1
---

## Un modèle ne s'ouvre pas {#opening}

Lisez le diagnostic au-dessus du viewport. Vérifiez que l'extension apparaît dans **Plugins**, que le fichier est complet et que ses textures/BIN/MTL externes restent accessibles. Une extension listée peut contenir une variante non prise en charge. Essayez un exemple fourni pour distinguer un problème du logiciel d'un problème du modèle.

Pour `.blend`, vérifiez l'exécutable Blender installé ou `CY3D_BLENDER`. Pour `.uasset`, vérifiez l'Unreal Editor correspondant, le `.uproject`, le maillage non cuit et les dépendances Content. Consultez les [prérequis des passerelles](doc:formats#bridges). Les premières conversions peuvent être longues ; le bandeau reste animé et **Annuler** arrête la demande.

## Le rendu ou la conversion diffère {#rendering}

Utilisez **Home** pour recadrer. Confirmez la prise en charge d'OpenGL 3.3 core si l'application ne crée pas de fenêtre. Vérifiez les chemins des images et activez **Textures** et **Relief des textures**. Consultez les [limites PBR](doc:materials#limits), les [limites d'animation](doc:animation#playback) et le [tableau d'export](doc:export#formats) avant de signaler une différence. L'export ne récupère pas les données écartées à l'import.

Les scènes très volumineuses peuvent dépasser la mémoire disponible. Les caches CPU, GPU et de conversion sont bornés, mais la scène active, les données en préparation et le travail des importeurs consomment aussi de la mémoire. Aucun chargement progressif au-delà de la mémoire disponible n'est prévu. Les temps affichés concernent le modèle et la machine courants, sans garantir une vitesse générale.

## Demander de l'aide {#report}

Utilisez le suivi des problèmes GitHub du projet. Indiquez version, système, pilote graphique, format, diagnostic et étapes de reproduction. Joignez si possible un exemple minimal redistribuable. Retirez chemins personnels, assets privés et identifiants avant de partager journaux ou captures. Aucune liste exhaustive de bugs n'accompagne la version 0.6.0 ; les limites documentées ne signifient pas une absence de bugs.
