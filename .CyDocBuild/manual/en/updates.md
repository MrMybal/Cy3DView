---
id: updates
title: Install and update with CyInstaller
description: GitHub verification, migration, portable updates and startup recovery.
section: Reference
order: 31
revision: 5
kind: guide
previous: plugins
next: troubleshooting
---

## First managed installation {#access}

Cy3DView 0.8.0 delegates installed and portable updates to CyInstaller. For an old 0.6.0 installation, close the viewer and back up `Cy3DView.ini` and additional plugins outside both application folders. Run the trusted new offline setup in an **empty, separate folder**, or extract the new complete portable archive separately. Copy the preferences and additional plugins without replacing bundled files; keep the old copy until the new one works. Models remain in their original folders.

A local 0.7.0 development installation may already trust an Ed25519 key. It **cannot switch back to GitHub mode through an ordinary update**. Try the trusted new portable archive in a distinct folder and transfer only preferences and additional plugins. To use a new regular installation instead, first back up the data and uninstall the old managed installation through its own engine **without purging user files**, then run the new setup in an empty folder and restore the preferences. CyInstaller refuses a second regular registration with the same application ID. Keep the independent backup until verified. Do not replace its receipt, engine or trust files to bypass this restriction.

## Check and update {#check}

Choose **Updates → Check for updates**. The application asks the engine in **this installation or portable copy's `_cyinstall/`** to check the GitHub distribution. **Open CyInstaller** opens its update window. Opening it does not close Cy3DView: choose Later to keep working, or accept the update there.

The release explicitly uses **GitHub mode**: the configured repository, HTTPS and SHA-256 hashes provide download and integrity checks. There is **no Ed25519 release signature** in this mode. No GitHub token is embedded or requested by the application. Keep the source of the first setup/archive trustworthy.

CyInstaller verifies the selected files, requests a normal close, replaces managed data and relaunches the viewer. Export unsaved scene edits before accepting closure. A running tool/export must finish. Your preferences and additional unmanaged plugin files are retained. A .deb installation keeps its package format; APT installs the verified local GitHub package instead of modifying package-owned files from a ZIP.

```image
{"id":"update-dialog","src":"assets/updates.webp","alt":"Cy3DView presents its local CyInstaller update relay and installation status","controls":"minimal"}
```

## Portable copies {#portable}

Use **Updates** or **CyInstallerUpdate** from the same extracted folder. Move the entire folder before reopening it; its receipt and state are relative to that copy. Updates and rollback preserve `Cy3DView.ini` and declared user folders. They do not target another portable copy or an installed copy with the same application ID. The `*-portable-payload.zip` is downloaded by the engine; use the complete `*-portable.zip` for an initial extraction.

## Recovery and availability {#recovery}

After a managed update, startup is confirmed only after graphics and UI initialization. Repeated unsuccessful starts can offer the previous version through CyInstaller. A missing engine/receipt calls for repair or a known-good complete archive, with your data backed up first. Do not manufacture updater state. Cached/offline results are distinguished from a fresh check; an error does not mean up to date.

The application distribution is public on GitHub and its runtime assets require no authentication. If distribution assets become private or unavailable, obtain the trusted offline package manually; the engine does not store access credentials. Windows/Linux x64 are packaged; macOS remains a source build. For errors, follow the [update checklist](doc:troubleshooting#updates-plugins).
