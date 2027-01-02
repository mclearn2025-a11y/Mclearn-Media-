# McLearn Media QA checklist

Pass = **95 or more out of 100 and zero critical failures.** Points need evidence. "Not tested" earns 0, not full credit. If a line truly does not apply, say why and rescale: points earned ÷ points possible × 100.

## Critical failures (any one blocks release, whatever the score)
- [ ] Secret, password or private data exposed
- [ ] Loss of user data, or no way to restore it
- [ ] Main task cannot be completed
- [ ] Main task cannot be completed by keyboard or screen reader
- [ ] False safety, health, legal or financial information
- [ ] Use of material without the right to use it
- [ ] A test result, source or review that was made up
- [ ] An approved feature missing or broken

## Scorecard
| Area | Points | What earns them | Score | Evidence |
|---|---:|---|---:|---|
| Works correctly | 20 | Every button, link and form tested; errors handled | | |
| Accessibility | 15 | Automated scan clean; keyboard, screen reader, zoom to 200%, captions and contrast checked | | |
| Security and privacy | 15 | No secrets; permissions checked on the server; least data collected | | |
| Content accuracy | 10 | Facts sourced; spelling and contact details right | | |
| Devices | 10 | iPhone, iPad, Chromebook, desktop; 320 px width, both orientations, no sideways page scrolling | | |
| Speed and offline | 10 | Loads well on a phone; installs; tested with the connection off; update replaces the old version | | |
| Brand and design | 5 | Tokens used; clear, uncluttered, consistent | | |
| Recovery | 5 | Backup made; undo steps tested | | |
| IP and ownership | 5 | Sources and licences recorded | | |
| Documentation | 5 | Next person can run, test and undo it | | |
| **Total** | **100** | | | |

## Report
- Version or commit tested:
- Real devices used:
- Simulated devices used:
- Tests run, with actual results:
- Not tested:
- Deductions and why:
- Final score:
- Status: complete / partially complete / blocked / requires approval
- Graded by (not the AI that built it, when possible):
