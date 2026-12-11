/* ===================== My state: McLearn personalized to where each learner lives =====================
   McLearn is for every learner, not one state. The learner picks a state or territory once (Start here, Settings,
   the one-time card on Home, or #mystate) and the app shows that place's official offices and rules:
     #mystate   one guide per state: teacher licensing and Praxis passing scores, home school rules, state student aid,
                state income tax, registering a business, consumer protection, with official links only.
   Stored as S.place = {code, asked, at} (syncs with the rest of S). Nothing is set until the learner chooses:
   "not set" means the national view, with no state assumed. Mississippi stays one state among many (it keeps its
   own detailed pages: #mississippi pathways, #homelaw rules, its aid programs and the finance course examples).
   Numbers are shown only when an official source confirms them (Praxis passing scores come straight from ETS);
   otherwise the page gives the official link instead. General information, never legal, tax or financial advice. */
I.mystate = '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>';
NAV.push(['mystate', 'My state']);
const PLACES_CHECKED = '2026-12-11';
/* PLACES: [code, name, usa.gov slug, ETS Praxis page slug ('' = not a Praxis state on ETS's list), educator licensing site,
   own educator test program ('' if none known), state education department, [state student aid agency, url] or null,
   income tax ('none' = no broad tax on wage income, 'yes', 'terr' = territory system), tax agency, business registration office]
   Licensing sites for Praxis states come from each state's ETS "Required Tests" page (checked 2026-12-11).
   Agency links are the official home pages; where we were not sure of an agency's site we left it out and show a
   national official directory instead. Never add a number here unless an official source confirms it. */
