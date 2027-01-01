"""Build the self-contained independent licensing prep starter page."""
from pathlib import Path
import json, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCES = {
"dmv": ["USAGov state motor vehicle services", "https://www.usa.gov/state-motor-vehicle-services"],
"belt": ["NHTSA seat belt safety", "https://www.nhtsa.gov/vehicle-safety/seat-belts"],
"distraction": ["NHTSA distracted driving", "https://www.nhtsa.gov/risky-driving/distracted-driving"],
"cdl": ["FMCSA: getting a CDL", "https://www.fmcsa.dot.gov/registration/commercial-drivers-license/how-do-i-get-commercial-drivers-license"],
"cdlstates": ["FMCSA state driver license agencies", "https://www.fmcsa.dot.gov/registration/commercial-drivers-license/state-resources-and-programs"],
"eldt": ["FMCSA: entry-level training applicability", "https://tpr.fmcsa.dot.gov/Drivers/Applicability"],
"provider": ["FMCSA training provider registry", "https://tpr.fmcsa.dot.gov/"],
"boatstate": ["Coast Guard state boating laws and contacts", "https://uscgboating.org/regulations/state-boating-laws.php"],
"lifejacket": ["Coast Guard life jacket guidance", "https://uscgboating.org/recreational-boaters/life-jacket-wear-wearing-your-life-jacket.php"],
"boat": ["Coast Guard recreational boating resources", "https://www.uscgboating.org/recreational-boaters/"],
"mariner": ["USCG National Maritime Center: merchant mariner credential", "https://www.dco.uscg.mil/nmc/merchant_mariner_credential/"],
"aviation": ["FAA airmen certification", "https://www.faa.gov/licenses_certificates/airmen_certification"],
"pilot": ["FAA: become a pilot", "https://www.faa.gov/pilots/become"],
"pilottypes": ["FAA pilot certificate types", "https://www.faa.gov/faq/what-are-differences-types-pilot-licenses-certificates"],
"mechanic": ["FAA aviation mechanic certification", "https://www.faa.gov/mechanics/become/test_requirements"],
"mechanicexperience": ["FAA mechanic experience pathways", "https://www.faa.gov/mechanics/become/experience"],
"dispatcher": ["FAA dispatcher course guidance", "https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_65-34.pdf"],
"remote": ["FAA remote pilot certification", "https://www.faa.gov/uas/commercial_operators/become_a_drone_pilot"],
"msdriver": ["Mississippi Driver Service Bureau: Class R/D", "https://www.driverservicebureau.dps.ms.gov/Drivers/ClassR"],
"mscdl": ["Mississippi Driver Service Bureau: CDL", "https://www.driverservicebureau.dps.ms.gov/Drivers/Classes_A-D"],
"msboat": ["Mississippi MDWFP boater education", "https://www.mdwfp.com/index.php/enforcement-education/boater-education"],
}
STATES = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"]
def q(prompt, options, answer, why, source):
    return {"prompt":prompt,"options":options,"answer":answer,"why":why,"source":source}
def module(id,title,tag,summary,lessons,checklist,questions,sources,regional=False):
    return dict(id=id,title=title,tag=tag,summary=summary,lessons=lessons,checklist=checklist,questions=questions,sources=sources,regional=regional)
