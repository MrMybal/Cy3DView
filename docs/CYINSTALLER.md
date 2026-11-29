# CyInstaller integration and migration

Cy3DView **0.8.0** uses the published CyInstaller **0.1.0**, commit `410d520f2f7298f61f8046b27d1e7ce0f338a37a`. The permanent identity stays `mrmybal.cy3dview`, distributed from the public `MrMybal/Cy3DView` repository. Engine archives and extracted executables are pinned by SHA-256 in `.cyinstaller/engine.lock.json`.

## Trust / Confiance

The manifest explicitly selects `"signing": {"mode":"github"}`. This uses the configured GitHub repository, HTTPS and SHA-256 integrity checks. It does **not** provide an Ed25519 release signature. There is no signing-key generation, key argument, signature workflow or external verifier in the release process. No publisher APT repository is added. Runtime updates never embed/request a GitHub token; private distribution assets would prevent unauthenticated checks/downloads. The engine repository being private does not prevent this public application's embedded engine from updating it.

The public predecessor 0.6.0 used the old installer/updater. Locally produced 0.7.0 development packages used Ed25519 and were not published. A client that has adopted Ed25519/root trust **must refuse an ordinary update back to GitHub mode**. Do not alter its receipt or remove its trust policy. Keep the historical public `publisher.pub` for identifying these local installations; it is not the policy of 0.8.0.

**Français :** le mode GitHub est explicite et sans signature cryptographique de release. Une installation locale 0.7.0 déjà signée ne peut pas abaisser sa confiance par mise à jour ordinaire. Utilisez une nouvelle distribution de confiance dans un dossier distinct, puis transférez uniquement préférences et plugins supplémentaires. Ne modifiez pas son reçu pour contourner la protection.

## Local signed 0.7.0 installations

A separate new portable copy can coexist with the old signed installation and is the simplest way to verify the new distribution. A second traditional registration with the same app ID is refused. If a new regular setup is required: make an independent data backup, uninstall the old managed installation with its own engine **without purging user files**, run the trusted new setup in an empty destination, then restore preferences/additional plugins. Do not copy receipts, engines or trust metadata from the old installation. Keep the backup until the new copy is verified.

**Français :** une nouvelle copie portable distincte peut coexister avec l'installation signée. Pour une installation classique, sauvegardez les données, désinstallez l'ancienne installation par son moteur sans purge des fichiers utilisateur, puis lancez le nouveau setup dans une destination vide et restaurez préférences/plugins supplémentaires. Un second enregistrement classique du même identifiant est refusé. Ne transférez pas les métadonnées de confiance.

## Installation directory

The packaging correction follows the updated CyInstaller main integration guide and `AGENTS.md` from commit `d0d6ae2`. `app.name`, shortcut labels and the uninstall display name are **Cy3DView**. The user default is `{programs}/Cy3DView`: `%LOCALAPPDATA%/Programs/Cy3DView` on Windows, `~/.local/opt/Cy3DView` for .run. The existing parent, user scope, `app.id`, internal registration IDs, trust mode and data paths remain unchanged. `install.allow_custom_dir` stays `true`; users may select another writable folder. The native .deb retains `/opt/mrmybal.cy3dview`; use .run for a custom Linux destination.

Changing this default does not relocate an existing installation. Normal updates retain its registered root, including an earlier suffixed root. To request a new location: independently back up preferences, additional plugins and local user folders; close the viewer; run its own `_cyinstall/cyinstall[.exe] --json uninstall` **without** `--clean` or `--include user_files`; preserve any remaining user files outside the program root; confirm the intended target is empty; run the trusted corrected setup; restore preferences/additional files. Keep the backup until verified. Never rename installed folders or rewrite receipts/registry. If the normal target contains a legacy installation, use that product's verified uninstall/migration before setup; do not invent a suffix to bypass occupied-target validation.

