<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="dist/website/index.html?lang=en">Local showcase</a><br>
      <a href="Documentation/Documentation.html#/en/overview">Offline manual</a><br>
      <a href="https://github.com/MrMybal/Cy3DView">GitHub</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <img src="assets/logo-256.png" alt="Cy3DView" width="128" height="128">
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Application license</sub><br><a href="LICENSE"><strong>GNU GPL v3.0 only</strong></a></p>
      <p><sub>Version</sub><br><a href="VERSION.md"><strong>0.8.0</strong></a><br><strong>RELEASE</strong></p>
      <p><a href="https://github.com/MrMybal/Cy3DView/releases/tag/v0.8.0"><strong>Download</strong></a><br><sub>Windows x64</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">Cy3DView</h1>
<p align="center">By <a href="https://github.com/MrMybal">Cyberalien</a></p>

A native **3D model viewer** for inspecting meshes, PBR materials, animations, point clouds and Gaussian splats. Convert a loaded scene and generate UV atlases through plugins. Inspired by CyImgView's approach to fast, extensible viewing, with its own C++/OpenGL implementation.

> **0.8.0.** Windows/Linux x64 installers and autonomous portable editions use CyInstaller in explicit GitHub mode (HTTPS and SHA-256, without release signatures). FBX export and USD import remain experimental. Read the [version notes](VERSION.md).

[![Cy3DView displaying the supplied turquoise knot, explorer and model information](website/assets/screenshots/overview.webp)](website/assets/screenshots/overview.webp)

## Open, inspect, prepare

Drop a model onto the window, select it in the folder explorer or choose **Open**. Orbit and pan with the mouse, move with **WASD or ZQSD**, and press **Home** to frame the object. The information panel shows dimensions, geometry and import statistics. English is the default; the French interface can be selected immediately and remembered.

The built-in studio renders metallic/roughness PBR with normal, occlusion and emission maps. Inspect animations with clip selection, playback, looping, timeline and skeleton display. Background loading, animated progress, cancellation and bounded caches keep navigation responsive; actual performance depends on the model and driver.

**Export** converts to GLB, glTF + BIN, FBX binary/ASCII, OBJ + MTL, STL or PLY. **Tools → UV atlas (xatlas)** generates UVs on an independent scene copy, with channel selection, preview and one-step undo. Export the modified copy to keep it.

[![The real xatlas panel with its generated knot atlas](website/assets/screenshots/uv-atlas.webp)](website/assets/screenshots/uv-atlas.webp)

<a id="conversion-et-outils"></a>
<a id="fonctions-disponibles"></a>

## Features and formats

- **Mesh readers:** OBJ/MTL, FBX, glTF/GLB, STL, PLY, Collada, 3DS, 3MF and more through Assimp. The Plugins panel lists the compiled extensions; not every format variant is supported.
- **Points and splats:** PLY/XYZ/PTS point clouds, Gaussian `.splat` and Gaussian PLY. No higher-order directional SH or out-of-core streaming.
- **External adapters:** recent `.blend` requires an installed Blender; uncooked Unreal `.uasset` meshes require the matching Unreal Editor, project and dependencies.
- **PBR and animation:** UV0/UV1, texture transforms, alpha modes, supported clips and skinning. Morph targets, exact CUBICSPLINE tangents and advanced PBR lobes are not retained.
- **Conversion:** GLB is preferred for PBR exchange. FBX has simplified Phong materials; OBJ/STL/PLY omit animation. Export cannot reconstruct data discarded on import.
- **Extensions:** import ABI 3, export/tool ABI 1, lazy-loaded native modules and SDK headers. Use trusted plugins; they run inside the application.

---

<a id="lancer"></a>

## Installation

