---
id: troubleshooting
title: Troubleshooting and limits
description: Diagnose opening, rendering, conversion and plugin problems.
section: Help
order: 32
revision: 3
kind: guide
previous: updates
next: license
---

## A model does not open {#opening}

Start with the diagnostic above the viewport, then open `samples/pbr_studio.gltf`. This separates a general application problem from a problem with your file.

| Symptom | Check and remedy | Expected result |
| --- | --- | --- |
| A supplied sample also fails | Keep `plugins/` beside the executable; check **Plugins** and the diagnostic. If no window opens, check the OpenGL 3.3 core driver. | The supplied sample loads before you retry your own file. |
| Only your file fails | Check the extension in **Plugins**, the file's completeness and its BIN/MTL/image dependencies. A listed extension may still contain an unsupported variant. | The scene opens, or its diagnostic identifies the unsupported data. |
| Textures are missing | Restore their relative paths and enable **Textures**. | Images appear on the model; otherwise check [material limits](doc:materials#limits). |
| Blender or Unreal conversion fails | Check the matching external program and the [adapter requirements](doc:formats#bridges). | Conversion completes and the imported scene appears. |

For `.blend`, verify the installed Blender executable or `CY3D_BLENDER`. For `.uasset`, check the matching Unreal Editor, `.uproject`, uncooked mesh and Content dependencies. See [adapter requirements](doc:formats#bridges). Long first conversions are expected; the loading banner remains animated and **Cancel** stops the request.

## Rendering or conversion differs {#rendering}

| Symptom | Check and remedy | Expected result |
| --- | --- | --- |
| The viewport is empty after loading | Press **Home**; zoom out for animation that moves beyond the initial frame. | The object returns to view. |
| Materials look different | Enable **Textures** and **Normal maps**, restore image paths and compare [PBR limits](doc:materials#limits). | Supported maps appear; unsupported material features remain different. |
| Animation is missing from an export | Check the [animation limits](doc:animation#playback) and [export table](doc:export#formats). Use GLB/glTF for supported clips and skin. | Retained clips play when you reopen the exported file. OBJ/STL/PLY remain static. |
| Export cannot write its output | Read the diagnostic, choose a writable folder and review replacement prompts. Keep related output files together. | The export completes and its saved scene can be reopened. |

Export cannot recover information already discarded during import. Geometry export uses the rest pose rather than baking the current timeline frame.

Very large scenes may exceed available memory. CPU, GPU and conversion caches are bounded, but the active scene, staging data and importer workspace also consume memory. There is no out-of-core streaming. The performance numbers shown in the interface describe the current model and machine, not a general speed guarantee.

## Updates or plugins are unavailable {#updates-plugins}

If an update check fails, read its status and distinguish a cached/offline result from a fresh check. For a missing or damaged installed engine, use the trusted offline setup/repair indicated by [CyInstaller](doc:updates#recovery). A complete 0.8.0 portable archive already includes its own engine. If an older or incomplete portable folder lacks `_cyinstall/`, extract the trusted complete archive separately and transfer preferences/additional plugins using the [migration guide](doc:updates#access).

If a plugin does not appear, close the application, check its library/manifest pair, OS, architecture and ABI, then restart. See [plugin installation](doc:plugins#install). Success means its formats or actions appear in the corresponding panel.

## Choose a diagnostic path {#diagnostic}

Try the sample first. If it also fails, check the installation and graphics driver. If only your model fails, check its format and dependencies, then any external adapter. The graph links to these checks; **Explore graph** enables movement and zoom. Its **Text view** offers the same nodes and links without manipulating the canvas.

```graph
{"id":"opening-diagnostic","title":"Find the cause of an opening failure","controls":"minimal","nodes":[{"id":"sample","title":"Try the PBR sample","description":"Open samples/pbr_studio.gltf and read the diagnostic. Does it load?","x":0,"y":120,"outputs":[{"id":"fails","label":"Sample fails","type":"exec"},{"id":"works","label":"Sample loads","type":"exec"}],"link":"doc:troubleshooting#opening"},{"id":"graphics","title":"Installation and driver","description":"Keep the complete plugin folder. Check OpenGL 3.3 core support if the window cannot open.","x":330,"y":0,"inputs":[{"id":"in","label":"Sample fails","type":"exec"}],"link":"doc:troubleshooting#rendering"},{"id":"dependencies","title":"Model and dependencies","description":"Check the supported variant and the model's BIN, MTL and image files.","x":330,"y":220,"inputs":[{"id":"in","label":"Sample loads","type":"exec"}],"outputs":[{"id":"bridge","label":"External format","type":"exec"},{"id":"unresolved","label":"Still fails","type":"exec"}],"link":"doc:formats#mesh"},{"id":"bridge","title":"Blender or Unreal","description":"Check the matching installed application, project and uncooked asset dependencies.","x":660,"y":120,"inputs":[{"id":"in","label":"External format","type":"exec"}],"link":"doc:formats#bridges"},{"id":"report","title":"Prepare a help request","description":"Include version, driver, diagnostic and a minimal redistributable sample.","x":660,"y":340,"inputs":[{"id":"in","label":"Still fails","type":"exec"}],"link":"doc:troubleshooting#report"}],"links":[{"from":["sample","fails"],"to":["graphics","in"]},{"from":["sample","works"],"to":["dependencies","in"]},{"from":["dependencies","bridge"],"to":["bridge","in"]},{"from":["dependencies","unresolved"],"to":["report","in"]}]}
```

## Ask for help {#report}

Use the project's [issue tracker](https://github.com/MrMybal/Cy3DView/issues). Include the application version, operating system, graphics driver, file format, diagnostic and short reproduction steps. State whether the supplied sample opens. Attach a minimal redistributable sample when possible. Remove personal paths, private assets and credentials before sharing logs or captures.
