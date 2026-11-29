<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="dist/website/index.html?lang=fr">Présentation locale</a><br>
      <a href="Documentation/Documentation.html#/fr/overview">Manuel hors ligne</a><br>
      <a href="https://github.com/MrMybal/Cy3DView">GitHub</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <img src="assets/logo-256.png" alt="Cy3DView" width="128" height="128">
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Licence du logiciel</sub><br><a href="LICENSE"><strong>GNU GPL v3.0 only</strong></a></p>
      <p><sub>Version</sub><br><a href="VERSION.fr.md"><strong>0.8.0</strong></a><br><strong>RELEASE</strong></p>
      <p><a href="https://github.com/MrMybal/Cy3DView/releases/tag/v0.8.0"><strong>Télécharger</strong></a><br><sub>Windows x64</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">Cy3DView</h1>
<p align="center">Par <a href="https://github.com/MrMybal">Cyberalien</a></p>

Une **visionneuse de modèles 3D native** pour examiner maillages, matériaux PBR, animations, nuages de points et splats gaussiens. Convertissez une scène et générez des atlas UV grâce aux plugins. Inspirée de l'approche de CyImgView pour une visualisation rapide et extensible, avec sa propre implémentation C++/OpenGL.

> **0.8.0.** Installateurs Windows/Linux x64 et portables autonomes utilisent CyInstaller en mode GitHub explicite (HTTPS et SHA-256, sans signature de release). Export FBX et import USD restent expérimentaux. Consultez les [notes de version](VERSION.fr.md).

