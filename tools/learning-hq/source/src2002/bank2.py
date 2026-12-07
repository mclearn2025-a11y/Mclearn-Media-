# Filmmaking practice bank, part 2.
CAT = "Directing and cinematography"
Q = [
("A high-angle shot usually makes a subject appear", ["Powerful", "Vulnerable or small", "Taller", "Faster"], 1, "Looking down diminishes."),
("Shooting a whole scene in a wide shot first is called a", ["Insert", "Master shot", "Cutaway", "Montage"], 1, "The master covers the whole scene."),
("The 30-degree rule helps avoid", ["Bad sound", "Jarring jump cuts", "Overexposure", "Long scripts"], 1, "Changing angle enough smooths the cut."),
("Leaving space in the direction a character looks is", ["Headroom", "Lead or looking room", "Negative fill", "Depth of field"], 1, "Looking room balances the frame."),
("Telephoto lenses tend to", ["Exaggerate depth", "Compress space and flatter faces", "Distort faces up close", "Show more of the room"], 1, "Long lenses compress."),
("A gimbal is used to", ["Record sound", "Stabilize smooth moving shots", "Light faces", "Store footage"], 1, "Gimbals stabilize cameras."),
("Hard light produces", ["No shadows", "Sharp, defined shadows", "Only colored light", "Soft wraparound light"], 1, "Small sources create hard shadows."),
("In three-point lighting, the fill light", ["Is the brightest", "Lifts the shadows created by the key", "Separates the subject from the background", "Lights the set only"], 1, "Fill softens shadows."),
("Low-key lighting is typical of", ["Bright sitcoms", "Thrillers and noir", "Commercials for cereal", "News broadcasts"], 1, "Strong shadows create tension."),
("Placing the key light where a lamp in the scene would cast light is", ["Motivated lighting", "Back lighting", "Flat lighting", "Mixed lighting"], 0, "Light appears to come from a real source."),
("Result direction such as be angrier is less useful than", ["Silence", "Playable direction based on intentions", "Shouting", "More takes"], 1, "Actors play intentions."),
("Before an emotional close-up, a director should", ["Make the set loud", "Keep the set calm and protect the actor's focus", "Change the script", "Skip rehearsal"], 1, "Focus helps actors."),
]
CAT2 = "Sound and production"
Q2 = [
("For film dialogue, the standard microphone setup is", ["A camera-mounted mic", "A shotgun mic on a boom", "A karaoke mic", "No mic"], 1, "Booming a shotgun gets close, clean dialogue."),
("Dialogue levels should peak around", ["0 dBFS", "−12 to −6 dBFS", "−60 dBFS", "+6 dBFS"], 1, "This leaves headroom without being too quiet."),
("Recording audio on a separate recorder from the camera is", ["Single-system sound", "Dual-system sound", "Foley", "ADR"], 1, "Dual-system uses a separate recorder."),
("A clapperboard helps", ["Light the scene", "Sync picture and sound", "Grade color", "Write dialogue"], 1, "The clap aligns audio and video."),
("Before rolling in a kitchen, you should", ["Turn on the fan", "Turn off the fridge and leave a reminder to turn it back on", "Open windows", "Play music"], 1, "Remove noise sources."),
("Slate 14C-2 refers to", ["Scene 14, shot C, take 2", "Page 14, line 2", "Camera 14", "Day 14"], 0, "Scene, shot, take."),
("After Roll camera, the camera operator answers", ["Speeding", "Rolling", "Cut", "Wrap"], 1, "Rolling confirms camera is recording."),
("Who tracks continuity and logs each take?", ["Gaffer", "Script supervisor", "Producer", "Grip"], 1, "The script supervisor handles continuity."),
("Back to one means", ["Go home", "Reset to the starting positions for another take", "Take a break", "Start editing"], 1, "Reset for another take."),
("A story-day breakdown helps track", ["Festival fees", "Which story day each scene is on so wardrobe matches", "Sound levels", "Lens choices"], 1, "It keeps continuity consistent."),
("The 3-2-1 backup rule means", ["Three cameras", "Three copies, two storage types, one offsite", "Three takes per shot", "Three crew members"], 1, "It protects footage."),
("A checksum verifies that", ["Lighting is correct", "A copied file matches the original", "Dialogue is clear", "Colors match"], 1, "Checksums confirm identical copies."),
]
CAT3 = "Post-production and distribution"
Q3 = [
("The first rough edit with scenes in script order is the", ["Fine cut", "Assembly", "Picture lock", "DCP"], 1, "The assembly comes first."),
("Cutting during a movement so it continues across shots is", ["Jump cut", "Match on action", "Dissolve", "Fade"], 1, "Match on action hides the cut."),
("A dissolve often suggests", ["Danger", "The passage of time", "A phone call", "A flashback only"], 1, "Dissolves imply time passing."),
("When production sound is unusable, filmmakers may use", ["Foley", "ADR", "Room tone only", "LUTs"], 1, "ADR re-records dialogue."),
("Ambience tracks such as traffic or birds help", ["Make spaces feel real and cover edits", "Replace dialogue", "Light scenes", "Sync cameras"], 0, "Backgrounds build the world."),
("Separate dialogue, music and effects tracks are called", ["Proxies", "Stems", "LUTs", "Slates"], 1, "Stems allow versions and remixes."),
("Online platforms commonly normalize loudness to about", ["−6 LUFS", "−14 to −16 LUFS", "−40 LUFS", "0 LUFS"], 1, "Streaming targets are around −14 to −16 LUFS."),
("Using scopes in color correction helps", ["Measure brightness and color objectively", "Record audio", "Write captions", "Schedule festivals"], 0, "Scopes don't depend on your monitor."),
("Log footage looks flat because it", ["Is broken", "Preserves detail in highlights and shadows for grading", "Has no color", "Is low resolution"], 1, "Log profiles keep latitude."),
("An SRT file contains", ["Video", "Timed captions or subtitles", "Music", "A DCP"], 1, "SRT is a caption format."),
("Which festival choice protects your budget?", ["Submitting to every festival at the latest deadline", "A focused list with early deadlines and fee waivers", "Only laurel mills", "None"], 1, "Plan and submit early."),
("Registering your film's copyright is best done", ["Never", "Before wide release", "Only after a lawsuit", "Only for features over 2 hours"], 1, "Register before release for strongest protection."),
]
