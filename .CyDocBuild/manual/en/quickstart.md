---
id: quickstart
title: Your first inspection and conversion
description: Open the PBR sample, inspect its surface and export a GLB copy.
section: Start here
parent: overview
order: 2
revision: 1
previous: installation#start
next: navigation#camera
kind: guide
---

The goal is to inspect a supplied model and save a converted copy you can reopen. You need a working [installation](doc:installation#install), its `samples/` folder and a writable destination for your export. The example uses `samples/pbr_studio.gltf`; keep your own model for a second attempt.

## Open and inspect the sample {#open}

```steps
{"items":[{"title":"Open the supplied scene","body":"Choose **Open** and select `samples/pbr_studio.gltf` from the application folder. Wait for the loading banner to finish.","result":"A group of sample spheres appears. The right panel reports geometry and dimensions.","troubleshooting":"If nothing opens, read the diagnostic and check the [opening checklist](doc:troubleshooting#opening). Keep the complete application folder, including `plugins/`."},{"title":"Frame and move around it","body":"Press **Home**, drag with the left mouse button to orbit, and use the wheel to zoom.","result":"The spheres remain framed while you inspect them from another angle.","troubleshooting":"Press **Home** again if you lose the model. See the [camera controls](doc:navigation#camera)."},{"title":"Compare material responses","body":"Choose **PBR materials** in the right panel. Change studio-light rotation and compare smooth, rough, metallic and nonmetallic spheres.","result":"Highlights and reflections change across the surfaces as the lighting rotates.","troubleshooting":"Check the [material controls and limits](doc:materials#studio) if surfaces appear flat or textures are missing."}]}
```

## Export and reopen a copy {#convert}

```steps
{"items":[{"title":"Save a GLB copy","body":"Choose **Export**, select **GLB** and a writable destination outside `samples/`, such as `my-pbr-copy.glb`. Read any warnings and start the export.","result":"The export completes and the destination GLB exists. The source glTF is unchanged.","troubleshooting":"For replacement prompts, cancel and choose a new filename if you want to keep the existing output. See [conversion](doc:export#convert)."},{"title":"Reopen the exported file","body":"Open `my-pbr-copy.glb`. Compare the geometry and materials with the sample.","result":"The converted scene loads with the supported PBR materials. You have checked the saved file, not just the scene in memory.","troubleshooting":"For a mismatch, compare the [retained-data table](doc:export#formats) with the import warnings. Check the exported file in its destination software as well."}]}
```

Continue with [navigation](doc:navigation#camera), try `samples/animated_flag.glb` for [animation playback](doc:animation#playback), or follow the [UV atlas tutorial](doc:uv-atlas#generate) on a triangle model.
