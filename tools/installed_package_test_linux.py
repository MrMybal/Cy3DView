#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Exercise the real Debian package lifecycle in a disposable/explicit test WSL.

Requires root and refuses any existing Cy3DView package or installation. Runs
under xvfb-run. It installs only verified local .deb files, adds no APT source,
and removes its own test package afterwards while retaining test user data.
"""
import argparse,hashlib,json,os,shutil,subprocess,uuid
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--release-dir',type=Path,required=True)
    p.add_argument('--fixture-release-dir',type=Path,required=True)
    p.add_argument('--probe',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    a=p.parse_args()
    if os.geteuid()!=0:p.error('Use an isolated root test environment.')
    installed=Path('/opt/mrmybal.cy3dview')
    query=subprocess.run(['dpkg-query','-W','-f=${db:Status-Abbrev}','cy3dview'],capture_output=True,text=True)
    if query.returncode==0 or installed.exists():p.error('Refusing to alter an existing Cy3DView installation/package.')
    a.work.mkdir(parents=True,exist_ok=False)
    env=dict(os.environ,HOME=str(a.work/'home'),XDG_CONFIG_HOME=str(a.work/'home/config'),
             XDG_CACHE_HOME=str(a.work/'home/cache'),XDG_DATA_HOME=str(a.work/'home/data'),LIBGL_ALWAYS_SOFTWARE='1')
    for key in ('CYI_SANDBOX','CYINSTALLER_SIGNING_KEY','CYINSTALLER_ROTATE_FROM_KEY'):env.pop(key,None)
    first=json.loads((a.release_dir/'update.json').read_text());second=json.loads((a.fixture_release_dir/'update.json').read_text())
    feed=a.work/'feed';repo=feed/'MrMybal/Cy3DView'
    for source,version in [(a.release_dir,first['version']),(a.fixture_release_dir,second['version'])]:
        shutil.copytree(source,repo/('v'+version))
    env['CYI_RELEASES_DIR']=str(feed)
    checks=[];count=0;created=False
    def run(cmd,codes=(0,),timeout=300):
        nonlocal count
        count+=1
        result=subprocess.run([str(x) for x in cmd],env=env,capture_output=True,text=True,timeout=timeout)
        (a.work/f'{count:03}.log').write_text(result.stdout+'\n'+result.stderr)
        if result.returncode not in codes:raise RuntimeError(str(cmd[0])+': '+result.stdout[-1200:]+result.stderr[-1200:])
        return result
    def check(value,label):
        if not value:raise RuntimeError(label)
        checks.append(label);print('PASS '+label,flush=True)
    def package(source,metadata):
        asset=metadata['assets']['linux-x64']['deb'];file=source/asset['file']
        check(hashlib.sha256(file.read_bytes()).hexdigest()==asset['sha256'],'Native package SHA-256 verified: '+metadata['version'])
        return file
    initial=package(a.release_dir,first)
    package(a.fixture_release_dir,second)
    contents=run(['dpkg-deb','--contents',initial]).stdout
    check('/etc/apt/' not in contents and 'keyrings/' not in contents,'Debian package adds no publisher APT source or signing key')
    try:
        created=True
        # APT must acquire the supplied local file; --no-download prevents that too.
        run(['apt-get','-o','DPkg::Lock::Timeout=300','-y','install',initial],timeout=600)
        engine=installed/'_cyinstall/cyinstall'
        check(engine.exists() and (installed/'_cyinstall/deb-install.json').exists(),'Real APT installation registers the native package and local engine')
        path=Path(run([a.probe,'--root',installed,'settings-path']).stdout.strip())
        check(path==a.work/'home/config/Cy3DView/Cy3DView.ini','Machine installation uses the per-user XDG preference path')
        path.parent.mkdir(parents=True,exist_ok=True);preferences='[Cy3DView]\nlanguage=fr\n';path.write_text(preferences)
        run([installed/'Cy3DView','--language','fr','--managed-smoke',installed/'samples/studio.obj',a.work/'deb-initial.png'])
        check((a.work/'deb-initial.png').exists(),'Debian-installed viewer starts and confirms graphics/UI health')
        run([engine,'--json','check'],codes=(100,))
        run([engine,'--json','update','--download-only'],codes=(102,))
        run([engine,'--json','update','--apply'],timeout=600)
        actual=run(['dpkg-query','-W','-f=${Version}','cy3dview']).stdout.strip()
        check(actual==second['version'],'Local CyInstaller updates the actual dpkg package through verified local GitHub DEB')
        check(path.read_text()==preferences and not (installed/'Cy3DView.ini').exists(),'Native update preserves per-user settings outside the machine-owned program')
        run([installed/'Cy3DView','--language','en','--managed-smoke',installed/'samples/studio.obj',a.work/'deb-next.png'])
        run([engine,'--json','rollback'],timeout=600)
        check(run(['dpkg-query','-W','-f=${Version}','cy3dview']).stdout.strip()==first['version'],'Native Debian rollback restores the previous package')
        check(path.read_text()==preferences,'Native rollback retains user preferences')
    finally:
        if created and subprocess.run(['dpkg-query','-W','cy3dview'],capture_output=True).returncode==0:
            run(['apt-get','-o','DPkg::Lock::Timeout=300','-y','purge','cy3dview'],timeout=600)
    check(path.read_text()==preferences,'Removing the test package keeps user settings')
    (a.work/'result.json').write_text(json.dumps({'checks':checks},indent=2))
    print(str(len(checks))+' native Debian checks passed.')

if __name__=='__main__':main()