[![Cy3DView affiche le nœud turquoise fourni, l'explorateur et les informations du modèle](website/assets/screenshots/overview.webp)](website/assets/screenshots/overview.webp)

## Ouvrir, examiner, préparer

Déposez un modèle sur la fenêtre, choisissez-le dans l'explorateur ou utilisez **Ouvrir**. Orbitez et déplacez la vue avec la souris, naviguez avec **WASD ou ZQSD** et utilisez **Home** pour recadrer. Le panneau d'informations présente dimensions, géométrie et statistiques d'import. L'anglais est la langue par défaut ; le français peut être choisi immédiatement et mémorisé.

Le studio intégré affiche le PBR métal/rugosité avec normales, occlusion et émission. Examinez les animations : sélection de clip, lecture, boucle, timeline et squelette. Chargement en arrière-plan, progression animée, annulation et caches bornés facilitent la navigation ; les performances dépendent du modèle et du pilote.

**Exporter** convertit vers GLB, glTF + BIN, FBX binaire/ASCII, OBJ + MTL, STL ou PLY. **Outils → Atlas UV (xatlas)** génère les UV sur une copie indépendante de la scène, avec choix du canal, aperçu et annulation d'une étape. Exportez cette copie pour la conserver.

[![Le véritable panneau xatlas avec l'atlas généré du nœud](website/assets/screenshots/uv-atlas.webp)](website/assets/screenshots/uv-atlas.webp)

## Fonctions et formats

- **Lecteurs de maillages :** OBJ/MTL, FBX, glTF/GLB, STL, PLY, Collada, 3DS, 3MF et d'autres via Assimp. Le panneau Plugins liste les extensions compilées ; toutes les variantes ne sont pas prises en charge.
- **Points et splats :** nuages PLY/XYZ/PTS, `.splat` et PLY gaussiens. Sans harmoniques sphériques directionnelles avancées ni scènes dépassant la mémoire disponible.
- **Passerelles externes :** un `.blend` récent nécessite un Blender installé ; un mesh `.uasset` Unreal non cuit demande l'Unreal Editor correspondant, son projet et ses dépendances.
- **PBR et animation :** UV0/UV1, transformations de textures, modes alpha, clips et skinning pris en charge. Morph targets, tangentes CUBICSPLINE exactes et lobes PBR avancés ne sont pas conservés.
- **Conversion :** privilégiez GLB pour le PBR. FBX simplifie les matériaux en Phong ; OBJ/STL/PLY omettent l'animation. L'export ne reconstitue pas les données écartées à l'import.
- **Extensions :** ABI d'import 3, ABI d'export/outil 1, modules natifs chargés à la demande et en-têtes SDK. Utilisez des plugins de confiance ; ils s'exécutent dans l'application.

---

## Installation

Ouvrez la [release 0.8.0](https://github.com/MrMybal/Cy3DView/releases/tag/v0.8.0). OpenGL 3.3 core est requis. Les binaires Linux ciblent Ubuntu 24.04 x64 / glibc 2.39+ ; macOS reste compilable depuis les sources.

| Plateforme | Installation | Portable autonome |
| --- | --- | --- |
| Windows x64 | [EXE hors ligne](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-win-x64-setup.exe) | [ZIP complet](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-win-x64-portable.zip) |
| Linux x64 | [RUN par utilisateur](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-linux-x64-setup.run) · [DEB système](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-linux-x64.deb) | [ZIP complet](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-linux-x64-portable.zip) |

Lancez le setup hors ligne dans une destination vide ou extrayez entièrement le ZIP portable dans un dossier accessible en écriture. Gardez `plugins/`, `_cyinstall/` et l'updater fourni ensemble. L'édition portable se met à jour directement et reste autonome après déplacement du dossier complet. Le `*-portable-payload.zip` sert à l'updater, pas à la première installation.

Les paquets 0.8.0 corrigés réutilisent les binaires applicatifs validés. Les nouvelles installations Windows/.run proposent **Cy3DView**, avec le même dossier parent et un emplacement personnalisable ; Program Files n'est pas imposé. Les installations existantes gardent leur chemin enregistré. Pour en déplacer une, suivez la [désinstallation/réinstallation contrôlée](docs/CYINSTALLER.md#installation-directory) avec sauvegarde indépendante des données. Ne renommez pas le dossier installé et ne modifiez pas son enregistrement. Une destination occupée par l'ancienne application doit d'abord être libérée par sa procédure prise en charge de désinstallation/migration.

Le logiciel et son updater utilisent GitHub/HTTPS/SHA-256 **sans signature Ed25519**. Préférences et plugins supplémentaires sont conservés. Une ancienne version 0.6.0 demande un premier setup ou une archive dans un dossier distinct. Les installations locales 0.7.0 signées ne peuvent pas abaisser leur politique de confiance par mise à jour ordinaire : suivez le [guide de migration](docs/CYINSTALLER.md). Le .deb utilise APT pour installer un paquet local GitHub vérifié, sans ajouter de dépôt éditeur. Consultez le [guide Linux](docs/LINUX.md).

## Sources, compilation et bibliothèques nécessaires

C++20, CMake 3.24+, Python 3 et Ninja sont nécessaires. Windows utilise les outils C++ de Visual Studio 2022. Linux nécessite aussi les bibliothèques de développement X11/OpenGL ; macOS utilise les outils Xcode et OpenGL système, déprécié par Apple.

```sh
git clone https://github.com/MrMybal/Cy3DView.git
cd Cy3DView
```

Sous Windows :

```powershell
.\build.ps1
```

Sous Linux :

```sh
cmake -S . -B build/Release -G Ninja -DCMAKE_BUILD_TYPE=Release -DGLFW_BUILD_WAYLAND=OFF
cmake --build build/Release --parallel
```

Utilisez les mêmes commandes sous macOS sans l'option Wayland. Lancez `build/Release/bin/Cy3DView` (`Cy3DView.exe` sous Windows). CMake récupère les dépendances épinglées et vérifie leur SHA-256 ; `python tools/fetch_deps.py` peut préparer des copies locales. Les références développeur décrivent les [plugins d'import](docs/PLUGIN_API.md), les [extensions](docs/PLUGIN_EXTENSIONS.md), la [conversion](docs/EXPORTING.md) et les [performances](docs/PERFORMANCE.md).

### Documentation et showcase

Node.js 22+ sert uniquement à générer la documentation et la présentation :

```sh
npm ci --prefix .CyDocBuild
node website/build.mjs
node website/preview.mjs
```

L'aperçu est disponible sur `http://127.0.0.1:4173/Cy3DView/`. Les entrées générées sont `dist/website/index.html` et `Documentation/Documentation.html` ; leurs ressources sont locales. La présentation contient tout le manuel dans `manual/`. Consultez les [instructions de génération et d'aperçu](website/README.md) et la [rédaction du manuel](.CyDocBuild/README.md). Ces commandes n'hébergent ni ne publient le résultat.

`tools/package.ps1` régénère le manuel avant la création du paquet. Une fois celui-ci généré, `cmake --install` inclut `Documentation/` dans les futurs paquets. La release propose aussi le [manuel hors ligne en ZIP autonome](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-Documentation.zip) : extrayez-le entièrement et ouvrez `Documentation.html`.

Le manuel utilise **CyDoc 0.2.0**, épinglé sur [9837f81](https://github.com/MrMybal/CyDoc/commit/9837f815cdaa67e3206f68e15d04f4700f040dbf). Ouvrez directement `Documentation/Documentation.html` pour les éditions anglaise et française complètes, l'arbre thématique, les parcours guidés, la recherche, les illustrations et les diagnostics. Commencez par le [tutoriel du premier modèle](Documentation/Documentation.html#/fr/quickstart/open), l'[atlas UV](Documentation/Documentation.html#/fr/uv-atlas/generate) ou le [dépannage](Documentation/Documentation.html#/fr/troubleshooting/opening). Distribuez tout le dossier `Documentation/` ; les consignes IA restent dans son fichier séparé `DocAI.md`.

Pour générer et vérifier uniquement le manuel hors ligne :

```sh
npm run check --prefix .CyDocBuild
```

---

## Licence

Cy3DView est distribué sous **[GNU GPL version 3 uniquement](LICENSE)** (`GPL-3.0-only`), sans garantie. Consultez [NOTICE](NOTICE) pour les crédits. Les licences des dépendances s'appliquent séparément.

### Bibliothèques tierces

| Bibliothèque · source | Licence · conditions | Usage / périmètre |
| --- | --- | --- |
| [GLFW](https://github.com/glfw/glfw) | [zlib/libpng](docs/THIRD_PARTY.md) | Fenêtres et contexte OpenGL |
| [Dear ImGui](https://github.com/ocornut/imgui) | [MIT](docs/THIRD_PARTY.md) | Interface native |
| [Assimp](https://github.com/assimp/assimp) | [BSD-3-Clause + notices](docs/THIRD_PARTY.md) | Plugins d’import et d’export |
| [tinyusdz](https://github.com/lighttransport/tinyusdz) | [Apache-2.0 + notices](docs/THIRD_PARTY.md) | Import USD expérimental |
| [stb](https://github.com/nothings/stb) | [MIT / public domain](docs/THIRD_PARTY.md) | Images et captures |
| [GLAD](https://github.com/Dav1dde/glad) | [MIT / Apache-2.0](docs/THIRD_PARTY.md) | Chargement OpenGL |
| [xatlas](https://github.com/jpcy/xatlas) | [MIT](docs/THIRD_PARTY.md) | Plugin d’atlas UV |
| [RapidJSON](https://github.com/Tencent/rapidjson) | [MIT](docs/THIRD_PARTY.md) | Métadonnées et passerelles |
| [CyInstaller (sources privées)](https://github.com/MrMybal/CyInstaller) | [MIT](docs/CYINSTALLER_LICENSE.txt) | Installer / updater |
| [CyDoc](https://github.com/MrMybal/CyDoc) | [MIT](docs/THIRD_PARTY.md) | Compilateur documentaire et lecteur HTML |

Ce tableau est un index ; conservez les [notices tierces complètes](docs/THIRD_PARTY.md) livrées avec le logiciel. Blender et Unreal Editor sont facultatifs et externes. CyDoc ne change pas la licence GPL de l'application.

## Références

- [Notes et limites de version](VERSION.fr.md) · [Historique](docs/CHANGELOG.md)
- [Générer la présentation et le manuel](website/README.md)
- [Dépôt](https://github.com/MrMybal/Cy3DView) · [Signaler un problème](https://github.com/MrMybal/Cy3DView/issues)
