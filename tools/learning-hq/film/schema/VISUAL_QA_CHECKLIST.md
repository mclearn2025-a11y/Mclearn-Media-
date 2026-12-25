# Visual QA checklist (version 1.1, 2026-12-25)
Every result is recorded in the video's manifest under `qa.checks` as PASS, FAIL, BLOCKED or NOT_RUN. Only Michael McLaurin sets `qa.status` to APPROVED, and the schema refuses APPROVED while any check is not PASS.

This is Claude's version. Gemini's checklist was named in the orders but the file has not been received. When it arrives, add its items as V20 and up; the validator accepts any `V##` id.

| ID | Check | How | Who |
|---|---|---|---|
| V01 | The file decodes from start to end; H.264 and AAC; 1280x720 or larger | automatic | validator |
| V02 | Length matches the manifest within 0.7 s | automatic | validator |
| V03 | Scenes are in order, with no overlap, and narration ends before its scene does | automatic | validator |
| V04 | Captions match the narration word for word and do not overlap | automatic | validator |
| V05 | Reading speed is 20 characters a second or less for each caption | automatic | validator |
| V06 | Every scene has alternate text | automatic | validator |
| V07 | Sound is present; peak between -12 and 0 dB | automatic | validator |
| V08 | Each question leaves at least 3 seconds to think before the answer | automatic | validator |
| V09 | Every source has a title and says what it was used for | automatic | validator |
| V10 | The picture shows what the words say, at the moment they are said | watch | person or multimodal reviewer |
| V11 | Objects counted on screen equal the number spoken | watch | person or multimodal reviewer |
| V12 | The teacher's hands and face fit the words | watch | person or multimodal reviewer |
| V13 | Words are said right and sound natural | listen | person |
| V14 | Text is readable on a phone, and nothing is cut off | look on a phone | person |
| V15 | Colors are not the only clue; contrast is 4.5 to 1 or better for text | look | person or tool |
| V16 | Nothing flashes more than three times a second | watch | person or tool |
| V17 | Pace fits the age | watch | teacher |
| V18 | Facts match the source | read | subject reviewer |
| V19 | No real person, brand or borrowed character without permission; license recorded | look | reviewer |
