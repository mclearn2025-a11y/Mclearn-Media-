# Order 014-C: Claude engineering status (2026-12-26)
Internal production only. PUBLIC RELEASE: HOLD. Nothing deployed, merged or overwritten. No paid services.

The "attached Order 014 package" did not reach this chat. The newest upload here is from 2026-12-25. Gemini's `McLearn_Order013_Gemini_Visual_Production.zip` is not here either. Items that depend on them are BLOCKED, not guessed.

| Order item | Status | Evidence / what's needed |
|---|---|---|
| Expandable Screening Room: chapter selection, continuous play, future chapters, coming-soon previews, resume, mobile/tablet/desktop | **PASS** | 3 test cycles in Chrome: cycle 1 23/26 (failures were the test server, not the player, plus a missing favicon); cycle 2 26/26; cycle 3 29/29 after adding doubled-lyrics and phone-header checks. Logs: screening_room/tests/out |
| Videos independent of the player | **PASS** | library.json only; videos referenced by path or URL |
| Chapter 1 latest master | PARTIAL | Corrected 1:20–2:30 test in both formats (McLearn_Chapter1_Final_Candidate.zip). Full-song render waits for listening sign-off on timing |
| Chapter 2 masters | **BLOCKED** | Full 3:19 files are in the Who Am I chat (delivered Dec 1). Attach them here |
| Chapter 3 | **BLOCKED here** | The official WAV is in this chat and checksum-verified. The full Chapter 3 candidate was built in another chat; attach it to integrate |
| Chapter 4 ("Keep the Receipt") | **BLOCKED** | The recording and Gemini's shot assets haven't arrived |
| Integrate Gemini's upgraded visuals | **BLOCKED** | Gemini's ZIP not received |
| Lip synchronization | **NOT POSSIBLE with these tools** | Matching mouth shapes to the vocal needs a face-animation model this workspace doesn't have. It can be done in a tool built for it, or by Gemini if its pipeline supports it |
| Verify vocal timing | **BLOCKED** | No speech recognition here, and nobody has listened yet. All lyric times are labelled provisional; the full-song timestamped lyric sheet is ready for a listening pass |
| Edits synced to the recordings (replace fixed-length graphics) | PARTIAL | Chapter 1 scenes now land on their vocal sections (Option D). Other chapters wait on their files |
| Three QA cycles | **PASS for the player** | Video QA cycles continue as each chapter's files arrive |
