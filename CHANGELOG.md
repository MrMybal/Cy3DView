# Changelog

## [0.8.0] - 2026-11-29

- Correct packaging defaults and shortcut labels to Cy3DView, retain custom destinations and existing registered paths, and document controlled relocation. Application binaries and version are unchanged.

- Update CyInstaller to the published 0.1.0 engine and explicitly select GitHub/HTTPS/SHA-256 verification, without release keys or signatures.
- Add autonomous Windows/Linux portable releases with copy-local updater state and preserved preferences after moving.
- Add Linux .run and .deb distributions; native Debian updates use verified local GitHub packages through APT without adding a publisher repository.
- Keep normal close/save/relaunch, startup confirmation, rollback and isolation between independent copies.
- Refresh the complete bilingual CyDoc 0.2.0 manual and document the separate migration required by locally signed development installations.

## [0.7.0] - 2026-11-27

- Replace the application's GitHub downloader and Inno update path with the installed CyInstaller engine.
- Delegate signed release discovery, installation, relaunch, startup confirmation and rollback to CyInstaller.
- Introduce a distinct first-install directory, preserved preferences and a non-destructive legacy migration helper.
- Add the complete bilingual offline manual to application packages.
- Preserve in-memory scene edits when an update requests a normal application close, including Linux SIGTERM.
- Add Linux x64 packaging, a shared Windows/Linux manifest and publisher-side signing without exporting the private key.

## [0.6.0] - 2026-10-03

- Mesh exports, extension ABI and xatlas UV atlas tool.
- See docs/CHANGELOG.md for the original release history.
