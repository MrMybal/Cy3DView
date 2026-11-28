// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import assert from 'node:assert/strict';
import {readFile,readdir,stat} from 'node:fs/promises';
import {dirname,resolve,join,relative,isAbsolute} from 'node:path';
import {fileURLToPath} from 'node:url';
const workspace=dirname(fileURLToPath(import.meta.url));
export async function verifyExport(output){
  const data=join(output,'DocData');
  const manifest=JSON.parse(await readFile(join(data,'manifest.json'),'utf8'));
  const report=JSON.parse(await readFile(join(data,'translation-report.json'),'utf8'));
  const contract=JSON.parse(await readFile(join(workspace,'public-contract.json'),'utf8'));
  const config=JSON.parse(await readFile(join(workspace,'cydoc.config.json'),'utf8'));
  assert.equal(manifest.defaultLocale,'en');
  assert.deepEqual(manifest.locales.map(l=>l.code).sort(),['en','fr']);
  assert.equal(report.missing.length+report.outdated.length,0,'Incomplete translations');
  const locales=Object.fromEntries(['en','fr'].map(locale=>[locale,new Map(manifest.pages.filter(p=>p.locale===locale).map(p=>[p.id,p]))]));
  assert.deepEqual([...locales.en.keys()].sort(),[...locales.fr.keys()].sort());
  for(const [id,en] of locales.en){
    const fr=locales.fr.get(id);
    assert.equal(en.revision,fr.sourceRevision,`Translation revision: ${id}`);
    assert.notEqual(en.text,fr.text,`Untranslated page: ${id}`);
    for(const key of ['parent','previous','next','kind'])assert.equal(en[key],fr[key],`${id}/${key}`);
    assert.equal(en.kind,'guide',`Illustrated guide missing from guide search: ${id}`);
    assert.deepEqual(en.headings.map(h=>h.id),fr.headings.map(h=>h.id),`Section parity: ${id}`);
    const mediaIds=page=>[...page.html.matchAll(/data-cydoc-id="([^"]+)"/g)].map(m=>m[1]);
    assert.deepEqual(mediaIds(en),mediaIds(fr),`Media parity: ${id}`);
  }
  for(const [locale,pages] of Object.entries(locales))for(const [id,address] of Object.entries(contract)){
    const page=pages.get(id);assert.ok(page,`Removed page: ${locale}/${id}`);
    for(const anchor of address.anchors)assert.ok(page.headings.some(h=>h.id===anchor),`Removed anchor: ${locale}/${id}#${anchor}`);
    for(const media of address.media)assert.ok(page.html.includes(`data-cydoc-id="${media}"`),`Removed media: ${locale}/${id}/${media}`);
  }
  for(const page of manifest.pages){
    assert.ok(!/DocAI|translation-report|AI coding assistants|npm ci|CyDocBuild/.test(page.html),`Internal content: ${page.id}`);
    for(const match of page.html.matchAll(/(?:src|href)="([^"]+)"/g)){
      const url=match[1].replaceAll('&amp;','&');
      if(url.startsWith('#/')||/^https?:|^mailto:/.test(url))continue;
      assert.ok(url.startsWith('assets/'),`Unexpected runtime URL: ${url}`);
      await stat(join(data,decodeURIComponent(url)));
    }
    const decode=value=>value.replaceAll('&quot;','"').replaceAll('&#39;',"'").replaceAll('&lt;','<').replaceAll('&gt;','>').replaceAll('&amp;','&');
    for(const match of page.html.matchAll(/data-cydoc-module="([^"]+)"/g))assert.ok(config.modules.includes(match[1]),`Disabled reader: ${match[1]}`);
    for(const match of page.html.matchAll(/data-config="([^"]+)"/g)){
      const media=JSON.parse(decode(match[1]));
      for(const item of media.items??[])if(item.type)assert.ok(config.modules.includes(item.type),`Disabled gallery child: ${item.type}`);
    }
  }
  const html=await readFile(join(output,'Documentation.html'),'utf8');
  assert.ok(!/type="module"|<iframe|https?:\/\//.test(html),'Reader must use local classic scripts');
  for(const [,url] of html.matchAll(/(?:src|href)="([^"]+)"/g)){
    const path=resolve(output,url),delta=relative(output,path);
    assert.ok(!delta.startsWith('..')&&!isAbsolute(delta),'Entry asset escapes export');
    await stat(path);
  }
  const moduleFiles=(await readdir(data)).filter(f=>/^media-.*\.js$/.test(f)).sort();
  assert.deepEqual(moduleFiles,config.modules.map(m=>`media-${m}.js`).sort());
  for(const name of ['cydoc','marked','prismjs','esbuild','cy3dview','cy3dview-NOTICE'])await stat(join(data,'notices',name+'.txt'));
  await stat(join(output,'DocAI.md'));
  async function walk(folder){for(const item of await readdir(folder,{withFileTypes:true})){
    assert.ok(!/^(?:node_modules|\.CyDocBuild|\.git|internal|manual)$/.test(item.name),`Private build input exported: ${item.name}`);
    if(item.isDirectory())await walk(join(folder,item.name));
  }}
  await walk(output);
  console.log(`Verified ${manifest.pages.length} EN/FR pages, legacy addresses, reading paths, assets and reader boundaries.`);
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url))await verifyExport(resolve(process.argv[2]??join(workspace,'../Documentation')));
