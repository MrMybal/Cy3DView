// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import {spawnSync} from 'node:child_process';
import {mkdir,copyFile,readFile} from 'node:fs/promises';
import {dirname,resolve,join} from 'node:path';
import {fileURLToPath} from 'node:url';
const workspace=dirname(fileURLToPath(import.meta.url));
const config=JSON.parse(await readFile(join(workspace,'cydoc.config.json'),'utf8'));
const cmake=await readFile(resolve(workspace,'../CMakeLists.txt'),'utf8');
const version=/project\(Cy3DView VERSION ([0-9.]+)/.exec(cmake)?.[1];
if(config.version!==version)throw new Error('Manual version differs from the application');
const run=spawnSync(process.execPath,[join(workspace,'node_modules/cydoc/tools/cli.mjs'),'build',join(workspace,'cydoc.config.json')],{stdio:'inherit'});
if(run.status!==0)process.exit(run.status??1);
const notices=resolve(workspace,config.out,'DocData/notices');
await mkdir(notices,{recursive:true});
for(const [name,file] of [['cydoc','LICENSE'],['marked','LICENSE.md'],['prismjs','LICENSE'],['esbuild','LICENSE.md']]){
  await copyFile(join(workspace,'node_modules',name,file),join(notices,name+'.txt'));
}
console.log('Reader dependency notices included.');