const PLACES = [
 ['AL','Alabama','alabama','alabama','https://www.alabamaachieves.org/teacher-center/teacher-certification/','','https://www.alabamaachieves.org/',['Alabama Commission on Higher Education','https://www.ache.edu/'],'yes','https://www.revenue.alabama.gov/','https://www.sos.alabama.gov/'],
 ['AK','Alaska','alaska','alaska','https://education.alaska.gov/TeacherCertification','','https://education.alaska.gov/',['Alaska Commission on Postsecondary Education','https://acpe.alaska.gov/'],'none','https://tax.alaska.gov/','https://www.commerce.alaska.gov/web/cbpl/corporations'],
 ['AZ','Arizona','arizona','','https://www.azed.gov/educator-certification','the AEPA/NES tests','https://www.azed.gov/',['Arizona Commission for Postsecondary Education','https://highered.az.gov/'],'yes','https://azdor.gov/','https://azcc.gov/'],
 ['AR','Arkansas','arkansas','arkansas','https://dese.ade.arkansas.gov/Offices/educator-effectiveness/licensure','','https://dese.ade.arkansas.gov/',['Arkansas Division of Higher Education','https://adhe.edu/'],'yes','https://www.dfa.arkansas.gov/','https://www.sos.arkansas.gov/'],
 ['CA','California','california','california','https://www.ctc.ca.gov/','CBEST, CSET and RICA','https://www.cde.ca.gov/',['California Student Aid Commission','https://www.csac.ca.gov/'],'yes','https://www.ftb.ca.gov/','https://www.sos.ca.gov/'],
 ['CO','Colorado','colorado','colorado','https://www.cde.state.co.us/cdeprof','','https://www.cde.state.co.us/',['Colorado Department of Higher Education','https://cdhe.colorado.gov/'],'yes','https://tax.colorado.gov/','https://www.coloradosos.gov/'],
 ['CT','Connecticut','connecticut','connecticut','https://portal.ct.gov/SDE','','https://portal.ct.gov/SDE',['Connecticut Office of Higher Education','https://portal.ct.gov/ohe'],'yes','https://portal.ct.gov/drs','https://business.ct.gov/'],
 ['DE','Delaware','delaware','delaware','https://education.delaware.gov/educators/child-care-licensing-and-careers/educator-credentialing/credentialing-application-deeds/','','https://education.delaware.gov/',null,'yes','https://revenue.delaware.gov/','https://corp.delaware.gov/'],
 ['DC','District of Columbia','washington-dc','dc','https://osse.dc.gov/node/1189301','','https://osse.dc.gov/',['DC Tuition Assistance Grant (OSSE)','https://osse.dc.gov/dctag'],'yes','https://otr.cfo.dc.gov/','https://dlcp.dc.gov/'],
 ['FL','Florida','florida','','https://www.fldoe.org/teaching/certification/','the FTCE tests','https://www.fldoe.org/',['Florida Office of Student Financial Assistance','https://www.floridastudentfinancialaidsg.org/'],'none','https://floridarevenue.com/','https://dos.fl.gov/sunbiz/'],
 ['GA','Georgia','georgia','georgia','https://www.gapsc.com/','the GACE tests','https://www.gadoe.org/',['Georgia Student Finance Commission (GAfutures)','https://www.gafutures.org/'],'yes','https://dor.georgia.gov/','https://sos.ga.gov/'],
 ['HI','Hawaii','hawaii','hawaii','https://hawaiiteacherstandardsboard.org/','','https://www.hawaiipublicschools.org/',null,'yes','https://tax.hawaii.gov/','https://cca.hawaii.gov/breg/'],
 ['ID','Idaho','idaho','idaho','https://www.sde.idaho.gov/cert-psc/','','https://www.sde.idaho.gov/',['Idaho State Board of Education','https://boardofed.idaho.gov/'],'yes','https://tax.idaho.gov/','https://sos.idaho.gov/'],
 ['IL','Illinois','illinois','','https://www.isbe.net/licensure','the ILTS tests','https://www.isbe.net/',['Illinois Student Assistance Commission','https://www.isac.org/'],'yes','https://tax.illinois.gov/','https://www.ilsos.gov/'],
 ['IN','Indiana','indiana','indiana','https://www.in.gov/doe/educators/educator-licensing/','','https://www.in.gov/doe/',['Indiana Commission for Higher Education','https://www.che.in.gov/'],'yes','https://www.in.gov/dor/','https://inbiz.in.gov/'],
 ['IA','Iowa','iowa','','https://boee.iowa.gov/','','https://educate.iowa.gov/',['Iowa College Aid','https://iowacollegeaid.gov/'],'yes','https://revenue.iowa.gov/','https://sos.iowa.gov/'],
 ['KS','Kansas','kansas','kansas','https://www.ksde.org/Agency/Division-of-Learning-Services/Teacher-Licensure-TL','','https://www.ksde.org/',['Kansas Board of Regents','https://www.kansasregents.org/'],'yes','https://www.ksrevenue.gov/','https://sos.ks.gov/'],
 ['KY','Kentucky','kentucky','kentucky','https://education.ky.gov/Pages/default.aspx','','https://education.ky.gov/',['Kentucky Higher Education Assistance Authority','https://www.kheaa.com/'],'yes','https://revenue.ky.gov/','https://www.sos.ky.gov/'],
 ['LA','Louisiana','louisiana','louisiana','https://www.teachlouisiana.net/Teachers.aspx?PageID=650','','https://doe.louisiana.gov/',['Louisiana Office of Student Financial Assistance','https://www.osfa.la.gov/'],'yes','https://revenue.louisiana.gov/','https://www.sos.la.gov/'],
 ['ME','Maine','maine','maine','https://www.maine.gov/doe/home','','https://www.maine.gov/doe/home',['Finance Authority of Maine','https://www.famemaine.com/'],'yes','https://www.maine.gov/revenue/','https://www.maine.gov/sos/cec/corp/'],
 ['MD','Maryland','maryland','maryland','https://marylandpublicschools.org/about/Pages/DEE/Certification/index.aspx','','https://marylandpublicschools.org/',['Maryland Higher Education Commission','https://mhec.maryland.gov/'],'yes','https://www.marylandtaxes.gov/','https://businessexpress.maryland.gov/'],
 ['MA','Massachusetts','massachusetts','massachusetts','https://www.doe.mass.edu/licensure/','the MTEL tests','https://www.doe.mass.edu/',['Massachusetts Office of Student Financial Assistance','https://www.mass.edu/osfa/'],'yes','https://www.mass.gov/orgs/massachusetts-department-of-revenue','https://www.sec.state.ma.us/divisions/corporations/'],
 ['MI','Michigan','michigan','','https://www.michigan.gov/mde','the MTTC tests','https://www.michigan.gov/mde',['MI Student Aid','https://www.michigan.gov/mistudentaid'],'yes','https://www.michigan.gov/treasury','https://www.michigan.gov/lara/bureau-list/cscl'],
 ['MN','Minnesota','minnesota','','https://mn.gov/pelsb/','the MTLE tests','https://education.mn.gov/',['Minnesota Office of Higher Education','https://www.ohe.state.mn.us/'],'yes','https://www.revenue.state.mn.us/','https://www.sos.state.mn.us/'],
 ['MS','Mississippi','mississippi','mississippi','https://www.mdek12.org/OEL','','https://www.mdek12.org/',['Mississippi Office of Student Financial Aid','https://www.msfinancialaid.org/'],'yes','https://www.dor.ms.gov/','https://www.sos.ms.gov/'],
 ['MO','Missouri','missouri','missouri','https://dese.mo.gov/educator-quality/certification','','https://dese.mo.gov/',['Missouri Department of Higher Education and Workforce Development','https://dhewd.mo.gov/'],'yes','https://dor.mo.gov/','https://www.sos.mo.gov/'],
 ['MT','Montana','montana','montana','https://opi.mt.gov/Educators/Licensure/Educator-Licensure','','https://opi.mt.gov/',['Montana University System','https://mus.edu/'],'yes','https://mtrevenue.gov/','https://sosmt.gov/'],
 ['NE','Nebraska','nebraska','nebraska','https://www.education.ne.gov/tcert/','','https://www.education.ne.gov/',['Nebraska Coordinating Commission for Postsecondary Education','https://ccpe.nebraska.gov/'],'yes','https://revenue.nebraska.gov/','https://sos.nebraska.gov/'],
 ['NV','Nevada','nevada','nevada','https://doe.nv.gov/Educator_Licensure/','','https://doe.nv.gov/',null,'none','https://tax.nv.gov/','https://www.nvsos.gov/'],
 ['NH','New Hampshire','new-hampshire','newhampshire','https://www.education.nh.gov/who-we-are/division-of-educator-support-and-higher-education/bureau-of-credentialing','','https://www.education.nh.gov/',null,'none','https://www.revenue.nh.gov/','https://www.sos.nh.gov/'],
 ['NJ','New Jersey','new-jersey','newjersey','https://www.nj.gov/education/certification/','','https://www.nj.gov/education/',['Higher Education Student Assistance Authority (HESAA)','https://www.hesaa.org/'],'yes','https://www.nj.gov/treasury/taxation/','https://www.nj.gov/treasury/revenue/'],
 ['NM','New Mexico','new-mexico','newmexico','https://webnew.ped.state.nm.us/bureaus/licensure/licensure-requirements/','','https://webnew.ped.state.nm.us/',['New Mexico Higher Education Department','https://hed.nm.gov/'],'yes','https://www.tax.newmexico.gov/','https://www.sos.nm.gov/'],
 ['NY','New York','new-york','newyork','https://www.nysed.gov/content/teacher-certification','the NYSTCE tests','https://www.nysed.gov/',['New York State Higher Education Services Corporation (HESC)','https://www.hesc.ny.gov/'],'yes','https://www.tax.ny.gov/','https://dos.ny.gov/'],
 ['NC','North Carolina','north-carolina','northcarolina','https://www.dpi.nc.gov/educators/educators-licensure','','https://www.dpi.nc.gov/',['College Foundation of North Carolina','https://www.cfnc.org/'],'yes','https://www.ncdor.gov/','https://www.sosnc.gov/'],
 ['ND','North Dakota','north-dakota','northdakota','https://www.nd.gov/espb/licensure','','https://www.nd.gov/dpi/',['North Dakota University System','https://www.ndus.edu/'],'yes','https://www.tax.nd.gov/','https://www.sos.nd.gov/'],
 ['OH','Ohio','ohio','ohio','https://education.ohio.gov/Topics/Teaching/Licensure','the OAE tests','https://education.ohio.gov/',['Ohio Department of Higher Education','https://highered.ohio.gov/'],'yes','https://tax.ohio.gov/','https://www.ohiosos.gov/'],
 ['OK','Oklahoma','oklahoma','oklahoma','https://sde.ok.gov/teacher-certification','the OSAT, OGET and OPTE tests','https://sde.ok.gov/',['Oklahoma State Regents for Higher Education','https://www.okhighered.org/'],'yes','https://oklahoma.gov/tax.html','https://www.sos.ok.gov/'],
 ['OR','Oregon','oregon','oregon','https://www.oregon.gov/tspc/LIC/Pages/default.aspx','','https://www.oregon.gov/ode/',['Oregon Office of Student Access and Completion','https://oregonstudentaid.gov/'],'yes','https://www.oregon.gov/dor/','https://sos.oregon.gov/business/'],
 ['PA','Pennsylvania','pennsylvania','pennsylvania','https://www.education.pa.gov/Educators/Certification/Pages/default.aspx','','https://www.education.pa.gov/',['Pennsylvania Higher Education Assistance Agency (PHEAA)','https://www.pheaa.org/'],'yes','https://www.revenue.pa.gov/','https://www.dos.pa.gov/'],
 ['RI','Rhode Island','rhode-island','rhodeisland','https://ride.ri.gov/teachers-administrators/educator-certification','','https://ride.ri.gov/',['Rhode Island Office of the Postsecondary Commissioner','https://riopc.edu/'],'yes','https://tax.ri.gov/','https://www.sos.ri.gov/'],
 ['SC','South Carolina','south-carolina','southcarolina','https://ed.sc.gov/educators/certification/','','https://ed.sc.gov/',['South Carolina Commission on Higher Education','https://che.sc.gov/'],'yes','https://dor.sc.gov/','https://sos.sc.gov/'],
 ['SD','South Dakota','south-dakota','southdakota','https://doe.sd.gov/certification/','','https://doe.sd.gov/',['South Dakota Board of Regents','https://www.sdbor.edu/'],'none','https://dor.sd.gov/','https://sdsos.gov/'],
 ['TN','Tennessee','tennessee','tennessee','https://www.tn.gov/education/licensing.html','','https://www.tn.gov/education.html',['Tennessee Student Assistance Corporation (College Pays)','https://www.tn.gov/collegepays.html'],'none','https://www.tn.gov/revenue.html','https://sos.tn.gov/'],
 ['TX','Texas','texas','texas','https://tea.texas.gov/texas-educators/certification','the TExES tests','https://tea.texas.gov/',['Texas Higher Education Coordinating Board','https://www.highered.texas.gov/'],'none','https://comptroller.texas.gov/','https://www.sos.state.tx.us/'],
 ['UT','Utah','utah','utah','https://www.schools.utah.gov/','','https://www.schools.utah.gov/',['Utah System of Higher Education','https://ushe.edu/'],'yes','https://tax.utah.gov/','https://corporations.utah.gov/'],
 ['VT','Vermont','vermont','vermont','https://education.vermont.gov/educator-licensure','','https://education.vermont.gov/',['Vermont Student Assistance Corporation','https://www.vsac.org/'],'yes','https://tax.vermont.gov/','https://sos.vermont.gov/'],
 ['VA','Virginia','virginia','virginia','https://www.doe.virginia.gov/teaching-learning-assessment/teaching-in-virginia/licensure','','https://www.doe.virginia.gov/',['State Council of Higher Education for Virginia','https://www.schev.edu/'],'yes','https://www.tax.virginia.gov/','https://www.scc.virginia.gov/'],
 ['WA','Washington','washington','washington','https://www.pesb.wa.gov/pathways/becoming-an-educator','the WEST tests','https://ospi.k12.wa.us/',['Washington Student Achievement Council','https://wsac.wa.gov/'],'none','https://dor.wa.gov/','https://www.sos.wa.gov/'],
 ['WV','West Virginia','west-virginia','westvirginia','https://wvde.us/certification/','','https://wvde.us/',['West Virginia Higher Education Policy Commission','https://www.wvhepc.edu/'],'yes','https://tax.wv.gov/','https://sos.wv.gov/'],
 ['WI','Wisconsin','wisconsin','wisconsin','https://dpi.wi.gov/licensing','','https://dpi.wi.gov/',['Wisconsin Higher Educational Aids Board','https://heab.state.wi.us/'],'yes','https://www.revenue.wi.gov/','https://www.wdfi.org/'],
 ['WY','Wyoming','wyoming','wyoming','https://edu.wyoming.gov/educators/staff-certification/','','https://edu.wyoming.gov/',null,'none','https://revenue.wyo.gov/','https://sos.wyo.gov/'],
 ['PR','Puerto Rico','puerto-rico','','https://de.pr.gov/','its own teacher certification tests (PCMAS)','https://de.pr.gov/',null,'terr','https://hacienda.pr.gov/','https://www.estado.pr.gov/'],
 ['GU','Guam','guam','guam','https://www.gcec.guam.gov/','','https://www.gdoe.net/',null,'terr','https://www.guamtax.com/',''],
 ['VI','U.S. Virgin Islands','us-virgin-islands','virginislands','https://myviboe.com/apply-for-certification/','','https://www.vide.vi/',null,'terr','https://bir.vi.gov/',''],
 ['AS','American Samoa','american-samoa','americansamoa','https://www.amsamoadoe.com/','','https://www.amsamoadoe.com/',null,'terr','',''],
 ['MP','Northern Mariana Islands','northern-mariana-islands','nmislands','https://cnmipss.org/state-boe-certification','','https://cnmipss.org/',null,'terr','','']
];
/* Praxis passing scores as published by ETS (praxis.ets.org/scores, "Passing scores vary by state or agency; they are
   not set by ETS"). Refresh with: python3 -I ets_scores.py. Codes: DD = DoDEA schools. */
