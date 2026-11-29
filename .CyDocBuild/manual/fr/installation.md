---
id: installation
title: Installer et démarrer
description: Installateurs Windows/Linux, portables autonomes et premier lancement.
section: Pour commencer
parent: overview
order: 1
sourceRevision: 6
kind: guide
previous: overview
next: quickstart
---

## Installer sous Windows {#install}

Téléchargez `Cy3DView-0.8.0-win-x64-setup.exe` depuis la [release](https://github.com/MrMybal/Cy3DView/releases/tag/v0.8.0). Lancez le setup hors ligne avec votre utilisateur normal. Il propose l'anglais et le français et suggère normalement `%LOCALAPPDATA%/Programs/Cy3DView`. Vous pouvez choisir un autre dossier accessible en écriture ; Program Files n'est pas imposé. Une première installation exige une destination vide et crée les raccourcis **Cy3DView** choisis. Gardez l'arborescence complète, notamment `plugins/` et `_cyinstall/`.

Pour une installation 0.6.0 ou une compilation locale 0.7.0 signée, suivez la [première migration](doc:updates#access). Le pilote doit prendre en charge **OpenGL 3.3 core**. Certaines machines virtuelles ou sessions distantes exposent un pilote plus ancien.

## Installeur Linux x64 {#linux}

Les binaires Linux ciblent **Ubuntu 24.04 x64**, glibc 2.39 ou ultérieure et des bibliothèques X11/OpenGL compatibles. Choisissez un format installé et conservez-le pour les mises à jour :

- **.run par utilisateur :** rendez `Cy3DView-0.8.0-linux-x64-setup.run` exécutable, puis lancez-le avec votre utilisateur normal. Le défaut est `~/.local/opt/Cy3DView` ; une autre destination accessible en écriture peut être choisie. Une première installation exige une destination vide.
- **.deb système :** installez le fichier vérifié `Cy3DView-0.8.0-linux-x64.deb` avec `sudo apt install ./Cy3DView-0.8.0-linux-x64.deb`. Le programme réside dans `/opt/mrmybal.cy3dview`. Les modifications du paquet exigent les droits administrateur ; recherches et téléchargements utilisent un cache utilisateur. Les mises à jour utilisent le `.deb` GitHub vérifié, installé localement par APT. Aucun dépôt APT éditeur n'est ajouté.

Ne remplacez pas une installation .run par un .deb sur place. Conservez préférences et modèles lors d'un changement de format. macOS reste compilable depuis les sources, sans paquet CyInstaller ; OpenGL système y est déprécié.

Les paquets 0.8.0 corrigés réutilisent les mêmes binaires applicatifs. Une installation existante garde son dossier actuel, même si un ancien paquet l'a créé avec un suffixe. Consultez les [emplacements existants](doc:updates#directory) avant de demander un déplacement ou de réutiliser un dossier occupé. Le .deb conserve l'emplacement géré par le paquet ; choisissez .run pour un chemin personnalisé.

## Utiliser une copie portable autonome {#portable}

Extrayez entièrement `Cy3DView-0.8.0-win-x64-portable.zip` ou `Cy3DView-0.8.0-linux-x64-portable.zip` dans un dossier accessible en écriture. Lancez `Cy3DView.exe` ou `Cy3DView`. Gardez `plugins/`, `_cyinstall/` et `CyInstallerUpdate` (avec `.exe` sous Windows). L'archive portable ne crée pas d'enregistrement système et peut être déplacée en entier.

Utilisez **Mises à jour** dans le logiciel ou le lanceur **CyInstallerUpdate** fourni. Chaque copie emploie son propre moteur et son propre état. `Cy3DView.ini`, les dossiers `UserData/` déclarés et les fichiers supplémentaires non gérés sont préservés lors des mises à jour. Conservez les modèles hors des chemins gérés du programme. Les fichiers `*-portable-payload.zip` servent à l'updater : ce ne sont pas des distributions utilisateur complètes.

## Démarrer et choisir la langue {#start}

Ouvrez le programme, passez un modèle en ligne de commande ou déposez un fichier sur sa fenêtre. Les exemples comprennent sphères PBR, animation, points, splats et scène USD. Suivez le [tutoriel du premier modèle](doc:quickstart#open).

Choisissez la langue dans la barre supérieure ou lancez avec `--language en` / `--language fr`. Windows, .run et copies portables conservent `Cy3DView.ini` près de l'exécutable, conformément à la disposition existante. Le .deb système conserve les préférences de chaque utilisateur dans `$XDG_CONFIG_HOME/Cy3DView/Cy3DView.ini`, normalement `~/.config/Cy3DView/Cy3DView.ini`.

La visualisation ne demande ni compte ni connexion. La [recherche de mises à jour](doc:updates#check), lancée à votre demande, contacte la distribution GitHub configurée par le moteur local. Les passerelles Blender et Unreal nécessitent leurs [applications externes](doc:formats#bridges).
