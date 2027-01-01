/* Mclearn Learning HQ — Excellence release. A final integration layer, preserving every existing route,
   user-state key, lesson identifier and official course bank. The career classes are introductory. */
const isPrimer = c => !!c && c.format === 'career-primer';
const FULL_COURSE_COUNT = courses.filter(c => !isPrimer(c)).length;
const PRIMER_COUNT = courses.filter(isPrimer).length;
const HQ_COUNTS = {lessons:courses.reduce((n,c)=>n+nLessons(c),0),questions:courses.reduce((n,c)=>n+nQuestions(c),0)};
const exNum = n => Number(n).toLocaleString(esUI() ? 'es' : 'en-US');
const exText = (en,es) => esc(tx(en,es));
const exTile = (href,icoName,title,desc,theme='')=>`<a href="${href}" class="ex-action ${theme}"><span class="ex-action-icon" aria-hidden="true">${ico(icoName)}</span><span><b>${esc(title)}</b><small>${esc(desc)}</small></span><span class="ex-arrow" aria-hidden="true">${ico('next')}</span></a>`;

PATHS.push(
  {id:'nursing-foundation',name:'Nursing Academic Foundations',who:'Explore approved CNA, LPN/LVN, ADN and RN education routes',steps:['patient_rights','patient_safety','hipaa','medterm','cna','lpn','adn','rn','bsn','rn_bsn'],tags:['healthcare','career','nursing']},
  {id:'hospital-tech',name:'Healthcare Technology and Diagnostics',who:'Explore medical support, diagnostic and hospital technician roles',steps:['patient_safety','patient_rights','medterm','phlebotomy','ekg','lab_tech','imaging','sterile_processing','biomed_tech'],tags:['healthcare','career']},
  {id:'therapy-support',name:'Rehabilitation and Community Support',who:'Explore occupational, physical and behavioral health support',steps:['patient_rights','community_health','mental_health','medterm','pt','ot','home_health'],tags:['healthcare','career']},
  {id:'it-foundation',name:'IT and Cybersecurity Foundations',who:'Build technical vocabulary and safe practice projects',steps:['it_support','networking','cybersecurity','cloud_foundations','database','web_dev','data_analytics','ai'],tags:['technology','career']},
  {id:'trade-foundation',name:'Industrial and Skilled Trades',who:'Explore trades and compare supervised apprenticeship routes',steps:['industrial','welding','utility','jobsite_safety','carpentry','electrician','plumbing','hvac','automotive'],tags:['trades','career']}
);
INTERESTS.push(['healthcare','Explore healthcare and nursing'],['trades','Explore skilled trades'],['career','Explore a new career']);
Object.assign(ES_NAV,{'Career finder':'Buscador de carreras','Introductory classes':'Fundamentos profesionales'});
const _exPrevHome=V.home;
V.home=()=>{
  const html=_exPrevHome();
  const started=courses.filter(c=>prog(c.id).started && !isDone(c)).length;
  const stats=`<section class="ex-metrics" aria-label="${exText('Learning overview','Resumen de aprendizaje')}">
    <a href="#explore"><b>${exNum(FULL_COURSE_COUNT)}</b><span>${exText('Extended courses','Cursos extensos')}</span></a>
    <a href="#foundations"><b>${exNum(PRIMER_COUNT)}</b><span>${exText('Introductory career classes','Clases de introducción')}</span></a>
    <a href="#learning"><b>${exNum(S.completedLessons.length)}</b><span>${exText('Lessons completed','Lecciones terminadas')}</span></a>
    <a href="#practice"><b>${exNum(HQ_COUNTS.questions)}</b><span>${exText('Practice questions','Preguntas de práctica')}</span></a>
  </section>
  <section class="ex-access" aria-label="${exText('Quick access','Acceso rápido')}">
    ${exTile('#explore','search',tx('Browse catalog','Ver catálogo'),tx('Search and filter every course','Busca y filtra todos los cursos'))}
    ${exTile('#careers','compass',tx('Find my career','Mi carrera'),tx('Discover paths that may fit','Descubre posibles rutas'),'ex-accent')}
    ${exTile('#videos','list',tx('Video classroom','Aula de videos'),tx('Watch any lesson with captions','Mira cualquier lección con subtítulos'))}
  </section>`;
  const academy=`<section class="ex-school-section" aria-labelledby="ex-school-title"><div class="ex-section-heading"><div><h2 id="ex-school-title">${exText('Explore your learning academies','Explora las academias')}</h2><p>${exText('Choose a school or open the complete catalog.','Elige una escuela o abre el catálogo completo.')}</p></div><a class="btn quiet sm" href="#schools">${exText('All academies','Todas las academias')}</a></div>
    <div class="ex-school-grid">${SCHOOLS.map(s=>schoolTile(s)).join('')}</div></section>`;
  let out=html.replace('<span class="bento st-anchor" style="display:none"></span>',stats+'<span class="bento st-anchor" style="display:none"></span>');
  const marker='<section class="st-sec" aria-labelledby="stgo">';
  const mine=out.match(/<section class="st-sec" aria-labelledby="stmine">[\s\S]*?<\/section>/);
  if(mine)out=out.replace(mine[0],'');
  const updates=`<section class="ex-learning-update" aria-label="${exText('New learning materials','Materiales nuevos')}"><div><h2>${exText('Put your knowledge to work','Pon en práctica tus conocimientos')}</h2><p>${exText('Try the executive management cases or explore a new career with an applied case.','Prueba los casos de gestión o explora una carrera con un caso práctico.')}</p></div><a class="btn quiet" href="#lesson-management-24">${exText('Management practicum','Práctica de gestión')}</a><a class="btn" href="#foundations">${exText('Career cases','Casos profesionales')}</a></section>`;
  out=out.replace(marker,(mine?mine[0]:'')+updates+academy+marker);
  return out.replace('class="st-home"','class="st-home ex-dashboard"');
};
NAV.push(['foundations','Introductory classes']);
I.foundations=I.compass;
const exGroups=[
  ['Nursing and degree readiness','Preparación de enfermería',['lpn','rn','adn','bsn','rn_bsn']],
  ['Clinical and allied health support','Apoyo clínico y salud',['medical_assistant','patient_care_tech','phlebotomy','ekg','billing_coding','pharmacy_tech','sterile_processing','surgical_tech','respiratory','imaging','lab_tech','dental_assistant','ems','biomed_tech']],
  ['Therapy, behavioral and community health','Terapia y salud comunitaria',['pt','ot','mental_health','home_health','long_term_care','community_health']],
  ['Healthcare administration, safety and rights','Administración, seguridad y derechos',['health_admin','patient_safety','hipaa','bloodborne','patient_rights']],
  ['Information technology, data and digital careers','Informática y datos',['it_support','networking','cybersecurity','web_dev','data_analytics','cloud_foundations','database','project_management']],
  ['Industrial, transportation and utility trades','Oficios industriales y servicios',['welding','industrial','automotive','utility']]
];
let exFoundationGroup='all';
const foundationGroups=()=>exGroups.filter((g,i)=>exFoundationGroup==='all'||String(i)===exFoundationGroup);
A.exFoundationGroup=(t)=>{exFoundationGroup=['all',...exGroups.map((_,i)=>String(i))].includes(t.value)?t.value:'all';redraw();};
V.foundations=()=>`<header class="pagehead ex-page"><p class="eyebrow">McLearn Media</p><h1 tabindex="-1">${exText('Introductory Career Classes','Clases de introducción')}</h1><p class="lead muted">${exText('Explore a career before investing in a degree or training program. Start with a real introductory class before advanced study. Each class has three taught units, twelve lessons, worked examples, practice with sample answers, a project and a final.','Explora una carrera antes de invertir en un programa. Cada clase de introducción incluye tres unidades, doce lecciones, práctica, un proyecto y un examen final (en inglés).')}</p><div class="row"><a class="btn" href="#careers">${exText('Take career finder','Descubre tu carrera')}</a><a class="btn quiet" href="#explore">${exText('Browse catalog','Ver catálogo')}</a></div></header>
  <aside class="ex-scope"><b>${exText('Independent education · Preview','Educación independiente · Vista previa')}</b><p>${exText('Introductory classes are not approved professional training, licensure, accredited credits, clinical hours or full-length exam preparation. For regulated careers, verify requirements with the appropriate authority and approved program.','Los fundamentos no son formación profesional aprobada, licencias, créditos, horas clínicas ni cursos completos de preparación para exámenes. Verifica los requisitos oficiales.')}</p></aside>
  <div class="ex-group-filter"><label for="ex-foundation-group">${exText('Career area','Área profesional')}</label><select id="ex-foundation-group" data-act="exFoundationGroup">${opt('all',exFoundationGroup,tx('Show all career areas','Todas las áreas'))}${exGroups.map(([en,es,ids],i)=>opt(String(i),exFoundationGroup,tx(en,es)+' · '+ids.length)).join('')}</select><span role="status" class="muted small">${foundationGroups().reduce((n,g)=>n+g[2].length,0)} ${exText('classes shown','clases visibles')}</span></div>
  ${foundationGroups().map(([en,es,ids])=>{const list=ids.map(byId).filter(Boolean);return list.length?`<section class="sec"><div class="ex-section-heading"><h2>${exText(en,es)}</h2><span class="muted small">${list.length} ${exText('introductory classes','clases de introducción')}</span></div><div class="grid">${list.map(card).join('')}</div></section>`:''}).join('')}`;