const PRAXIS_PASS_ASOF = '2026-12-11';
const PRAXIS_PASS = {"AK":{"5733":150,"5713":156,"5723":162,"5362":155,"5355":145,"5205":159},"AL":{"5412":146,"5362":155,"5358":157,"5622":160,"5355":145},"AR":{"5362":155,"5358":151,"5622":160,"5355":132},"AS":{"5733":134,"5713":142,"5723":144,"5622":160,"5355":145},"CA":{"5355":145},"CO":{"5412":146,"5362":155,"5358":157,"5355":145,"5205":159},"CT":{"5362":155,"5355":145},"DC":{"5733":150,"5713":156,"5723":162,"5362":155,"5358":157,"5622":160,"5355":145},"DD":{"5733":150,"5713":156,"5723":162,"5622":160},"DE":{"5733":150,"5723":162,"5412":146,"5362":149,"5358":157,"5355":145,"5205":159},"GU":{"5733":150,"5713":156,"5723":162,"5362":155,"5622":160,"5355":151},"HI":{"5733":150,"5713":156,"5723":162,"5362":140,"5622":160,"5355":145},"ID":{"5362":155,"5358":157,"5355":145,"5205":159},"IN":{"5412":150,"5362":155,"5358":157,"5622":160,"5355":145,"5205":159},"KS":{"5362":149,"5358":157,"5355":145},"KY":{"5733":144,"5713":150,"5723":158,"5362":150,"5358":152,"5622":155,"5355":139},"LA":{"5622":160,"5355":145,"5205":159},"MA":{"5713":156,"5723":162,"5362":155},"MD":{"5713":156,"5723":162,"5362":163,"5355":145,"5205":159},"ME":{"5733":150,"5713":156,"5723":156,"5362":155,"5358":157,"5622":160},"MO":{"5412":135,"5362":145,"5358":147,"5355":132},"MP":{"5733":150,"5713":156,"5723":162,"5412":146,"5362":140,"5622":163,"5355":140,"5205":159},"MS":{"5733":130,"5713":156,"5723":162,"5412":146,"5362":149,"5358":151,"5622":160,"5355":139},"MT":{"5362":155,"5355":153},"NC":{"5733":150,"5713":156,"5723":162,"5412":146,"5362":155,"5358":157,"5355":145},"ND":{"5733":150,"5713":156,"5723":160,"5362":155,"5358":157,"5622":160,"5355":151,"5205":159},"NE":{"5412":146,"5355":145},"NH":{"5733":150,"5713":156,"5723":162},"NJ":{"5733":150,"5713":156,"5723":162},"NM":{"5412":146,"5362":155,"5358":157,"5622":160,"5355":151,"5205":159},"NV":{"5733":144,"5713":150,"5723":156,"5412":141,"5622":160,"5355":145},"NY":{"5362":155,"5358":157,"5355":145},"OH":{"5205":159},"OK":{"5412":146,"5362":155,"5358":157,"5622":160,"5355":145,"5205":159},"OR":{"5733":150,"5713":156,"5723":162,"5362":155,"5355":145},"PA":{"5733":142,"5412":146,"5355":145},"RI":{"5362":155,"5355":145},"SC":{"5733":150,"5713":156,"5723":158,"5412":146,"5362":155,"5622":160,"5355":145,"5205":159},"SD":{"5412":146,"5362":155,"5358":151,"5622":160,"5355":145},"TN":{"5733":150,"5713":156,"5723":162,"5362":155,"5358":157,"5622":160,"5355":145,"5205":159},"UT":{"5412":146,"5362":149,"5358":157,"5355":139},"VA":{"5362":149,"5205":159},"VI":{"5733":150,"5713":156,"5723":162,"5362":155,"5622":160,"5355":145,"5205":159},"VT":{"5733":146,"5713":156,"5723":162,"5362":155,"5355":145},"WI":{"5733":150,"5713":156,"5723":162,"5362":149},"WV":{"5733":150,"5713":156,"5723":162,"5412":146,"5362":155,"5358":157,"5622":160,"5355":145,"5205":159},"WY":{"5412":146,"5362":155,"5358":157,"5355":158}};
const PRAXIS_TESTS = {praxis5358:[['5358', 'Gifted Education']], praxis5412:[['5412', 'Educational Leadership: Administration and Supervision']], praxis5362:[['5362', 'English to Speakers of Other Languages']],
  praxis5355:[['5355', 'Special Education: Foundational Knowledge']], praxis_plt:[['5622', 'PLT: Grades K-6']], praxis5205:[['5205', 'Teaching Reading: Elementary']],
  praxis5752:[['5713', 'Core: Reading'], ['5723', 'Core: Writing'], ['5733', 'Core: Mathematics']]};
