// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import {readFile,writeFile,mkdir,cp,readdir,unlink} from 'node:fs/promises';
import {dirname,resolve,join} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {copy,scenes} from './content.mjs';
import {render} from './template.mjs';
const source=dirname(fileURLToPath(import.meta.url));
const project=resolve(source,'..');
const output=join(project,'dist/website');
const version=/project\(Cy3DView VERSION ([0-9.]+)/.exec(await readFile(join(project,'CMakeLists.txt'),'utf8'))?.[1];
for(const locale of ['en','fr'])if(!copy[locale]['hero.status'].startsWith(version+' '))throw new Error('Showcase version differs from the application');
const en=Object.keys(copy.en).sort(),fr=Object.keys(copy.fr).sort();
if(JSON.stringify(en)!==JSON.stringify(fr))throw new Error('English/French translation keys differ');
for(const [locale,messages] of Object.entries(copy))for(const [key,value] of Object.entries(messages)){
  if(typeof value!=='string'||!value.trim())throw new Error(`Empty ${locale} translation: ${key}`);
}
const manual=spawnSync(process.execPath,[join(project,'.CyDocBuild/build.mjs')],{stdio:'inherit'});
if(manual.status!==0)throw new Error('Manual generation failed; run npm ci --prefix .CyDocBuild first');
await mkdir(join(output,'assets/screenshots'),{recursive:true});
const hash=data=>createHash('sha256').update(data).digest('hex').slice(0,12);
const imagePaths={};
for(const name of await readdir(join(source,'assets/screenshots'))){
 if(!name.endsWith('.webp'))continue;
 const bytes=await readFile(join(source,'assets/screenshots',name));
 const revised=name.replace('.webp','.'+hash(bytes)+'.webp');
 await writeFile(join(output,'assets/screenshots',revised),bytes);
 imagePaths[name.slice(0,-5)]='./assets/screenshots/'+revised;
}
for(const name of ['overview','materials','uv-atlas','updates',...scenes])if(!imagePaths[name])throw new Error('Missing public capture: '+name);
const logo=await readFile(join(source,'assets/logo.png'));
const logoPath='./assets/logo.'+hash(logo)+'.png';
await writeFile(join(output,logoPath),logo);
const {build}=await import(pathToFileURL(join(project,'.CyDocBuild/node_modules/esbuild/lib/main.js')));
const bundle=await build({entryPoints:[join(source,'main.mjs')],bundle:true,format:'iife',target:'es2020',minify:true,write:false,define:{__IMAGE_PATHS__:JSON.stringify(imagePaths)}});
const script=bundle.outputFiles[0].contents;
const styles=await readFile(join(source,'styles.css'));
const jsPath='./assets/site.'+hash(script)+'.js',cssPath='./assets/site.'+hash(styles)+'.css';
await writeFile(join(output,jsPath),script);
await writeFile(join(output,cssPath),styles);
// Remove only obsolete files owned by the revisioned-asset generator.
const current=new Set([jsPath.split('/').at(-1),cssPath.split('/').at(-1),logoPath.split('/').at(-1)]);
for(const name of await readdir(join(output,'assets'))){
 if(/^(?:site\.[a-f0-9]{12}\.(?:js|css)|logo\.[a-f0-9]{12}\.png)$/.test(name)&&!current.has(name))await unlink(join(output,'assets',name));
}
const currentImages=new Set(Object.values(imagePaths).map(path=>path.split('/').at(-1)));
for(const name of await readdir(join(output,'assets/screenshots'))){
 if(/^[a-z-]+\.[a-f0-9]{12}\.webp$/.test(name)&&!currentImages.has(name))await unlink(join(output,'assets/screenshots',name));
}
let html=render().replace('__STYLE__',cssPath).replace('__SCRIPT__',jsPath).replaceAll('./assets/logo.png',logoPath);
for(const [name,path] of Object.entries(imagePaths))html=html.replaceAll('./assets/screenshots/'+name+'.webp',path);
await writeFile(join(output,'index.html'),html);
await cp(join(project,'Documentation'),join(output,'manual'),{recursive:true});
await cp(join(project,'LICENSE'),join(output,'LICENSE'));
await cp(join(project,'NOTICE'),join(output,'NOTICE'));
await writeFile(join(output,'.nojekyll'),'');
await writeFile(join(output,'asset-manifest.json'),JSON.stringify({version,script:jsPath,stylesheet:cssPath,images:imagePaths},null,2));
const check=spawnSync(process.execPath,[join(source,'verify.mjs')],{stdio:'inherit'});
if(check.status!==0)throw new Error('Showcase verification failed');
console.log(`Showcase: ${en.length} translated strings per locale → ${output}`);
