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

Not done (needs the owner): an outside red-team review, and a lawyer's review of COPPA/FERPA duties for school use.
