/* Measure each original alpha silhouette; no asset edits. Scoped to Infinite and Locker. */
(()=>{
'use strict';
const selector='#mainView .familyRow img,#lockerView .lockerBaseCard img,#lockerView .lockerVariantCard img',cache=new Map(),watched=new WeakSet();
function metrics(img){
 const key=img.currentSrc||img.src;if(cache.has(key))return cache.get(key);
 if(new URL(key,location.href).origin!==location.origin)return null;
 const c=document.createElement('canvas'),w=img.naturalWidth,h=img.naturalHeight;if(!w||!h)return null;
 const k=Math.min(1,256/Math.max(w,h));c.width=Math.max(1,Math.round(w*k));c.height=Math.max(1,Math.round(h*k));
 const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(img,0,0,c.width,c.height);
 let data;try{data=ctx.getImageData(0,0,c.width,c.height).data}catch(_){return null}
 let x0=c.width,y0=c.height,x1=-1,y1=-1;
 for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++)if(data[(y*c.width+x)*4+3]>=24){x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)}
 if(x1<x0)return null;const m={x0:x0/c.width,y0:y0/c.height,x1:(x1+1)/c.width,y1:(y1+1)/c.height};cache.set(key,m);return m;
}
function normalize(img){
 if(!img.complete||!img.naturalWidth)return;
 const w=img.clientWidth,h=img.clientHeight;if(!w||!h)return;
 const m=metrics(img);if(!m)return;
 const fit=Math.min(w/img.naturalWidth,h/img.naturalHeight),rw=img.naturalWidth*fit,rh=img.naturalHeight*fit;
 const bw=(m.x1-m.x0)*rw,bh=(m.y1-m.y0)*rh;if(!bw||!bh)return;
 const scale=Math.min(2.4,.92*Math.min(w/bw,h/bh));
 const dx=(.5-(m.x0+m.x1)/2)*rw*scale/w*100,dy=(.5-(m.y0+m.y1)/2)*rh*scale/h*100;
 img.style.setProperty('--scl-art-scale',scale.toFixed(4));img.style.setProperty('--scl-art-dx',dx.toFixed(3)+'%');img.style.setProperty('--scl-art-dy',dy.toFixed(3)+'%');img.dataset.sclArtNormalized='true';
}
const resize=new ResizeObserver(entries=>entries.forEach(e=>normalize(e.target)));
function scan(){document.querySelectorAll(selector).forEach(img=>{if(img.closest('#mainView')&&!document.body.classList.contains('season-c8s1'))return;if(!watched.has(img)){watched.add(img);img.addEventListener('load',()=>normalize(img));resize.observe(img)}normalize(img)})}
let pending=false;function queue(){if(pending)return;pending=true;requestAnimationFrame(()=>{pending=false;scan()})}
const observer=new MutationObserver(queue);for(const id of ['familyRows','lockerBaseGrid','lockerVariantGrid'])observer.observe(document.getElementById(id),{childList:true,subtree:true});
observer.observe(document.body,{attributes:true,attributeFilter:['class']});queue();
})();
