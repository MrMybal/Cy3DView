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
      <p><sub>Version</sub><br><a href="VERSION.fr.md"><strong>0.6.0</strong></a><br><strong>VERSION DISPONIBLE</strong></p>
      <p><a href="https://github.com/MrMybal/Cy3DView/releases/tag/v0.6.0"><strong>Télécharger</strong></a><br><sub>Windows x64</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">Cy3DView</h1>
<p align="center">Par <a href="https://github.com/MrMybal">Cyberalien</a></p>

Une **visionneuse de modèles 3D native** pour examiner maillages, matériaux PBR, animations, nuages de points et splats gaussiens. Convertissez une scène et générez des atlas UV grâce aux plugins. Inspirée de l'approche de CyImgView pour une visualisation rapide et extensible, avec sa propre implémentation C++/OpenGL.

> **0.6.0 · Version Windows disponible.** L'export FBX et l'import USD sont expérimentaux. Consultez les [notes et limites de version](VERSION.fr.md). La présentation locale et le manuel HTML ci-dessus sont générés avec la [compilation documentaire](#documentation-et-showcase).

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

Les paquets 0.6.0 publiés concernent **Windows x64**. Un pilote **OpenGL 3.3 core** est requis. Linux/macOS sont compilables depuis les sources ; aucun installeur natif correspondant n'accompagne cette version.

1. Téléchargez l'[installeur Windows](https://github.com/MrMybal/Cy3DView/releases/download/v0.6.0/Cy3DView-0.6.0-win64-setup.exe) ou le [ZIP portable](https://github.com/MrMybal/Cy3DView/releases/download/v0.6.0/Cy3DView-0.6.0-win64.zip).
2. Lancez l'installeur anglais/français par utilisateur ou extrayez tout le ZIP. Conservez `plugins/` à côté de `Cy3DView.exe`.
3. Démarrez Cy3DView et ouvrez un modèle ou un exemple de `samples/`.

**Mises à jour → Rechercher une mise à jour** consulte GitHub manuellement. Les téléchargements Windows sont vérifiés par taille et SHA-256 avant ouverture de l'installeur. Les mises à niveau conservent préférences et plugins supplémentaires. La visualisation ne demande ni compte ni connexion.

## Sources, compilation et bibliothèques nécessaires

C++20, CMake 3.24+, Python 3 et Ninja sont nécessaires. Windows utilise les outils C++ de Visual Studio 2022. Linux nécessite aussi les bibliothèques de développement X11/OpenGL et libcurl ; macOS utilise les outils Xcode et OpenGL système, déprécié par Apple.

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

`tools/package.ps1` régénère le manuel avant la création du paquet. Une fois celui-ci généré, `cmake --install` inclut `Documentation/` dans les futurs paquets. Les téléchargements 0.6.0 déjà publiés restent inchangés.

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
| [libcurl](https://curl.se) | [curl](docs/THIRD_PARTY.md) | HTTPS système Linux/macOS |
| [Inno Setup](https://jrsoftware.org/isinfo.php) | [Inno Setup](docs/THIRD_PARTY.md) | Création et composants de l’installeur Windows |
| [CyDoc](https://github.com/MrMybal/CyDoc) | [MIT](docs/THIRD_PARTY.md) | Compilateur documentaire et lecteur HTML |

Ce tableau est un index ; conservez les [notices tierces complètes](docs/THIRD_PARTY.md) livrées avec le logiciel. Blender et Unreal Editor sont facultatifs et externes. CyDoc ne change pas la licence GPL de l'application.

## Références

- [Notes et limites 0.6.0](VERSION.fr.md) · [Historique](docs/CHANGELOG.md)
- [Générer la présentation et le manuel](website/README.md)
- [Dépôt](https://github.com/MrMybal/Cy3DView) · [Signaler un problème](https://github.com/MrMybal/Cy3DView/issues)
