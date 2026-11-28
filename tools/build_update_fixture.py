#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Cyberalien
"""Build a genuinely higher-version test executable without editing release sources.

Reuse Ninja's actual compiler/link commands and unchanged dependency libraries.
Only the main translation unit and Windows version resource need another version.
Production objects and the production executable remain untouched.
On Windows run from the same Visual Studio developer environment as the build.
"""
import argparse, json, platform, re, subprocess
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--build-dir',type=Path,required=True)
    p.add_argument('--version',required=True)
    p.add_argument('--ninja',default='ninja')
    a=p.parse_args()
    if not re.fullmatch(r'\d+\.\d+\.\d+',a.version):p.error('Use a numeric test version.')
    build=a.build_dir.resolve()
    fixture=build/('fixture-'+a.version)
    fixture.mkdir(exist_ok=True)
    commands=subprocess.check_output([a.ninja,'-C',str(build),'-t','commands','Cy3DView'],text=True,encoding='utf-8').splitlines()
    win=platform.system()=='Windows'
    main_obj=r'CMakeFiles\Cy3DView.dir\src\main.cpp.obj' if win else 'CMakeFiles/Cy3DView.dir/src/main.cpp.o'
    compile=next(c for c in commands if main_obj in c and (' -c ' in c or ' /c ' in c) and ('link.exe' not in c))
    define=re.search(r'CY3D_VERSION=\\?"([0-9.]+)',compile)
    version=define.group(1)
    new_obj=str(fixture/('main.obj' if win else 'main.o'))
    # Only replace the macro value: the build/source path may contain the version.
    compile=(compile[:define.start(1)]+a.version+compile[define.end(1):]).replace(main_obj,new_obj)
    subprocess.run(compile,shell=True,cwd=build,check=True)
    output=fixture/('Cy3DView.exe' if win else 'Cy3DView')
    if win:
        old_rc=build/'generated/cy3dview.rc'
        new_rc=fixture/'cy3dview.rc'
        resource=old_rc.read_text(encoding='utf-8').replace(version,a.version)
        old_numbers=','.join(version.split('.')+['0'])
        resource=resource.replace(old_numbers,','.join(a.version.split('.')+['0']))
        new_rc.write_text(resource,encoding='utf-8')
        old_res=r'CMakeFiles\Cy3DView.dir\generated\cy3dview.rc.res'
        new_res=str(fixture/'version.res')
        rc=next(c for c in commands if '/fo ' in c and old_res in c)
        rc=rc.replace(str(old_rc),str(new_rc)).replace(old_res,new_res).replace(version,a.version)
        subprocess.run(rc,shell=True,cwd=build,check=True)
        link=next(c for c in commands if '/out:bin\\Cy3DView.exe' in c)
        link=link.replace(main_obj,new_obj).replace(old_res,new_res)
        link=link.replace('/out:bin\\Cy3DView.exe','/out:'+str(output))
        link=link.replace('/implib:Cy3DView.lib','/implib:'+str(fixture/'Cy3DView.lib'))
        link=link.replace('/pdb:bin\\Cy3DView.pdb','/pdb:'+str(fixture/'Cy3DView.pdb'))
    else:
        link=next(c for c in commands if ' -o bin/Cy3DView ' in c)
        link=link.replace(main_obj,new_obj).replace(' -o bin/Cy3DView ',' -o '+str(output)+' ')
    subprocess.run(link,shell=True,cwd=build,check=True)
    print(output)

if __name__=='__main__':main()
