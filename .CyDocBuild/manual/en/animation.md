---
id: animation
title: Animation and skeletons
description: Select clips, scrub time and inspect skinning.
section: Inspect a scene
order: 13
revision: 2
parent: formats
kind: guide
previous: materials
next: uv-atlas
---

## Playback {#playback}

To try playback, open `samples/animated_flag.glb`. Start a clip, pause it, then move **Time** manually: the flag should change pose. Return to your own model once these controls work with the sample.

When the imported scene contains clips, the right panel adds **Animations**. Select a clip, toggle **Play** and **Loop**, scrub **Time**, and change **Speed**. **Show skeleton** overlays recognized bone nodes. Node transforms and skinned vertices update on playback; a maximum of four bone influences is retained per vertex.

```image
{"id":"timeline","src":"assets/animation.webp","alt":"The animated flag demonstration with clip selection, playback, time and speed controls","controls":"minimal"}
```

Linear and STEP tracks are supported; rotations use spherical interpolation. Exact glTF CUBICSPLINE tangents, morph targets, constraints and simulations are not preserved. Unsupported animation features produce import warnings. Initial framing uses the imported pose: zoom out if the animated model moves outside the view.

## Save the result {#export}

[GLB/glTF export](doc:export#formats) retains supported imported clips and skin. FBX is experimental and converts STEP animation to linear. OBJ, STL and PLY do not retain clips or skin. Geometry exports use the rest pose rather than baking the current timeline frame.

The animated flag is a minimal demonstration, not a cloth simulation. A separate Unreal AnimationSequence is not automatically attached to an imported SkeletalMesh.
