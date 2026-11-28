// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
// Headless Chrome checks: no desktop control, server or downloaded browser.
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {mkdir,readFile,writeFile} from 'node:fs/promises';
import {dirname,join,resolve} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {randomUUID} from 'node:crypto';
const workspace=dirname(fileURLToPath(import.meta.url));
const output=resolve(process.argv[2]??join(workspace,'../Documentation'));
const browser=process.env.CYDOC_CHROME??'C:/Program Files/Google/Chrome/Application/chrome.exe';
const captures=join(workspace,'.cache/browser-check');
const profile=join(captures,randomUUID());
await mkdir(profile,{recursive:true});
const chrome=spawn(browser,['--headless=new','--remote-debugging-port=0',`--user-data-dir=${profile}`,'--no-first-run','--no-default-browser-check','--disable-background-networking','about:blank'],{windowsHide:true,stdio:'ignore'});
let launchError;chrome.on('error',error=>launchError=error);
const pause=ms=>new Promise(r=>setTimeout(r,ms));
let socket;
try{
  let port;
  for(let i=0;i<100;i++){
    if(launchError)throw launchError;
    try{port=(await readFile(join(profile,'DevToolsActivePort'),'utf8')).split('\n')[0];break;}catch{await pause(100);}
  }
  assert.ok(port,'Headless browser did not start');
  const tabs=await(await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  socket=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject;});
  let serial=0;const pending=new Map(),errors=[],remote=[];
  socket.onmessage=event=>{
    const msg=JSON.parse(event.data);
    if(msg.id){const p=pending.get(msg.id);pending.delete(msg.id);msg.error?p.reject(new Error(JSON.stringify(msg.error))):p.resolve(msg.result);}
    if(msg.method==='Runtime.exceptionThrown')errors.push(msg.params.exceptionDetails);
    if(msg.method==='Log.entryAdded'&&msg.params.entry.level==='error')errors.push(msg.params.entry);
    if(msg.method==='Network.requestWillBeSent'&&/^https?:/.test(msg.params.request.url))remote.push(msg.params.request.url);
  };
  const send=(method,params={})=>new Promise((resolve,reject)=>{
    const id=++serial;pending.set(id,{resolve,reject});socket.send(JSON.stringify({id,method,params}));
  });
  const evaluate=async expression=>{
    const result=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
    if(result.exceptionDetails)throw new Error(JSON.stringify(result.exceptionDetails));
    return result.result.value;
  };
  const until=async(expression,label)=>{
    for(let i=0;i<100;i++){if(await evaluate(expression))return;await pause(50);}
    throw new Error('Timed out: '+label);
  };
  await send('Page.enable');await send('Runtime.enable');await send('Log.enable');await send('Network.enable');
  await send('Network.setBlockedURLs',{urls:['http://*','https://*']});
  const manifest=JSON.parse(await readFile(join(output,'DocData/manifest.json'),'utf8'));
  const pageCount=manifest.pages.length,localePageCount=pageCount/manifest.locales.length;
  const base=pathToFileURL(join(output,'Documentation.html')).href;
  const navigate=async(locale,id,anchor='')=>{
    const page=manifest.pages.find(p=>p.id===id&&p.locale===locale);
    await send('Page.navigate',{url:`${base}#/${locale}/${id}${anchor?'/'+anchor:''}`});
    await until(`document.querySelector('main h1')?.textContent===${JSON.stringify(page.title)}&&document.querySelector('article')?.lang===${JSON.stringify(locale)}`,locale+'/'+id);
    if(anchor)assert.ok(await evaluate(`!!document.getElementById(${JSON.stringify(anchor)})`),'Missing anchor');
  };
  const screenshot=async name=>{
    const shot=await send('Page.captureScreenshot',{format:'png'});
    await writeFile(join(captures,name+'.png'),Buffer.from(shot.data,'base64'));
  };
  for(const width of [1440,390]){
    await send('Emulation.setDeviceMetricsOverride',{width,height:width===390?844:1000,deviceScaleFactor:1,mobile:width===390});
    await send('Emulation.setTouchEmulationEnabled',{enabled:width===390});
    for(const page of manifest.pages){
      await navigate(page.locale,page.id);
      const figures=await evaluate(`document.querySelectorAll('[data-cydoc-module]').length`);
      for(let i=0;i<figures;i++){
        await evaluate(`document.querySelectorAll('[data-cydoc-module]')[${i}].scrollIntoView({block:'center',behavior:'instant'})`);
        await until(`document.querySelectorAll('[data-cydoc-module]')[${i}].classList.contains('cy-media')`,'media mount');
      }
      await evaluate(`document.querySelectorAll('img').forEach(i=>i.loading='eager')`);
      await until(`[...document.images].every(i=>i.complete&&i.naturalWidth>0)`,'local images');
      const dimensions=await evaluate(`({width:innerWidth,scroll:document.documentElement.scrollWidth})`);
      assert.ok(dimensions.scroll<=dimensions.width+1,`Horizontal overflow ${page.locale}/${page.id} at ${width}: ${JSON.stringify(dimensions)}`);
      assert.equal(await evaluate(`document.querySelectorAll('.side-nav [data-page]').length`),localePageCount,'Topic tree');
    }
    await navigate('fr','overview');await evaluate(`scrollTo({top:0,behavior:'instant'})`);await screenshot('overview-'+width);
    await navigate('fr','quickstart','open');
    await evaluate(`document.querySelector('.content-steps').scrollIntoView({block:'start',behavior:'instant'})`);
    await screenshot('quickstart-'+width);
    console.log(`Read all ${pageCount} pages with local media at ${width}px.`);
  }
  await navigate('en','overview','first-model');
  await evaluate(`document.querySelector('.locale-control select').value='fr';document.querySelector('.locale-control select').dispatchEvent(new Event('change',{bubbles:true}))`);
  await until(`location.hash==='#/fr/overview/first-model'&&document.querySelector('article')?.lang==='fr'`,'language switch preserves anchor');
  await evaluate(`document.querySelector('[data-header-search]').value='atlas';document.querySelector('[data-header-search]').dispatchEvent(new Event('input',{bubbles:true}))`);
  await until(`document.querySelectorAll('.search-result').length>0`,'search');
  assert.ok(await evaluate(`[...document.querySelectorAll('.search-result')].some(a=>a.hash.includes('/uv-atlas'))`),'Search finds illustrated guides');
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await navigate('fr','export','workflow');
  await until(`!!document.querySelector('.diagram-expand')`,'diagram controls');
  await evaluate(`document.querySelector('.diagram-expand').click()`);
  await until(`!!document.querySelector('dialog[open] .diagram')`,'enlarged diagram');
  await screenshot('diagram-390');
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await until(`!document.querySelector('dialog[open]')`,'close diagram');
  await navigate('fr','formats','points');
  await until(`!!document.querySelector('.cy-gallery .gallery-tab')`,'gallery');
  await evaluate(`document.querySelector('.gallery-tab[data-index="1"]').click()`);
  await until(`document.querySelector('.gallery-tab[data-index="1"]').getAttribute('aria-selected')==='true'`,'gallery selection');
  await until(`!!document.querySelector('.gallery-content img')&&[...document.querySelectorAll('.gallery-content img')].every(i=>i.complete&&i.naturalWidth>0)`,'gallery image');
  await evaluate(`document.querySelector('.gallery-content [data-action=expand]').click()`);
  assert.ok(await evaluate(`!!document.querySelector('.media-expanded')&&!document.fullscreenElement`),'In-window media expansion');
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await navigate('fr','troubleshooting','diagnostic');
  await until(`!!document.querySelector('[data-graph=explore]')`,'graph');
  await evaluate(`document.querySelector('[data-graph=explore]').click()`);
  assert.ok(await evaluate(`document.querySelector('.cy-graph').classList.contains('is-exploring')`),'Graph exploration');
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Escape',code:'Escape',windowsVirtualKeyCode:27});
  assert.ok(await evaluate(`!document.querySelector('.cy-graph').classList.contains('is-exploring')`),'Escape leaves exploration');
  await evaluate(`document.querySelector('.graph-text-view').open=true`);
  await until(`document.querySelectorAll('.graph-node-list>li').length===5`,'graph text alternative');
  await evaluate(`document.querySelector('[data-graph-search]').value='pilote';document.querySelector('[data-graph-search]').dispatchEvent(new Event('input',{bubbles:true}))`);
  assert.ok(await evaluate(`document.querySelectorAll('.graph-node-list>li').length>0&&document.querySelectorAll('.graph-node-list>li').length<5`),'Text alternative search');
  await evaluate(`document.querySelector('.graph-text-view').scrollIntoView({block:'start',behavior:'instant'})`);
  await screenshot('graph-390');
  await evaluate(`document.querySelector('[data-locate-node]').click()`);
  assert.ok(await evaluate(`!!document.querySelector('.graph-node[aria-pressed=true]')`),'Text view locates node');
  await evaluate(`document.querySelector('.graph-node-list a').click()`);
  await until(`location.hash!=='#/fr/troubleshooting/diagnostic'`,'graph contextual link');
  assert.deepEqual(remote,[],'Reader attempted remote requests');
  assert.deepEqual(errors,[],'Browser runtime or resource errors');
  await writeFile(join(captures,'result.json'),JSON.stringify({protocol:'file:',pages:pageCount,widths:[1440,390],remoteRequests:remote,errors,checks:['tree','anchors','language switch','search','local images','gallery selection','in-window enlargement','diagram','graph exploration','graph text search','contextual links']},null,2));
  console.log(`Verified file:// navigation, EN/FR, search, image/gallery, diagram and graph without remote requests. Captures: ${captures}`);
  await send('Browser.close');
}finally{
  socket?.close();
  chrome.kill();
}
