# Music practice bank, part 1. Answer index is the position of the correct choice (merge.py reshuffles).
CAT = "Music foundations"
Q = [
("A song at 128 BPM has", ["128 bars per minute", "128 beats per minute", "128 notes total", "128 seconds"], 1, "BPM counts beats per minute."),
("A waltz feel is usually in", ["4/4", "3/4", "5/4", "7/8"], 1, "Waltzes have three beats per bar."),
("In 4/4, a half note lasts", ["One beat", "Two beats", "Four beats", "Half a beat"], 1, "Half notes last two beats."),
("Swing feel", ["Makes all eighth notes even", "Delays every second eighth note for a lilting groove", "Removes the beat", "Doubles the tempo"], 1, "Swing lengthens the first and shortens the second eighth."),
("The distance from C to D is", ["A half step", "A whole step", "An octave", "A fifth"], 1, "Two half steps make a whole step."),
("The natural minor scale pattern is", ["W W H W W W H", "W H W W H W W", "H W H W H W H", "W W W H W W H"], 1, "Natural minor: W H W W H W W."),
("Which key shares its notes with A minor?", ["C major", "A major", "E major", "F major"], 0, "C major is A minor's relative major."),
("A minor triad is built from", ["Root, major third, perfect fifth", "Root, minor third, perfect fifth", "Root, fourth, sixth", "Root, second, fifth"], 1, "Minor triads use a minor third."),
("The progression I–V–vi–IV in C major is", ["C G Am F", "C F G C", "Am F C G", "D G A D"], 0, "I=C, V=G, vi=Am, IV=F."),
("The ii–V–I progression is most associated with", ["Punk", "Jazz", "Trap", "Polka"], 1, "It's central to jazz harmony."),
("Learning a bassline by ear from a recording is", ["Mixing", "Transcription", "Mastering", "Quantizing"], 1, "Transcribing works out parts by ear."),
("Which frequency range do hi-hats and cymbals mostly occupy?", ["Sub bass", "Low mids", "Highs", "Below 60 Hz"], 2, "Cymbals live in the high frequencies."),
]
CAT2 = "Songwriting"
Q2 = [
("The most common pop structure is", ["Verse–chorus–verse–chorus–bridge–chorus", "Chorus only", "Intro–outro", "AAAA"], 0, "V–C–V–C–B–C is most common."),
("A pre-chorus mainly", ["Ends the song", "Builds tension toward the chorus", "Replaces the verse", "Contains the credits"], 1, "It lifts into the chorus."),
("The song's title most often appears in", ["The intro", "The chorus or hook", "The bridge only", "The outro only"], 1, "Titles usually sit in the hook."),
("A motif is", ["A short musical idea that repeats and develops", "A recording format", "A contract", "A plugin"], 0, "Motifs are building blocks of melody."),
("Good prosody means", ["Lyrics and melody stresses fit naturally", "Using big words", "Avoiding rhyme", "Singing quietly"], 0, "Prosody aligns words and music."),
("Which is an internal rhyme?", ["Two lines ending in the same sound", "Rhyming words inside the same line", "No rhyme", "A rhyme in the next song"], 1, "Internal rhymes occur within a line."),
("Concrete images in lyrics help", ["Show emotion vividly", "Shorten songs", "Avoid choruses", "Raise the tempo"], 0, "Specific details make feelings real."),
("A split sheet records", ["Studio rental times", "Each writer's ownership share", "The song's tempo", "The mastering chain"], 1, "Split sheets document ownership."),
("A topliner usually writes", ["The beat", "Melody and lyrics over a track", "The contract", "The mix"], 1, "Topliners write vocal melody and lyrics."),
("Writing nonsense syllables to find a melody is useful because", ["It skips lyrics forever", "It lets melody and rhythm come first", "It's required by PROs", "It finishes the mix"], 1, "Melody first, words later."),
("In verse–chorus songs, the second verse should", ["Copy the first verse", "Add new information or perspective", "Be removed", "Be the chorus"], 1, "Verses develop the story."),
("Exclusive beat licenses differ from leases because they", ["Are always free", "Give broader rights, often preventing further licensing", "Never require contracts", "Last one day"], 1, "Exclusives limit the producer's further sales."),
]
CAT3 = "Recording"
Q3 = [
("Which free tool can record and edit audio?", ["Audacity", "A PRO", "An ISRC", "SoundExchange"], 0, "Audacity is free audio software."),
("Closed-back headphones are preferred for recording because they", ["Sound brighter", "Reduce bleed into the microphone", "Are cheaper", "Add reverb"], 1, "They keep sound from leaking into the mic."),
("Phantom power is needed for most", ["Dynamic mics", "Condenser mics", "Guitars", "Monitors"], 1, "Condensers need 48V."),
("Lowering the buffer size", ["Increases latency", "Reduces latency", "Improves mastering", "Adds tracks"], 1, "Smaller buffers lower latency."),
("Acoustic treatment mainly controls", ["Outside noise entering", "Reflections and resonances inside the room", "Electricity", "Copyright"], 1, "Treatment shapes the room's sound."),
("A cardioid microphone picks up", ["Equally from all sides", "Mainly from the front", "Front and back only", "Only from behind"], 1, "Cardioid favors the front."),
("Recording levels should usually peak around", ["0 dBFS", "−12 to −6 dBFS", "+6 dBFS", "−60 dBFS"], 1, "Leave headroom."),
("Re-recording only part of a take is", ["Comping", "Punching in", "Mastering", "Panning"], 1, "Punch-ins replace sections."),
("Velocity in MIDI describes", ["Note length", "How hard a note is played", "Pitch", "Tempo"], 1, "Velocity measures intensity."),
("Ghost notes in drum programming are", ["Notes you delete", "Quiet hits that add groove", "Out-of-tune notes", "Samples you didn't clear"], 1, "Soft hits enhance feel."),
("An 808 bass should usually be", ["Left untuned", "Tuned to the song's key", "Panned hard left", "Muted in choruses"], 1, "Tuned 808s fit the harmony."),
("Royalty-free sample packs generally", ["Require clearing like commercial records", "Grant a license to use sounds in your music under stated terms", "Are illegal", "Pay you royalties"], 1, "Read the license, but usage is pre-cleared."),
]
