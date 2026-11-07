---
id: updates
title: Update Cy3DView
description: Check releases and download a verified Windows installer.
section: Reference
order: 31
revision: 1
---

## Check and install {#check}

Choose **Updates → Check for updates**. The application reads published, non-prerelease GitHub releases; it does not check automatically at startup. Release notes explain the available version. On Windows, download the installer and follow the progress indicator. You can cancel a check or download.

Before enabling installation, Cy3DView verifies the downloaded size and SHA-256 digest against GitHub's release metadata. Choose **Close app and install** to close the viewer and open the installer. The update preserves preferences and additional plugins; the wizard can launch the app again. Save any edited scene by [exporting](doc:export#convert) before closing.

```image
{"id":"update-dialog","src":"assets/updates.webp","alt":"The real update dialog before checking for a release, with manual check and GitHub release actions","controls":"minimal"}
```

## Access and other platforms {#access}

The public repository needs no sign-in. Optional private-repository access accepts a GitHub token with Contents read access; it remains in memory for the session and is not saved. Never put a token into a model, screenshot or public issue.

Linux and macOS can check versions and open the release page, but installation remains manual and depends on an available build. The 0.6.0 release provides Windows x64 packages. A network or verification error leaves the current installation in place. If a download fails, retry or use **GitHub releases**.
