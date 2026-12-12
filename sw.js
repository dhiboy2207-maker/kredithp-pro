const CACHE_NAME = 'myka-kredithp-preview-cache-rc3';
const PREFIX = 'myka-kredithp-preview-cache-';
const ASSETS = ['./','./index.html','./manifest.json','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE_NAME).then(c=>c.addAll(ASSETS))));
self.addEventListener('message',e=>{if(e.data?.type==='SKIP_WAITING')self.skipWaiting();});
self.addEventListener('activate',e=>e.waitUntil((async()=>{
  for(const k of await caches.keys())if(k.startsWith(PREFIX)&&k!==CACHE_NAME)await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==self.location.origin)return;
  const allowed=ASSETS.map(x=>new URL(x,self.registration.scope).href);
  const url=new URL(e.request.url);url.search='';url.hash='';
  if(!allowed.includes(url.href))return;
  e.respondWith((async()=>{
    const c=await caches.open(CACHE_NAME);
    const hit=await c.match(url.href);
    if(hit)return hit;
    const res=await fetch(e.request);
    if(res.ok)await c.put(url.href,res.clone());
    return res;
  })());
});