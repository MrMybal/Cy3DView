// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Cyberalien
import {copy, scenes} from './content.mjs';
const imagePaths = __IMAGE_PATHS__;
let language = new URL(location.href).searchParams.get('lang') === 'fr' ? 'fr' : 'en';
let activeScene = scenes[0];
const dialog = document.querySelector('#lightbox');
const menu = document.querySelector('.menu');
let openedBy, scrollPosition = 0, previousOverflow = '';
function manualUrl(target) {
  const [page,anchor] = target.split('#');
  return `./manual/Documentation.html#/${language}/${encodeURIComponent(page)}${anchor?'/'+encodeURIComponent(anchor):''}`;
}
function localize() {
  const strings = copy[language];
  document.documentElement.lang = language;
  document.title = strings['meta.title'];
  document.querySelector('meta[name="description"]').content = strings['meta.description'];
  document.querySelector('meta[property="og:title"]').content = strings['meta.title'];
  document.querySelector('meta[property="og:description"]').content = strings['meta.description'];
  document.querySelectorAll('[data-i18n]').forEach(el => el.textContent = strings[el.dataset.i18n]);
  document.querySelectorAll('[data-i18n-alt]').forEach(el => el.alt = strings[el.dataset.i18nAlt]);
  document.querySelectorAll('[data-i18n-label]').forEach(el => el.setAttribute('aria-label',strings[el.dataset.i18nLabel]));
  document.querySelectorAll('[data-doc]').forEach(el => el.href = manualUrl(el.dataset.doc));
  document.querySelectorAll('[data-lang]').forEach(el => el.setAttribute('aria-pressed',String(el.dataset.lang===language)));
  document.querySelectorAll('[data-shot]').forEach(el => el.setAttribute('aria-label',strings['lightbox.open']+': '+strings[el.dataset.caption]));
}
function setLanguage(next, updateUrl=true) {
  language = next==='fr'?'fr':'en';
  if(updateUrl) {
    const url = new URL(location.href);
    url.searchParams.set('lang',language);
    history.replaceState(null,'',url);
  }
  localize();
}
document.querySelectorAll('[data-lang]').forEach(button => button.addEventListener('click',()=>setLanguage(button.dataset.lang)));
menu.addEventListener('click',()=>{
  const expanded = menu.getAttribute('aria-expanded')!=='true';
  menu.setAttribute('aria-expanded',String(expanded));
  document.querySelector('#navigation').classList.toggle('expanded',expanded);
});
document.querySelector('#navigation').addEventListener('click',event=>{
  if(event.target.closest('a')){menu.setAttribute('aria-expanded','false');document.querySelector('#navigation').classList.remove('expanded');}
});
document.addEventListener('keydown',event=>{
  if(event.key==='Escape'&&menu.getAttribute('aria-expanded')==='true'){
    menu.setAttribute('aria-expanded','false');
    document.querySelector('#navigation').classList.remove('expanded');
    menu.focus();
  }
});
function chooseScene(id,focus=false) {
  activeScene = id;
  const panel = document.querySelector('#scene-panel');
  panel.setAttribute('aria-labelledby','tab-'+id);
  panel.querySelector('h3').dataset.i18n = 'scene.'+id+'.title';
  panel.querySelector('.scene-copy p').dataset.i18n = 'scene.'+id+'.body';
  panel.querySelector('[data-doc]').dataset.doc = id==='animation'?'animation#playback':'formats#points';
  const image = panel.querySelector('.shot img');
  image.src = imagePaths[id];
  image.dataset.i18nAlt = 'scene.'+id+'.alt';
  panel.querySelector('[data-shot]').dataset.caption = 'scene.'+id+'.title';
  panel.querySelector('figcaption').dataset.i18n = 'scene.'+id+'.title';
  document.querySelectorAll('[data-scene]').forEach(button=>{
    const selected = button.dataset.scene===id;
    button.setAttribute('aria-selected',String(selected));
    button.tabIndex = selected?0:-1;
    if(focus&&selected)button.focus();
  });
  localize();
}
document.querySelectorAll('[data-scene]').forEach(button=>{
  button.addEventListener('click',()=>chooseScene(button.dataset.scene));
  button.addEventListener('keydown',event=>{
    const index=scenes.indexOf(activeScene);
    let next;
    if(event.key==='ArrowRight')next=scenes[(index+1)%scenes.length];
    if(event.key==='ArrowLeft')next=scenes[(index+scenes.length-1)%scenes.length];
    if(event.key==='Home')next=scenes[0];
    if(event.key==='End')next=scenes.at(-1);
    if(next){event.preventDefault();chooseScene(next,true);}
  });
});
document.querySelectorAll('[data-shot]').forEach(button=>button.addEventListener('click',()=>{
  openedBy=button;
  scrollPosition=window.scrollY;
  previousOverflow=document.documentElement.style.overflow;
  const image=button.querySelector('img');
  document.querySelector('#lightbox-image').src=image.src;
  document.querySelector('#lightbox-image').alt=image.alt;
  document.querySelector('#lightbox-caption').textContent=copy[language][button.dataset.caption];
  dialog.showModal();
  document.documentElement.style.overflow='hidden';
  dialog.querySelector('.close').focus();
}));
dialog.querySelector('.close').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',event=>{if(event.target===dialog)dialog.close();});
dialog.addEventListener('keydown',event=>{
  if(event.key==='Tab'){event.preventDefault();dialog.querySelector('.close').focus();}
});
dialog.addEventListener('close',()=>{
  document.documentElement.style.overflow=previousOverflow;
  openedBy?.focus({preventScroll:true});
  window.scrollTo({top:scrollPosition,behavior:'instant'});
});
window.addEventListener('popstate',()=>setLanguage(new URL(location.href).searchParams.get('lang'),false));
const selection=new URL(location.href).searchParams.get('lang');
setLanguage(language,selection!==null&&selection!=='en'&&selection!=='fr');