const _exCard=card;
card=c=>{
  let h=_exCard(c),status=courseStatus(c);
  // Cards used to hide Preview. Status matters when deciding how much to trust a course.
  if(status && !h.includes('status-'+status.level.split(' ')[0].toLowerCase())) h=h.replace(/(<h3[^>]*>[\s\S]*?<\/h3>)/,'$1<div class="ex-card-status">'+statusBadge(c)+'</div>');
  if(isPrimer(c))h=h.replace('class="card has-cover"','class="card has-cover ex-primer"').replaceAll('href="#course-'+c.slug+'"','href="electives.html#'+c.id+'"').replace(/View course|Review course/g,'Open introductory class');
  return h;
};
const _exCover=coverFor;
coverFor=c=>{
  if(!isPrimer(c))return _exCover(c);
  const palette={health:['#163b43','#22636a'],technology:['#3c0d19','#7a1f38'],trades:['#463725','#80613b']}[c.academy]||['#3c0d19','#7a1f38'];
  // A consistent, compact course type graphic; existing course illustrations are kept.
  return {c:palette,a:'#f2c98b',code:tx('Introductory class','Fundamentos'),art:a=>`<circle cx="290" cy="95" r="75" fill="none" stroke="${a}" stroke-width="1" opacity=".5"/><circle cx="290" cy="95" r="55" fill="none" stroke="${a}" stroke-width="1" opacity=".6"/><path d="M258 95h64M290 63v64" stroke="${a}" stroke-width="2"/><circle cx="290" cy="95" r="22" fill="${a}" opacity=".95"/><path d="M284 95l4 4 9-10" fill="none" stroke="#153442" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`};
};
const _exFiltered=filtered;
UI.format='all';
filtered=function(){
  const all=_exFiltered();return UI.format==='primer'?all.filter(isPrimer):UI.format==='full'?all.filter(c=>!isPrimer(c)):all;
};
const _exExplore=V.explore;
V.explore=()=>_exExplore().replace('<div class="filters">',`<div class="ex-catalog-intro"><p>${exText('Search all learning materials. Extended courses and introductory classes are labeled separately.','Busca todos los materiales. Los cursos extensos y los fundamentos tienen etiquetas distintas.')}</p><a class="btn quiet sm" href="#foundations">${exText('Introductory career classes','Clases de introducción')}</a><button class="btn quiet sm" data-act="exResetFilters">${exText('Clear filters','Borrar filtros')}</button></div><div class="filters">`).replace('<div id="clist">',`<div class="ex-type-filter"><label for="ex-format">${exText('Course type','Tipo de curso')}</label><select id="ex-format" data-ui="format">${opt('all',UI.format,tx('All types','Todos'))}${opt('full',UI.format,tx('Extended courses','Cursos extensos'))}${opt('primer',UI.format,tx('Introductory career classes','Clases de introducción'))}</select></div><div id="clist">`);
A.exResetFilters=()=>{Object.assign(UI,{q:'',div:'all',cat:'all',level:'all',sort:'default',school:'all',format:'all',allGoals:true});redraw();};
const _exCourse=V.course;
V.course=c=>{
  const html=_exCourse(c);
  if(!isPrimer(c))return html;
  return html
    .replace('A worked example in every lesson','Guided applications and examples')
    .replace(/(<h1 tabindex="-1">[\s\S]*?<\/h1>)/,'$1<div class="ex-mini-scope"><b>Introductory class · Preview</b><span>Independent learning only; not professional training or licensure.</span></div><p><a class="btn" href="electives.html#'+c.id+'">'+tx('Start the introductory class first','Toma la clase de introducción completa')+'</a></p>');
};
const _exLesson=V.lesson;
V.lesson=(c,i)=>{const h=_exLesson(c,i);return isPrimer(c)?h.replace(/(<h1[^>]*>[\s\S]*?<\/h1>)/,'$1<p class="ex-mini-scope">Introductory class · Educational orientation only. No clinical, licensed or safety-critical work is authorized by this material.</p>'):h;};
const _exSchools=V.schools;
V.schools=()=>_exSchools().replace('<div class="schools big">',`<div class="ex-access ex-sch-access">${exTile('#foundations','compass',tx('Introductory career classes','Clases de introducción'),tx(PRIMER_COUNT+' introductory classes for career fields',PRIMER_COUNT+' clases de introducción a carreras'))}${exTile('#explore','search',tx('Search all courses','Buscar cursos'),tx('Filter by school or course type','Filtra por escuela o tipo'))}</div><div class="schools big">`);
AFTER.push(()=>{
  try{
    const route=location.hash;
    const match=route.match(/^#course-(.+)$/), c=match&&bySlug(match[1]);
    if(isPrimer(c)&&document.querySelector('.ch-head')){
      const ht=document.querySelector('.ch-head .ch-ht');
      if(ht&&!ht.querySelector('.ex-mini-scope'))ht.insertAdjacentHTML('afterbegin','<div class="ex-mini-scope"><b>Introductory class · Preview</b><span>Independent learning, not professional training.</span></div>');
      document.querySelectorAll('.ch-tab[data-s=exam] span,.ch-grid [data-s=exam] b,.ch-examtop h2').forEach(e=>e.textContent=tx('Knowledge check','Autoevaluación'));
      document.querySelectorAll('.ch-examtop [data-act=startSet] b').forEach(e=>e.textContent=tx('Review lesson checks','Repasar preguntas'));
    }
    if(c && document.querySelector('.ch-head')){
      const ht=document.querySelector('.ch-head .ch-ht');
      const oldCount=c.extension?.previousLessons ?? (isPrimer(c)?4:c.id==='management'?24:null);
      if(oldCount!==null && c.full && ht && !ht.querySelector('.ex-new-lesson')){
        if(c.lessons.length < CATALOG[c.id].lessons){
          ht.insertAdjacentHTML('beforeend',`<p class="ex-new-lesson">${exText('You have an older offline copy. Reconnect to the internet, reload Learning HQ, and reopen this course to load the new material.','Tienes una copia anterior sin conexión. Conéctate, recarga Learning HQ y vuelve a abrir el curso para cargar el material nuevo.')}</p>`);
        }else{
          const completed=prog(c.id).completed.filter(i=>i<oldCount).length;
          const firstNew=Array.from({length:c.lessons.length-oldCount},(_,i)=>i+oldCount).find(i=>!done(c,i));
          ht.insertAdjacentHTML('beforeend',`<div class="ex-new-lesson"><div><b>${exText(isPrimer(c)?'New applied career cases':c.id==='management'?'Executive management practicum':'Applied mastery studio',isPrimer(c)?'Nuevos casos profesionales':c.id==='management'?'Práctica de gestión ejecutiva':'Taller de aplicación')}</b><small>${completed?exText(completed+' earlier lessons remain credited.',completed+' lecciones anteriores siguen acreditadas.'):exText('New practice material added.','Material práctico nuevo.')}</small></div><a class="btn quiet sm" href="#lesson-${c.slug}-${firstNew===undefined?oldCount:firstNew}">${exText(firstNew===undefined?'Review':'Open new lesson',firstNew===undefined?'Repasar':'Abrir nueva lección')}</a></div>`);
        }
      }
    }
    const nav=document.querySelector('#nav .navmain');
    if(nav){
      const active=route.split('/')[0];
      if(active==='#foundations') nav.querySelector('a[href="#schools"]')?.setAttribute('aria-current','page');
      if(active==='#careers')nav.querySelector('a[href="#careers"]')?.setAttribute('aria-current','page');
    }
  }catch(e){console.error('Excellence release:',e);}
});
