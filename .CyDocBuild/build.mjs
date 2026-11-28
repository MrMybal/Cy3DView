// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import {spawnSync} from 'node:child_process';
import {mkdir,copyFile,readFile,writeFile} from 'node:fs/promises';
import {dirname,resolve,join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {verifyExport} from './verify.mjs';
const workspace=dirname(fileURLToPath(import.meta.url));
const config=JSON.parse(await readFile(join(workspace,'cydoc.config.json'),'utf8'));
const compiler=JSON.parse(await readFile(join(workspace,'node_modules/cydoc/package.json'),'utf8'));
if(compiler.version!=='0.2.0')throw new Error('Install the pinned CyDoc 0.2.0 archive with npm ci');
const cmake=await readFile(resolve(workspace,'../CMakeLists.txt'),'utf8');
const version=/project\(Cy3DView VERSION ([0-9.]+)/.exec(cmake)?.[1];
if(config.version!==version)throw new Error('Manual version differs from the application');
const command=process.argv[2]??'build';
if(!['build','check'].includes(command))throw new Error('Use build or check');
const run=spawnSync(process.execPath,[join(workspace,'node_modules/cydoc/tools/cli.mjs'),command,join(workspace,'cydoc.config.json')],{stdio:'inherit'});
if(run.status!==0)process.exit(run.status??1);
// CyDoc's stock entry references a demo favicon that is not part of this manual.
// Apply host branding on every generation, keeping all reader resources local.
const entry=resolve(workspace,config.out,'Documentation.html');
await writeFile(entry,(await readFile(entry,'utf8'))
  .replace('<html lang="fr">','<html lang="en">')
  .replace(/<link rel="icon"[^>]+>/,`<link rel="icon" href="DocData/${config.logo}">`)
  .replace(/<title>[^<]+<\/title>/,'<title>Cy3DView — Documentation</title>')
  .replace(/<meta name="description"[^>]+>/,'<meta name="description" content="Cy3DView: inspect, convert and prepare 3D models. English and French manual.">')
  .replace(/<noscript>[\s\S]*?<\/noscript>/,'<noscript>Enable JavaScript to read this manual. Activez JavaScript pour lire ce manuel.</noscript>'));
const notices=resolve(workspace,config.out,'DocData/notices');
await mkdir(notices,{recursive:true});
for(const [name,file] of [['cydoc','LICENSE'],['marked','LICENSE.md'],['prismjs','LICENSE'],['esbuild','LICENSE.md']]){
  await copyFile(join(workspace,'node_modules',name,file),join(notices,name+'.txt'));
}
await copyFile(resolve(workspace,'../LICENSE'),join(notices,'cy3dview.txt'));
await copyFile(resolve(workspace,'../NOTICE'),join(notices,'cy3dview-NOTICE.txt'));
console.log('Reader dependency notices included.');
await verifyExport(resolve(workspace,config.out));
