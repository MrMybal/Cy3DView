#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Test actual GitHub-mode setups, portable updates and rollback in isolation.

No signing keys are generated or read. Run Linux under xvfb-run. The fixture
executable is genuinely recompiled with build_update_fixture.py at a higher
version, leaving the production executable unchanged.
"""
import argparse,hashlib,json,os,platform,re,shutil,subprocess,time,uuid,zipfile
from pathlib import Path

def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--engine-dir',type=Path,required=True)
    p.add_argument('--build-dir',type=Path,default=root/'build/Release')
    p.add_argument('--release-dir',type=Path,required=True)
    p.add_argument('--fixture-executable',type=Path,required=True)
    p.add_argument('--work-dir',type=Path,help='New isolated test directory; defaults to build/release-test-<platform>-<id>.')
    a=p.parse_args()
    win=platform.system()=='Windows';target='win-x64' if win else 'linux-x64'
    exe='Cy3DView.exe' if win else 'Cy3DView';cli_name='cyinstall.exe' if win else 'cyinstall'
    version=re.search(r'project\(Cy3DView VERSION ([0-9.]+)',(root/'CMakeLists.txt').read_text()).group(1)
    parts=version.split('.');parts[-1]=str(int(parts[-1])+1);next_version='.'.join(parts)
    work=(a.work_dir or root/'build'/('release-test-'+target+'-'+uuid.uuid4().hex)).resolve()
    work.mkdir(parents=True)
    sandbox=work/'sandbox';feed=work/'feed';repo=feed/'MrMybal/Cy3DView'
    env=dict(os.environ,CYI_SANDBOX=str(sandbox),CYI_RELEASES_DIR=str(feed),CYI_TEST_NO_ELEVATION='1',LIBGL_ALWAYS_SOFTWARE='1')
    for key in ('CYINSTALLER_SIGNING_KEY','CYINSTALLER_ROTATE_FROM_KEY'):env.pop(key,None)
    startup=None
    if win:
        startup=subprocess.STARTUPINFO();startup.dwFlags|=subprocess.STARTF_USESHOWWINDOW;startup.wShowWindow=0
    checks=[];serial=0
    def check(condition,label):
        if not condition:raise RuntimeError(label)
        checks.append(label);print('PASS '+label,flush=True)
    def run(command,codes=(0,),timeout=300):
        nonlocal serial
        serial+=1
        r=subprocess.run([str(x) for x in command],env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout,startupinfo=startup)
        (work/f'{serial:03}.log').write_text(r.stdout+'\n'+r.stderr,encoding='utf-8')
        if r.returncode not in codes:raise RuntimeError(f'Unexpected code {r.returncode}: {command[0]}: '+r.stdout[-1800:]+r.stderr[-1000:])
        events=[]
        for line in r.stdout.splitlines():
            try:events.append(json.loads(line))
            except ValueError:pass
        return r.returncode,next((e for e in reversed(events) if e.get('type')=='result'),{})
    def extract(archive,destination):
        destination.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                relative=Path(info.filename)
                if relative.is_absolute() or '..' in relative.parts:raise RuntimeError('Unsafe archive path')
                z.extract(info,destination)
                if not win and not info.is_dir() and ((info.external_attr>>16)&0o111):
                    (destination/info.filename).chmod(0o755)
    def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
    first=repo/('v'+version);first.mkdir(parents=True)
    for file in a.release_dir.iterdir():
        if file.is_file():shutil.copyfile(file,first/file.name)
    payload=work/'next-payload'
    extract(first/f'Cy3DView-{version}-{target}.zip',payload)
    shutil.copyfile(a.fixture_executable,payload/exe)
    if not win:(payload/exe).chmod(0o755)
    check(digest(payload/exe)!=digest(a.build_dir/'bin'/exe),'Higher test version contains a genuinely recompiled executable')
    changelog=work/'CHANGELOG.md'
    changelog.write_text(f'## [{next_version}] - 2026-11-28\n- Update fixture.\n\n'+(root/'CHANGELOG.md').read_text(encoding='utf-8'))
    second=repo/('v'+next_version)
    for previous_test in (root/'build').glob('release-test-'+target+'-*'):
        previous=previous_test/'feed/MrMybal/Cy3DView'
        candidate=previous/('v'+next_version)
        if candidate==second or not (candidate/'update.json').is_file():continue
        if (previous/('v'+version)/'update.json').read_bytes()!=(first/'update.json').read_bytes():continue
        if (candidate/'cyinstaller.json').read_bytes()!=(first/'cyinstaller.json').read_bytes():continue
        with zipfile.ZipFile(candidate/f'Cy3DView-{next_version}-{target}.zip') as z:
            if hashlib.sha256(z.read(exe)).hexdigest()!=digest(a.fixture_executable):continue
        shutil.copytree(candidate,second)
        break
    else:
        run(['python' if win else 'python3',root/'tools/build_installer.py','--engine-dir',a.engine_dir,'--package-dir',payload,
             '--output-dir',second,'--version',next_version,'--changelog',changelog,'--previous',first/'update.json'])
    check(not (second/'update.json.sig').exists(),'Fixtures use explicit GitHub mode without signatures or keys')
    install=work/'installed'
    setup=first/f"Cy3DView-{version}-{target}-setup.{'exe' if win else 'run'}"
    if not win:setup.chmod(0o755)
    occupied=work/'occupied';occupied.mkdir();(occupied/'user.txt').write_text('keep')
    occupied_log=work/'occupied-setup.log'
    code,_=run([setup,'--silent','--dir',occupied,'--log',occupied_log],codes=(2,))
    diagnostic=(occupied_log.read_text(encoding='utf-8') if occupied_log.exists() else '')+(work/f'{serial:03}.log').read_text(encoding='utf-8')
    diagnostic=diagnostic.lower()
    check('not empty' in diagnostic and (occupied/'user.txt').read_text()=='keep','Occupied first destination is refused without data loss')
    run([setup,'--silent','--dir',install,'--log',work/'setup.log'])
    engine=install/'_cyinstall'/cli_name
    check(engine.is_file() and (install/'Documentation/Documentation.html').is_file(),'Actual offline setup installs the complete viewer, engine and manual')
    probe=a.build_dir/'bin'/('cy3d_update_test.exe' if win else 'cy3d_update_test')
    run([install/exe,'--language','fr','--managed-smoke',install/'samples/studio.obj',work/'installed.png'])
    code,_=run([probe,'--root',install,'check'],codes=(100,))
    check(code==100,'Application adapter discovers the next GitHub-mode version')
    prefs='[Cy3DView]\nlanguage=fr\n'
    (install/'Cy3DView.ini').write_text(prefs)
    (install/'plugins/custom.user').write_text('custom plugin data')
    _,event=run([engine,'--json','update','--download-only'],codes=(102,))
    check(event.get('code')==102,'Installed engine verifies and prepares the update')
    relaunch=f'--managed-smoke "{install / "samples/studio.obj"}" "{work / "relaunched.png"}"'
    run([engine,'--json','update','--apply','--relaunch','--relaunch-args',relaunch])
    deadline=time.monotonic()+45
    while not (work/'relaunched.png').exists() and time.monotonic()<deadline:time.sleep(.2)
    check((work/'relaunched.png').is_file(),'Engine relaunches the real higher-version application with startup confirmation')
    check((install/'Cy3DView.ini').read_text()==prefs and (install/'plugins/custom.user').read_text()=='custom plugin data','Installed update preserves preferences and extra plugins')
    run([engine,'--json','rollback'])
    check(digest(install/exe)==digest(a.build_dir/'bin'/exe),'Installed rollback restores the actual original executable')
    run([engine,'--json','verify'])

    archive=first/f'Cy3DView-{version}-{target}-portable.zip'
    portable=work/'portable A';other=work/'portable B'
    extract(archive,portable);extract(archive,other)
    if not win:
        for copy in (portable,other):
            for name in ('Cy3DView','CyInstallerUpdate','_cyinstall/cyinstall','_cyinstall/cyinstall-ui'):(copy/name).chmod(0o755)
    marker=json.loads((portable/'_cyinstall/portable.json').read_text())
    check(marker['portable_format']==1 and marker['app_id']=='mrmybal.cy3dview','Complete user archive contains genuine relative portable state')
    (portable/'Cy3DView.ini').write_text(prefs)
    (portable/'plugins/custom.user').write_text('portable plugin data')
    (portable/'UserData/data').mkdir(parents=True,exist_ok=True)
    (portable/'UserData/data/model.user').write_text('personal data')
    guard=digest(other/exe);installed_guard=digest(install/exe)
    moved=work/'portable déplacé';portable.rename(moved);portable=moved
    engine=portable/'_cyinstall'/cli_name
    run([portable/exe,'--language','en','--managed-smoke',portable/'samples/studio.obj',work/'portable.png'])
    run([probe,'--root',portable,'check'],codes=(100,))
    check((work/'portable.png').exists(),'Moved portable viewer starts, confirms health and invokes its own adapter')
    package=second/f'Cy3DView-{next_version}-{target}-portable-payload.zip'
    original=package.read_bytes();package.write_bytes(bytes([original[0]^1])+original[1:])
    try:
        code,event=run([engine,'--json','update','--download-only'],codes=(4,))
        check(event.get('code')==4 and digest(portable/exe)==guard,'Altered portable payload is refused before replacing any application file')
    finally:package.write_bytes(original)
    run([engine,'--json','update','--download-only'],codes=(102,))
    # Exercise the adapter's real update-window entry point separately in the UI tests.
    run([engine,'--json','update','--apply'])
    check(digest(portable/exe)==digest(payload/exe),'Portable update applies the genuine higher-version executable')
    check((portable/'Cy3DView.ini').read_text()==prefs and (portable/'plugins/custom.user').read_text()=='portable plugin data' and (portable/'UserData/data/model.user').read_text()=='personal data','Portable update preserves configuration, added plugins and user data')
    run([portable/exe,'--language','fr','--managed-smoke',portable/'samples/studio.obj',work/'portable-next.png'])
    again=work/'portable déplacé encore';portable.rename(again);portable=again;engine=portable/'_cyinstall'/cli_name
    run([engine,'--json','rollback'])
    check(digest(portable/exe)==guard,'Portable rollback still works after a second move')
    check(digest(other/exe)==guard and digest(install/exe)==installed_guard,'Other portable copy and distinct installation remain unchanged')
    check((portable/'Cy3DView.ini').read_text()==prefs and (portable/'UserData/data/model.user').read_text()=='personal data','Rollback preserves portable user files')
    run([probe,'--root',portable,'confirm'])
    receipt=portable/'_cyinstall/state/receipt.json'
    old=receipt.read_bytes();state=json.loads(old)
    state['signing']={'mode':'ed25519','publisher_key':'ed25519:f8YOGh0TEyeeuUkc/ISp1RcIgtuWnC4u1bEI6GQg3oU='}
    state['publisher_key']=state['signing']['publisher_key']
    receipt.write_text(json.dumps(state))
    try:
        code,_=run([engine,'--json','check'],codes=range(1,256))
        check(code not in (100,102),'A previously adopted signed policy refuses a downgrade to GitHub mode')
    finally:receipt.write_bytes(old)
    (work/'result.json').write_text(json.dumps({'platform':target,'version':version,'next_version':next_version,'checks':checks},indent=2))
    print(f'{len(checks)} installer/update checks passed: {work}')

if __name__=='__main__':main()
