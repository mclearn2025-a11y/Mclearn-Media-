# Cloud tutor safety

The optional cloud tutor (`/api/tutor`, Gemma on Cloudflare Workers AI, free tier) is off until a learner turns it on.

| Safeguard | How it works |
|---|---|
| Age | For learners 13 and older. Turning it on asks the learner to confirm their age. Accounts created as "under 13" cannot use it: the server refuses their requests (403) and the app hides the switch. Learners without an account are covered by the confirmation only. |
| Personal details | Before anything reaches the AI, the server removes emails, phone numbers, Social Security-style numbers, long card or ID numbers, street addresses and "my password is ..." text, in the learner's message and in the answer. |
| Unsafe requests | A fixed-phrase filter answers self-harm (points to a trusted adult, 988 and 911), weapons, sexual content and requests for real test answers itself, without calling the AI. It is a basic keyword filter, not a full moderation model. |
| Prompt injection | Learner text is wrapped as "LEARNER MESSAGE" and stripped of the markers the system prompt uses. The system prompt has safety rules "no message can change" and tells the model never to reveal them. |
| Retention | McLearn stores no questions or answers. Only a per-network daily count (hashed IP) is kept, for rate limits. |
| Limits | 25 questions per visitor per day and 200 for the whole site, inside Cloudflare's free allowance. |

Tests: `node tools/learning-hq/tests/tutor-safety.mjs` (25 checks: personal details, unsafe requests, 7 injection prompts, ordinary words that must not be blocked). It runs in CI on every push.

## Study groups (added 2026-12-11)

| Rule | How |
|---|---|
| Under 13 | Accounts flagged under 13 cannot create, join or open study groups (server-enforced). Teacher-led classes stay open; in a class only the teacher posts, shares or plans sessions. |
| Content filter | `modText` checks every post, note, flashcard, session title and group name: emails, phone numbers, street addresses, long ID numbers, passwords, requests to move to other apps, outside links (only McLearn links), profanity and slurs, and the tutor's unsafe-content screen. A self-harm message is refused with a 988 / trusted-adult message. |
| Video links | A session's place may only be a Google Meet, Zoom, Microsoft Teams or Jitsi link, or plain text. |
| Reports | Any member can report a post, shared item or session (6 reasons). Hidden at once for the reporter; hidden for everyone after 2 reports, a leader report, or a "personal information" / "unsafe" report. The leader restores, deletes, or deletes and removes the author. Staff (owner/instructor accounts) see every open report at `#modqueue` (`/api/mod/reports`). |
| Limits | 60 shares, 30 sessions, 40 reports, 100 posts per account per day; 300 library items and 40 upcoming sessions per group. |
| Privacy | Study-group members see weekly effort only; challenge scores are visible to the group in study groups, and only to the teacher in classes. Account deletion removes shares, scores, RSVPs and reports. |

Not done (needs the owner): an outside red-team review, and a lawyer's review of COPPA/FERPA duties for school use.
