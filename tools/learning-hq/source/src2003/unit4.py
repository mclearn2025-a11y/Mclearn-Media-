UNIT = {
"title": "Mixing and mastering",
"summary": "Levels and panning, EQ and compression, effects and space, and mastering for release.",
"lessons": [
{
"title": "Gain staging, balance and panning",
"objective": "Set healthy levels and build a static mix with balance and stereo placement.",
"content": """Mixing combines all tracks into a stereo song where every part is clear and the song's emotion comes through. Start with the basics: level and panning do most of the work.

Gain staging means keeping healthy signal levels at every stage of the chain. In a DAW:
- Keep individual tracks peaking well below 0 dBFS, around −18 to −10 dBFS on average, so plugins behave as designed and the mix bus has headroom.
- Use clip gain or a trim plugin to set levels before effects.
- Leave the master bus peaking around −6 to −3 dBFS before mastering.
- Never clip the master.

Prepare the session:
- Organize and color-code tracks; group drums, vocals and instruments into buses.
- Remove noise, silence and unused takes.
- Import one or two reference tracks in your genre, level-matched to your mix, to compare against.

The static mix. With faders and pan only, no effects, balance the song:
1. Start with the most important elements, usually the vocal or the kick and bass.
2. Bring in other parts one at a time, setting each so it supports the song.
3. Listen at low volume; balance problems are easier to hear quietly.
A good static mix can sound 80 percent finished.

Panning places sounds in the stereo field from left to right:
- Usually centered: kick, snare, bass, lead vocal, which carry the song's energy and keep mono compatibility.
- Spread: guitars, keys, backing vocals, percussion and stereo effects. Double-tracked guitars panned hard left and right sound wide.
- Think of a stage: where would each player stand?

Mono compatibility. Check your mix in mono, since many phones and venue systems play mono. If parts disappear or thin out, there may be phase problems from stereo effects or multiple mics.

Monitoring. Mix at moderate levels, around a normal conversation volume, to avoid ear fatigue and hearing damage. Take breaks. Check mixes on several systems: monitors, headphones, a phone, earbuds and a car.""",
"example": """A producer's rough mix sounds loud and harsh because every track is pushed near 0 dBFS and the master is clipping. She pulls all faders down, sets each track's clip gain so peaks sit around −10 dBFS, and rebuilds the balance starting with the vocal and kick.

Panning doubled guitars left and right opens space in the center for the vocal, and the master now peaks at −5 dBFS.""",
"terms": [
{"t": "Gain staging", "d": "Managing signal levels at each stage to avoid clipping and keep headroom."},
{"t": "Static mix", "d": "A balance built only with volume and panning before adding effects."},
{"t": "Mono compatibility", "d": "How well a stereo mix holds up when played in mono."}
],
"apply": "Gain-stage every track in your song, build a static mix using only faders and pan, check it in mono and compare it with a level-matched reference track.",
"quiz": [
{"q": "Which elements are usually panned center?", "choices": ["Doubled guitars", "Kick, snare, bass and lead vocal", "Backing vocal harmonies", "Stereo pads"], "answer": 1, "explanation": "Core elements anchor the center."},
{"q": "Why mix at moderate volume?", "choices": ["To save power", "To avoid ear fatigue and judge balance accurately", "It's required by law", "To increase bass"], "answer": 1, "explanation": "Loud levels tire ears and distort judgment."},
{"q": "A static mix uses", "choices": ["Only EQ", "Only volume faders and panning", "Only reverb", "Mastering plugins"], "answer": 1, "explanation": "It is built with level and pan."}
]
},
{
"title": "EQ and compression",
"objective": "Use equalization to give each part its own space and compression to control dynamics.",
"content": """EQ (equalization) adjusts the balance of frequencies in a sound. Human hearing spans roughly 20 Hz to 20 kHz.

Frequency guide (approximate):
- Sub bass, 20 to 60 Hz: felt more than heard; 808s and kick fundamentals.
- Bass, 60 to 250 Hz: warmth and weight.
- Low mids, 250 to 500 Hz: body, but too much sounds muddy or boxy.
- Mids, 500 Hz to 2 kHz: presence and tone of most instruments.
- Upper mids, 2 to 5 kHz: clarity, attack and intelligibility; harsh if overdone.
- Highs, 5 to 20 kHz: brightness, air and sibilance.

EQ tools:
- High-pass filter: removes low frequencies. Use on tracks that don't need low end, such as vocals, guitars and hi-hats, to clean up mud. Don't overdo it.
- Low-pass filter: removes high frequencies.
- Bell or peaking EQ: boosts or cuts a range.
- Shelf EQ: boosts or cuts everything above or below a point.

EQ approach:
- Cut before you boost: removing problem frequencies often sounds more natural.
- Sweep to find problems: boost a narrow band, sweep to find an ugly resonance, then cut it.
- Make space: if the kick and bass clash, decide which owns the lowest frequencies and carve the other slightly.
- EQ in context of the whole mix, not solo.

Compression reduces the dynamic range, the difference between loud and quiet parts, so performances sit steadily in the mix and gain punch or sustain.
Controls:
- Threshold: the level above which compression starts.
- Ratio: how much the signal is reduced above the threshold; 4:1 means a signal 4 dB over the threshold comes out 1 dB over.
- Attack: how quickly compression starts. Slow attack lets transients, the initial hits, through for punch; fast attack tames peaks.
- Release: how quickly it stops.
- Makeup gain: raises the output to compensate for reduced level.
Start gently: 2:1 to 4:1 with 3 to 6 dB of gain reduction for vocals.

Other dynamics tools: limiters (very high ratio, stop peaks), de-essers (reduce harsh S sounds), gates (silence noise below a threshold) and sidechain compression, where one signal, often the kick, ducks another, such as bass or pads, for a pumping effect and clarity.

Watch out: over-compression squashes life and dynamics out of music. Compare with bypass at matched loudness.""",
"example": """A vocal is muddy and jumps in volume. The engineer high-passes it at 100 Hz, cuts 3 dB at 300 Hz, adds a gentle shelf boost above 10 kHz for air and compresses at 3:1 with a medium attack for 4 dB of gain reduction. A de-esser tames harsh S sounds.

The vocal now sits steadily in front of the music.""",
"terms": [
{"t": "High-pass filter", "d": "An EQ that removes frequencies below a set point."},
{"t": "Compression ratio", "d": "How much a compressor reduces a signal that exceeds the threshold."},
{"t": "Sidechain compression", "d": "Compression triggered by a different signal, such as a kick ducking the bass."}
],
"apply": "On your vocal and your bass or 808, apply a high-pass filter where useful, find and cut one problem frequency, and set compression with 3 to 6 dB of gain reduction. Compare before and after at matched volume.",
"quiz": [
{"q": "Muddiness is most often found around", "choices": ["20 Hz", "250 to 500 Hz", "10 kHz", "18 kHz"], "answer": 1, "explanation": "Low mids cause mud."},
{"q": "With a 4:1 ratio, a signal 8 dB over the threshold comes out", "choices": ["8 dB over", "2 dB over", "4 dB over", "0 dB over"], "answer": 1, "explanation": "8 ÷ 4 = 2 dB."},
{"q": "A slow compressor attack time", "choices": ["Removes transients", "Lets transients through for punch", "Adds reverb", "Changes pitch"], "answer": 1, "explanation": "Slow attack preserves initial hits."}
]
},
{
"title": "Effects, space and automation",
"objective": "Use reverb, delay, modulation and automation to create depth and movement.",
"content": """Effects add space, depth, character and movement. Used with intent, they make a mix feel three-dimensional.

Reverb simulates a space. Types include room (small and natural), hall (large and lush), plate (bright and smooth, classic on vocals), spring and chamber. Key settings:
- Decay or reverb time: how long the reverb lasts.
- Pre-delay: a short gap before reverb starts, which keeps the dry sound clear and upfront.
- Wet/dry mix.
- EQ the reverb: high-passing and sometimes low-passing it keeps it from muddying the mix.

Delay repeats the sound. Settings include time (often synced to tempo, such as quarter or eighth notes), feedback (number of repeats) and filtering. A slapback delay (single short repeat) is classic on rockabilly vocals; a ping-pong delay bounces left and right.

Send and return. Rather than putting reverb on every track, create a reverb on an auxiliary (aux) bus and send different amounts from each track. This saves processing power and makes parts sound like they share one space.

Depth. Sounds that are louder, brighter and drier feel closer; quieter, darker and wetter sounds feel farther away. Use this to place parts front to back.

Modulation effects: chorus (thickening), flanger and phaser (sweeping textures), tremolo (volume pulsing) and vibrato (pitch wobble).

Saturation and distortion add harmonics and warmth. Subtle saturation helps elements cut through small speakers.

Automation records changes over time: volume rides, pan moves, effect sends and plugin settings. Uses:
- Riding vocal levels so every word is clear.
- Raising the chorus slightly for impact.
- Adding a delay throw on the last word of a line.
- Filtering a section, then opening it up for a drop.
Automation makes a mix feel alive and intentional.

Restraint. Too many effects blur the mix. Solo and bypass often to check that each effect helps the song.""",
"example": """A producer sets up two aux buses: a short plate reverb with 30 ms pre-delay and an eighth-note delay, both high-passed at 200 Hz. She sends the lead vocal lightly to both, the snare to the plate and pads heavily to the reverb to push them back.

She automates a delay throw on the last word of each chorus and rides the vocal up 1 dB in the final chorus.""",
"terms": [
{"t": "Pre-delay", "d": "The time before reverb begins after the dry sound."},
{"t": "Aux send", "d": "Routing part of a track's signal to a shared effects bus."},
{"t": "Automation", "d": "Recorded changes to mix settings over time."}
],
"apply": "Create one reverb and one delay aux bus, send at least four tracks to them at different amounts to create depth, and write three automation moves that support the song's structure.",
"quiz": [
{"q": "Adding pre-delay to a vocal reverb helps", "choices": ["The vocal stay clear and upfront", "Increase distortion", "Lower the key", "Remove bass"], "answer": 0, "explanation": "It separates the dry sound from the reverb."},
{"q": "Sounds that feel farther away are usually", "choices": ["Louder, brighter, drier", "Quieter, darker, wetter", "Panned center", "Compressed harder"], "answer": 1, "explanation": "Distance reduces level and highs and adds reverb."},
{"q": "Using one reverb on an aux bus for many tracks", "choices": ["Wastes processing", "Saves processing and creates a shared space", "Is impossible", "Removes the need for EQ"], "answer": 1, "explanation": "Sends share one effect."}
]
},
{
"title": "Mastering and preparing for release",
"objective": "Prepare a final master that translates on all systems and meets streaming specifications.",
"content": """Mastering is the final step before release: polishing the stereo mix so it sounds its best, matches other songs on a release and meets delivery specifications.

Before mastering:
- Fix problems in the mix, not the master. Mastering can't fix a buried vocal.
- Leave headroom: export the mix peaking around −6 to −3 dBFS, without a limiter on the master bus unless you used one deliberately.
- Export at the session's sample rate, usually 24-bit WAV.

Common mastering steps:
1. Corrective EQ: gentle broad adjustments to tonal balance, compared with references.
2. Compression: light glue compression, often only 1 to 2 dB of gain reduction.
3. Stereo imaging: subtle width adjustments, keeping low frequencies centered.
4. Saturation: optional warmth.
5. Limiting: raising overall loudness while preventing peaks from exceeding a ceiling.

Loudness and streaming. Streaming services normalize playback loudness so songs play at similar levels. Spotify, YouTube and many others target roughly −14 LUFS integrated; Apple Music uses about −16 LUFS. Masters louder than the target get turned down, so extreme loudness brings no advantage and often hurts dynamics. Many engineers master to around −14 to −9 LUFS depending on genre, with a true peak ceiling around −1 dBTP to avoid distortion after conversion to lossy formats like AAC and MP3.

Measuring. Use a loudness meter that shows integrated LUFS, short-term loudness and true peak. Compare your master with references at matched loudness.

Album or EP mastering includes consistent loudness and tone across songs, track order and gaps.

Deliverables:
- High-resolution master WAV, 24-bit, for distributors that accept it, or 16-bit 44.1 kHz WAV, the CD standard and a common distributor requirement.
- Instrumental and clean versions for sync licensing and radio.
- Stems for remixes and sync.
- Metadata: song title, artists, writers, ISRC codes (covered in the release unit) and lyrics.

DIY versus professional. Many DIY musicians master their own music with stock plugins and references; professional mastering engineers bring trained ears and a treated room. Online automated mastering services are a middle option. Whichever you choose, compare carefully on several systems.""",
"example": """An artist masters her single by adding a gentle EQ dip at 250 Hz, 1.5 dB of bus compression and a limiter with a −1 dBTP ceiling. The meter reads −10 LUFS integrated, similar to her reference tracks after normalization.

She exports a 24-bit WAV master, a 16-bit WAV, an instrumental and a clean version.""",
"terms": [
{"t": "Mastering", "d": "The final process of preparing a mix for release and consistent playback."},
{"t": "LUFS", "d": "Loudness Units relative to Full Scale, a measure of perceived loudness."},
{"t": "True peak", "d": "The maximum level of the signal after conversion, measured in dBTP."}
],
"apply": "Master your song with EQ, light compression and a limiter. Measure integrated LUFS and true peak, compare with two references at matched loudness, and export a master WAV, an instrumental and a clean version if needed.",
"quiz": [
{"q": "If your master is much louder than a streaming platform's target, the platform will typically", "choices": ["Reject it", "Turn it down to the target level", "Make it louder", "Delete the vocals"], "answer": 1, "explanation": "Normalization reduces louder tracks."},
{"q": "A common true peak ceiling for streaming masters is about", "choices": ["+3 dBTP", "−1 dBTP", "−30 dBTP", "0 LUFS"], "answer": 1, "explanation": "About −1 dBTP avoids conversion clipping."},
{"q": "A buried vocal should be fixed", "choices": ["In mastering", "In the mix", "In distribution", "By streaming services"], "answer": 1, "explanation": "Mastering can't rebalance individual tracks."}
]
}
]
}
