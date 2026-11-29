---
id: installation
title: Install and start
description: Windows/Linux installers, autonomous portables and first launch.
section: Start here
parent: overview
order: 1
revision: 6
kind: guide
previous: overview
next: quickstart
---

## Install on Windows {#install}

Download `Cy3DView-0.8.0-win-x64-setup.exe` from the [release](https://github.com/MrMybal/Cy3DView/releases/tag/v0.8.0). Run the offline setup as your normal user. It offers English/French and normally proposes `%LOCALAPPDATA%/Programs/Cy3DView`. You can choose another writable folder; Program Files is not required. A first installation needs an empty destination and creates the selected **Cy3DView** shortcuts. Keep the complete installed tree, including `plugins/` and `_cyinstall/`.

For an existing 0.6.0 installation or a local signed 0.7.0 build, follow [first migration](doc:updates#access). You need a graphics driver supporting **OpenGL 3.3 core**. Some virtual machines and remote sessions expose an older driver.

## Linux x64 setup {#linux}

Linux binaries target **Ubuntu 24.04 x64**, glibc 2.39 or later and compatible X11/OpenGL libraries. Choose one installed format and retain it for later updates:

- **Per-user .run:** give `Cy3DView-0.8.0-linux-x64-setup.run` executable permission, then run it as your normal user. The default is `~/.local/opt/Cy3DView`; another writable destination can be selected. A first installation needs an empty destination.
- **System .deb:** install the verified `Cy3DView-0.8.0-linux-x64.deb` with `sudo apt install ./Cy3DView-0.8.0-linux-x64.deb`. It installs under `/opt/mrmybal.cy3dview`. Package changes need administrator rights; checks and downloads use a user cache. Updates come from the verified GitHub `.deb`, installed locally by APT. No publisher APT repository is added.

Do not replace a .run installation with a .deb in place. Keep preferences and models when moving between formats. macOS remains a source-build target without a CyInstaller package; system OpenGL is deprecated there.

The corrected 0.8.0 packages reuse the same application binaries. An existing installation keeps its current directory, including one created by an earlier package with a suffix. See [existing installation locations](doc:updates#directory) before requesting a move or reusing an occupied folder. The .deb retains its package-owned location; choose .run for a custom installation path.

## Use an autonomous portable copy {#portable}

Extract the complete `Cy3DView-0.8.0-win-x64-portable.zip` or `Cy3DView-0.8.0-linux-x64-portable.zip` into a writable folder. Start `Cy3DView.exe` or `Cy3DView`. Preserve `plugins/`, `_cyinstall/` and `CyInstallerUpdate` (with `.exe` on Windows). The portable archive needs no system registration and can be moved as a whole.

Use **Updates** in the application or the bundled **CyInstallerUpdate** launcher. Each copy uses its own engine and state. `Cy3DView.ini`, the declared `UserData/` folders and additional unmanaged files are preserved during updates. Keep your models outside program-managed paths. Files named `*-portable-payload.zip` are updater inputs, not complete user distributions.

## Start and choose a language {#start}

Open the program, pass a model on its command line or drop a file onto its window. Supplied examples include PBR spheres, animation, point clouds, splats and a USD scene. Follow the [first-model tutorial](doc:quickstart#open).

Choose the language in the top bar, or start with `--language en` / `--language fr`. Windows, .run and portable copies keep `Cy3DView.ini` beside the executable, preserving the existing layout. The machine-owned .deb keeps each user's preferences in `$XDG_CONFIG_HOME/Cy3DView/Cy3DView.ini`, normally `~/.config/Cy3DView/Cy3DView.ini`.

Viewing needs no account or connection. Requested [update checks](doc:updates#check) contact the configured GitHub distribution through the local engine. Blender and Unreal adapters require their [external applications](doc:formats#bridges).
