# Licensing Prep Academy - starter build (Dec 30, 2026)

Entry: `learn/licensing-prep.html`. Build from repository root:
```sh
python3 tools/learning-hq/licensing/build.py
CHROME_BIN=/path/to/chromium node tools/learning-hq/licensing/test.cjs
```

The builder embeds all authored content from `build.py` into `page.template.html` (no network calls at study time; links to official resources still require connectivity). The page uses the established Learning HQ logo/font path and returns to `./#schools`. It stores no names or license identifiers; research checklists and best quiz scores are browser-local, grouped by state for road/CDL/recreational boating and federal pathway for the other tracks. No score or checklist is a certificate, test score or eligibility determination.

Scope actually built:
- 51 selectable US jurisdictions (50 states + DC); direct Mississippi state driver, CDL and boater routes. All others are linked to official USAGov, FMCSA and U.S. Coast Guard directory starting points; no state-specific eligibility, syllabus or test coverage claimed.
- 7 independent starter modules; 21 lesson readings, 29 research actions and 30 original practice questions with answer explanations and official-source pointers.
- Driver/permit including motorcycle/special category research, commercial CDL including A/B/C and endorsement research, recreational boating and PWC, commercial maritime credentials, pilot certificates, aviation mechanic/dispatcher/airline ground and cabin roles, civilian remote pilot certification pathway.
- Official sources checked December 30, 2026 (agency indexes/guidance and current starting pages, not line-by-line regulatory verification for every credential):
  - USAGov: https://www.usa.gov/state-motor-vehicle-services
  - NHTSA: https://www.nhtsa.gov/vehicle-safety/seat-belts and https://www.nhtsa.gov/risky-driving/distracted-driving
  - FMCSA: https://www.fmcsa.dot.gov/registration/commercial-drivers-license/how-do-i-get-commercial-drivers-license ; https://www.fmcsa.dot.gov/registration/commercial-drivers-license/state-resources-and-programs ; https://tpr.fmcsa.dot.gov/Drivers/Applicability ; https://tpr.fmcsa.dot.gov/
  - USCG: https://uscgboating.org/regulations/state-boating-laws.php ; https://uscgboating.org/recreational-boaters/life-jacket-wear-wearing-your-life-jacket.php ; https://www.uscgboating.org/recreational-boaters/ ; https://www.dco.uscg.mil/nmc/merchant_mariner_credential/
  - FAA: https://www.faa.gov/licenses_certificates/airmen_certification ; https://www.faa.gov/pilots/become ; https://www.faa.gov/faq/what-are-differences-types-pilot-licenses-certificates ; https://www.faa.gov/mechanics/become/test_requirements ; https://www.faa.gov/mechanics/become/experience ; https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_65-34.pdf ; https://www.faa.gov/uas/commercial_operators/become_a_drone_pilot
  - Mississippi DPS and MDWFP: https://www.driverservicebureau.dps.ms.gov/Drivers/ClassR ; https://www.driverservicebureau.dps.ms.gov/Drivers/Classes_A-D ; https://www.mdwfp.com/index.php/enforcement-education/boater-education

QA run with headless Chromium 158: 101 checks passed. This included all 7 module quiz flows and retry, correct and incorrect scoring, explanations, state selection, state checklists isolated, federal checklist shared as appropriate, saved score after reload, keyboard skip link, no horizontal overflow on 1280/720/390/320 px widths, no JS errors, no outbound requests. This is not WCAG certification or physical device testing. Full state-specific lessons, official test-format mapping, content/assessment subject expert review and device/offline app integration remain incomplete. No approved ELDT/boating/FAA/USCG training status or credentials issued. Do not use while operating any vehicle, vessel or aircraft.
