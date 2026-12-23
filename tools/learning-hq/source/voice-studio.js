/* Voice Studio — private, device-only lesson narration. No audio upload, cloning, or cloud sync. */
const voiceStudio=(()=>{
  const DB='mclearn-lesson-narration-v1', STORE='recordings', MAX_BYTES=24*1024*1024, MAX_MS=15*60*1000;
  let dbPromise=null, active=null, pending=null, panel=null, panelKey='', audioUrl='', current=null, uiEpoch=0;
  const lessonKey=()=>/^#lesson-[a-z0-9_-]+-\d+$/i.test(location.hash)?location.hash:'';
  const status=(msg)=>{const el=panel&&panel.querySelector('[data-vs-status]');if(el)el.textContent=msg;};
  const releaseAudio=()=>{if(audioUrl){URL.revokeObjectURL(audioUrl);audioUrl='';}};
  const stopTracks=stream=>{if(stream)stream.getTracks().forEach(t=>t.stop());};
  const openDB=()=>{
    if(!window.indexedDB)return Promise.reject(new Error('Local recording storage is not available.'));
    if(!dbPromise)dbPromise=new Promise((resolve,reject)=>{
      const r=indexedDB.open(DB,1);
      r.onupgradeneeded=()=>{if(!r.result.objectStoreNames.contains(STORE))r.result.createObjectStore(STORE);};
      r.onsuccess=()=>{const db=r.result;db.onversionchange=()=>{db.close();dbPromise=null;};resolve(db);};
      r.onerror=()=>reject(r.error||new Error('Cannot open recording storage.'));
      r.onblocked=()=>reject(new Error('Close other McLearn tabs and try again.'));
    }).catch(e=>{dbPromise=null;throw e;});
    return dbPromise;
  };
  async function dbOp(mode,action){
    const db=await openDB();
    return new Promise((resolve,reject)=>{
      const tx=db.transaction(STORE,mode);let result;
      const req=action(tx.objectStore(STORE));
      req.onsuccess=()=>{result=req.result;};
      tx.oncomplete=()=>resolve(result);
      tx.onabort=tx.onerror=()=>reject(tx.error||req.error||new Error('Recording storage failed.'));
    });
  }
  const get=key=>dbOp('readonly',st=>st.get(key));
  const put=(key,value)=>dbOp('readwrite',st=>st.put(value,key));
  const remove=key=>dbOp('readwrite',st=>st.delete(key));
  function extension(mime){return /mp4|m4a|aac/i.test(mime)?'m4a':/mpeg|mp3/i.test(mime)?'mp3':/wav/i.test(mime)?'wav':/ogg/i.test(mime)?'ogg':'webm';}
  function audioType(file){
    const mime=String(file.type||'').toLowerCase();
    if(/^audio\/(?:mpeg|mp3|mp4|x-m4a|m4a|aac|wav|x-wav|wave|webm|ogg|opus)(?:;.*)?$/.test(mime))return mime;
    if(mime&&mime!=='application/octet-stream')return '';
    const ext=String(file.name||'').split('.').pop().toLowerCase();
    return ({mp3:'audio/mpeg',m4a:'audio/mp4',aac:'audio/aac',wav:'audio/wav',webm:'audio/webm',ogg:'audio/ogg',opus:'audio/ogg'})[ext]||'';
  }
  function buttons(){
    if(!panel)return;
    const busy=!!(active||pending), file=panel.querySelector('[data-vs-file]');
    panel.querySelector('[data-vs-record]').disabled=busy||!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia||typeof MediaRecorder==='undefined';
    panel.querySelector('[data-vs-stop]').disabled=!active||active.rec.state==='inactive';
    file.disabled=busy;
    panel.querySelector('[data-vs-delete]').disabled=busy||!current;
    panel.querySelector('[data-vs-download]').disabled=busy||!current;
  }
  function showSaved(){
    if(!panel)return;
    const player=panel.querySelector('[data-vs-player]'), audio=player.querySelector('audio');
    audio.pause();releaseAudio();audio.removeAttribute('src');
    player.hidden=!current;
    if(current){audioUrl=URL.createObjectURL(current.blob);audio.src=audioUrl;if(!soundOn())audio.dataset.hqSoundMuted='1';audio.muted=!soundOn();audio.load();}
    buttons();
  }
  async function loadSaved(key,epoch){
    const token={};pending=token;buttons();
    try{const value=await get(key);if(pending!==token||key!==panelKey||epoch!==uiEpoch)return;pending=null;current=value&&value.blob instanceof Blob?value:null;showSaved();if(current)status('Your narration is saved on this device. Turn sound on to play it.');}
    catch(e){if(pending===token)pending=null;if(key===panelKey&&epoch===uiEpoch){buttons();status('Local recording storage is unavailable. Try a regular browser tab.');}}
  }
  function replaceOK(){return !current||window.confirm('Replace the saved narration for this lesson? Download a backup first if you want to keep it.');}
  async function saveRecording(key,blob,epoch){
    if(!blob.size||blob.size>MAX_BYTES){if(key===panelKey&&epoch===uiEpoch)status('Recording is empty or exceeds 24 MB. Try a shorter recording.');return;}
    const token={};if(key===panelKey&&epoch===uiEpoch){pending=token;buttons();}
    try{await put(key,{blob,created:new Date().toISOString()});if(key===panelKey&&epoch===uiEpoch){if(pending===token)pending=null;current={blob};showSaved();status('Saved privately on this device. Listen, download, or replace it whenever you want.');}}
    catch(e){if(pending===token)pending=null;if(key===panelKey&&epoch===uiEpoch){buttons();status('Could not save the recording. Free some device storage and try again. Your previous recording is unchanged.');}}
  }
  function stopRecording(discard=false){
    if(!active)return;
    active.discard=active.discard||discard;clearTimeout(active.timer);
    try{if(active.rec.state!=='inactive')active.rec.stop();}catch(_){}
    stopTracks(active.stream);buttons();
  }
  async function record(){
    const key=panelKey,epoch=uiEpoch;
    if(!key||active||pending||!replaceOK())return;
    if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia||typeof MediaRecorder==='undefined'){status('Microphone recording is unavailable in this browser. Import an audio file instead.');return;}
    const token={};pending=token;buttons();status('Waiting for microphone permission…');
    let stream;
    try{
      startVoiceChannel();stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true}});
      if(pending!==token||panelKey!==key||uiEpoch!==epoch){stopTracks(stream);return;}
      pending=null;startVoiceChannel();
      const preferred=['audio/mp4','audio/webm;codecs=opus','audio/webm','audio/ogg;codecs=opus'];
      const type=typeof MediaRecorder.isTypeSupported==='function'?preferred.find(x=>MediaRecorder.isTypeSupported(x)):null;
      const rec=type?new MediaRecorder(stream,{mimeType:type}):new MediaRecorder(stream);
      const entry={rec,stream,key,epoch,chunks:[],bytes:0,discard:false,timer:null};active=entry;
      rec.ondataavailable=e=>{if(!e.data||!e.data.size)return;entry.bytes+=e.data.size;if(entry.bytes>MAX_BYTES){entry.discard=true;status('Recording reached 24 MB. Try a shorter recording.');stopRecording(true);return;}entry.chunks.push(e.data);};
      rec.onerror=()=>{entry.discard=true;status('Microphone recording failed. Try importing audio.');stopRecording(true);};
      rec.onstop=async()=>{clearTimeout(entry.timer);stopTracks(entry.stream);if(active===entry)active=null;buttons();if(!entry.discard&&entry.bytes){const blob=new Blob(entry.chunks,{type:rec.mimeType||entry.chunks[0].type||'audio/webm'});await saveRecording(key,blob,epoch);}else if(!entry.discard&&key===panelKey&&epoch===uiEpoch)status('No audio was captured. Try again.');};
      rec.start(1000);entry.timer=setTimeout(()=>{status('15-minute limit reached. Saving your narration.');stopRecording();},MAX_MS);
      status('Recording… speak naturally. Tap Stop & save when finished.');buttons();
    }catch(e){if(pending===token)pending=null;stopTracks(stream);if(active&&active.stream===stream){clearTimeout(active.timer);active=null;}if(key===panelKey&&epoch===uiEpoch){buttons();status('Microphone unavailable or permission denied. You can import an audio file instead.');}}
  }
  async function importFile(file){
    const key=panelKey,epoch=uiEpoch;if(!file||!key||active||pending)return;
    const mime=audioType(file);
    if(!mime||!file.size||file.size>MAX_BYTES){status('Choose a valid MP3, M4A, WAV, OGG or WebM audio file up to 24 MB.');return;}
    if(!replaceOK())return;
    const probe=document.createElement('audio'), blob=new Blob([file],{type:mime}),url=URL.createObjectURL(blob),token={};
    pending=token;buttons();status('Checking the audio file…');
    let timer;
    const playable=await new Promise(resolve=>{const finish=ok=>{clearTimeout(timer);probe.onloadedmetadata=probe.onerror=null;probe.removeAttribute('src');probe.load();URL.revokeObjectURL(url);resolve(ok);};probe.preload='metadata';probe.onloadedmetadata=()=>finish(true);probe.onerror=()=>finish(false);timer=setTimeout(()=>finish(false),10000);probe.src=url;});
    if(pending!==token||key!==panelKey||epoch!==uiEpoch)return;
    pending=null;buttons();if(!playable){status('This audio format cannot be played on this device. Try an MP3 or M4A.');return;}
    await saveRecording(key,blob,epoch);
  }
  function reset(){
    // Never continue microphone capture when leaving the lesson.
    uiEpoch++;pending=null;stopRecording(true);
    const a=panel&&panel.querySelector('audio');if(a)a.pause();
    releaseAudio();panel=null;panelKey='';current=null;
  }
  function render(){
    const key=lessonKey();
    if(!key){if(panelKey)reset();return;}
    if(panel&&panel.isConnected&&panelKey===key)return;
    if(panelKey)reset();
    const h=document.querySelector('#main article h1');
    if(!h)return;
    panelKey=key;const epoch=++uiEpoch;
    const details=document.createElement('details');details.className='band voice-studio';details.style.cssText='margin:12px 0;padding:14px;max-width:100%;';
    details.innerHTML=`<summary style="cursor:pointer;font-weight:700;min-height:44px;display:list-item;align-content:center">Voice Studio · Narration &amp; your voice</summary>
      <div style="display:grid;gap:12px;margin-top:8px">
        ${DEV.speech?`<label for="vs-voice">Narration voice <select id="vs-voice" data-act="voice" style="width:100%">${voiceOptions()}</select></label><div class="row" style="flex-wrap:wrap"><button type="button" class="btn sm" data-act="testVoice">Preview voice</button><button type="button" class="btn sm quiet" data-act="stopVoicePreview">Stop</button><button type="button" class="btn sm quiet" data-act="soundToggle" aria-pressed="${soundOn()}">${soundOn()?'Sound on · Turn off':'Sound off · Turn on'}</button><a href="#preferences" class="btn sm quiet">All voice settings</a></div>`:''}
        <div style="border-top:1px solid var(--line);padding-top:10px">
          <h3 style="margin:0 0 6px">My voice for this lesson</h3>
          <p class="small muted">Read the lesson aloud and record it, or import your own narration. It stays on this device; it is not used to clone your voice.</p>
          <div class="row" style="flex-wrap:wrap;gap:8px"><button type="button" class="btn sm" data-vs-record>Record my voice</button><button type="button" class="btn sm quiet" data-vs-stop disabled>Stop &amp; save</button></div>
          <label style="display:block;margin-top:10px">Import narration (up to 24 MB)<input type="file" data-vs-file accept="audio/*,.mp3,.m4a,.wav,.ogg,.webm,.aac" style="display:block;max-width:100%;margin-top:6px"></label>
          <div data-vs-player hidden style="margin-top:10px"><audio controls preload="metadata" style="max-width:100%;width:100%" aria-label="My recorded lesson narration"></audio>
          <div class="row" style="flex-wrap:wrap;margin-top:8px"><button type="button" class="btn sm quiet" data-vs-download>Download recording</button><button type="button" class="btn sm quiet" data-vs-delete>Remove recording</button></div></div>
          <p class="small muted" role="status" data-vs-status>Record up to 15 minutes. Allow microphone access only when recording.</p>
        </div></div>`;
    panel=details;(document.querySelector('#main #vc-notes .vc-h')||h).insertAdjacentElement('afterend',panel);
    panel.querySelector('[data-vs-record]').addEventListener('click',record);
    panel.querySelector('[data-vs-stop]').addEventListener('click',()=>stopRecording());
    panel.querySelector('[data-vs-file]').addEventListener('change',e=>{const f=e.target.files[0];e.target.value='';importFile(f);});
    panel.querySelector('[data-vs-download]').addEventListener('click',()=>{if(!current)return;const u=URL.createObjectURL(current.blob),a=document.createElement('a');a.href=u;a.download='mclearn-narration-'+key.slice(1)+'.'+extension(current.blob.type);a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);});
    panel.querySelector('[data-vs-delete]').addEventListener('click',async()=>{if(active||pending||!current||!window.confirm('Remove the saved narration for this lesson from this browser?'))return;try{await remove(key);if(panelKey===key&&epoch===uiEpoch){current=null;showSaved();status('Recording removed.');}}catch(_){status('Could not remove the recording. Try again.');}});
    buttons();loadSaved(key,epoch);
  }
  addEventListener('hashchange',()=>{if(panelKey&&lessonKey()!==panelKey)reset();});
  addEventListener('pagehide',reset);
  document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden'&&active)stopRecording();});
  return {render,audioType,extension,stopCapture:()=>{if(active)stopRecording();}};
})();
function voiceStudioAfterRender(){voiceStudio.render();}
