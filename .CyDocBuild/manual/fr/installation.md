---
id: installation
title: Installer et démarrer
description: Installation Windows, version portable et premier lancement.
section: Pour commencer
parent: overview
order: 1
sourceRevision: 1
---

## Installer sous Windows {#install}

Téléchargez l'installeur Windows x64 ou le ZIP portable depuis les versions GitHub du projet. Pour la version 0.6.0, les fichiers sont `Cy3DView-0.6.0-win64-setup.exe` et `Cy3DView-0.6.0-win64.zip`.

L'installeur propose l'anglais et le français, installe pour l'utilisateur courant sans droits administrateur et ajoute une entrée au menu Démarrer ainsi qu'un raccourci bureau facultatif. Il propose les associations de fichiers sans remplacer votre programme par défaut. Pour utiliser la version portable, extrayez tout le ZIP et lancez `Cy3DView.exe` ; ne séparez pas l'exécutable du dossier `plugins`.

Le pilote graphique doit prendre en charge **OpenGL 3.3 core**. Certaines machines virtuelles ou sessions distantes exposent un pilote trop ancien. Linux et macOS sont compilables depuis les sources, mais aucun installeur correspondant n'est joint à la version 0.6.0. OpenGL est déprécié sur macOS.

## Démarrer et choisir la langue {#start}

Ouvrez le programme, passez un modèle en ligne de commande ou déposez un fichier sur sa fenêtre. Les exemples comprennent un nœud, des sphères PBR, une animation, des points, des splats et une scène USD.

Utilisez le sélecteur de langue de la barre supérieure. Le choix est conservé dans `Cy3DView.ini`, à côté de l'exécutable ; ce dossier doit être accessible en écriture pour le mémoriser. Vous pouvez également démarrer avec `--language en` ou `--language fr`.

La visualisation ne demande ni compte ni connexion. La [recherche de mises à jour](doc:updates#check) contacte GitHub uniquement à votre demande. Les fichiers Blender récents et les assets Unreal nécessitent des [logiciels externes](doc:formats#bridges), qui ne sont pas embarqués.
