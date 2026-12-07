UNIT = {
"title": "Home studio and recording",
"summary": "Studio setup and the DAW, room acoustics and microphones, recording vocals and instruments, and MIDI and beat production.",
"lessons": [
{
"title": "Setting up a home studio",
"objective": "Choose a DAW, audio interface, monitors and headphones that fit your budget and goals.",
"content": """Professional-sounding music can be made at home with a modest setup. Skill matters far more than expensive gear.

The digital audio workstation (DAW) is the software where you record, arrange, edit and mix. Options include free choices such as GarageBand (Mac and iOS), Cakewalk by BandLab (Windows), BandLab (browser and mobile) and Audacity for simple audio editing, as well as paid DAWs like Logic Pro, FL Studio, Ableton Live, Pro Tools, Studio One and Reaper (low cost). Pick one and learn it deeply; they all can produce great results.

Core gear:
- Computer with enough memory and storage for your projects.
- Audio interface: converts microphone and instrument signals to digital and back. Look for the number of inputs you need, phantom power (48V) for condenser mics and low-latency drivers.
- Microphone: a dynamic mic (rugged, rejects room noise, great for loud sources and untreated rooms) or a large-diaphragm condenser mic (detailed and sensitive, common for vocals in treated rooms). USB mics are a simple starting option.
- Headphones: closed-back for recording (no bleed into the mic); open-back are often preferred for mixing comfort and accuracy.
- Studio monitors: speakers designed for flat, accurate sound. Place them in an equilateral triangle with your head, at ear height.
- MIDI controller: a keyboard or pad controller to play virtual instruments.
- Cables, mic stand, pop filter.

Signal flow. Sound source → microphone → cable → interface preamp (gain) → converter → DAW track → effects → mix bus → interface outputs → monitors or headphones. Understanding signal flow helps you fix problems: if there's no sound, check each step in order.

Latency is the delay between playing and hearing yourself through the computer. Lower the buffer size when recording for low latency, and raise it when mixing for more processing power. Many interfaces offer direct monitoring with zero latency.

Sample rate and bit depth. Common settings are 44.1 or 48 kHz and 24-bit. Higher bit depth gives more headroom when recording.

Organization. Name tracks and files clearly, use templates and back up projects using the 3-2-1 rule. Lost sessions are heartbreaking.""",
"example": """A beginner with $400 buys a two-input USB interface, a dynamic vocal microphone, closed-back headphones and a mic stand, and uses a free DAW.

She records in a carpeted bedroom closet full of clothes, which deadens reflections, and her first demos sound clean enough to share with collaborators.""",
"terms": [
{"t": "DAW", "d": "Digital audio workstation; software for recording, editing and mixing music."},
{"t": "Audio interface", "d": "A device that converts analog audio to digital for the computer and back."},
{"t": "Latency", "d": "The delay between producing a sound and hearing it back through the system."}
],
"apply": "List your current gear and DAW, draw your signal flow from source to speakers and choose the one upgrade that would most improve your recordings. Set up a track template in your DAW.",
"quiz": [
{"q": "Which microphone is usually better in an untreated room?", "choices": ["Large-diaphragm condenser", "Dynamic", "Ribbon", "Contact"], "answer": 1, "explanation": "Dynamic mics reject more room sound."},
{"q": "To reduce latency while recording, you should", "choices": ["Increase buffer size", "Lower buffer size", "Add more effects", "Raise sample rate only"], "answer": 1, "explanation": "Smaller buffers reduce delay."},
{"q": "Condenser microphones generally require", "choices": ["Batteries only", "Phantom power", "No power", "A USB cable only"], "answer": 1, "explanation": "Condensers need 48V phantom power."}
]
},
{
"title": "Acoustics and microphone technique",
"objective": "Improve room sound and place microphones for clean, natural recordings.",
"content": """The room shapes your sound as much as your gear. Hard parallel surfaces cause reflections, echoes and uneven bass that make recordings and mixes harder.

Room problems:
- Reflections and flutter echo: sound bouncing between bare walls.
- Standing waves and room modes: certain bass frequencies build up or cancel at different spots.
- Outside noise: traffic, HVAC, neighbors.

Treatment versus soundproofing. Acoustic treatment controls sound inside the room: absorption panels, bass traps and diffusers. Soundproofing stops sound entering or leaving and requires mass and sealed construction; foam does not soundproof.

Practical treatment:
- Place absorption panels at the first reflection points beside and above your listening position, and behind the microphone.
- Bass traps in corners help low end.
- Rugs, curtains, bookcases, couches and closets full of clothes help.
- Record vocals facing into absorptive material, not a bare wall, or use a portable vocal shield plus blankets.
- Don't sit exactly in the middle of the room, where bass problems are often worst.

Polar patterns describe where a mic picks up sound:
- Cardioid: picks up mostly from the front; the most common for vocals and instruments.
- Omnidirectional: picks up from all directions; natural but captures more room.
- Figure-8: picks up front and back, rejects sides.

Mic technique:
- Distance: closer gives more direct sound, more bass due to the proximity effect and less room; farther gives more room and a natural tone. For vocals, about 6 to 12 inches is a good start.
- Use a pop filter to stop plosives, the bursts of air on P and B sounds.
- Angle the mic slightly off-axis to reduce harshness and sibilance (sharp S sounds).
- Experiment: move the mic and listen; small changes make big differences.
- Instruments: for acoustic guitar, start around where the neck meets the body, 6 to 12 inches away, not directly at the sound hole, which is boomy. For guitar amps, place a dynamic mic close to the speaker cone; moving from center to edge changes brightness.

Gain staging while recording. Set the preamp gain so peaks reach around −12 to −6 dBFS, leaving headroom. At 24-bit, there is no need to record hot; clipping can't be undone.""",
"example": """A singer's recordings sound boxy and echoey in a small bedroom. He hangs two heavy blankets behind himself and one behind the mic, moves the mic out of the room's center, adds a pop filter and sings about eight inches away, slightly off-axis.

The new vocals are clear and dry, ready for adding reverb later.""",
"terms": [
{"t": "Acoustic treatment", "d": "Materials that control reflections and resonance inside a room."},
{"t": "Cardioid", "d": "A microphone pattern that picks up mainly from the front."},
{"t": "Proximity effect", "d": "The bass boost that occurs when a directional mic is very close to a source."}
],
"apply": "Record the same vocal or instrument phrase in three spots in your room and at two distances. Compare them, choose the best, and improve that spot with blankets, panels or furniture.",
"quiz": [
{"q": "Foam panels on a wall mainly", "choices": ["Soundproof the room", "Reduce reflections inside the room", "Increase bass", "Block traffic noise completely"], "answer": 1, "explanation": "Treatment controls reflections, not isolation."},
{"q": "A pop filter reduces", "choices": ["Plosives", "Latency", "Clipping", "Hum"], "answer": 0, "explanation": "It stops bursts of air on P and B sounds."},
{"q": "Moving a cardioid mic very close to a singer will", "choices": ["Reduce bass", "Increase bass due to the proximity effect", "Remove the voice", "Change the key"], "answer": 1, "explanation": "Proximity effect boosts low end."}
]
},
{
"title": "Recording vocals and instruments",
"objective": "Run efficient recording sessions and capture strong performances with comping and punch-ins.",
"content": """A great recording captures a great performance. Technical quality matters, but emotion and energy matter more.

Preparing for a session:
- Finalize key, tempo and arrangement before recording.
- Create a rough guide track or demo.
- Set up a headphone mix the performer likes: often more of their own voice or instrument and the elements that help them keep time and pitch.
- Warm up voices and instruments; tune instruments before every take.
- Label tracks and set the click and count-in.

Recording vocals:
- Make the singer comfortable: lighting, water (room temperature), breaks.
- Record several full takes, then focus on sections.
- Coach with specific, positive direction: More breath on the verse, Push the last line of the chorus.
- Record doubles (the same part sung again for thickness), harmonies and ad-libs after the lead.
- Watch for pitch and timing but prioritize emotion; small flaws can be fixed or may add character.

Comping. Short for compiling: choosing the best parts from multiple takes to build one composite performance. Most DAWs support take lanes for easy comping. Crossfade between pieces to avoid clicks.

Punching in. Re-recording just a section of a take by having the DAW record only between set points. Use pre-roll so the performer hears the music before the punch.

Recording instruments:
- Drums: from one overhead mic for simple setups to many mics; phase issues can occur when multiple mics pick up the same source.
- Bass and electric guitar: record DI (direct input) signals into the interface's instrument input, and optionally a mic on the amp. A clean DI lets you reamp or use amp simulators later.
- Acoustic instruments: experiment with placement; one well-placed mic often beats several.

Editing. Clean up noise between phrases, tighten timing gently with your DAW's editing tools, and use pitch correction subtly or as a creative effect. Preserve the original takes.

Session file hygiene. Name takes and playlists clearly, note the best takes, and export stems or a rough mix after each session.""",
"example": """A singer records five passes of a verse. The producer comps the best lines from takes 2, 3 and 5, punches in a single word in the last line and records two doubles and a harmony for the chorus.

The finished vocal feels both polished and natural.""",
"terms": [
{"t": "Comping", "d": "Combining the best sections of multiple takes into one performance."},
{"t": "Punch-in", "d": "Recording over only a selected section of a take."},
{"t": "DI", "d": "Direct input; recording an instrument's signal directly without a microphone."}
],
"apply": "Record the lead vocal or main instrument for your song with at least three takes. Comp the best performance, punch in one fix and record one double or harmony.",
"quiz": [
{"q": "Building one performance from the best parts of several takes is", "choices": ["Mastering", "Comping", "Panning", "Mixing"], "answer": 1, "explanation": "That's comping."},
{"q": "Recording a clean DI guitar signal lets you", "choices": ["Avoid tuning", "Change amp sounds later", "Skip mixing", "Record vocals"], "answer": 1, "explanation": "DI tracks can be reamped."},
{"q": "When coaching a singer, it's best to", "choices": ["Criticize harshly", "Give specific, positive direction", "Say nothing", "Fix everything later"], "answer": 1, "explanation": "Specific encouragement improves takes."}
]
},
{
"title": "MIDI, beats and sampling",
"objective": "Program drums and virtual instruments with MIDI and use samples legally.",
"content": """Much modern music is produced inside the computer with MIDI, virtual instruments and samples.

MIDI (Musical Instrument Digital Interface) is data, not sound: it records which notes are played, when, how hard (velocity) and for how long. A virtual instrument turns MIDI into sound, so you can change the instrument, notes or timing anytime.

The piano roll shows MIDI notes as bars on a grid: pitch vertically, time horizontally. You can draw notes, play them in with a controller, and edit them freely.

Programming drums:
- Start with kick, snare or clap, and hi-hats.
- Vary velocity so hits aren't all identical; ghost notes are quiet hits that add groove.
- Quantize, which snaps notes to the grid, but not always 100 percent; partial quantize or swing keeps a human feel.
- Use fills and variations to mark section changes.
- 808s: tuned bass drums popular in hip-hop and trap; tune them to the song's key.

Virtual instruments and sound design. Synthesizers create sounds from oscillators, filters, envelopes and LFOs. Learn one synth well. An envelope (ADSR: attack, decay, sustain, release) shapes how a sound starts and ends. A filter removes frequencies; a low-pass filter sweep is a classic build-up effect.

Loops and sample packs. Royalty-free loops and one-shot sounds from reputable sample packs are licensed for use in your music, usually without further clearance. Read the license: some restrict using loops as the main element of a track sold as a sample pack or library.

Sampling recordings. Using part of someone else's recording, even a second, generally requires clearing two rights: the sound recording (master), usually owned by a label, and the composition, owned by publishers and writers. Clearing can take time and money. Uncleared samples can lead to takedowns, lost royalties and lawsuits.
Alternatives:
- Replay or interpolation: re-record the part yourself; this avoids the master license but still requires permission from the composition's owners.
- Royalty-free samples.
- Sample public domain compositions in your own recordings, or recordings that are clearly in the public domain or licensed for reuse.

Creative tips. Chop, pitch, reverse and resample your own recordings for unique textures. Save your best sounds as presets so you build a personal sound library.""",
"example": """A producer wants to use a horn line from a 1970s soul record. Clearing the master is too expensive, so she hires a horn player to replay the line and contacts the publisher for an interpolation license, agreeing to a share of publishing.

Her drums use velocity variation and 60 percent swing quantize, giving the beat a human feel.""",
"terms": [
{"t": "MIDI", "d": "Digital data describing musical notes and controls, not audio itself."},
{"t": "Quantize", "d": "Aligning notes to a rhythmic grid."},
{"t": "Interpolation", "d": "Re-recording part of an existing composition rather than sampling the original recording."}
],
"apply": "Program an 8-bar drum pattern with velocity variation and swing, add a bassline and chords with virtual instruments, and list every sample or loop you used with its license.",
"quiz": [
{"q": "MIDI data contains", "choices": ["Recorded sound waves", "Note, timing and velocity information", "MP3 files", "Lyrics only"], "answer": 1, "explanation": "MIDI is performance data."},
{"q": "Sampling a commercial recording typically requires clearing", "choices": ["Nothing if it's short", "Both the master recording and the composition", "Only the lyrics", "Only the album art"], "answer": 1, "explanation": "Two rights are involved."},
{"q": "Re-recording a melody from an existing song instead of sampling it still requires", "choices": ["No permission", "Permission from the composition's owners", "Only a master license", "A trademark"], "answer": 1, "explanation": "Interpolations use the composition."}
]
}
]
}
