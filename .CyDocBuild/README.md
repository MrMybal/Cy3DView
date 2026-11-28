# Cy3DView manual sources

Authoring inputs and toolchain for the CyDoc 0.2.0 offline reader. The English originals and full French translations live in `manual/en/` and `manual/fr/`. Edit these inputs and regenerate `../Documentation/`; generated bundles are not authoring inputs.

```sh
npm ci --prefix .CyDocBuild
npm run build --prefix .CyDocBuild
npm run check --prefix .CyDocBuild
```

Both build and check write the export and validate it. Node.js 22+ is needed for generation; reading the result needs neither Node.js nor a server. Distribute `Documentation.html`, `DocAI.md` and the complete `DocData/` directory together. Open `Documentation/Documentation.html` directly from disk. To refresh the showcase's copy and verify its help links, run `node website/build.mjs` from the project root.

## Authoring and navigation

Read the pinned package's [guide index](node_modules/cydoc/ai/README.md), [update requirements](node_modules/cydoc/ai/UPDATE.md), [integration](node_modules/cydoc/ai/INTEGRATION.md) and [authoring](node_modules/cydoc/ai/AUTHORING.md). Their online equivalents belong to [commit 9837f81](https://github.com/MrMybal/CyDoc/tree/9837f815cdaa67e3206f68e15d04f4700f040dbf/ai).

The 13 topics per language reuse the original 12 page IDs and all explicit anchors/media IDs. `quickstart` is the only new page. Overview groups installation, the first-model tutorial and camera controls; formats groups materials and animation; conversion groups the UV tool. Reference and troubleshooting remain easy to reach. Parent IDs control the topic tree. Explicit `previous`/`next` destinations control the reading path independently, with empty endpoints. Illustrated task pages explicitly use `kind: guide` so they remain discoverable with guide search filters.

Keep IDs stable and identical across languages. Translate titles, descriptions, prose, captions, graph nodes/ports, diagram labels and the optional result/troubleshooting fields in steps. Update the English `revision` when meaning changes; update French `sourceRevision` only after translating it. Put media under `assets/` and use logical `assets/name.webp` paths. Only image, gallery and graph modules are enabled; static diagrams need no module.

`public-contract.json` records the addresses present before this migration. `verify.mjs` checks them in both editions alongside translation parity, reading paths, modules, local assets and distribution boundaries. The CyDoc compiler validates destinations, anchors, parents and cycles. Browser checks remain necessary to assess the actual layout and interactions. Keep QA captures and temporary builds under the ignored `.cache/` directory, outside the content roots.

With Chrome installed, `npm run check:browser --prefix .CyDocBuild` checks the generated reader through `file://` in a headless browser at desktop and narrow touch sizes. It blocks remote requests and checks both languages, images, gallery, diagram enlargement and graph exploration/text view. Set `CYDOC_CHROME` to another Chrome-compatible executable if needed. Captures and results stay in `.cache/browser-check/`; this command does not control the desktop.

## User content and assistant guidance

The generated `Documentation/DocAI.md` is a separate assistant sidecar and is excluded from the reader's navigation/search. Keep build instructions here, and working notes outside `manual/en/` and `manual/fr/`. Do not add audits, verification histories or source listings to the user manual.

External help links use `Documentation/Documentation.html#/en/page-id/anchor` (or `/fr/`); source links use `doc:page-id#anchor`. README and showcase links follow this contract. The native viewer currently has no Help/F1 command. Its existing packaging already includes the complete generated directory; this documentation update does not add a native UI command.

## Compiler provenance

`vendor/cydoc-0.2.0.tgz` is the local package built from the exact CyDoc main commit [`9837f815cdaa67e3206f68e15d04f4700f040dbf`](https://github.com/MrMybal/CyDoc/commit/9837f815cdaa67e3206f68e15d04f4700f040dbf). Source inputs came from `git archive` of that commit, excluding unrelated changes in the local CyDoc checkout. TypeScript was compiled, the source stylesheet copied to `dist/viewer.css`, then `npm pack --ignore-scripts` used the upstream package file selection. Compiler and reader code are unchanged. The package includes the 0.2.0 AI guides; it is not an assumed npm registry release. The lockfile records the archive integrity and exact dependency versions.

To prepare a replacement archive, use a clean checkout of that commit with the upstream `npm ci` and `npm pack` workflow. Normal manual builds need no other checkout or GitHub access. Initial dependency installation may contact npm; the generated reader has no runtime CDN, font or dependency download. `build.mjs` retains CyDoc, marked, Prism and esbuild notices, plus the host GPL license and NOTICE, under `DocData/notices/`. It also applies the host title, metadata and logo/favicon to the stock HTML entry, whose demo favicon is not included in application assets.