MODULES = [
module("driver","Standard driver & learner permit","Road","Prepare your study routine for a noncommercial license or permit.",
[
["Find your official requirements","Use the issuing state's official driver licensing agency, not an unofficial test website. Confirm the current handbook, license classification, minimum age, identity documents, supervised practice, exams and applicable appointment process."],
["Protection and attention","Before starting a trip, use the vehicle's restraint systems and keep attention on driving. Air bags supplement rather than replace seat belts. Arrange a safe way to stop before handling messages."],
["Motorcycle and special categories","Motorcycle permits, endorsements and state-specific noncommercial classifications are separate research targets. Read the current state handbook for the exact category and required supervised or approved training. This module does not teach vehicle control."],
],
["Find the state-issued driver handbook and verify its edition.","Record the official age, permit, testing, vision and documentation requirements.","Check motorcycle or other noncommercial endorsements if applicable.","Arrange any required supervised practice and official instruction."],
[
q("Which source should settle an uncertainty about permit eligibility?",["A social media clip","The current issuing state's driver licensing authority","A practice-score screenshot","A friend's old license"],1,"The state licensing authority defines the applicable eligibility and test requirements. Unofficial summaries can be obsolete.","dmv"),
q("A car has air bags. What should passengers do?",["Skip belts if they sit in the back","Only buckle in bad weather","Continue to wear seat belts","Replace a belt with a backpack"],2,"Air bags and seat belts work together; air bags do not replace belts.","belt"),
q("When a message comes in during a trip, which plan best protects attention?",["Arrange to stop safely before handling it","Read it at every intersection","Have the driver hold the phone below the window","Use a practice test app while moving"],0,"Driving demands attention. Plan a safe stop rather than diverting attention to a message.","distraction"),
q("You move to a new state. How should you check whether your motorcycle endorsement transfers?",["Assume all states use identical categories","Use the license from a friend","Treat it as part of the car exam without checking","Ask the new state's issuing authority"],3,"Transfer rules and categories may differ; ask the receiving licensing agency.","dmv"),
q("You score 100% on this starter quiz. What have you earned?",["An official driver's license","A record of study practice only","A substitute for supervised training","Permission to skip state tests"],1,"This is independent practice and confers no official authorization.","dmv")
],["dmv","belt","distraction"],True),
module("cdl","Commercial driver licensing (CDL)","Road","Understand the credential route: classes A, B and C, specialized endorsements and approved training.",
[
["Understand the route","The state issues a CDL. Select the vehicle type and use the state CDL handbook with the federal overview to identify the class, endorsement and testing path. The commercial learner permit, applicable training and official skills tests have distinct purposes."],
["Entry-level driver training (ELDT)","Federal ELDT applies to certain first-time classes and endorsements. Use FMCSA's applicability tool before relying on a checklist. For applicants who need it, the training must be completed through a provider registered with FMCSA before the applicable test. There may be additional state requirements."],
["Endorsement research","Review endorsement pathways for passenger transport, school buses, tanks, hazardous materials and multiple trailers using the applicable state CDL manual. Medical and residency documentation can also apply. This course does not teach operating, loading or transporting hazardous materials."],
],
["Obtain the state's current CDL manual and identify the correct class.","Check vehicle-specific endorsement and restriction requirements.","Confirm medical, residency, CLP and state testing requirements.","Check whether ELDT is required and locate a registered provider if applicable.","Schedule official training and testing with the appropriate agency/provider."],
[
q("Who issues the CDL itself?",["McLearn Media","The state driver licensing agency","A training video service","A trucking forum"],1,"States issue CDLs, with federal standards set by FMCSA.","cdl"),
q("An applicant needs entry-level driver training. Where should they verify a provider?",["Any provider listed in an advertisement","A friend with a commercial vehicle","FMCSA's Training Provider Registry","The car dealership"],2,"The federal registry identifies registered providers and records applicable training completion.","provider"),
q("What is the role of a commercial learner permit?",["Conditional practice before qualification, subject to the applicable rules","A lifetime CDL","A substitute for the official skills test","Permission for unsupervised commercial driving"],0,"A permit supports practice under the applicable supervision and other conditions; it is not the full CDL.","cdl"),
q("Which checklist is appropriate before choosing a CDL class?",["Pick the one with the fewest questions","Always choose class C","Ignore endorsements","Identify intended vehicle and work, then verify class and endorsements in the official state manual"],3,"The vehicle and the work determine applicable class and specialized requirements; official rules explain the categories.","cdl"),
q("Which is true about state rules and federal ELDT?",["Federal guidance means every state has identical paperwork","A state may have additional requirements","This online lesson counts as ELDT","Anyone with a car license is exempt"],1,"Federal requirements establish a baseline; state processes and extra requirements may apply.","eldt")
],["cdl","cdlstates","eldt","provider"],True),
module("boating","Recreational boating & PWC","Water","Read the state boater education route and build safety knowledge before approved instruction.",
[
["Know the issuing authority","Recreational boating education and operator rules can vary by jurisdiction, age, vessel and waterway. Coast Guard state contacts help you find the relevant authority. Some learners need an approved course and documentation; confirm that your provider qualifies."],
["Choose flotation equipment","Learn to identify approved and appropriately sized flotation equipment. Read its label and intended use, inspect its condition, and consult official guidance for the vessel and activity. A flotation device is protective equipment, not proof of operator competence."],
["Trip planning & readiness","The Coast Guard promotes sharing a float plan, understanding the weather, and avoiding operating under the influence. Plan ahead; keep emergency contacts and the intended route available to a trusted person on shore. Seek approved, hands-on boating instruction for operating skills."],
],
["Check state age, vessel, PWC and waterway requirements.","Find an approved boater safety education provider and card process.","Confirm current equipment and registration requirements for the vessel.","Review float planning and weather guidance; obtain supervised instruction."],
[
q("Which source should resolve a state's recreational boater education requirement?",["The state boating authority reached through official USCG contacts","An advertisement for an unverified course","A friend's old certificate","A general license quiz"],0,"The relevant state authority determines applicable state education requirements; federal resources help locate it.","boatstate"),
q("Which evidence helps determine an appropriate life jacket?",["Color alone","The manufacturer's approval/use, fit and condition information","Price alone","The number of passengers"],1,"Read the approval and sizing information and inspect condition, then follow applicable guidance.","lifejacket"),
q("Why share a float plan with a trusted person ashore?",["It replaces training","It permits boating in any weather","It can help others know where to look if a trip is overdue","It registers the boat"],2,"A float plan records key trip information that can assist search efforts.","boat"),
q("Does an online quiz in this app authorize you to operate a PWC?",["Yes, for anyone","Yes, after five correct answers","Yes, if printed","No; applicable state and training rules still govern"],3,"State rules and approved education cannot be replaced by this starter exercise.","boatstate")
],["boatstate","lifejacket","boat"],True),
module("mariner","Commercial maritime careers","Water","Explore the U.S. Coast Guard credential route for professional vessel and merchant marine work.",
[
["Distinguish work and recreation","Commercial maritime credentials and recreational boating education are different. Start with the Coast Guard National Maritime Center credential checklist for the work, role and route you intend to pursue."],
["Prepare the evidence","Credential applications may require identity documentation, training, assessments, medical qualification and documented experience. Exact requirements vary with endorsement. Use the current NMC checklist rather than a generic list."],
["Choose a program","Find the official approval and credential requirements before spending money on a program. Confirm that the training and assessments fit your intended maritime credential. This module does not provide navigational, emergency or vessel-operating instruction."],
],
["Identify intended maritime role, route, and credential.","Review the NMC checklist for that credential.","Verify any sea service, medical, identity, training and assessment requirements.","Confirm accepted training providers and submit through the official process when ready."],
[
q("Which resource is the appropriate commercial maritime credential starting point?",["State noncommercial driver's handbook","USCG National Maritime Center","A recreational boating score","An airline applicant portal"],1,"NMC administers the relevant Coast Guard merchant mariner credential route.","mariner"),
q("A friend has a recreational boating education card. What does that prove about commercial credential eligibility?",["Everything necessary","No separate requirements exist","It is an automatic merchant mariner credential","Commercial eligibility must be verified separately"],3,"A recreational education card does not substitute for the credential-specific NMC requirements.","mariner"),
q("What should a learner check before paying for an assessment?",["Whether the official credential checklist accepts the specific training/assessment","Whether the logo is impressive","Whether a website guarantees employment","Whether a friend likes the course"],0,"Verify the official pathway and acceptance of the training before paying.","mariner"),
q("Why are the requirements in this module not a single checklist for every maritime job?",["All roles are identical","Paperwork never changes","Endorsement and credential requirements vary by role and route","The app can issue the credential itself"],2,"The credential and work arrangement determine which eligibility and assessment requirements apply.","mariner")
],["mariner"]),
module("pilot","Pilot & airline flight careers","Air","Understand the FAA certificate and rating pathways; plan formal ground and flight training.",
[
["A certificate is not a job offer","Pilot privileges vary by certificate and ratings. Explore student, sport, recreational, private, commercial and airline transport pathways through official FAA resources. Individual airline employment standards may differ from certification requirements."],
["Formal training requirements","FAA resources explain eligibility, aeronautical knowledge, experience, training and practical testing by pathway. Verify current medical requirements with the FAA and qualified professionals; they vary by certificate and intended privileges."],
["Keep an evidence trail","Use your qualified instructor and the official application process to check documents, records, endorsements and testing authorization. A private knowledge quiz cannot confer a certificate, rating or permission to fly."],
],
["Use the FAA certificate type guide to choose a pathway.","Confirm current eligibility, medical and rating requirements.","Locate appropriate qualified flight/ground instruction and testing routes.","Check documentation, endorsements and the official application process."],
[
q("Which authority issues U.S. pilot certificates?",["A general education app","An airline fan club","FAA","A local driver's license office"],2,"The FAA administers U.S. airman certification, including pilot certificates.","aviation"),
q("Why identify a pilot certificate and rating before training?",["Privileges, qualifications and requirements vary","All certificates have identical privileges","A rating is the same as an airline job","It guarantees employment"],0,"Certificate and rating requirements depend on the intended activity and aircraft.","pilottypes"),
q("Where should an applicant verify eligibility and testing requirements?",["A social media comment","An old quiz score","A travel booking site","Current FAA guidance and a qualified instructor"],3,"Current FAA guidance and qualified training are the appropriate route for certification.","pilot"),
q("What does passing this starter knowledge practice authorize?",["Solo flight","Nothing beyond a local practice record","An airline job","Automatic FAA certification"],1,"This independent exercise is not an FAA examination, endorsement or flight authorization.","aviation"),
],["aviation","pilot","pilottypes"]),
module("aviation-careers","Aviation ground & airline careers","Air","Explore mechanic, dispatcher, cabin crew and air traffic credential pathways.",
[
["Aviation maintenance","The FAA identifies experience and approved-school routes for aviation mechanic testing; airframe and powerplant ratings have distinct qualifications. Verify the current requirements for the specific rating and approved or acceptable experience."],
["Dispatcher and other roles","Aircraft dispatchers have a distinct FAA certification pathway. Flight attendants can have demonstrated-proficiency credentials tied to carrier training; control tower operators and other FAA airmen have separate processes. Consult the FAA's relevant certificate and application information rather than assuming that every airport or airline job has the same license."],
["Build a role-specific plan","Compare the issuing body, experience requirements, approved school or employer training, required testing, documents and renewal/recency rules. For noncertificated jobs, verify the actual employer's hiring requirements. This page teaches career navigation, not aircraft maintenance or dispatch operations."],
],
["Choose a particular aviation industry role.","Identify the relevant certificate/rating or employer qualification.","Check official training, experience and tests for that role.","Contact qualified school, employer or FAA office when requirements are unclear."],
[
q("Which route should you investigate for an aviation mechanic rating?",["A commercial driver's permit","A recreational boating card","A passenger airline ticket","FAA's approved schooling or documented experience pathways"],3,"FAA explains accepted school and experience routes to mechanic testing eligibility.","mechanicexperience"),
q("How should a candidate identify the required mechanic tests?",["Use the current FAA rating-specific requirements","Assume a general pilot quiz is equivalent","Ask an unverified recruiter only","Use the state DMV manual"],0,"The FAA publishes the mechanic testing requirements connected to the desired rating.","mechanic"),
q("Are dispatcher and mechanic credentials interchangeable?",["Yes, they are both airport jobs","No, each has its own certification route","Yes, after a practice quiz","Yes, with a driver license"],1,"Distinct aviation roles use different qualifications, application forms, and tests.","aviation"),
q("Which is an appropriate starting step for a dispatcher candidate?",["Complete an unrelated driver education quiz","Assume no qualification requirements","Review the official FAA dispatcher guidance for an accepted route","Treat an airline booking as evidence"],2,"FAA guidance explains the dispatcher qualification and course framework.","dispatcher"),
q("How should an applicant verify flight attendant demonstrated proficiency requirements?",["By passing this module","By using a pilot license","By ordering a certificate online","By checking relevant FAA and carrier training information"],3,"Consult the FAA airmen certification information and the carrier's approved qualification process.","aviation")
],["aviation","mechanic","mechanicexperience","dispatcher"]),
module("remote","Remote pilot certificate pathway","Air","Explore lawful civilian certification requirements without operational flight instruction.",
[
["Understand the category","The FAA differentiates types of civilian drone flight. Use FAA guidance to determine which rules and certification requirements apply to the proposed civilian activity. This page does not grant flight permission."],
["Find certification requirements","The FAA remote pilot page explains eligibility, application, testing and knowledge recency. Review current official requirements and accepted training rather than relying on advertisements or expired advice."],
["Safety and limits","Respect official restrictions, applicable authorizations and other people's safety. Do not undertake flight on the basis of this starter module. Qualified instruction is necessary where appropriate."],
],
["Identify which civilian flight category applies.","Read FAA's current certificate requirements and limitations.","Verify official application/testing and knowledge recency requirements.","Seek appropriate authorized training and guidance before flight."],
[
q("Which source describes remote pilot certification requirements?",["The FAA remote pilot certification page","A seller's advertisement","A state CDL manual","A boating forum"],0,"The FAA is the relevant authority for U.S. remote pilot certification.","remote"),
q("What does this quiz provide?",["FAA flight approval","An official remote pilot certificate","Independent learning practice only","Permission to disregard restrictions"],2,"The quiz is educational and confers no official skills endorsement or flight permission.","remote"),
q("Why review official FAA information before choosing training?",["All training providers are automatically accepted","Requirements, categories and recency may differ","Regulations do not apply to civilian activity","It guarantees employment"],1,"The FAA supplies current requirements for the relevant type of civilian operation and certificate.","remote")
],["remote","aviation"])
]
from intro_cases import CASES
RATIONALES={
"driver":["A recollection about another state cannot establish current destination rules.","Commercial material is not the issuing agency’s rule.","Vehicle price has no bearing on credential transfer."],
"cdl":["A flyer cannot confirm the remaining licensing requirements.","Endorsements have separate applicability requirements.","Private study is not a CDL."],
"boating":["The question concerns state requirements, not another country.","Equipment and vessel-category rules matter.","A research worksheet cannot authorize vessel operation."],
"mariner":["A logo or photograph provides no credential evidence.","The quiz cannot create an official credential.","Recreational boating is not proof of commercial eligibility."],
"pilot":["Design quality is not FAA eligibility evidence.","An employment promise is not a certification requirement.","A partner cannot replace the issuing authority."],
"aviation-careers":["Different roles may have different tests and requirements.","A class cannot guarantee employment.","Issuing authority requirements must still be checked."],
"remote":["Marketing visuals do not establish legal scope.","A photograph provides no certification evidence.","Unrelated prices cannot establish a regulatory requirement."],
"remote-2":["No worksheet grants operational authorization.","McLearn does not issue FAA pilot certificates.","Training and eligibility must be verified separately."]}
for mi,m in enumerate(MODULES):
    objective,case,activity,model,extra=CASES[m["id"]]
    m["introClass"]={"objective":objective,"case":case,"activity":activity,"model":model}
    for qi,row in enumerate(extra):
        item=q(*row);why=[""]+RATIONALES[m["id"]+("-2" if qi else "")];right=(mi+qi)%4
        item["options"][0],item["options"][right]=item["options"][right],item["options"][0]
        why[0],why[right]=why[right],why[0];item["answer"]=right;item["whyNot"]=why
        m["questions"].append(item)
    assert len(m["questions"])>=5
DATA = {"states":STATES,"sources":SOURCES,"modules":MODULES,"reviewed":"2026-12-30"}
template=(HERE/"page.template.html").read_text()
payload=json.dumps(DATA,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
output=ROOT/"learn/licensing-prep.html"
rendered=template.replace("__DATA__",payload)
if "--check" in sys.argv:
    assert output.read_text(encoding="utf-8")==rendered, "licensing-prep.html differs from authored source"
else:
    output.write_text(rendered,encoding="utf-8")
print(f"{output}: {len(STATES)} jurisdictions, {len(MODULES)} modules, {sum(len(m['questions']) for m in MODULES)} questions")
