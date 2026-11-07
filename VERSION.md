# Cy3DView 0.6.0

[Français](VERSION.fr.md) · [README](README.md) · [Published release](https://github.com/MrMybal/Cy3DView/releases/tag/v0.6.0)

Version 0.6.0 was published on **3 October 2026**. Windows x64 setup and portable packages are available. This identifies release availability, not a claim that every format or feature is production complete. FBX export and USD import remain experimental.

## Changes in 0.6.0

- Export GLB, glTF + BIN, FBX binary/ASCII, OBJ + MTL, STL and PLY.
- Retain supported glTF PBR, textures, UVs, clips and skin; report destination-format limits.
- Add exporter/tool ABI 1 while keeping import ABI 3 compatible.
- Generate UV atlases with xatlas: settings, preview, background processing, cancellation and one-step undo on a scene copy.
- Protect source dependencies and review destination replacements; include SDK headers and developer references.

## Documentation in the current source tree

The bilingual CyDoc manual, static showcase and English/French READMEs are maintained in source. Build them with `node website/build.mjs` after installing `.CyDocBuild` dependencies. They are separate from the previously published 0.6.0 binaries; do not assume those existing downloads contain this newly authored manual.

## Documented limits

- FBX uses simplified Phong materials and converts STEP animation to linear. Prefer GLB for metallic/roughness PBR.
- USD composition, variants, materials and animation are only partially supported.
- Recent `.blend` requires installed Blender; uncooked `.uasset` meshes need the matching Unreal Editor, project and dependencies.
- Morph targets, exact CUBICSPLINE tangents, higher-order splat SH and out-of-core streaming are unsupported.
- Clearcoat, transmission and other advanced PBR lobes are not reproduced faithfully; transparency sorts instances, not individual triangles.
- OBJ/STL/PLY omit animation; export uses the rest pose and cannot recover data discarded by an importer.
- Linux/macOS can be built from source; the release has no native installer for them.

## Issues and history

No curated bug-by-bug list is published for this release. These documented limits are separate from confirmed bug tickets; consult the [actual issue tracker](https://github.com/MrMybal/Cy3DView/issues) for reports. The [existing changelog](docs/CHANGELOG.md) retains the earlier release history in French.
