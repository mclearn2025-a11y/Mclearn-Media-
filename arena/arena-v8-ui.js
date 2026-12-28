(() => {
'use strict';
const V=window.McArenaV8,S=window.McShared,$=id=>document.getElementById(id),L=S.LS;
if(!V||!S)return;
const artMap={dominoes:0,chess:1,spades:2,bidwhist:2,bingo:3,mogul:'b14',showdown:7,colorclash:'b15',checkers:'b1',parcheesi:'b2',pool:'b0',outdoors:6,solitaire:'b4',sudoku:'b5',mahjong:'b3',stack:'b6',mines:'b7',memory:'b8',four:'b9',dots:'b10',ttt:'b11',bowling:'b12',pong:'b13',tonk:2,pittypat:2,gofish:2,eights:'b15',war:2,pluck:2,bourre:2,blackjack:2,roulette:3,keno:3,poker:2};
const orig=new Set(['bingo','mogul','showdown','colorclash','outdoors',...V.defs.map(d=>d.v)]);
const legacyOriginal=new Set(['bingo','mogul','showdown','colorclash','outdoors']);
const escape=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const series={};
const newIds={chess:'btn-new',checkers:'ck-new',spades:'sp-new',parcheesi:'pc-new',colorclash:'cc-new',pittypat:'pp-new',mogul:'mg-new',dominoes:'dm-new',bidwhist:'bw-new',tonk:'tk-new',gofish:'gf-new',war:'war-new',showdown:'sd-new',bingo:'bg-new',pluck:'pl-new',pool:'pl-new',solitaire:'solitaire-new',sudoku:'sudoku-new',mahjong:'mahjong-new',stack:'stack-new',mines:'mines-new',memory:'memory-new',four:'four-new',dots:'dots-new',ttt:'ttt-new',eights:'eights-new',bowling:'bowling-new',pong:'pong-new'};
const soloConfig={
 solitaire:{draw:[1,1,3]},sudoku:{level:['easy','medium','hard']},stack:{goal:[512,1024,2048]},mines:{size:['small','medium','large']},memory:{mode:['easy','medium','hard']},four:{level:['easy','medium','hard']},dots:{level:['easy','medium','hard']},ttt:{level:['easy','medium','hard']},eights:{n:[2,3,4]},bowling:{level:['easy','medium','hard']},pong:{level:['easy','medium','hard']}
};
const canSeries=v=>!!newIds[v]&&!!$('view-'+v)?.querySelector('[id="'+newIds[v]+'"]');
const canTrinity=v=>canSeries(v)&&v!=='mahjong'&&(!!rules(v)||!!soloConfig[v]);
const rules=v=>window.McRules?McRules._def(v):null;
const root=v=>$('view-'+v);
const activeView=()=>document.body.dataset.view;
// The player's previous rule preferences are restored after a session, including cancellation.
function snapshot(v){
 const r=rules(v);if(r)return {r:McRules.mode(v),vals:McRules.get(v)};
 return {opts:[...root(v).querySelectorAll('select[data-opt]')].map(k=>({k:k.dataset.opt,val:k.value}))};
}
function findNew(v){return root(v)?.querySelector('[id="'+newIds[v]+'"]')}
function setOpt(v,k,val){const sel=root(v).querySelector('select[data-opt="'+k+'"]');if(sel&&[...sel.options].some(o=>o.value===String(val))){sel.value=String(val);sel.dispatchEvent(new Event('change',{bubbles:true}));return true}return false}
function restore(v,old){
 if(!old)return;
 if(old.r) McRules._setMode(v,old.r,old.vals);else for(const s of old.opts||[])setOpt(v,s.k,s.val);
}
function applyStage(v,step,mode){
 const r=rules(v);
 if(r){
   if(mode==='tournament'){McRules._setMode(v,'standard');return}
   if(step===0){McRules._setMode(v,'standard');return}
   if(step===1){const val={...r.presets.standard};
     // Focus: explicitly disable guidance or select tougher options if the engine exposes them.
     for(const k of ['hints','undo','coach','tips','assist','lessons'])if(k in val)val[k]=false;
     if('timer'in val&&val.timer===0&&r.presets.pro.timer)val.timer=r.presets.pro.timer;
     if(v==='chess'){val.touch=false}
     if(v==='parcheesi')val.timer=20;
     McRules._setMode(v,'house',val);return;
   }
   // Chess stays casual, avoiding rating changes when entering a local series.
   if(v==='chess'){McRules._setMode(v,'house',{...r.presets.standard,...r.presets.pro});return}
   McRules._setMode(v,'pro');
 } else {
   const opts=soloConfig[v];
   if(opts)for(const [k,a] of Object.entries(opts))setOpt(v,k,a[mode==='tournament'?1:step]);
 }
}
function existingGameStart(v){
 const el=findNew(v);
 if(!el)return false;
 el.click();return true;
}
function update(v){
 const wrap=root(v)?.querySelector('.v8-series');if(!wrap)return;
 const a=series[v];const status=wrap.querySelector('.v8-series-status');
 wrap.querySelectorAll('[data-format]').forEach(b=>{b.classList.toggle('active',a?.mode===b.dataset.format);b.setAttribute('aria-pressed',String(a?.mode===b.dataset.format))});
 const next=wrap.querySelector('[data-next-heat]'),cancel=wrap.querySelector('[data-cancel-heat]');
 next.hidden=!a||a.running||a.finished; cancel.hidden=!a||a.finished; wrap.querySelector('[data-restore-heat]').hidden=!a||!a.finished;
 if(!a){status.textContent=canTrinity(v)?'Tournament: three completed matches. Trinity: three stages with progressive rules or difficulty. Local sessions only.':'Tournament: three completed matches. Trinity is not available for this fixed-rule game.';return}
 const results=a.outcomes.map(x=>x==='w'?'Win':x==='d'?'Draw':'Loss').join(' · ');
 if(a.finished){const points=a.outcomes.reduce((p,x)=>p+(x==='w'?1:x==='d'?.5:0),0);status.textContent='Session finished · '+results+' · '+points+' / 3 points. '+(points>=2?'Champion!':'Try again.');return}
 const step=a.outcomes.length;
 status.textContent=(a.mode==='trinity'?['Foundation','Focus','Mastery'][step]:'Heat '+(step+1))+' · '+(a.running?'Complete this match':'Match recorded — continue when ready')+(results?' · '+results:'');
}
function startHeat(v){
 const a=series[v]; if(!a||a.finished||a.running)return;
 const step=a.outcomes.length; if(step>=3)return;
 a.running=true;applyStage(v,step,a.mode);
 if(!existingGameStart(v)){a.running=false;delete series[v];S.toast?.('This game does not expose a new-match control','x');}
 update(v);
}
function end(v,cancel=false){
 const a=series[v];if(!a)return;
 a.running=false;a.finished=true;
 if(cancel)delete series[v];
 // On some games changing preferences can restart a table, so restore only when
 // the player explicitly exits a completed or cancelled series.
 restore(v,a.old);update(v);
}
const origResult=S.onResult;
if(typeof origResult==='function')S.onResult=function(v,res,extra){
 const ret=origResult.apply(this,arguments),a=series[v];
 if(a&&a.running&&!a.finished&&activeView()===v&&['w','l','d'].includes(res)){
   a.running=false;a.outcomes.push(res);
   if(a.outcomes.length===3){
      a.finished=true;
      L.set('v8-series-history-'+v,{mode:a.mode,results:a.outcomes,completed:new Date().toISOString()});
   }
   update(v);
 }return ret;
};
function expandOptions(v){
 const p=root(v);const r=p.querySelector('details.rules');
 if(r){r.open=true;r.querySelector('[data-rmode=house]')?.click();r.scrollIntoView({block:'nearest'});return}
 const o=p.querySelector('select[data-opt]');if(o){o.scrollIntoView({block:'center'});o.focus();return}
 S.toast?.('This game uses fixed gameplay rules. Existing presentation controls remain available.');
}
function standard(v){
 if(rules(v)){McRules._setMode(v,'standard');S.toast?.('Standard rules selected for the next match.');return}
 if(soloConfig[v]){for(const [k,a] of Object.entries(soloConfig[v]))setOpt(v,k,a[0]);S.toast?.('Standard difficulty selected.');return}S.toast?.('This game uses its native fixed rules.');
}
function mountModes(v){
 const p=root(v),bar=p?.querySelector('.gbar');if(!bar||p.querySelector('.v8-series')||V.defs.some(d=>d.v===v))return;
 const hasCustom=!!rules(v)||!!p.querySelector('select[data-opt]');
 const can=canSeries(v);
 const el=document.createElement('div');el.className='v8-series';
 const t=orig.has(v)?'<span class="v8-exclusive">McLearn Original Edition</span>':'<strong>Play format</strong>';
 el.innerHTML=t+'<button data-format="standard">Standard Play</button>'+(hasCustom?'<button data-format="custom">Custom Play</button>':'')+(can?'<button data-format="tournament">Tournament Play</button>':'')+(canTrinity(v)?'<button data-format="trinity">Trinity Play</button>':'')+'<span class="v8-series-info"></span><div class="v8-series-status" aria-live="polite"></div><button hidden data-next-heat>Next heat</button><button hidden data-cancel-heat>End session</button><button hidden data-restore-heat>Restore prior rules</button>';
 bar.after(el);
 if(!can){el.querySelector('.v8-series-status').textContent='Native game formats and rules remain available in the game panel.';}
 else update(v);
 el.querySelectorAll('[data-format]').forEach(b=>b.onclick=()=>{
   const mode=b.dataset.format, a=series[v];
   if(a&&!a.finished&&!confirm('End the current series and change format?'))return;
   if(a)end(v,true);
   if(mode==='standard')return standard(v);
   if(mode==='custom')return expandOptions(v);
   if(!confirm('Start a new three-match '+(mode==='trinity'?'Trinity':'Tournament')+' session? This starts a new match at the current table.'))return;
   series[v]={mode,outcomes:[],running:false,finished:false,old:snapshot(v)};
   startHeat(v);
 });
 el.querySelector('[data-next-heat]').onclick=()=>startHeat(v);
 el.querySelector('[data-cancel-heat]').onclick=()=>{if(confirm('End this series and restore your previous rules?'))end(v,true)};
 // A completed series is kept visible. Allow restoration before another format.
 el.querySelector('[data-restore-heat]').onclick=()=>end(v,true);
 if(can){
   const guide=S.howto?._G?.[v]; if(guide){guide.modes=guide.modes||[];guide.modes.push(['Tournament Play','Three completed matches in a local session. A win is 1 point; a draw is ½. Earn at least 2 points to become champion.']);if(canTrinity(v))guide.modes.push(['Trinity Play','Three stages: Foundation, Focus, Mastery. Each stage uses available native rule presets or difficulty settings. Finish all three matches; earn at least 2 points.']);}
 }
}
function decorate(){
 const lobby=$('view-lobby'), shelves=$('shelves');if(!lobby||!shelves)return;
 for(const tile of shelves.querySelectorAll('.gtile[data-go]')){
   const id=tile.dataset.go,d=V.defs.find(x=>x.v===id), art=d?.art??artMap[id];
   if(tile.dataset.v8Decorated)continue;tile.dataset.v8Decorated='1';const top=tile.querySelector('.gt-top');
   if(top&&art!==undefined){const image=document.createElement('div');image.className='v8-art-square art-'+art;image.setAttribute('aria-hidden','true');top.prepend(image)}
   if(orig.has(id)){const badge=document.createElement('span');badge.className='v8-badge';badge.textContent=legacyOriginal.has(id)?'McLearn Original Edition':'McLearn Original';tile.appendChild(badge)}
   const p=tile.querySelector('.gt-play');if(p)p.insertAdjacentText('beforeend',' Play');
 }
}
function mountArt(){
 for(const d of V.defs){
  const p=root(d.v);if(!p)continue;
  for(const head of p.querySelectorAll('.v8-gamehead:not([data-artready]),.v8-target:not([data-artready])')){
    head.dataset.artready='1';const art=[...head.classList].find(c=>c.startsWith('art-'))||'art-'+d.art;
    if(head.classList.contains('v8-target')){const t=document.createElement('div');while(head.firstChild)t.appendChild(head.firstChild);head.appendChild(t)}
    const image=document.createElement('div');image.className='v8-art-square '+art;image.setAttribute('aria-hidden','true');head.prepend(image);
  }
 }
}
const lobby=$('view-lobby');
if(lobby){
 const s=document.createElement('section');s.className='v8-room-section';s.setAttribute('aria-label','Gaming rooms');
 s.innerHTML='<h2>Choose your room</h2><div class="v8-rooms">'+V.groups.map(g=>'<button class="v8-room" data-room="'+g.c+'"><span class="v8-art-square art-'+g.art+'" aria-hidden="true"></span><span><b>'+escape(g.name)+'</b><small>'+escape(g.sub)+'</small></span></button>').join('')+'</div>';
 const day=new Date().getDay(), suggested=day===0?'sunday':day===5?'friday':day===6?'cookout':'reunion';
 const rec=document.createElement('p');rec.className='v8-room-recommendation';rec.textContent='Recommended today: '+V.groups.find(g=>g.id===suggested).name+' · Every room is open all week.';
 s.querySelector('h2').after(rec);
 $('spot').after(s);
 const tools=lobby.querySelector('.lob-tools');s.after(tools);tools.after($('shelves'));
 s.querySelectorAll('[data-room]').forEach(b=>b.onclick=()=>{const chip=$('lob-chips').querySelector('[data-cat="'+b.dataset.room+'"]');if(chip){$('lob-q').value='';chip.click();tools.scrollIntoView({block:'start',behavior:'smooth'})}});
 const hr=$('ht-all');if(hr)tools.before(hr);
 const resume=$('cont-row');if(resume)s.before(resume);
 $('ver-tag').textContent='V9 · Review';
 document.querySelectorAll('.s-cta button').forEach(b=>{if(b.textContent.includes('34 games'))b.textContent='All '+S.catalog.length+' games'});
 decorate();
 new MutationObserver(decorate).observe($('shelves'),{childList:true,subtree:true});
 const maybeMoveSaved=new MutationObserver(()=>{const saved=$('save-row');if(saved&&saved.parentElement===lobby&&saved.previousElementSibling!==$('spot'))$('spot').after(saved)});
 maybeMoveSaved.observe(lobby,{childList:true});
}
for(const g of S.catalog)mountModes(g.v);
new MutationObserver(mountArt).observe(document.body,{childList:true,subtree:true});mountArt();
const prevGo=S.go;if(typeof prevGo==='function')S.go=function(v){const ret=prevGo.apply(this,arguments);update(v);return ret};
window.McArenaV8.series=series;
})();
