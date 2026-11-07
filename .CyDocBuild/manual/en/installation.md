---
id: installation
title: Install and start
description: Windows setup, portable use and first launch.
section: Start here
parent: overview
order: 1
revision: 1
---

## Install on Windows {#install}

Download the Windows x64 setup or portable ZIP from the project's GitHub releases. For 0.6.0, the files are `Cy3DView-0.6.0-win64-setup.exe` and `Cy3DView-0.6.0-win64.zip`.

The installer offers English and French, installs for the current user without administrator rights, and adds a Start menu entry and an optional desktop shortcut. It offers file associations without replacing your chosen default program. To use the portable edition, extract the complete ZIP and run `Cy3DView.exe`; do not move the executable away from `plugins`.

You need a graphics driver with **OpenGL 3.3 core** support. Virtual machines and remote sessions may expose an older driver. Linux and macOS have source-build support but no installer attached to the 0.6.0 release. OpenGL is deprecated on macOS.

## Start and choose a language {#start}

Open the program normally, pass a model on its command line, or drop a file onto its window. The sample folder contains a knot, PBR spheres, animation, points, splats and a USD scene.

Use the top-bar language selector. The preference is stored in `Cy3DView.ini` beside the executable; this directory needs write access to remember it. You can also start with `--language en` or `--language fr`.

Viewing does not need an account or connection. [Update checks](doc:updates#check) contact GitHub only when requested. Recent Blender files and Unreal assets need [external software](doc:formats#bridges), which is not bundled.
