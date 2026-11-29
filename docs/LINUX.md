# Linux x64 build and packaging

Cy3DView 0.8.0 provides .run, .deb and autonomous portable ZIPs. These binaries target Ubuntu 24.04 x64 with glibc 2.39+, X11/OpenGL and compatible system libraries. macOS and Linux ARM64 have no packaged release. Software rendering validates behavior, not native GPU performance; Blender/Unreal still require their separate applications.

## Build locally

```sh
sudo apt-get install build-essential cmake ninja-build python3 pkg-config xorg-dev libgl1-mesa-dev libcurl4-openssl-dev xvfb xauth dpkg-dev
cmake -S . -B build/Release -G Ninja -DCMAKE_BUILD_TYPE=Release -DGLFW_BUILD_WAYLAND=OFF
cmake --build build/Release --parallel 4
LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a ctest --test-dir build/Release --output-on-failure
cmake --install build/Release --prefix build/payload-linux-x64
python3 tools/build_installer_linux.py --engine-dir '<verified-linux-engine>' --package-dir build/payload-linux-x64
```

Generate the complete bilingual offline manual before the install step with `npm ci --prefix .CyDocBuild` and `node website/build.mjs`. The application input contains plugins, samples, assets, notices and Documentation, without a fabricated `_cyinstall/`.

## Distribution formats

- `.run` installs per user, normally in `~/.local/opt/Cy3DView`; another writable folder can be selected. First installation needs an empty folder. Preferences remain in `Cy3DView.ini` beside the executable. Existing installations retain their registered root; relocation uses the [controlled uninstall/reinstall procedure](CYINSTALLER.md#installation-directory), without manual folder/receipt changes.
- `.deb` installs machine-owned files under `/opt/mrmybal.cy3dview` and uses the user's normal XDG configuration directory. CyInstaller verifies the selected GitHub .deb, then delegates installation of that local file to APT. No publisher APT repository is configured; dependencies use the system's existing repositories. Keep the .deb format for updates.
- The complete `*-portable.zip` contains its own engine, updater and relative state. Move the whole writable folder. Preferences remain beside the executable and are preserved. Additional unmanaged plugins and declared user folders survive updates/rollback. Do not use `*-portable-payload.zip` as an initial archive.

All formats use the local engine for checks, application, startup confirmation and recovery. `.run`/portable process closure uses SIGTERM with the viewer's normal save/close handling. The manifest never permits forced termination. See [integration and migration](CYINSTALLER.md) for GitHub mode and the restriction on reverting previously signed clients.

Keep test evidence in ignored build directories, outside shipped payloads. Use an isolated test environment for real installation/update/rollback, and never replace another installation or portable copy sharing the same application ID.
