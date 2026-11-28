#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Assemble Windows/Linux artifacts into one coherent GitHub-mode release."""
import argparse,hashlib,json,platform,re,shutil,subprocess
from pathlib import Path
from finalize_installer_release import finalize

def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--windows',type=Path,required=True)
    p.add_argument('--linux',type=Path,required=True)
    p.add_argument('--output-dir',type=Path,required=True)
    p.add_argument('--engine-dir',type=Path,required=True)
    a=p.parse_args()
    source_manifest=root/'.cyinstaller/cyinstaller.json'
    manifest=json.loads(source_manifest.read_text(encoding='utf-8'))
    version=re.search(r'project\(Cy3DView VERSION ([0-9.]+)',(root/'CMakeLists.txt').read_text()).group(1)
    output=a.output_dir.resolve()
    if output.exists() and any(output.iterdir()):p.error('Use an empty combined release directory.')
    output.mkdir(parents=True,exist_ok=True)
    for target,source in [('win-x64',a.windows),('linux-x64',a.linux)]:
        if json.loads((source/'cyinstaller.json').read_text(encoding='utf-8'))!=manifest:
            p.error('Both platforms must use the exact shared manifest.')
        for file in source.iterdir():
            if not file.is_file() or file.is_symlink():continue
            if target in file.name and file.name.endswith(('.zip','.exe','.run','.deb')):
                shutil.copyfile(file,output/file.name)
    shutil.copyfile(source_manifest,output/'cyinstaller.json')
    win=platform.system()=='Windows'
    name='cyinstall.exe' if win else 'cyinstall'
    cli=a.engine_dir.resolve()/name
    lock=json.loads((root/'.cyinstaller/engine.lock.json').read_text())['windows-x64' if win else 'linux-x64']
    if hashlib.sha256(cli.read_bytes()).hexdigest()!=lock[name]:p.error('Metadata engine differs from lock.')
    subprocess.run([str(cli),'release-manifest','--manifest',str(source_manifest),'--changelog',str(root/'CHANGELOG.md'),
                    '--version',version,'--assets',str(output)],check=True)
    finalize(output)

if __name__=='__main__':main()