**Français :** le dossier proposé est **Cy3DView**, sous le même parent, et l'emplacement reste personnalisable. Une installation existante garde son chemin enregistré, même avec un ancien suffixe. Un déplacement facultatif passe par une sauvegarde indépendante, la fermeture, la désinstallation par son propre moteur sans purge des données, puis une installation dans la cible vide et la restauration des préférences/plugins supplémentaires. Ne renommez pas le dossier et ne modifiez ni reçu ni registre. Libérez une ancienne destination occupée par sa procédure vérifiée avant le setup, sans suffixe de contournement. Le .deb conserve son emplacement géré ; .run permet un chemin personnalisé.

Version 0.8.0 and its compiled binaries are unchanged. The release assets were repackaged together; an ordinary same-version check does not advertise a higher application version.

## First migration / Première migration

Close both viewers. Keep an independent backup of `Cy3DView.ini` and additional plugins outside old/new program directories. If the normal destination is occupied by the legacy application, uninstall/migrate it through its verified procedure before setup and preserve remaining user data independently. Confirm the target is empty. Alternatively extract a complete portable archive separately. Existing models stay in their folders. The Windows helper copies preferences/additional plugin files without overwriting destination files or deleting the source:

```powershell
./tools/migrate_legacy.ps1 -LegacyDir 'C:/Old/Cy3DView' -InstallDir 'C:/New/Cy3DView' -BackupDir 'C:/Backups/Cy3DView-migration'
```

Keep the old copy and backup until the new one works. A .run installation and native .deb use different ownership models: do not overwrite one with the other. Existing Windows/.run/portable preference paths remain beside the executable. The new machine-owned .deb uses `$XDG_CONFIG_HOME/Cy3DView/Cy3DView.ini` (normally `~/.config/Cy3DView/Cy3DView.ini`) per user.

## Application adapter

`src/updater.cpp` binds the application's actual root to its local `_cyinstall/cyinstall` and `cyinstall-ui` pair. Installed receipts require the matching absolute root. Portable receipts require `portable: true`, `install_dir: "."` and the matching format-1 `_cyinstall/portable.json`. Relative paths resolve from that copy, not the working directory; escaping paths/engines are refused. No global installation lookup or PATH engine is used.

All application checks and update-window actions use this adapter. `startup` precedes normal initialization; `confirm` follows a successful rendered UI. Code 103 opens recovery. Relaunch consumes `--cy-updated-from` separately from model paths. The update window can remain open while the viewer works. Normal close/save prompts preserve scene edits; running tools/exports block immediate close. Engine results preserve errors and offline/cached status.

Portables are generated by the real `release` command, including `_cyinstall/`, its relative receipt/state and `CyInstallerUpdate`. The source payload must not fabricate `_cyinstall/`. `Cy3DView.ini` is explicitly preserved; additional plugin files stay unmanaged. Bundled plugins remain managed and updateable. User models are outside the managed payload.

## Local package generation

Build the manual and application, then stage application-only payloads with CMake install. Use the matching verified engine on each OS:

```powershell
node website/build.mjs
./build.ps1
cmake --install build/Release --prefix build/payload-win-x64
./tools/build_installer.ps1 -EngineDir '<verified-windows-engine>' -PackageDir build/payload-win-x64
```

```sh
python3 tools/build_installer_linux.py --engine-dir '<verified-linux-engine>' --package-dir build/payload-linux-x64
```

These scripts enforce explicit GitHub mode and do not read a signing key. Initial downloads must match the release API digest and published SHA256SUMS before execution. Assemble both platform folders with `tools/combine_installer_releases.py`; it creates one `update.json` and validates every referenced payload/engine/.deb. `tools/finalize_installer_release.py` only validates metadata and writes checksums; it does not sign.

Publish the offline setups, complete user portable ZIPs, portable payload ZIPs, installed update payload ZIPs, both engine ZIPs, native .deb, `cyinstaller.json`, `update.json` and `SHA256SUMS.txt` together. Use `*-portable.zip` for initial extraction; `*-portable-payload.zip` is for the updater. Never publish fixture releases, test reports, signing secrets, build directories or authentication data.

See the [Linux guide](LINUX.md), [English user manual](../Documentation/Documentation.html#/en/updates) and [manuel français](../Documentation/Documentation.html#/fr/updates).
