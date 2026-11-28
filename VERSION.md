# Cy3DView 0.8.0

[Français](VERSION.fr.md) · [README](README.md) · [Migration](docs/CYINSTALLER.md)

- Windows x64 offline installer and autonomous portable ZIP.
- Linux x64 .run, .deb and autonomous portable ZIP, targeting Ubuntu 24.04 / glibc 2.39+.
- Updates use the local CyInstaller 0.1.0 engine from release commit 410d520, with explicit GitHub verification (HTTPS and SHA-256), without release signing or embedded credentials.
- Each portable copy retains relative state after moving, with preserved preferences and separate rollback.
- Native Debian updates install the verified local GitHub .deb through APT; no publisher APT repository is configured. Personal settings use XDG storage.
- CyDoc 0.2.0 provides complete English/French user guides, tutorials and diagnostics.

Existing signed 0.7.0 development installations cannot switch back to GitHub mode through an ordinary update. Try the trusted new portable distribution separately and transfer only preferences/additional plugins. For a new regular installation, back up first, uninstall the old managed copy without purging user files, then use an empty destination and restore preferences. Retain the independent backup until verified. Public 0.6.0 used the former installer and requires the same initial manual migration.

FBX export and USD import remain experimental. Morph targets, exact CUBICSPLINE tangents, advanced PBR lobes and out-of-core splat streaming remain unsupported. Blender/Unreal adapters require their external applications. macOS has no packaged installer in this release.
