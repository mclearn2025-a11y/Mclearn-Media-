/* Introductory classroom integration. Native record IDs and progress remain unchanged.
   Suggested order, not enrollment eligibility or secure proctoring. */
const introName=id=>INTRO_PATHWAYS.names[id]||id;
const introURL=id=>'electives.html#'+id;
function introRecord(id){
 try{const raw=JSON.parse(localStorage.getItem('mclearn_electives_v1')||'{}'),r=raw?.masteryV2||{};return [0,1,2,3].every(i=>r[id+'/'+i]?.ap===true&&r[id+'/'+i]?.b>=(['bloodborne','patient_safety','ems','sterile_processing','surgical_tech','phlebotomy','respiratory','biomed_tech','hipaa','automotive','industrial','utility','welding'].includes(id)?100:80));}catch(e){return false;}
}
function introPrior(id,started=false){
 const ids=INTRO_PATHWAYS.before[id]||[];if(!ids.length)return '';
 return `<section class="band intro-prior noprint" aria-label="${esc(tx('Start with introductory classes','Empieza con clases introductorias'))}"><h2 class="h3">${esc(tx('Start here before this course','Empieza aquí antes de este curso'))}</h2><p class="small muted">${esc(tx('Recommended introductory learning sequence. Not an official admissions or licensing prerequisite.','Secuencia de aprendizaje introductoria recomendada. No es un requisito oficial de admisión o licencia.'))} ${started?esc(tx('Your existing study progress is preserved.','Tu progreso anterior se conserva.')):''}</p><div class="row">${ids.map(k=>`<a class="btn ${introRecord(k)?'quiet':''}" href="${introURL(k)}">${esc(introName(k))} · ${esc(tx(introRecord(k)?'Passed':'Start class',introRecord(k)?'Aprobada':'Abrir clase (inglés)'))}</a>`).join('')}</div></section>`;
}
const introSchool=V.foundations;
V.foundations=()=>introSchool().replace(/(<h1 tabindex="-1">[\s\S]*?<\/h1>)/,'$1<p><a class="btn" href="electives.html">'+esc(tx('Open all 45 introductory classes','Abrir las 45 clases introductorias (inglés)'))+'</a></p>');
const introHome=V.home;
V.home=()=>{const html=introHome();return html.replace(/(<h1[^>]*>[\s\S]*?<\/h1>)/,'$1<p><a class="btn quiet" href="electives.html">'+esc(tx('Start an introductory class','Empieza una clase introductoria (inglés)'))+'</a></p>');};
AFTER.push(()=>{
 try{
 const match=location.hash.match(/^#course-(.+)$/),c=match&&bySlug(match[1]);if(!c)return;
 const main=document.querySelector('#main'),head=document.querySelector('.ch-head .ch-ht')||main?.querySelector('.chead');if(!head||head.querySelector('.intro-prior'))return;
 if(isPrimer(c)){
  const h=`<section class="band intro-prior noprint"><h2 class="h3">${esc(tx('Start the actual introductory class','Empieza la clase introductoria'))}</h2><p class="small muted">${esc(tx('Three taught units, instructor examples, applied activities, explained checks and a final. The old lesson records remain available below.','Tres unidades, ejemplos, práctica y evaluación final (inglés). Los registros anteriores se conservan.'))}</p><a class="btn" href="${introURL(c.id)}">${esc(tx(introRecord(c.id)?'Review passed introductory class':'Start introductory class',introRecord(c.id)?'Repasar clase':'Empezar clase'))}</a></section>`;
  const cont=head.querySelector('.ch-cont');if(cont)cont.insertAdjacentHTML('beforebegin',h);else head.insertAdjacentHTML('afterbegin',h);
  const old=head.querySelector('.ch-cont > a');if(old)old.textContent=tx('Continue previous lesson records','Continuar lecciones anteriores');
 }else{
  const h=introPrior(c.id,prog(c.id).started);if(h){const cont=head.querySelector('.ch-cont');if(cont)cont.insertAdjacentHTML('beforebegin',h);else head.insertAdjacentHTML('afterbegin',h);}
 }
 }catch(e){console.warn('Intro classroom:',e);}
});
const introLesson=V.lesson;
V.lesson=(c,i)=>{const h=introLesson(c,i);return isPrimer(c)?h.replace(/(<h1[^>]*>[\s\S]*?<\/h1>)/,'$1<p class="note"><a href="'+introURL(c.id)+'">'+esc(tx('Open the complete introductory class','Abrir clase introductoria (inglés)'))+'</a> · '+esc(tx('Previous study record is preserved.','El registro anterior se conserva.'))+'</p>'):h;};
const introSearch=palIndex;
palIndex=function(){const entries=introSearch();if(Array.isArray(entries))entries.unshift({t:tx('Introductory classes','Clases introductorias'),k:tx('Class','Clase'),h:'#foundations',s:tx('45 foundations before related advanced study','45 clases introductorias')});return entries;};
