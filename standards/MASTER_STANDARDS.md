# McLearn Media Universal Engineering Standards

Operation A+ | Version 1.0 | Draft until Michael McLaurin approves it

This is the authoritative policy. Platform files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Copilot, skills) only point here. Change a rule here first.

**Must** means required. **Should** means required unless the report gives a reason.

## Who decides
1. Michael McLaurin's current instruction
2. A project's own approved standard, where it is stricter
3. This document
4. Platform files and skills

No instruction overrides the law, a signed agreement, or the safety of the people using our products.

## Scope
Covers Learning Headquarters, Communara, McLearn Arena, McLearn Media Central, music and film sites, and future McLearn apps.

**Client projects** use only sections 2, 3, 4, 5, 6, 8 and 11. They keep the client's brand, and ownership follows the client agreement.

## The standards

### 1. Brand
- New McLearn work **must** use burgundy, rose gold and white gold from `BRAND_TOKENS.json`.
- An approved design **must not** be recolored without approval.
- Colors that carry meaning are exempt. Communara's word-type colors help people communicate and **must not** be changed for branding. Green for right and red for wrong also stay.
- Official contact: Mclearn2025@gmail.com, 601-808-9559.

### 2. Quality
- Work **must** score 95 or more out of 100 on `QA_CHECKLIST.md` with no critical failure.
- Every feature shown to a user **must** work. Unfinished parts are labeled or left out.
- The score is our internal grade. It **must not** be advertised as an outside certification.

### 3. Accessibility
- Target: WCAG 2.2 level AA, checked by automated tools **and** by hand.
- **Must** include: captions for speech, a text version of audio, a listening option for main text, full keyboard use, visible focus, screen-reader names, reduced motion, and no meaning carried by color alone.
- People **should** be able to choose to read, listen, or both, and have the choice remembered.
- Do not claim "WCAG compliant" until a full audit supports it. Say "built to target WCAG 2.2 AA."

### 4. Architecture
- Apps **should** work offline where the feature allows it, and **must** tell the user when something needs a connection.
- Prefer one web codebase that installs on phones, tablets and computers as a progressive web app (PWA).
- An installable app **must** have a web manifest, a service worker, real icons, and an offline page or offline main screen.
- The service worker **must** use a new cache version for each release, clear only its own old caches, and never cache sign-in, payment or private replies.
- Work done offline **must** be kept on the device and synced later without overwriting newer saved data.
- Offline behavior **must** be tested with the connection turned off, not assumed.
- Changes **must** be additive and keep existing features, links and saved data working.

### 5. Cost
- Use free-tier and open-source options first. A paid service **must** have approval first, with the monthly cost stated.
- Anything with a free limit **must** have a cap so it cannot create a surprise bill.

### 6. Security and privacy
- Secrets **must not** be in code, chat, logs or documents. Use the host's secret storage.
- If a secret is exposed, treat it as stolen. Stop, tell Michael right away, and do not repeat the secret anywhere. He approves the replacement, or makes it himself; then the old one is turned off. An AI agent **must not** change a credential on its own, even in an emergency.
- Collect the least personal data possible. Children's data needs extra care and legal review before new collection.
- Server code **must** check permission. Hiding a button is not security.

### 7. Intellectual property
Follow `IP_POLICY.md`.

### 8. Deployment
Follow `DEPLOYMENT_POLICY.md`. Tests come first, then approval, then release, then a live check.

### 9. Responsive design and compatibility
- Layouts **must** work from 320 pixels wide to a large desktop, in portrait and landscape, with no sideways scrolling of the page. Wide tables and maps may scroll inside their own box.
- Text **must** stay readable and usable at 200% zoom. Never block pinch-zoom.
- Touch targets **should** be 44 by 44 pixels and **must** be at least 24 by 24 or meet a WCAG 2.2 spacing exception.
- Content **must not** hide behind a phone's notch, home bar or on-screen keyboard.
**Must** be checked on iPhone, iPad, Chromebook and desktop. State which were real devices and which were simulated.

### 10. Business growth and innovation
- Every new McLearn project **should** have a one-page business review, kept in the private business file.
- A new technology is adopted only when it solves a named user problem, has a fallback, and passes sections 3, 5 and 6.
- Business goals **must not** lead to misleading claims, hidden costs or pressure tactics.

### 11. Data protection
- Keep originals unchanged. Work on copies.
- Before a risky change, **must** have a backup and a tested way to restore it.

### 12. Completion and improvement
- Hold back only the incomplete or unverified part. Finished, verified parts can move to approval.
- After each delivery: critique, correct, upgrade, retest.
- An upgrade to one app **should** be offered to the others where it helps and does no harm.

## Exceptions
Record the rule, the reason, the risk, who approved it and when it will be reviewed.

## Changes
| Version | Date | Change | Approved by |
|---|---|---|---|
| 1.0 draft | 2027-01-02 | First universal edition | Pending: Michael McLaurin |
