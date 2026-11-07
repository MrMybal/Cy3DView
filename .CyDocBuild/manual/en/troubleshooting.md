---
id: troubleshooting
title: Troubleshooting and limits
description: Diagnose opening, rendering, conversion and plugin problems.
section: Reference
order: 32
revision: 1
---

## A model does not open {#opening}

Read the diagnostic above the viewport. Check that the extension appears in **Plugins**, the file is complete, and its external textures/BIN/MTL files remain available. A listed extension can still contain an unsupported variant. Try a supplied sample to distinguish an application problem from a model problem.

For `.blend`, verify the installed Blender executable or `CY3D_BLENDER`. For `.uasset`, check the matching Unreal Editor, `.uproject`, uncooked mesh and Content dependencies. See [adapter requirements](doc:formats#bridges). Long first conversions are expected; the loading banner remains animated and **Cancel** stops the request.

## Rendering or conversion differs {#rendering}

Use **Home** to reframe. Confirm OpenGL 3.3 core driver support if the app cannot create a window. Verify texture paths and enable **Textures** and **Normal maps**. Consult [PBR limits](doc:materials#limits), [animation limits](doc:animation#playback) and the [export table](doc:export#formats) before reporting a mismatch. Export cannot recover information already discarded during import.

Very large scenes may exceed available memory. CPU, GPU and conversion caches are bounded, but the active scene, staging data and importer workspace also consume memory. There is no out-of-core streaming. The performance numbers shown in the interface describe the current model and machine, not a general speed guarantee.

## Ask for help {#report}

Use the project's GitHub issue tracker. Include the application version, operating system, graphics driver, file format, diagnostic and short reproduction steps. Attach a minimal redistributable sample when possible. Remove personal paths, private assets and credentials before sharing logs or captures. No curated bug-by-bug list is published with 0.6.0; documented limitations are not a claim that there are no bugs.
