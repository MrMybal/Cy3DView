// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import {createServer} from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {dirname,resolve,join,relative,isAbsolute,extname} from 'node:path';
import {fileURLToPath} from 'node:url';
const project=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const root=process.argv.includes('--readme')?join(project,'build/documentation-work/readme-preview'):join(project,'dist/website');
const port=Number(process.argv.find(x=>x.startsWith('--port='))?.slice(7)||4173);
const types={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json','.png':'image/png','.webp':'image/webp','.svg':'image/svg+xml','.txt':'text/plain; charset=utf-8','.md':'text/plain; charset=utf-8'};
const server=createServer(async(req,res)=>{
 try{
  let url=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname);
  if(url==='/Cy3DView')url='/Cy3DView/';
  if(url.startsWith('/Cy3DView/'))url=url.slice('/Cy3DView'.length);
  let path=resolve(root,'.'+url);
  const delta=relative(root,path);
  if(delta.startsWith('..')||isAbsolute(delta)||url.includes('\0')){res.writeHead(403).end();return;}
  if((await stat(path)).isDirectory())path=join(path,'index.html');
  const body=await readFile(path);
  res.writeHead(200,{'Content-Type':types[extname(path)]||'application/octet-stream','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});res.end(body);
 }catch{res.writeHead(404,{'Content-Type':'text/plain'}).end('Not found');}
});
server.listen(port,'127.0.0.1',()=>console.log(`Local showcase: http://127.0.0.1:${port}/Cy3DView/`));
