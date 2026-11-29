#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Build the complete native CyInstaller distribution in GitHub mode, without keys."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess

def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-dir',type=Path,default=os.environ.get('CYINSTALLER_ENGINE_DIR'))
    p.add_argument('--package-dir',type=Path,default=root/'dist/Cy3DView')
    p.add_argument('--output-dir',type=Path)
    p.add_argument('--manifest',type=Path,default=root/'.cyinstaller/cyinstaller.json')
    p.add_argument('--changelog',type=Path,default=root/'CHANGELOG.md')
    p.add_argument('--version')
    p.add_argument('--previous',type=Path)
    p.add_argument('--no-websetup',action='store_true')
    a=p.parse_args()
    if not a.engine_dir:p.error('Provide --engine-dir with the pinned CLI/UI pair.')
    win=platform.system()=='Windows'
    if platform.machine().lower() not in ('amd64','x86_64') or platform.system() not in ('Windows','Linux'):
        p.error('Only Windows/Linux x64 are packaged by this project.')
    target='win-x64' if win else 'linux-x64'
    lock=json.loads((root/'.cyinstaller/engine.lock.json').read_text())['windows-x64' if win else 'linux-x64']
    for name in (('cyinstall.exe','cyinstall-ui.exe') if win else ('cyinstall','cyinstall-ui')):
        file=a.engine_dir/name
        if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest()!=lock[name]:
            p.error('Engine does not match the reviewed SHA-256 lock: '+name)
    manifest=json.loads(a.manifest.read_text(encoding='utf-8'))
    if manifest['app']['id']!='mrmybal.cy3dview' or manifest.get('signing')!={'mode':'github'}:
        p.error('This release requires the permanent application identity and explicit GitHub mode.')
    install=manifest.get('install',{})
    if manifest['app']['name']!='Cy3DView' or install.get('allow_custom_dir') is not True:
        p.error('Keep the real product name and allow the user to choose the installation directory.')
    if any(path.replace('\\','/').rstrip('/').rsplit('/',1)[-1] not in ('Cy3DView','{app.name}')
           for path in install.get('default_dir',{}).values()):
        p.error('Default installation folders must use Cy3DView, without an installer suffix.')
    if (a.package_dir/'_cyinstall').exists():p.error('Use application-only input; the engine generates its own state.')
    version=a.version or re.search(r'project\(Cy3DView VERSION ([0-9.]+)',(root/'CMakeLists.txt').read_text()).group(1)
    output=a.output_dir or root/f'dist/CyInstaller/v{version}-{target}'
    if output.exists() and any(output.iterdir()):p.error('Use an empty output directory.')
    cli=a.engine_dir/('cyinstall.exe' if win else 'cyinstall')
    env=dict(os.environ)
    # A publisher's unrelated signing environment must never affect GitHub-mode output.
    for name in ('CYINSTALLER_SIGNING_KEY','CYINSTALLER_ROTATE_FROM_KEY'):env.pop(name,None)
    subprocess.run([str(cli),'manifest','validate',str(a.manifest.resolve())],env=env,check=True)
    cmd=[str(cli),'release','--manifest',str(a.manifest.resolve()),'--changelog',str(a.changelog.resolve()),
         '--app-dir',str(a.package_dir.resolve()),'--version',version,'--out',str(output.resolve()),'--platform',target]
    if a.previous:cmd+=['--previous',str(a.previous.resolve())]
    if a.no_websetup:cmd+=['--no-websetup']
    subprocess.run(cmd,env=env,check=True)
    if (output/'update.json.sig').exists():raise RuntimeError('Unexpected signature in GitHub-mode release.')
    print(output)

if __name__=='__main__':main()