const PL = {}; PLACES.forEach(([code, name, usa, ets, lic, own, edu, aid, tax, rev, sos]) => PL[code] = {code, name, usa, ets, lic, own, edu, aid, tax, rev, sos, terr:['PR', 'GU', 'VI', 'AS', 'MP'].includes(code)});
const PL_ALIAS = {'Virgin Islands':'VI', 'US Virgin Islands':'VI', 'Washington DC':'DC', 'Washington, D.C.':'DC', 'Northern Mariana Islands':'MP', 'CNMI':'MP'};
/* Name, code or alias -> place; '' when unknown. */
const placeFind = v => { v = String(v || '').trim(); if (!v) return null; if (PL[v.toUpperCase()] && v.length === 2) return PL[v.toUpperCase()];
  const k = PL_ALIAS[v] || (PLACES.find(p => p[1].toLowerCase() === v.toLowerCase()) || [])[0]; return k ? PL[k] : null; };
function placeState(){ const p = S.place && typeof S.place === 'object' ? S.place : {}; return {code:typeof p.code === 'string' ? p.code : '', asked:!!p.asked, at:p.at || ''}; }
/* The learner's place: a PL entry, {code:'OUT'} outside the U.S., or null when not set. */
function myPlace(){ const c = placeState().code; return c === 'OUT' ? {code:'OUT', name:'Outside the U.S.', out:true} : PL[c] || null; }
const myPlaceName = () => { const p = myPlace(); return p ? p.name : ''; };
const placeIs = code => { const p = myPlace(); return !!p && p.code === code; };
function setPlace(code){
  code = code === 'OUT' || PL[code] ? code : ''; const before = placeState().code;
  S.place = {code, asked:true, at:new Date().toISOString()};
  const p = myPlace(), nm = p && !p.out ? p.name : '';
  if (nm) { const rp = S.regionalPlan; if (rp && (!rp.jurisdictionName || placeFind(rp.jurisdictionName) && rp.jurisdictionName === (PL[before] || {}).name)) rp.jurisdictionName = nm;
    const sc = S.home && S.home.school; if (sc && !sc.name && (!sc.state || sc.state === 'Mississippi' || sc.state === (PL[before] || {}).name)) sc.state = nm; }
  if (code !== before) log(code ? 'Set my state: ' + (p ? p.name : code) : 'Cleared my state');
  save();
}
const placeOptions = cur => `${opt('', cur, tx('Not set (national view)', 'Sin elegir (vista nacional)'))}<optgroup label="${esc(tx('States and D.C.', 'Estados y D.C.'))}">${PLACES.filter(p => !PL[p[0]].terr).map(p => opt(p[0], cur, p[1])).join('')}</optgroup><optgroup label="${esc(tx('Territories', 'Territorios'))}">${PLACES.filter(p => PL[p[0]].terr).map(p => opt(p[0], cur, p[1])).join('')}</optgroup>${opt('OUT', cur, tx('Outside the U.S.', 'Fuera de EE. UU.'))}`;
const placeForm = (id, btn, extra = '') => `<form data-form="place" class="row placef"><div style="flex:1 1 240px"><label for="${id}">${esc(tx('My state or territory', 'Mi estado o territorio'))}</label><select id="${id}" name="code">${placeOptions(placeState().code)}</select></div><div style="align-self:end"><button class="btn">${esc(btn)}</button>${extra}</div></form>`;
document.addEventListener('submit', e => { const f = e.target; if (f.dataset.form !== 'place') return; e.preventDefault();
  const code = new FormData(f).get('code') || ''; setPlace(code); const p = myPlace();
  toast(p ? tx(`Saved. McLearn now shows ${p.out ? 'the national view with notes for learners abroad' : p.name + "'s rules and offices"}.`, `Guardado. McLearn ahora muestra ${p.out ? 'la vista nacional' : 'las reglas de ' + p.name}.`) : tx('Saved. McLearn shows the national view.', 'Guardado. McLearn muestra la vista nacional.'));
  if (f.closest('.placecard') && p && !p.out) location.hash = 'mystate'; else redraw(); });
