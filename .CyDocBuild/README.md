# Cy3DView manual sources

Authoring inputs and toolchain for the actual CyDoc offline reader. Human guides live in `manual/en` and `manual/fr`, with matching stable IDs and explicit section anchors. Generated output belongs in `../Documentation`, and must not be edited directly.

```sh
npm ci --prefix .CyDocBuild
npm run build --prefix .CyDocBuild
```

`npm run check --prefix .CyDocBuild` also regenerates and validates the output. The generator requires complete English originals and French translations; update `revision` and `sourceRevision` together after translating a meaning change. Put referenced images under `assets/`, using `assets/name.webp` in authored media blocks. The generated `DocAI.md` sidecar stays separate from reader navigation and search.

To build the showcase and its manual copy, run `node website/build.mjs` from the project root. Browser inspection remains necessary in addition to compiler/link checks. Keep QA screenshots and working records in the ignored `build/` directory.

## Compiler provenance

`vendor/cydoc-0.1.0.tgz` is a compact runtime/compiler distribution repacked from the clean CyDoc source revision [`93f64486d61dae27a94ae1e5a05a20f6edd99914`](https://github.com/MrMybal/CyDoc/commit/93f64486d61dae27a94ae1e5a05a20f6edd99914). It includes compiled library modules, CLI/compiler tools, the genuine reader bootstrap, stylesheet and MIT license. Studio, demonstration sites and unrelated example assets are omitted through package file selection; runtime/compiler code is unchanged. CyDoc 0.1.0 is distributed as a local package, not installed by assuming a published npm registry package.

The lockfile records this archive's integrity and the compiler dependencies. Normal generation does not require access to another checkout, a Git remote or the GitHub API. Installation may download the pinned npm dependencies; the generated reader has no runtime CDN or dependency download. `build.mjs` includes CyDoc, marked and Prism license notices with the export.
