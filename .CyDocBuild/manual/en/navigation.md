---
id: navigation
title: Navigate the scene
description: Camera, folder explorer and keyboard controls.
section: Start here
order: 10
revision: 2
parent: overview
kind: guide
previous: quickstart
next: formats
---

## Camera and shortcuts {#camera}

| Gesture or key | Action |
| --- | --- |
| Left drag | Orbit the model |
| Right or middle drag | Pan |
| Wheel | Zoom |
| W or Z / S | Move forward / backward |
| A or Q / D | Move left / right |
| Shift + movement | Move four times faster |
| Home or double-click | Frame the model |
| Left / right arrows | Previous / next model |
| F / G / T | Toggle wireframe / grid / textures |
| Space | Toggle automatic rotation |
| F11 | Toggle fullscreen |
| Escape | Cancel loading or leave fullscreen |
| Ctrl+O / Ctrl+S | Open / save a viewport PNG |

WASD and ZQSD work together, without changing a layout setting. Movement follows the camera direction and adapts to model scale and zoom. Movement pauses during loading, text entry, dialog interaction and loss of window focus.

## Browse and inspect {#explorer}

The left explorer lists recognized models in the current folder, with search and natural sorting. **Folder** hides this panel; **Info** hides the right panel. Choose **Parent folder** to move up, or enter a folder path. **Frame** resets the camera if navigation takes you away from the object.

The right panel reports geometry, dimensions in file units, import time and estimated memory. **Screenshot** saves the rendered viewport rather than the complete interface and asks before overwriting an existing file.

An animated loading banner shows work and provides **Cancel**. Some conversion stages cannot report a percentage. The viewer keeps the previous rendered model while preparing a new one.
