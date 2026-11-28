# Cy3DView showcase

Maintained inputs for the bilingual static showcase. The generated site is `dist/website/`; it is ignored by Git and must not be edited by hand. The published application version is 0.8.0, with Windows/Linux installers and autonomous portable archives.

## Build and preview

With Node.js 22 or later, from the project root:

```sh
npm ci --prefix .CyDocBuild
node website/build.mjs
node website/preview.mjs
```

Open `http://127.0.0.1:4173/Cy3DView/`. The preview binds only to loopback and serves only the generated site. `--port=4180` chooses another port. Stop it with Ctrl+C. The same output is also served at `/` to check domain-root use.

`dist/website/index.html` is the portable entry. `?lang=fr` selects French, `?lang=en` selects English, and an absent/unsupported language selects English. Language changes preserve unrelated query parameters and section anchors. The entire generated directory can be moved; its local resources use relative URLs. Opening local HTML is supported by the static architecture, subject to the browser's file-access policy.

The build validates both languages, public screenshot assets, manual pages/sections and local references. To rerun artifact checks:

```sh
node website/verify.mjs
```

## Files

| Input | Role |
| --- | --- |
| `content.mjs` | Complete EN/FR copy and verified optional GitHub/download destinations |
| `template.mjs` | Prerendered English HTML, chapters and genuine manual links |
| `main.mjs` | Language selection, accessible tabs, menu and modal image viewer |
| `styles.css` | Responsive graphite/violet presentation |
| `assets/` | Existing logo and selected public captures |
| `captures.json` | Source-side catalog of actual application views |
| `build.mjs` | Manual generation, revisioned assets and static packaging |
| `preview.mjs` | Loopback-only preview, including project-subpath routing |
| `verify.mjs` | Artifact/link/translation checks |

The build also generates `Documentation/` from `.CyDocBuild/` and copies its complete reader into `dist/website/manual/`. Documentation links use existing page and anchor IDs. Never replace that reader with Markdown views or edit its generated bundles to fix content.

The reader is CyDoc 0.2.0 (commit `9837f81`), supplied by the local archive and lockfile in `.CyDocBuild/`. Both language editions contain 13 pages, including the first-model tutorial, explicit reading paths, a conversion diagram and an interactive diagnostic graph with a text alternative. To regenerate and check only the manual, use `npm run check --prefix .CyDocBuild`. Open `Documentation/Documentation.html` directly without the showcase preview server. The standalone manual keeps assistant instructions in `DocAI.md`, outside user navigation and search.

## Readme and hosting

The repository's English and French READMEs use native three-column HTML tables. Their showcase/manual header actions point at local generated entries, available after the build. They are local entry points, not claims of a hosted website. Before publishing README links intended for online reading, use the actual deployed showcase and manual URLs and inspect the GitHub rendering. No hosted URL is configured by this task.

Building and previewing do not push, upload, deploy or change repository settings. No GitHub Pages workflow is installed. To host later, publish only `dist/website/`; keep `.CyDocBuild`, dependencies, captures in progress and working records out of the served directory. Revalidate HTML on the host; CSS, script and replaced images receive content hashes, but these do not refresh an already cached HTML page.

The showcase and Cy3DView-authored content use GPL-3.0-only. The generated reader retains CyDoc and dependency notices under `manual/DocData/notices/`.
