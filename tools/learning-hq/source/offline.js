/* Offline: all non-private course/language JSON content. Confirm cache presence before reporting success. */
const offlineMB=()=>Math.ceil(OFFLINE_CONTENT.reduce((sum,item)=>sum+item.bytes,0)/1000000);
const offlineBox=()=>`<section class="band"><h2>Use courses offline</h2>
  <p class="small">Open this app online first. Courses are cached as you study; save all ${OFFLINE_CONTENT.length} course and language files (about ${offlineMB()} MB) for a trip or weak connection. Large downloads need sufficient available space. Browser storage may be cleared by the device.</p>
  <button class="btn quiet" data-act="saveAllOffline">Save all learning files offline</button><p id="offline-save-result" role="status" class="small muted" aria-live="polite"></p></section>`;
async function verifiedLearningCache(file){
  const url=new URL(file,location.href).href;
  for(const name of (await caches.keys()).filter(x=>x.startsWith('mclearn-hq-'))){
    const r=await (await caches.open(name)).match(url);
    if(r&&r.ok) return true;
  }
  return false;
}
Object.assign(A, {
  async saveAllOffline(b){
    const result=$('#offline-save-result');
    if(!navigator.onLine){toast('Connect to the internet first.');return;}
    if(!('serviceWorker' in navigator)||!('caches' in window)||!navigator.serviceWorker.controller){
      toast('Offline storage is not ready yet. Reload this page once, then try again.');return;
    }
    b.disabled=true; let ok=0, failed=[];
    try{
      const est=await navigator.storage?.estimate?.().catch(()=>null);
      const bytes=OFFLINE_CONTENT.reduce((n,x)=>n+x.bytes,0);
      if(est&&Number.isFinite(est.quota)&&est.quota-est.usage<bytes){if(result)result.textContent='Available storage may be too low for every course. Open individual courses or free storage first.';return;}
      for(let i=0;i<OFFLINE_CONTENT.length;i++){
        const item=OFFLINE_CONTENT[i];b.textContent=`Saving ${i+1} / ${OFFLINE_CONTENT.length}…`;
        try{const r=await fetch(item.file);if(r.ok&&await verifiedLearningCache(item.file)) ok++;else failed.push(item.file);}catch(_){failed.push(item.file);}
      }
      const msg=failed.length?`${ok} of ${OFFLINE_CONTENT.length} files verified in offline storage. Retry to save the remaining ${failed.length}.`:`All ${ok} learning files verified in this browser's offline cache. Export a progress backup separately.`;
      if(result)result.textContent=msg;toast(msg);
    }catch(e){if(result)result.textContent='Offline download could not finish. Your progress was not changed.';}
    finally{b.disabled=false;b.textContent='Save all learning files offline';}
  }
});
const _prefsOffline=V.preferences;
V.preferences=()=>{const h=_prefsOffline(),mk='<section class="band"><h2>Back up your progress</h2>';return h.includes(mk)?h.replace(mk,offlineBox()+mk):h+offlineBox();};