A.placeLater = () => { S.place = {...placeState(), asked:true}; save(); redraw(); };
/* Start here (Register): the same choice, saved with the profile. */
document.addEventListener('submit', e => { const f = e.target; if (f.dataset.form !== 'enReg') return; const v = new FormData(f).get('place'); if (v !== null) setPlace(String(v)); });

const ext = (u, t) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}<span class="sr"> (opens in a new tab)</span></a>`;
const usaGov = p => p && p.usa ? 'https://www.usa.gov/states/' + p.usa : 'https://www.usa.gov/states';
const L_IRS_STATES = 'https://www.irs.gov/businesses/small-businesses-self-employed/state-government-websites';
const L_FAFSA_DEADLINES = 'https://studentaid.gov/apply-for-aid/fafsa/fafsa-deadlines';
const L_SBA_REGISTER = 'https://www.sba.gov/business-guide/launch-your-business/register-your-business';
const L_SBA_LOCAL = 'https://www.sba.gov/local-assistance/find';
const L_ETS_STATES = 'https://praxis.ets.org/state-requirements.html', L_ETS_SCORES = 'https://praxis.ets.org/scores';

/* ---------- Praxis passing scores (from ETS) ---------- */
function passFor(code, testCode){ const t = PRAXIS_PASS[code]; return t && Number.isFinite(t[testCode]) ? t[testCode] : null; }
/* Rows for one course in one state: [[test code, name, score|null]] or [] for a non-Praxis course. */
const passRows = (cid, code) => (PRAXIS_TESTS[cid] || []).map(([t, n]) => [t, n, passFor(code, t)]);
const passSource = () => `${tx('Source', 'Fuente')}: ${ext(L_ETS_SCORES, tx('ETS Praxis Score Requirements', 'Requisitos de puntaje de ETS'))}, ${tx('checked', 'revisado el')} ${esc(fmtDate(PRAXIS_PASS_ASOF + 'T12:00:00'))}. ${tx('States and agencies set these scores, not ETS or McLearn, and they change. Confirm with your licensing office before you test.', 'Los estados fijan estos puntajes y cambian. Confírmalos antes del examen.')}`;
function passTable(p){
  const rows = Object.keys(PRAXIS_TESTS).map(byId).filter(Boolean).flatMap(c => passRows(c.id, p.code).map(r => [c, ...r]));
  const any = rows.some(r => r[3] !== null);
  if (!any) return `<p class="small">${esc(tx(`ETS does not list a passing score for ${p.name} on the Praxis tests McLearn teaches. ${p.own ? p.name + ' is known for using ' + p.own + ' for many licenses.' : ''} Ask the licensing office which tests and scores apply to you.`, `ETS no publica puntajes para ${p.name} en estas pruebas. Pregunta a la oficina de licencias.`))}</p>`;
  return `<div class="tablewrap"><table class="info"><thead><tr><th>${esc(tx('McLearn course', 'Curso de McLearn'))}</th><th>${esc(tx('Praxis test', 'Prueba Praxis'))}</th><th>${esc(tx(`${p.name} passing score`, `Puntaje para aprobar en ${p.name}`))}</th></tr></thead><tbody>
    ${rows.map(([c, t, n, s]) => `<tr><td data-l="Course"><a href="#course-${c.slug}">${esc(c.title)}</a></td><td data-l="Test">${esc(n)} (${t})</td><td data-l="Passing score">${s !== null ? `<b>${s}</b>` : `<span class="muted">${esc(tx('Not listed by ETS for this state', 'ETS no lo publica para este estado'))}</span>`}</td></tr>`).join('')}</tbody></table></div>
    <p class="tiny muted">${passSource()} ${esc(tx('"Not listed" can mean the state uses a different test for that license, or none: check the official requirements.', '"No publicado" puede significar que el estado usa otra prueba.'))}</p>`;
}

/* ---------- The one-time question on Home ---------- */
function placeCard(){
  if (placeState().asked) return '';
  return `<section class="band placecard noprint" aria-labelledby="pch"><h2 id="pch">${esc(tx('Where do you live or plan to work?', '¿Dónde vives o piensas trabajar?'))}</h2>
    <p class="small">${esc(tx('McLearn is for learners everywhere. Choose your state once and the app shows your state\'s official rules and offices: teacher licensing and Praxis passing scores, home school rules, state college aid, taxes and business registration. You can change it any time in Settings.', 'McLearn es para todos. Elige tu estado una vez y la app mostrará las reglas y oficinas oficiales de tu estado. Puedes cambiarlo en Ajustes.'))}</p>
    ${placeForm('pcsel', tx('Save my state', 'Guardar mi estado'), ` <button type="button" class="btn quiet" data-act="placeLater">${esc(tx('Not now', 'Ahora no'))}</button>`)}</section>`;
}
const _homePlace = V.home;
V.home = () => { const h = _homePlace(), card = placeCard(); if (!card) return h;
  const i = h.indexOf('</h1>'), j = i < 0 ? -1 : h.indexOf('</section>', i); return j > 0 ? h.slice(0, j + 10) + card + h.slice(j + 10) : card + h; };

/* ---------- Settings ---------- */
const _prefsPlace = V.preferences;
V.preferences = () => { const h = _prefsPlace(), p = myPlace();
  const box = `<section class="band" id="setplace"><h2>${esc(tx('My state', 'Mi estado'))}</h2><p class="small">${esc(tx('McLearn uses this to show your state\'s official rules and offices. It stays with your progress (and syncs if you sign in). Choose "Not set" for the national view.', 'McLearn lo usa para mostrar las reglas oficiales de tu estado. Elige "Sin elegir" para la vista nacional.'))}</p>
    ${placeForm('setpl', tx('Save', 'Guardar'))}${p && !p.out ? `<p class="small"><a href="#mystate">${esc(tx(`Open the ${p.name} guide`, `Abrir la guía de ${p.name}`))}</a></p>` : ''}</section>`;
  const i = h.indexOf('Profile and appearance'), j = i < 0 ? -1 : h.indexOf('</section>', i); return j > 0 ? h.slice(0, j + 10) + box + h.slice(j + 10) : h + box; };

/* ---------- Start here (Register step) ---------- */
const _enrollPlace = V.enroll;
V.enroll = () => { const p = myPlace(); try { const e = EN(); if (!e.state && p) e.state = p.out ? 'Outside the U.S.' : p.name; } catch (x) {}
  const h = _enrollPlace(); if (!h.includes('data-form="enReg"')) return h;
  const f = `<div class="enplace"><label for="enPlace">${esc(tx('State or territory where I live or plan to work', 'Estado o territorio donde vivo o pienso trabajar'))}</label><select id="enPlace" name="place">${placeOptions(placeState().code)}</select><p class="tiny muted">${esc(tx('Used to show your state\'s official rules, like teacher licensing, home school, college aid and taxes. Optional.', 'Sirve para mostrar las reglas oficiales de tu estado. Opcional.'))}</p></div>`;
  return h.replace('<div class="engrid">', f + '<div class="engrid">'); };

/* ---------- Course counselor: start from the learner's state, and show what ETS lists for it ---------- */
const _counselPlace = V.counselor;
V.counselor = () => { const p = myPlace(); if (!CS.state && p) CS.state = p.out ? 'Outside the U.S.' : p.name;
  const h = _counselPlace(), g = GOALS.find(x => x.id === CS.goal), sp = placeFind(CS.state); if (!g || !g.exam || !sp) return h;
  const rows = g.courses.flatMap(id => byId(id) ? passRows(id, sp.code).map(r => [byId(id), ...r]) : []);
  const box = `<h3>${esc(tx(`${sp.name} at a glance`, `${sp.name} de un vistazo`))}</h3><ul class="small">
    <li>${ext(sp.lic, tx(`${sp.name} educator licensing office`, `Oficina de licencias de ${sp.name}`))}</li>${sp.ets ? `<li>${ext('https://praxis.ets.org/state-requirements/' + sp.ets + '-tests.html', tx(`ETS: Praxis tests ${sp.name} requires`, `ETS: pruebas Praxis que exige ${sp.name}`))}</li>` : ''}</ul>
    ${rows.length ? `<ul class="small">${rows.map(([c, t, n, s]) => `<li>${esc(n)} (${t}): ${s !== null ? `${esc(tx('ETS lists a passing score of', 'ETS publica un puntaje de'))} <b>${s}</b>` : esc(tx('no passing score listed by ETS for this state', 'ETS no publica puntaje para este estado'))}</li>`).join('')}</ul><p class="tiny muted">${passSource()}</p>` : ''}
    <p class="small"><a href="#mystate">${esc(tx('See everything for your state', 'Ver todo sobre tu estado'))}</a></p>`;
  return h.replace('<p class="tiny muted">Guidance only.', box + '<p class="tiny muted">Guidance only.'); };

/* ---------- Home school rules for states other than Mississippi ---------- */
const hsStateName = () => { const sc = S.home && S.home.school; return (sc && sc.state) || myPlaceName(); };
const siteSearch = (p, q) => p && p.edu ? 'https://www.google.com/search?q=' + encodeURIComponent('site:' + new URL(p.edu).hostname + ' ' + q) : 'https://www.google.com/search?q=' + encodeURIComponent(q);
function homeLawFor(p){
  const nm = p ? p.name : '';
  return `<p class="small"><a href="#homeschool">Homeschool</a></p><h1 tabindex="-1">${esc(nm ? `Home school rules in ${nm}` : 'Home school rules by state')}</h1>
  <div class="note"><b>General information, not legal advice.</b> Every state writes its own home school law, and several states changed theirs in 2025 and 2026. McLearn has written a plain-language summary only for Mississippi so far, so for ${esc(nm || 'your state')} we point you to the official sources instead of guessing. Confirm with your state department of education or local school district, and ask an attorney about your own situation.</div>
  ${nm ? '' : `<section class="sec band"><h2>Choose your state</h2>${placeForm('hlpl', 'Show my state')}</section>`}
  ${p && !p.out ? `<section class="sec band"><h2>Official sources for ${esc(nm)}</h2><ul class="list">
    <li>${ext(p.edu, nm + ' department of education')}<br><span class="small muted">Look for its home school, home instruction or nonpublic school page.</span></li>
    <li>${ext(siteSearch(p, 'homeschool OR "home instruction" OR "home education"'), 'Search the official ' + nm + ' education site for home school rules')}<br><span class="small muted">A search limited to the state's own education website.</span></li>
    <li>${ext(usaGov(p), nm + ' state government (USA.gov)')}<br><span class="small muted">Links to the state's agencies, including its legislature, where the law itself is published.</span></li></ul></section>` : ''}
  <section class="sec band"><h2>What to find out for your state</h2><p class="small">Home school laws differ a lot: some states ask only for a notice, others ask for set subjects, days or hours, records, yearly tests or a portfolio review. Look for these answers on the official pages:</p><ol>
    <li><b>Do I have to notify anyone?</b> To whom (the state, the district or a county office), on what form, and by what date each year.</li>
    <li><b>Which ages must attend school?</b> The compulsory attendance age range and the cutoff date.</li>
    <li><b>Required subjects.</b> Some states list subjects that must be taught.</li>
    <li><b>Days or hours.</b> Whether a set number of days or hours is required, and whether you must keep attendance.</li>
    <li><b>Records to keep.</b> Attendance, a list of materials, work samples or a portfolio.</li>
    <li><b>Tests or evaluations.</b> Whether a yearly standardized test, portfolio review or teacher evaluation is required, in which grades, and who sees the results.</li>
    <li><b>Parent qualifications.</b> Whether the teaching parent needs a diploma or degree.</li>
    <li><b>Other options.</b> Some states let families homeschool through a private, church or umbrella school instead, with different rules.</li>
    <li><b>Extras.</b> Diplomas and transcripts, dual enrollment, public school classes, sports and special education services for home school students.</li></ol></section>
  <section class="sec band"><h2>How McLearn helps in any state</h2><p class="small">The <a href="#homeschool">Homeschool</a> hub keeps the records most states ask for: an attendance and hours log, a weekly plan per child, grades, work samples, report cards and a high school transcript. Set your days and hours goal to match your state's rule.</p></section>`;
}
const _homelawMS = V.homelaw;
V.homelaw = () => { const p = placeFind(hsStateName()) || myPlace(); return p && p.code === 'MS' ? _homelawMS().replace('Change the state on the <a href="#homeschool">Homeschool</a> page', 'Choose your state in <a href="#preferences">Settings</a> or on the <a href="#homeschool">Homeschool</a> page') : homeLawFor(p && !p.out ? p : null); };
const _hsHubPlace = V.homeschool;
V.homeschool = () => { if (S.home && S.home.school && !S.home.school.state) { const p = myPlace(); if (p && !p.out) S.home.school.state = p.name; }
  const nm = hsStateName(), p = placeFind(nm), ms = p && p.code === 'MS';
  return _hsHubPlace().replace(/See <a href="#homelaw">Mississippi home school rules<\/a> for what the law asks, with official sources\.|Check your state's department of education for its current rules\./, ms ? 'See <a href="#homelaw">Mississippi home school rules</a> for what the law asks, with official sources.' : p ? `See <a href="#homelaw">home school rules in ${esc(p.name)}</a> for the official sources and what to check.` : 'Enter your state below, or choose it in <a href="#preferences">Settings</a>, to see its official sources.')
    .replace('<b>Mississippi home school rules</b></a><br><span class="small muted">The certificate of enrollment, who must file and when, with official sources.</span>', ms ? '<b>Mississippi home school rules</b></a><br><span class="small muted">The certificate of enrollment, who must file and when, with official sources.</span>' : `<b>Home school rules${p ? ' in ' + esc(p.name) : ' by state'}</b></a><br><span class="small muted">Official sources for your state and a checklist of what to find out.</span>`); };

/* ---------- Grant and scholarship finder: state aid for the learner's state ---------- */
function stateAidBox(p){
  if (!p) return `<section class="sec band"><h2>2. State aid</h2><p>Most states have their own grants and scholarships, often based on the FAFSA, with their own deadlines. Choose your state to see its official agency.</p>${placeForm('afpl', 'Show my state')}<p class="small">${ext(L_FAFSA_DEADLINES, 'StudentAid.gov: FAFSA deadlines for every state')}</p></section>`;
  if (p.out) return `<section class="sec band"><h2>2. State aid</h2><p class="small">Living outside the U.S.? Federal student aid generally requires U.S. citizenship or eligible noncitizen status. ${ext('https://studentaid.gov/understand-aid/eligibility/requirements/non-us-citizens', 'StudentAid.gov: aid for non-U.S. citizens')}. State aid usually requires living in that state. Ask each college's financial aid office about scholarships for international students.</p></section>`;
  return `<section class="sec band"><h2>2. ${esc(p.name)} state aid</h2><ul class="list">
    ${p.aid ? `<li>${ext(p.aid[1], p.aid[0])}<br><span class="small">The official home of state student aid in ${esc(p.name)}. Check which programs you qualify for, how to apply (many use the FAFSA) and this year's deadlines.</span></li>` : `<li>${ext(usaGov(p), p.name + ' state government (USA.gov)')}<br><span class="small">McLearn has not confirmed ${esc(p.name)}'s state aid office yet. Start here, or ask your high school counselor or a college financial aid office in ${esc(p.name)}.</span></li>`}
    <li>${ext(L_FAFSA_DEADLINES, 'StudentAid.gov: FAFSA deadlines by state')}<br><span class="small">The federal list of each state's aid deadline. Some states award money first come, first served, so file early.</span></li></ul>
    <p class="small muted">Amounts, rules and deadlines change every year: confirm on the official site before you apply. Moving or attending college in another state? Aid usually follows where you are a legal resident.</p></section>`;
}
const _aidPlace = V.aidfinder;
V.aidfinder = () => { const h = _aidPlace(), p = myPlace(); if (p && p.code === 'MS') return h;
  const a = h.indexOf('<section class="sec band"><h2>2. Mississippi state aid</h2>'), b = a < 0 ? -1 : h.indexOf('</section>', a);
  let out = b > 0 ? h.slice(0, a) + stateAidBox(p) + h.slice(b + 10) : h;
  out = out.replace(/<li><a href="https:\/\/www\.mssbdc\.org\/"[\s\S]*?<\/li>\s*<li><a href="https:\/\/mississippi\.org\/"[\s\S]*?<\/li>/, `<li>${ext(L_SBA_LOCAL, 'SBA: find free local business help')}<br><span class="small">Small Business Development Centers and other free advisers near you${p && !p.out ? ' in ' + esc(p.name) : ''}, including help finding funding programs.</span></li>`);
  return out; };

/* ---------- #mystate: the state guide ---------- */
const STATE_COURSES = {taxes101:'tax', small_biz_money:'biz', college_pay:'aid', credit_debt:'consumer', money_basics:'consumer', financial_literacy:'consumer', investing_basics:'consumer', autism:'edu'};
function taxLine(p){
  if (p.tax === 'none') return `${p.name} has no broad state income tax on wages${p.code === 'WA' ? ' (it does tax some long-term capital gains)' : p.code === 'NH' ? ' (its old tax on interest and dividends ended starting with 2025)' : ''}. Sales, property and other state or local taxes still apply.`;
  if (p.tax === 'terr') return `${p.name} runs its own income tax system, separate from state rules. Residents may file with the territory instead of, or as well as, the IRS: check with its tax office.`;
  return `${p.name} has a state income tax, and most workers there file a state return as well as a federal one. Rates, brackets and credits change often, so McLearn links the official tax agency instead of quoting numbers.`;
}
const secG = (h, body) => `<section class="sec band"><h2>${h}</h2>${body}</section>`;
V.mystate = () => { const p = myPlace();
  const head = `<h1 tabindex="-1">${esc(p && !p.out ? `My state: ${p.name}` : tx('My state', 'Mi estado'))}</h1>
    <p class="muted reading">${esc(tx('McLearn is for learners in every state. Choose where you live or plan to work, and this page gathers your state\'s official offices and rules in one place: teaching licenses, home school, college aid, taxes, starting a business and consumer help.', 'McLearn es para todos los estados. Elige dónde vives y esta página reúne las oficinas y reglas oficiales de tu estado.'))}</p>
    <section class="band">${placeForm('mspl', tx('Show my state', 'Mostrar mi estado'))}</section>`;
  const foot = `<p class="tiny muted">General information, not legal, tax or financial advice. Official links checked ${esc(fmtDate(PLACES_CHECKED + 'T12:00:00'))}; agencies sometimes move their pages. Found a broken link or a change? <a href="#request">Tell McLearn Media</a>.</p>`;
  if (!p) return head + secG('The national view', `<p>No state is set, so McLearn shows national information and assumes no state. These official directories cover every state:</p><ul class="list">
    <li>${ext(L_ETS_STATES, 'ETS: Praxis requirements for each state')}</li><li>${ext(L_FAFSA_DEADLINES, 'StudentAid.gov: state aid deadlines')}</li>
    <li>${ext(L_IRS_STATES, 'IRS: every state\'s tax agency')}</li><li>${ext(L_SBA_REGISTER, 'SBA: register a business in your state')}</li><li>${ext('https://www.usa.gov/states', 'USA.gov: state and territory governments')}</li></ul>`) + foot;
  if (p.out) return head + secG('Learning from outside the U.S.', `<ul><li><b>Teaching.</b> Teaching requirements are set by each country's ministry or licensing body. Praxis scores are sometimes accepted by international schools: ask the school directly.</li>
    <li><b>College tests.</b> The SAT and ACT are offered internationally: see ${ext('https://satsuite.collegeboard.org/sat', 'College Board')} and ${ext('https://www.act.org/', 'ACT')}.</li>
    <li><b>Aid.</b> U.S. federal student aid generally requires U.S. citizenship or eligible noncitizen status: ${ext('https://studentaid.gov/understand-aid/eligibility/requirements/non-us-citizens', 'StudentAid.gov')}.</li>
    <li><b>Money courses.</b> McLearn's finance courses explain U.S. rules. The ideas (budgeting, saving, interest, avoiding scams) work anywhere; tax and law details differ.</li></ul>`) + foot;
  const ms = p.code === 'MS', tbl = passTable(p);
  return head + `<p class="note small">${ms ? 'McLearn Media is based in Brandon, Mississippi, so Mississippi has the most detail: see also <a href="#mississippi">Mississippi pathways</a>.' : `Showing official sources for ${esc(p.name)}. McLearn Media is based in Mississippi, and some finance lessons use Mississippi as their worked example; those lessons now point you to ${esc(p.name)}'s offices.`}</p>`
  + secG('Teaching license and Praxis', `<p class="small">${p.ets ? `${esc(p.name)} appears on ETS's list of states and agencies that use Praxis tests.` : `${esc(p.name)} does not appear on ETS's list of Praxis states.`} ${p.own ? `It is known for using ${esc(p.own)} for many licenses, so check which tests apply before you register.` : ''}</p>
    <ul class="list"><li>${ext(p.lic, p.name + ' educator licensing office')}<br><span class="small muted">The official place for license types, alternate routes and applications.</span></li>
    ${p.ets ? `<li>${ext('https://praxis.ets.org/state-requirements/' + p.ets + '-tests.html', 'ETS: Praxis tests ' + p.name + ' requires')}</li>` : ''}</ul>
    <h3>Passing scores for McLearn's Praxis courses</h3>${tbl}`)
  + secG('Home school', `<p class="small">${ms ? 'Mississippi asks for a yearly certificate of enrollment. See the plain-language summary with official sources.' : 'Rules differ a lot by state. See the official sources for ' + esc(p.name) + ' and a checklist of what to find out.'}</p><p><a class="btn sm quiet" href="#homelaw">Home school rules${ms ? ' (Mississippi)' : ' in ' + esc(p.name)}</a> <a class="btn sm quiet" href="#homeschool">Homeschool hub</a></p>`)
  + secG('Paying for college', `<ul class="list">${p.aid ? `<li>${ext(p.aid[1], p.aid[0])}<br><span class="small muted">State grants and scholarships for ${esc(p.name)} residents.</span></li>` : ''}<li>${ext(L_FAFSA_DEADLINES, 'StudentAid.gov: FAFSA and state aid deadlines')}</li></ul><p><a class="btn sm quiet" href="#aidfinder">Grant and scholarship finder</a></p>`)
  + secG('Taxes', `<p class="small">${esc(taxLine(p))}</p><ul class="list">${p.rev ? `<li>${ext(p.rev, p.name + ' tax agency')}</li>` : ''}<li>${ext(L_IRS_STATES, 'IRS: links to every state tax agency')}</li></ul>${ms ? '<p class="small">The Taxes 101 course includes Mississippi\'s figures as its worked example.</p>' : ''}`)
  + secG('Starting a business', `<ul class="list">${p.sos ? `<li>${ext(p.sos, p.name + ' business registration office')}<br><span class="small muted">Where LLCs and corporations are formed and business names are registered.</span></li>` : ''}<li>${ext(L_SBA_REGISTER, 'SBA: how to register your business')}</li><li>${ext(L_SBA_LOCAL, 'SBA: free local business help (SBDCs and more)')}</li></ul>
    ${ms ? '<p class="small">Forming a Mississippi LLC? The <a href="https://mclearn-formation-portal.mclearn2025.workers.dev/" target="_blank" rel="noopener">McLearn Business Formation Portal</a> prepares your worksheets.</p>' : ''}`)
  + secG('Consumer help and your rights', `<ul class="list"><li>${ext(usaGov(p), p.name + ' on USA.gov')}<br><span class="small muted">Official links to the attorney general, consumer protection office and other state agencies.</span></li>
    ${ms ? `<li>${ext('https://www.ago.ms.gov/', 'Mississippi Attorney General (Consumer Protection Division)')}</li>` : ''}<li>${ext('https://www.consumerfinance.gov/complaint/', 'CFPB: submit a complaint about a financial product')}</li><li>${ext('https://reportfraud.ftc.gov/', 'FTC: report fraud and scams')}</li></ul>`)
  + foot; };

/* ---------- Lessons and course pages that use Mississippi as their example ---------- */
function stateLinksFor(kind, p){
  const L = [];
  if (kind === 'tax' || kind === 'biz') { if (p.rev) L.push(ext(p.rev, p.name + ' tax agency')); }
  if (kind === 'biz' && p.sos) L.push(ext(p.sos, p.name + ' business registration office'));
  if (kind === 'aid') { if (p.aid) L.push(ext(p.aid[1], p.aid[0])); L.push(ext(L_FAFSA_DEADLINES, 'State aid deadlines')); }
  if (kind === 'edu') L.push(ext(p.edu, p.name + ' department of education'));
  L.push(ext(usaGov(p), p.name + ' agencies on USA.gov'));
  return L;
}
function stateNote(c, text){
  const kind = STATE_COURSES[c.id]; if (!kind || !/Mississippi/.test(text)) return '';
  const p = myPlace(); if (p && p.code === 'MS') return '';
  if (!p) return `<div class="note small stnote noprint"><b>Mississippi is the worked example here.</b> Rules and figures for Mississippi are labeled as such; other states differ. <a href="#mystate">Choose your state</a> to see your own state's official offices.</div>`;
  if (p.out) return `<div class="note small stnote noprint"><b>Mississippi is the worked example here.</b> These are U.S. state rules; where you live, the law is different.</div>`;
  return `<div class="note small stnote noprint"><b>You chose ${esc(p.name)}.</b> This uses Mississippi as its worked example, and ${esc(p.name)}'s rules and figures may differ. Check: ${stateLinksFor(kind, p).join(' · ')} · <a href="#mystate">My state guide</a></div>`;
}
const _lessonPlace = V.lesson;
V.lesson = (c, i) => { const h = _lessonPlace(c, i), l = c.lessons && c.lessons[i]; if (!l) return h; let txt = ''; try { txt = JSON.stringify(l); } catch (e) {}
  const n = stateNote(c, txt); if (!n) return h; const k = h.indexOf('</h1>'); return k > 0 ? h.slice(0, k + 5) + n + h.slice(k + 5) : n + h; };
const _coursePlace = V.course;
V.course = c => { const h = _coursePlace(c); let txt = ''; try { txt = JSON.stringify([c.description, c.tagline, (c.lessons || []).map(l => l.title + ' ' + (l.content || ''))]); } catch (e) {}
  const n = stateNote(c, txt); if (!n) return h; const k = h.indexOf('</h1>'); return k > 0 ? h.slice(0, k + 5) + n + h.slice(k + 5) : n + h; };
