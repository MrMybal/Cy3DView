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
      <p><sub>Version</sub><br><a href="VERSION.md"><strong>0.6.0</strong></a><br><strong>RELEASE AVAILABLE</strong></p>
      <p><a href="https://github.com/MrMybal/Cy3DView/releases/tag/v0.6.0"><strong>Download</strong></a><br><sub>Windows x64</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">Cy3DView</h1>
<p align="center">By <a href="https://github.com/MrMybal">Cyberalien</a></p>

A native **3D model viewer** for inspecting meshes, PBR materials, animations, point clouds and Gaussian splats. Convert a loaded scene and generate UV atlases through plugins. Inspired by CyImgView's approach to fast, extensible viewing, with its own C++/OpenGL implementation.

> **0.6.0 · Windows release available.** FBX export and USD import are experimental. Read the [version notes and limits](VERSION.md). The local showcase and HTML manual above are generated with the [documentation build](#documentation-and-showcase).

[![Cy3DView displaying the supplied turquoise knot, explorer and model information](website/assets/screenshots/overview.webp)](website/assets/screenshots/overview.webp)

## Open, inspect, prepare

Drop a model onto the window, select it in the folder explorer or choose **Open**. Orbit and pan with the mouse, move with **WASD or ZQSD**, and press **Home** to frame the object. The information panel shows dimensions, geometry and import statistics. English is the default; the French interface can be selected immediately and remembered.

The built-in studio renders metallic/roughness PBR with normal, occlusion and emission maps. Inspect animations with clip selection, playback, looping, timeline and skeleton display. Background loading, animated progress, cancellation and bounded caches keep navigation responsive; actual performance depends on the model and driver.

**Export** converts to GLB, glTF + BIN, FBX binary/ASCII, OBJ + MTL, STL or PLY. **Tools → UV atlas (xatlas)** generates UVs on an independent scene copy, with channel selection, preview and one-step undo. Export the modified copy to keep it.

[![The real xatlas panel with its generated knot atlas](website/assets/screenshots/uv-atlas.webp)](website/assets/screenshots/uv-atlas.webp)

## Features and formats

- **Mesh readers:** OBJ/MTL, FBX, glTF/GLB, STL, PLY, Collada, 3DS, 3MF and more through Assimp. The Plugins panel lists the compiled extensions; not every format variant is supported.
- **Points and splats:** PLY/XYZ/PTS point clouds, Gaussian `.splat` and Gaussian PLY. No higher-order directional SH or out-of-core streaming.
- **External adapters:** recent `.blend` requires an installed Blender; uncooked Unreal `.uasset` meshes require the matching Unreal Editor, project and dependencies.
- **PBR and animation:** UV0/UV1, texture transforms, alpha modes, supported clips and skinning. Morph targets, exact CUBICSPLINE tangents and advanced PBR lobes are not retained.
- **Conversion:** GLB is preferred for PBR exchange. FBX has simplified Phong materials; OBJ/STL/PLY omit animation. Export cannot reconstruct data discarded on import.
- **Extensions:** import ABI 3, export/tool ABI 1, lazy-loaded native modules and SDK headers. Use trusted plugins; they run inside the application.

---

## Installation

The published 0.6.0 packages are **Windows x64**. An **OpenGL 3.3 core** driver is required. Linux/macOS can be built from source; no native installers for them are attached to this release.

1. Download the [Windows installer](https://github.com/MrMybal/Cy3DView/releases/download/v0.6.0/Cy3DView-0.6.0-win64-setup.exe) or [portable ZIP](https://github.com/MrMybal/Cy3DView/releases/download/v0.6.0/Cy3DView-0.6.0-win64.zip).
2. Run the English/French per-user installer, or extract the entire ZIP. Keep `plugins/` beside `Cy3DView.exe`.
3. Start Cy3DView and open your model or an example in `samples/`.

**Updates → Check for updates** checks GitHub manually. Windows downloads are verified by size and SHA-256 before opening the installer. Upgrades preserve preferences and additional plugins. Viewing models does not require an account or connection.

## Source, build and required libraries

C++20, CMake 3.24+, Python 3 and Ninja are required. Windows uses the Visual Studio 2022 C++ workload. Linux additionally needs X11/OpenGL and libcurl development packages; macOS uses Xcode tools and system OpenGL, which Apple has deprecated.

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

`tools/package.ps1` regenerates the manual before packaging. After generation, `cmake --install` includes `Documentation/` in future application packages. Previously published 0.6.0 downloads are unchanged.

---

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
| [libcurl](https://curl.se) | [curl](docs/THIRD_PARTY.md) | System HTTPS on Linux/macOS |
| [Inno Setup](https://jrsoftware.org/isinfo.php) | [Inno Setup](docs/THIRD_PARTY.md) | Windows installer build and components |
| [CyDoc](https://github.com/MrMybal/CyDoc) | [MIT](docs/THIRD_PARTY.md) | Documentation compiler and HTML reader |

This table is an index; retain the [complete third-party notices](docs/THIRD_PARTY.md) shipped with the program. Blender and Unreal Editor are optional external applications. CyDoc does not change the application's GPL license.

## References

- [0.6.0 notes and limits](VERSION.md) · [Full history, French](docs/CHANGELOG.md)
- [Build the showcase and manual](website/README.md)
- [Repository](https://github.com/MrMybal/Cy3DView) · [Report an issue](https://github.com/MrMybal/Cy3DView/issues)
