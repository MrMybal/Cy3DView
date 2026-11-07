// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import {readFile,readdir,stat} from 'node:fs/promises';
import {dirname,resolve,join,relative,isAbsolute} from 'node:path';
import {fileURLToPath} from 'node:url';
import {copy} from './content.mjs';
const project=resolve(dirname(fileURLToPath(import.meta.url)),'..'),output=join(project,'dist/website');
const html=await readFile(join(output,'index.html'),'utf8');
const manifest=JSON.parse(await readFile(join(output,'manual/DocData/manifest.json'),'utf8'));
const translations=JSON.parse(await readFile(join(output,'manual/DocData/translation-report.json'),'utf8'));
if(translations.missing.length||translations.outdated.length)throw new Error('Incomplete manual translations');
for(const [locale,messages] of Object.entries(copy))for(const key of Object.keys(copy.en))if(!messages[key]?.trim())throw new Error(`Missing ${locale}/${key}`);
for(const match of html.matchAll(/data-i18n(?:-alt|-label)?="([^"]+)"/g))if(!copy.en[match[1]])throw new Error('Unknown UI text: '+match[1]);
for(const match of html.matchAll(/data-doc="([^"]+)"/g)){
 const [id,anchor]=match[1].split('#');
 for(const locale of ['en','fr']){
  const page=manifest.pages.find(page=>page.id===id&&page.locale===locale);
  if(!page)throw new Error('Missing manual page: '+locale+'/'+id);
  if(anchor&&!page.html.includes(`id="${anchor}"`))throw new Error('Missing manual section: '+locale+'/'+match[1]);
 }
}
for(const match of html.matchAll(/(?:src|href)="([^"]+)"/g)){
 const target=match[1];
 if(target.startsWith('#')){if(!html.includes(`id="${target.slice(1)}"`))throw new Error('Missing section: '+target);continue;}
 if(/^https:\/\//.test(target))continue;
 if(target.startsWith('/')||/^\w+:/.test(target))throw new Error('Nonportable local URL: '+target);
 const path=resolve(output,decodeURIComponent(target.split('#')[0].split('?')[0]));
 const delta=relative(output,path);
 if(delta.startsWith('..')||isAbsolute(delta))throw new Error('URL escapes showcase');
 if(!(await stat(path)).isFile())throw new Error('Missing local file: '+target);
}
async function walk(dir){for(const item of await readdir(dir,{withFileTypes:true})){
 const path=join(dir,item.name);
 if(/^(?:\.git|\.env|\.CyDocBuild|node_modules)$|\.(?:pdb|log|ini|blend1)$/i.test(item.name))throw new Error('Unexpected distributed file: '+item.name);
 if(item.isDirectory())await walk(path);
}}
await walk(output);
for(const entry of ['Documentation.html','DocAI.md','DocData/data.js','DocData/viewer.js','DocData/viewer.css','DocData/notices/cydoc.txt'])await stat(join(output,'manual',entry));
for(const file of ['README.md','README.fr.md','VERSION.md','VERSION.fr.md']){
 const content=await readFile(join(project,file),'utf8');
 if(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/.test(content))throw new Error('Control character in '+file);
 for(const match of content.matchAll(/(?:\]\(|href=")([^\s)"#]+)(?:[^)"]*)[)"]/g)){
  const target=match[1];
  if(/^https?:/.test(target))continue;
  await stat(resolve(project,target.split('?')[0]));
 }
}
console.log(`Verified showcase links, EN/FR routes, ${manifest.pages.length} manual pages and artifact boundaries.`);