Open the [0.8.0 release](https://github.com/MrMybal/Cy3DView/releases/tag/v0.8.0). OpenGL 3.3 core is required. Linux binaries target Ubuntu 24.04 x64 / glibc 2.39+; macOS remains a source build.

| Platform | Installed | Autonomous portable |
| --- | --- | --- |
| Windows x64 | [Offline EXE](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-win-x64-setup.exe) | [Complete ZIP](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-win-x64-portable.zip) |
| Linux x64 | [Per-user RUN](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-linux-x64-setup.run) · [System DEB](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-linux-x64.deb) | [Complete ZIP](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-linux-x64-portable.zip) |

Run the offline setup in an empty destination, or extract the complete portable ZIP into a writable folder. Keep `plugins/`, `_cyinstall/` and the bundled updater together. The portable edition updates itself and remains autonomous after moving its entire folder. `*-portable-payload.zip` is for the updater, not initial installation.

The corrected 0.8.0 packages reuse the validated application binaries. New Windows/.run installations propose **Cy3DView**, with the same parent directory and a custom-folder choice; Program Files is not required. Existing installations keep their registered path. To move one, use the [controlled uninstall/reinstall procedure](docs/CYINSTALLER.md#installation-directory) with an independent data backup. Do not rename an installed folder or edit its registration. An occupied legacy destination must be made available through its supported uninstall/migration first.

The application and its bundled updater use GitHub/HTTPS/SHA-256 with **no Ed25519 signature**. Preferences and additional plugins are preserved. Legacy 0.6.0 users need a first setup/archive in a distinct folder. Local signed 0.7.0 installations cannot downgrade their trust policy through ordinary updates; use the [migration guide](docs/CYINSTALLER.md). The .deb uses APT to install a verified local GitHub package and adds no publisher repository. See the [Linux guide](docs/LINUX.md).

<a id="compiler"></a>
<a id="vérifier-et-mesurer"></a>
<a id="distribuer"></a>

## Source, build and required libraries

C++20, CMake 3.24+, Python 3 and Ninja are required. Windows uses the Visual Studio 2022 C++ workload. Linux additionally needs X11/OpenGL development packages; macOS uses Xcode tools and system OpenGL, which Apple has deprecated.

```sh
git clone https://github.com/MrMybal/Cy3DView.git
cd Cy3DView
```

On Windows:

```powershell
.\build.ps1
```

On Linux:

```sh
cmake -S . -B build/Release -G Ninja -DCMAKE_BUILD_TYPE=Release -DGLFW_BUILD_WAYLAND=OFF
cmake --build build/Release --parallel
```

Use the same commands on macOS without the Wayland option. Run `build/Release/bin/Cy3DView` (`Cy3DView.exe` on Windows). CMake retrieves pinned dependencies with SHA-256 verification; `python tools/fetch_deps.py` can prepare local copies. Developer references cover [import plugins](docs/PLUGIN_API.md), [extensions](docs/PLUGIN_EXTENSIONS.md), [conversion](docs/EXPORTING.md) and [performance](docs/PERFORMANCE.md).

### Documentation and showcase

Node.js 22+ is needed only to build documentation and the showcase:

```sh
npm ci --prefix .CyDocBuild
node website/build.mjs
node website/preview.mjs
```

The preview serves `http://127.0.0.1:4173/Cy3DView/`. The generated entries are `dist/website/index.html` and `Documentation/Documentation.html`; both use local assets. The showcase includes the complete manual under `manual/`. See [build and preview instructions](website/README.md) and [manual authoring](.CyDocBuild/README.md). No hosting or deployment is performed by these commands.

`tools/package.ps1` regenerates the manual before packaging. After generation, `cmake --install` includes `Documentation/` in future application packages. The release also offers a [standalone offline manual ZIP](https://github.com/MrMybal/Cy3DView/releases/download/v0.8.0/Cy3DView-0.8.0-Documentation.zip): extract it completely and open `Documentation.html`.

The manual uses **CyDoc 0.2.0**, pinned to [9837f81](https://github.com/MrMybal/CyDoc/commit/9837f815cdaa67e3206f68e15d04f4700f040dbf). Open `Documentation/Documentation.html` directly for complete English/French editions, a topic tree, guided reading paths, search, illustrations and diagnostics. Start with the [first-model tutorial](Documentation/Documentation.html#/en/quickstart/open), [UV atlas](Documentation/Documentation.html#/en/uv-atlas/generate), or [troubleshooting](Documentation/Documentation.html#/en/troubleshooting/opening). Ship the complete `Documentation/` directory; assistant guidance remains in its separate `DocAI.md` sidecar.

To generate and verify only the offline manual:

```sh
npm run check --prefix .CyDocBuild
```

---

<a id="licence"></a>

## License

Cy3DView is distributed under **[GNU GPL version 3 only](LICENSE)** (`GPL-3.0-only`), without warranty. See [NOTICE](NOTICE) for attribution. Dependency licenses apply separately.

### Third-party libraries

| Library · source | License · terms | Use / scope |
| --- | --- | --- |
| [GLFW](https://github.com/glfw/glfw) | [zlib/libpng](docs/THIRD_PARTY.md) | Windows and OpenGL context |
| [Dear ImGui](https://github.com/ocornut/imgui) | [MIT](docs/THIRD_PARTY.md) | Native interface |
| [Assimp](https://github.com/assimp/assimp) | [BSD-3-Clause + notices](docs/THIRD_PARTY.md) | Import and export plugins |
| [tinyusdz](https://github.com/lighttransport/tinyusdz) | [Apache-2.0 + notices](docs/THIRD_PARTY.md) | Experimental USD import |
| [stb](https://github.com/nothings/stb) | [MIT / public domain](docs/THIRD_PARTY.md) | Images and screenshots |
| [GLAD](https://github.com/Dav1dde/glad) | [MIT / Apache-2.0](docs/THIRD_PARTY.md) | OpenGL loading |
| [xatlas](https://github.com/jpcy/xatlas) | [MIT](docs/THIRD_PARTY.md) | UV atlas plugin |
| [RapidJSON](https://github.com/Tencent/rapidjson) | [MIT](docs/THIRD_PARTY.md) | Metadata and adapters |
| [CyInstaller (private source)](https://github.com/MrMybal/CyInstaller) | [MIT](docs/CYINSTALLER_LICENSE.txt) | Installer / updater |
| [CyDoc](https://github.com/MrMybal/CyDoc) | [MIT](docs/THIRD_PARTY.md) | Documentation compiler and HTML reader |

This table is an index; retain the [complete third-party notices](docs/THIRD_PARTY.md) shipped with the program. Blender and Unreal Editor are optional external applications. CyDoc does not change the application's GPL license.

## References

- [Version notes and limits](VERSION.md) · [Full history, French](docs/CHANGELOG.md)
- [Build the showcase and manual](website/README.md)
- [Repository](https://github.com/MrMybal/Cy3DView) · [Report an issue](https://github.com/MrMybal/Cy3DView/issues)
