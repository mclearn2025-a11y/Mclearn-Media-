UNIT = {
"title": "Post-production and distribution",
"summary": "Editing, sound design and music, color and delivery, and sharing your film through festivals and online.",
"lessons": [
{
"title": "Editing the story",
"objective": "Assemble and refine a cut using continuity editing, pacing and purposeful transitions.",
"content": """Editing is often called the final rewrite. The editor shapes performances, pacing and meaning by choosing which takes to use and when to cut.

Editing stages:
1. Organize: import footage, sync sound, label clips by scene and take, and mark good takes using notes.
2. Assembly: put scenes in script order using the best takes, without fine-tuning. It is usually long and rough.
3. Rough cut: shape scenes, choose performances and find the story.
4. Fine cut: tighten timing, rhythm and transitions frame by frame.
5. Picture lock: no more picture changes, so sound, music and color can be finished.
Free professional software such as DaVinci Resolve handles all of these steps.

Continuity editing aims for invisible cuts that keep space and time clear:
- Match on action: cut during a movement, such as a door opening, so the action continues across the cut.
- Eyeline match: cut from a character looking to what they see.
- Shot/reverse shot: alternate between characters in conversation.
- Respect the 180-degree rule.
- Use cutaways and inserts to cover jumps.

Pacing and rhythm. Shot length affects energy: quick cuts feel urgent; long takes build tension or intimacy. Cut when a shot has delivered its information or emotion. Let moments breathe after big emotional beats.

J-cuts and L-cuts. In a J-cut, the audio of the next shot starts before its picture. In an L-cut, the audio of the current shot continues over the next picture. Both smooth transitions and feel natural in conversations.

Montage compresses time or builds meaning by juxtaposing shots. The Kuleshov effect, from early Soviet film experiments, shows that audiences read emotion in a neutral face differently depending on the shot that follows.

Transitions. Most cuts are straight cuts. Dissolves suggest time passing; fades begin or end sequences. Fancy transitions usually distract.

Cutting for length. Be ruthless: cut lines, scenes and even characters that don't serve the story. Show cuts to trusted viewers and watch where attention drops.

Kill your darlings. A beautiful shot that slows the story may need to go.""",
"example": """A rough cut of a 12-minute short runs 19 minutes. Test viewers lose interest in the middle. The editor cuts a slow establishing sequence, removes repeated information in two scenes and uses L-cuts to overlap dialogue.

The fine cut runs 11 minutes, and viewers react strongly to the ending.""",
"terms": [
{"t": "Picture lock", "d": "The point at which no further picture edits are made."},
{"t": "Match on action", "d": "Cutting during a movement so it continues smoothly across shots."},
{"t": "J-cut", "d": "A transition in which the next shot's audio begins before its picture."}
],
"apply": "Edit an assembly of your film, then a rough cut. Use at least one match on action and one J- or L-cut. Show it to two viewers, note where attention drops and tighten.",
"quiz": [
{"q": "In an L-cut", "choices": ["The next shot's audio starts early", "The current shot's audio continues over the next picture", "The image fades to black", "Color changes"], "answer": 1, "explanation": "Audio extends past the picture cut."},
{"q": "Picture lock means", "choices": ["The camera is locked", "No more picture edits are made", "The film is copyrighted", "The film is sold"], "answer": 1, "explanation": "After lock, sound and color can be finished."},
{"q": "The Kuleshov effect shows that", "choices": ["Color affects mood", "Meaning comes from how shots are juxtaposed", "Sound is most important", "Long takes are best"], "answer": 1, "explanation": "Audiences infer meaning from shot order."}
]
},
{
"title": "Sound design, mixing and music",
"objective": "Build a soundtrack with clean dialogue, effects, ambience and properly licensed music.",
"content": """Sound is half of the film experience. Post-production sound turns raw recordings into an immersive, polished soundtrack.

Soundtrack layers:
- Dialogue: cleaned, leveled and smoothed between takes.
- ADR (automated dialogue replacement): re-recording lines in a studio when production sound is unusable. Matching lip sync and room sound takes care.
- Sound effects: hard effects (door slams, car engines) and Foley, sounds performed to picture like footsteps, cloth movement and prop handling.
- Ambience or backgrounds: room tone, birds, traffic, crowd walla. Ambience makes spaces feel real and covers edits.
- Music: score composed for the film, or licensed songs.

Dialogue editing. Remove clicks, breaths and noises; fill gaps with room tone; use noise reduction carefully, as too much makes voices sound watery. Keep dialogue clear above everything else.

Mixing balances all layers:
- Dialogue is usually the priority and should sit consistently.
- Music and effects support but don't bury dialogue; duck music under lines.
- Panning places sounds left or right in stereo.
- Equalization (EQ) shapes tone; compression evens out levels.
- Common loudness targets: streaming and online platforms often normalize to about −14 to −16 LUFS integrated, while broadcast standards are typically −23 or −24 LUFS. Check delivery specs for each festival or platform.
- Mix on good headphones and speakers, and check on phone and laptop speakers where many people watch.

Music.
- Score supports emotion and pacing. Use it sparingly; silence can be powerful.
- Temp music during editing can help, but the final film needs licensed or original music. Don't fall in love with temp tracks you can't license.
- Working with a composer: share the film, discuss mood, spot the film together to decide where music starts and stops, and sign an agreement covering rights, fees and credit.
- Licensed music needs sync and master rights. Royalty-free libraries and Creative Commons music are options, but read each license: some forbid commercial use or require attribution.

Stems. Export separate dialogue, music and effects tracks (a DME or M&E mix). Distributors use music and effects stems to make foreign-language versions.""",
"example": """In a tense hallway scene, the sound designer removes the score entirely, adds a buzzing fluorescent light, distant traffic and the character's breathing, and builds Foley footsteps that grow louder.

When the door finally bursts open, a sharp hit of sound and the return of the score make audiences jump. The mix keeps dialogue clear at all times.""",
"terms": [
{"t": "Foley", "d": "Everyday sounds performed and recorded in sync with the picture."},
{"t": "ADR", "d": "Re-recording dialogue in a studio to replace production sound."},
{"t": "LUFS", "d": "Loudness Units relative to Full Scale, a measure of perceived loudness used for delivery standards."}
],
"apply": "Clean dialogue for one scene, add ambience and at least three Foley or effects sounds, and mix music under the dialogue. Export stems for dialogue, music and effects.",
"quiz": [
{"q": "Footsteps recorded in a studio to match the picture are", "choices": ["ADR", "Foley", "Score", "Room tone"], "answer": 1, "explanation": "Foley recreates everyday sounds."},
{"q": "In most film mixes, the top priority is", "choices": ["Music", "Clear dialogue", "Sound effects", "Ambience"], "answer": 1, "explanation": "Audiences must understand the dialogue."},
{"q": "Before using a Creative Commons song, you should", "choices": ["Assume it's free for any use", "Read the license terms for commercial use and attribution", "Rename the file", "Ask a friend"], "answer": 1, "explanation": "CC licenses vary in what they allow."}
]
},
{
"title": "Color, graphics and delivery",
"objective": "Correct and grade color, add titles and captions, and export files that meet delivery specs.",
"content": """After picture lock, the film gets its final look and is prepared for screens.

Color correction makes shots technically consistent: correct exposure, white balance and contrast so that shots in a scene match. Use scopes (waveform, vectorscope and histogram) rather than trusting your eyes on an uncalibrated screen.

Color grading creates the film's look and mood: warm and golden, cool and desaturated, high contrast. Grading builds on the palette from production design. Keep skin tones natural unless the story calls for otherwise. LUTs (look-up tables) can apply a starting look or convert log footage, but they are a starting point, not a finished grade.

Log footage. Many cameras record in flat log profiles that preserve detail in highlights and shadows. It looks washed out until converted and graded.

Titles and graphics:
- Opening title and credits: list every cast and crew member with their roles, plus thanks, music credits and copyright notice. Spell names correctly and follow any agreements about credit.
- Keep text within the title-safe area so it isn't cut off on some screens.
- Use legible fonts and enough time on screen to read.

Captions and subtitles. Closed captions transcribe dialogue and important sounds for deaf and hard-of-hearing viewers; subtitles translate dialogue. Many festivals and platforms require captions or English subtitles. Create an SRT caption file in your editing software or a captioning tool and check timing and accuracy. Captions also help viewers who watch with the sound off.

Exporting and delivery:
- A master file at the highest quality, often ProRes or DNxHR, kept as an archive.
- Distribution files: H.264 or H.265 MP4 for online platforms and screeners, at the resolution and frame rate of your project.
- DCP (Digital Cinema Package) for theatrical festival screenings, often required by larger festivals; some free tools can create them.
- Check each platform's or festival's specs: resolution, frame rate, audio loudness, file type, captions.
Watch the entire export before sending; errors like missing frames or audio drift happen.

Archive. Store the master, project files, stems and paperwork using the 3-2-1 rule.""",
"example": """Footage shot over two days looks warmer in the morning scenes. The colorist uses the waveform and vectorscope to match exposure and white balance across all shots, then applies a cool, slightly desaturated grade for the film's lonely mood, keeping skin tones natural.

She exports a ProRes master, an H.264 screener, an SRT caption file and a DCP for a festival screening.""",
"terms": [
{"t": "Color grading", "d": "Creatively adjusting color and contrast to create a film's look and mood."},
{"t": "Scopes", "d": "Tools such as the waveform and vectorscope that measure brightness and color objectively."},
{"t": "DCP", "d": "Digital Cinema Package, the standard file format for theatrical projection."}
],
"apply": "Color-correct and grade one scene using scopes. Build full end credits, create an accurate caption file and export a master and a screener that meet one festival's specs.",
"quiz": [
{"q": "Making shots in a scene match technically is", "choices": ["Color grading", "Color correction", "Foley", "Proxy editing"], "answer": 1, "explanation": "Correction creates consistency; grading creates a look."},
{"q": "Closed captions differ from subtitles because captions", "choices": ["Translate only", "Include dialogue and important sounds for deaf and hard-of-hearing viewers", "Are always burned in", "Show only titles"], "answer": 1, "explanation": "Captions describe sounds as well as dialogue."},
{"q": "Which format is the standard for theatrical projection?", "choices": ["GIF", "DCP", "MP3", "SRT"], "answer": 1, "explanation": "Digital cinemas project DCPs."}
]
},
{
"title": "Festivals, distribution and your career",
"objective": "Plan a release through festivals and online platforms, and use the film to build your career.",
"content": """A finished film needs an audience. Plan your release strategy before you finish, ideally before you shoot.

Film festivals screen films for audiences and industry and award prizes.
- Research festivals that fit your film's genre, length, theme and audience. Look at past selections.
- Premiere status matters: some top festivals require world or regional premieres, so plan which festival gets your first screening.
- Use submission platforms such as FilmFreeway to find festivals and track deadlines. Early deadlines usually have lower fees; many festivals offer fee waivers for students or specific communities.
- Budget: festival fees add up fast. Choose a focused list, including a mix of reach festivals, well-matched mid-size festivals and local or niche festivals.
- Be wary of laurel mills: festivals that accept many films mainly for fees and offer little audience or industry value.
- Prepare a press kit: logline, synopsis, director's statement, bios, stills, poster, trailer and credits.

Online release:
- YouTube and Vimeo: free and wide reach. Vimeo Staff Picks and curated channels can bring attention.
- Short film channels and curated platforms: some select and promote shorts.
- Social media: trailers, behind-the-scenes clips and vertical cut-downs build audience.
- Many festivals require that films not be publicly online before screening; check rules and use private, password-protected links for screeners until your festival run ends.

Distribution for features may involve sales agents, distributors and streaming platforms. Read contracts carefully: rights granted, territories, term, fees and how revenue is reported. Seek advice before signing away rights.

Protect your rights. Register your copyright with the U.S. Copyright Office before wide release. Keep all releases, licenses and agreements organized as a chain of title, which proves you own or licensed everything.

Building your career:
- Treat each short as a calling card that shows your voice and skills.
- Network at festivals, panels and screenings; follow up with people you meet.
- Maintain a portfolio website and reel.
- Keep making work; momentum matters more than any single film.
- Collaborate generously; today's crew members are tomorrow's producers and partners.""",
"example": """A director finishes a 9-minute drama. She researches 40 festivals, chooses 15 fitting her film's theme and budget, starting with a regional premiere at a respected local festival, and saves on fees by submitting early.

The film plays at six festivals and wins an audience award. After its run, she releases it on Vimeo with a press kit and uses it to land a commercial directing job.""",
"terms": [
{"t": "Premiere status", "d": "Whether a film's screening at a festival is its first in the world or in a region."},
{"t": "Press kit", "d": "Materials about a film, such as synopsis, bios, stills and credits, for festivals and media."},
{"t": "Chain of title", "d": "The documents proving a filmmaker owns or has licensed all rights in a film."}
],
"apply": "Capstone: finish your short film. Then build a release plan: a list of 10 to 20 festivals with deadlines and fees, a press kit, a chain-of-title folder and an online release plan.",
"quiz": [
{"q": "Why might you avoid posting your film publicly before festivals?", "choices": ["It's illegal", "Many festivals require premieres or no public online availability", "It improves quality", "Festivals prefer old films"], "answer": 1, "explanation": "Premiere rules often exclude films already online."},
{"q": "A chain of title proves", "choices": ["The film's running time", "The filmmaker owns or licensed all rights", "The festival schedule", "The budget"], "answer": 1, "explanation": "It documents rights."},
{"q": "Which is usually true of festival submission fees?", "choices": ["Late deadlines are cheapest", "Early deadlines are usually cheaper", "They are always free", "They are paid after acceptance only"], "answer": 1, "explanation": "Early deadlines have lower fees."}
]
}
]
}
