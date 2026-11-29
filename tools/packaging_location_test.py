#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Exercise real setups, registered locations and uninstall without recompiling.

The higher package version is an isolated fixture containing the exact published
application binaries. It tests packaging updates, not a newer application build.
Run Linux under xvfb-run. All installation state uses CYI_SANDBOX.
"""
import argparse,hashlib,json,os,platform,shutil,subprocess,zipfile
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--release-dir',type=Path,required=True)
    p.add_argument('--original-setup',type=Path,required=True)
    p.add_argument('--fixture-release-dir',type=Path,required=True)
    p.add_argument('--work-dir',type=Path,required=True)
    a=p.parse_args();win=platform.system()=='Windows'
    target='win-x64' if win else 'linux-x64';exe='Cy3DView.exe' if win else 'Cy3DView'
    cli='cyinstall.exe' if win else 'cyinstall'
    work=a.work_dir.resolve();work.mkdir(parents=True,exist_ok=False)
    first=json.loads((a.release_dir/'update.json').read_text())
    next_info=json.loads((a.fixture_release_dir/'update.json').read_text())
    assert first['version']=='0.8.0' and next_info['version']=='0.8.1'
    with zipfile.ZipFile(a.release_dir/f'Cy3DView-0.8.0-{target}.zip') as z:binary=z.read(exe)
    with zipfile.ZipFile(a.fixture_release_dir/f'Cy3DView-0.8.1-{target}.zip') as z:assert z.read(exe)==binary
    baseline=hashlib.sha256(binary).hexdigest()
    feed=work/'feed/MrMybal/Cy3DView';feed.mkdir(parents=True)
    shutil.copytree(a.fixture_release_dir,feed/'v0.8.1')
    checks=[];serial=0
    startup=None
    if win:
        startup=subprocess.STARTUPINFO();startup.dwFlags|=subprocess.STARTF_USESHOWWINDOW;startup.wShowWindow=0
    def check(value,label):
        if not value:raise RuntimeError(label)
        checks.append(label);print('PASS '+label,flush=True)
    def run(cmd,env,codes=(0,),timeout=600):
        nonlocal serial
        serial+=1
        r=subprocess.run([str(x) for x in cmd],env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout,startupinfo=startup)
        (work/f'{serial:03}.log').write_text(r.stdout+'\n'+r.stderr,encoding='utf-8')
        if r.returncode not in codes:raise RuntimeError(f'Code {r.returncode}: {cmd[0]}: '+r.stdout[-1400:]+r.stderr[-600:])
        return r
    def setup(source,env,destination=None):
        if not win:source.chmod(0o755)
        args=[source,'--silent','--log',work/f'setup-{serial}.log']
        if destination:args+=['--dir',destination]
        run(args,env)
    def hashfile(file):return hashlib.sha256(file.read_bytes()).hexdigest()
    def metadata(root):
        receipt=root/'_cyinstall/state/receipt.json'
        return json.loads((receipt if receipt.is_file() else root/'_cyinstall/app-install.json').read_text())
    def labels(sandbox,root):
        if win:
            import winreg
            key=r'Software\CyInstaller-Sandbox\HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\mrmybal.cy3dview'
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER,key) as entry:
                assert winreg.QueryValueEx(entry,'DisplayName')[0]=='Cy3DView'
                assert Path(winreg.QueryValueEx(entry,'InstallLocation')[0]).resolve()==root.resolve()
            links=list((sandbox/'StartMenu').glob('*.lnk'))
            assert any(x.name=='Cy3DView.lnk' for x in links)
            assert not any('(CyInstaller)' in x.name for x in links)
        else:
            links=list((sandbox/'home/.local/share/applications').glob('*.desktop'))
            assert links and any('Name=Cy3DView\n' in x.read_text() for x in links)
            assert not any('Cy3DView (CyInstaller)' in x.read_text() for x in links)
    for case in ['default','custom','existing-suffixed']:
        casework=work/case;casework.mkdir();sandbox=casework/'sandbox'
        env=dict(os.environ,CYI_SANDBOX=str(sandbox),CYI_RELEASES_DIR=str(work/'feed'),CYI_TEST_NO_ELEVATION='1',LIBGL_ALWAYS_SOFTWARE='1')
        for key in ['CYINSTALLER_SIGNING_KEY','CYINSTALLER_ROTATE_FROM_KEY']:env.pop(key,None)
        parent=sandbox/('LocalAppData/Programs' if win else 'home/.local/opt')
        expected=parent/('Cy3DView-CyInstaller' if case=='existing-suffixed' else 'Cy3DView')
        if case=='custom':expected=casework/'Applications choisies/Cy3DView'
        source=a.original_setup if case=='existing-suffixed' else a.release_dir/f"Cy3DView-0.8.0-{target}-setup.{'exe' if win else 'run'}"
        setup(source,env,expected if case=='custom' else None)
        check((expected/exe).is_file() and Path(metadata(expected)['install_dir']).resolve()==expected.resolve(),case+': real setup uses its expected registered location')
        if case=='custom':check(not (parent/'Cy3DView').exists(),'Custom destination does not create an unwanted default installation')
        if case!='existing-suffixed':labels(sandbox,expected);check(True,case+': shortcuts and uninstall display name use Cy3DView')
        check(hashfile(expected/exe)==baseline,case+': application executable is byte-identical to the published binary')
        run([expected/exe,'--language','fr','--managed-smoke',expected/'samples/studio.obj',casework/'start.png'],env)
        check((casework/'start.png').is_file(),case+': installed application starts and confirms health')
        preferences='[Cy3DView]\nlanguage=fr\n';(expected/'Cy3DView.ini').write_text(preferences)
        plugin=expected/'plugins/personal.user';plugin.write_text('user plugin')
        data=casework/'personal-model.user';data.write_text('user model')
        engine=expected/'_cyinstall'/cli
        run([engine,'--json','update','--download-only'],env,codes=(102,))
        run([engine,'--json','update','--apply'],env)
        check(metadata(expected)['version']=='0.8.1' and Path(metadata(expected)['install_dir']).resolve()==expected.resolve(),case+': real packaging update retains the registered directory')
        labels(sandbox,expected)
        check(hashfile(expected/exe)==baseline and (expected/'Cy3DView.ini').read_text()==preferences and plugin.read_text()=='user plugin' and data.read_text()=='user model',case+': update preserves binaries, preferences, additional plugins and personal model')
        if case=='existing-suffixed':check(not (parent/'Cy3DView').exists(),'Updating an older suffixed installation does not relocate it or create another copy')
        run([expected/exe,'--language','en','--managed-smoke',expected/'samples/studio.obj',casework/'updated.png'],env)
        run([engine,'--json','uninstall'],env)
        check(not (expected/exe).exists() and (expected/'Cy3DView.ini').read_text()==preferences and plugin.read_text()=='user plugin' and data.read_text()=='user model',case+': supported uninstall removes managed binaries and preserves user files')
        if win:
            import winreg
            try:winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Software\CyInstaller-Sandbox\HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\mrmybal.cy3dview')
            except FileNotFoundError:pass
            else:raise RuntimeError('Uninstall registration was not removed')
    sandbox=work/'occupied-sandbox';env=dict(os.environ,CYI_SANDBOX=str(sandbox),CYI_TEST_NO_ELEVATION='1')
    occupied=work/'occupied';occupied.mkdir();(occupied/'personal.user').write_text('keep')
    source=a.release_dir/f"Cy3DView-0.8.0-{target}-setup.{'exe' if win else 'run'}"
    run([source,'--silent','--dir',occupied,'--log',work/'occupied.log'],env,codes=(2,))
    check((occupied/'personal.user').read_text()=='keep','Occupied destination is refused without a suffix workaround or data loss')
    portable=work/'portable';portable.mkdir()
    with zipfile.ZipFile(a.release_dir/f'Cy3DView-0.8.0-{target}-portable.zip') as z:
        for info in z.infolist():
            assert not Path(info.filename).is_absolute() and '..' not in Path(info.filename).parts
            z.extract(info,portable)
            if not win and not info.is_dir() and ((info.external_attr>>16)&0o111):(portable/info.filename).chmod(0o755)
    moved=work/'portable déplacé';portable.rename(moved);portable=moved
    env.update(CYI_RELEASES_DIR=str(work/'feed'))
    (portable/'Cy3DView.ini').write_text(preferences)
    run([portable/exe,'--managed-smoke',portable/'samples/studio.obj',work/'portable.png'],env)
    run([portable/'_cyinstall'/cli,'--json','update','--download-only'],env,codes=(102,))
    run([portable/'_cyinstall'/cli,'--json','update','--apply'],env)
    check(metadata(portable)['portable'] and metadata(portable)['install_dir']=='.' and hashfile(portable/exe)==baseline and (portable/'Cy3DView.ini').read_text()==preferences,'Corrected portable starts and updates after moving, preserving relative state and identical binaries')
    (work/'result.json').write_text(json.dumps({'platform':target,'checks':checks,'fixture':'0.8.1 package metadata with unchanged published 0.8.0 application binaries'},indent=2))
    print(str(len(checks))+' packaging/location checks passed.',flush=True)

if __name__=='__main__':main()
