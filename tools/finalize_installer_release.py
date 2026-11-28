#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Validate a complete GitHub-mode release and write its public checksums."""
import argparse, hashlib, json, re
from pathlib import Path

def finalize(release):
    manifest=json.loads((release/'cyinstaller.json').read_text(encoding='utf-8'))
    update=json.loads((release/'update.json').read_text(encoding='utf-8'))
    if manifest['app']['id']!='mrmybal.cy3dview' or update['app_id']!=manifest['app']['id']:
        raise RuntimeError('Application identity mismatch.')
    if manifest.get('signing')!={'mode':'github'} or update.get('signing')!={'mode':'github'}:
        raise RuntimeError('Both manifests must explicitly use GitHub mode.')
    if set(update['assets'])!={'win-x64','linux-x64'}:
        raise RuntimeError('Both supported platforms are required.')
    if (release/'update.json.sig').exists() or (release/'CYINSTALLER-SIGNING-PENDING.json').exists():
        raise RuntimeError('Unexpected signing file in GitHub mode.')
    assets=[update['manifest']]
    for target,entries in update['assets'].items():
        for required in ('payload','portable_payload','engine'):
            if required not in entries:raise RuntimeError('Missing '+target+'/'+required)
        assets.extend(entries.values())
        portable=release/f"Cy3DView-{update['version']}-{target}-portable.zip"
        if not portable.is_file():raise RuntimeError('Missing complete portable archive.')
    if 'deb' not in update['assets']['linux-x64']:raise RuntimeError('Missing Debian update asset.')
    for asset in assets:
        file=release/asset['file']
        if file.resolve().parent!=release.resolve() or file.is_symlink() or not file.is_file():
            raise RuntimeError('Unsafe release asset.')
        if file.stat().st_size!=asset['size'] or hashlib.sha256(file.read_bytes()).hexdigest()!=asset['sha256']:
            raise RuntimeError('Release asset changed: '+file.name)
    (release/'SHA256SUMS.txt').write_text(''.join(
        hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'
        for p in sorted(release.iterdir()) if p.is_file() and p.name!='SHA256SUMS.txt'),encoding='utf-8')
    print('Verified GitHub-mode release '+update['version']+'; checksums refreshed; no cryptographic signature.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('release_dir',type=Path)
    finalize(p.parse_args().release_dir.resolve())
