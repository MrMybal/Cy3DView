---
id: plugins
title: Plugins and extensions
description: Install readers, exporters and small editing tools.
section: Reference
order: 30
revision: 2
kind: guide
previous: export
next: updates
---

## Install a plugin {#install}

Close Cy3DView. Place the plugin library and its manifest in the `plugins` directory beside the application, then restart. Use a build matching your operating system and CPU architecture. **Plugins** shows import readers and their formats; extension actions appear under **Export** and **Tools**.

Import readers use ABI **3** and `.cy3d` manifests. Exporters and tools use extension ABI **1** and `.cy3dx` manifests. A library can implement both interfaces. Modules load only when their functions are needed. A format name is not a guarantee that every variant is supported.

Native plugins run inside Cy3DView and are not sandboxed. Install modules from sources you trust. Blender and Unreal adapters additionally require their corresponding external applications; installing the adapter does not install those programs.

## For extension authors {#developers}

The distribution includes SDK headers in `sdk/`. In the source tree, `include/cy3d_plugin.h` defines imports and `include/cy3d_extension.h` defines exports/tools. Return plugin-owned scenes with a matching release callback; never transfer C++ containers or ImGui objects across the boundary.

Export and tool processing run on a worker with progress and cancellation callbacks. Tool panels use host-provided controls and receive the active language. The supplied `plugins/export` and `plugins/xatlas` implementations demonstrate both roles. Detailed contracts are maintained in `docs/PLUGIN_API.md` and `docs/PLUGIN_EXTENSIONS.md` in the source/package; those files are developer references, separate from this user manual.
