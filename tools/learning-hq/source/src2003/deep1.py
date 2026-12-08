"""Expert depth for Music units 1-3: a Go deeper section, practice exercises
with model answers, and sources for each lesson. Keys must match lesson titles exactly.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"Rhythm, tempo and groove": {
"deeper": """Musicians talk about "the pocket" as if it were mysterious, but groove has learnable parts: subdivision, accent, placement and repetition.

Subdivision is the engine. Great players feel the smaller notes between beats even when they do not play them. Practicing with a metronome set to subdivisions (eighth notes, then sixteenths, then triplets) builds steady time. A powerful exercise is to set the click to sound only on beats 2 and 4, the backbeat in most pop, rock, R&B and hip-hop, so you supply beats 1 and 3 yourself. Later, set it to sound only once per bar.

Placement creates feel. Notes can sit slightly ahead of the beat (pushing, urgent), on it (tight) or behind it (laid-back). Many celebrated grooves in soul, neo-soul and hip-hop place snare or bass slightly behind the beat. Producers such as J Dilla became famous for grooves in which different instruments sit at different distances from the grid, creating a loose, human swing.

Swing and shuffle. In swing, pairs of eighth notes are played long-short rather than even. A full triplet swing gives roughly a 2:1 ratio, but real performances vary: jazz drummers often swing lighter at fast tempos and harder at slow ones. DAWs express this as a swing percentage, typically 50 percent (straight) to about 66 to 67 percent (triplet swing).

Syncopation and cross-rhythm. Syncopation accents unexpected parts of the beat. Many styles rest on repeating rhythmic patterns: the clave in Afro-Cuban music (3-2 and 2-3 son clave), the tresillo (3+3+2) that underlies much Latin, reggaeton and pop music, and polyrhythms such as 3 against 2 from many West African traditions. Learning to clap these while tapping a steady pulse builds independence.

Tempo and genre. Genres cluster around typical tempos: hip-hop often sits around 80 to 100 BPM, house around 120 to 128, drum and bass around 170 to 175, and many ballads below 80. Tempo also shapes perceived energy alongside drum density; a "half-time" feel puts the snare on beat 3, making a fast tempo feel slow.

Why groove moves us. Music psychology research, such as studies by Petr Janata and colleagues on "the groove," links the urge to move with moderate syncopation: too little feels boring, too much feels chaotic. That sweet spot is something producers can design.""",
"practice": [
{"task": """Set a metronome to 80 BPM. Clap quarter notes, then eighth notes, then sixteenths, then eighth-note triplets, eight bars each, without stopping. Then set the click to play only on beats 2 and 4 and repeat. Record yourself and listen back. What did you notice?""",
"answer": """Typical findings: sixteenths rush at first, triplets drift toward straight eighths, and with the click only on 2 and 4, beats 1 and 3 tend to wander. Recording reveals timing errors you cannot hear while playing. Progress looks like flams with the click disappearing (your clap hides the click). Practice a few minutes daily, slower if needed, before increasing tempo."""},
{"task": """Program a simple drum beat (kick on 1 and 3, snare on 2 and 4, eighth-note hi-hats) at 90 BPM. Make three versions: straight, 58 percent swing, and with the snare moved about 15 to 20 milliseconds late. Describe the difference in feel.""",
"answer": """Straight feels mechanical and pushes forward; 58 percent swing adds a subtle bounce typical of hip-hop and R&B; the late snare feels relaxed and heavier, sitting "in the pocket." A strong answer notes that small timing changes, often under 30 milliseconds, change the emotion of a groove without changing any notes."""},
{"task": """Clap the tresillo (3+3+2: hits on 1, the "and" of 2, and 4 in eighth notes) while tapping a steady quarter-note pulse with your foot. Then name two songs or genres where you hear it.""",
"answer": """In a bar of eight eighth notes, the tresillo hits on positions 1, 4 and 7 (counted 1, 2-and... or "1 . . 4 . . 7 ."). It underlies habanera, reggaeton's dembow pattern, much Afro-Cuban music, many Latin pop songs and countless modern pop basslines and synth parts. Any reasonable examples count; the key skill is keeping the foot steady while the hands play off it."""}
],
"sources": [
["Berklee Online: Music theory and rhythm resources", "https://online.berklee.edu/takenote/"],
["musictheory.net: Lessons on rhythm and meter (free)", "https://www.musictheory.net/lessons"],
["Janata, Tomic and Haberman, Sensorimotor coupling in music and the psychology of the groove (J Exp Psychol Gen, 2012)", "https://pubmed.ncbi.nlm.nih.gov/21767048/"],
["Open Music Theory (free open textbook)", "https://viva.pressbooks.pub/openmusictheory/"]
]
},

"Notes, keys and scales": {
"deeper": """Western tonal music organizes pitch with a tuning system, a collection of scales and the idea of a key center. Understanding the physics and the patterns lets you move freely between instruments and styles.

The physics. Pitch corresponds to frequency. An octave doubles the frequency: A4 is 440 Hz by the most common international standard, A5 is 880 Hz and A3 is 220 Hz. Modern Western instruments mostly use twelve-tone equal temperament, which divides the octave into 12 equal half steps (each a frequency ratio of the twelfth root of 2, about 1.0595). Equal temperament makes every key sound equally in tune (and equally slightly out of tune compared with pure ratios), which is why you can play in any key on a piano.

Scales as step patterns. The major scale follows whole and half steps: W W H W W W H. The natural minor follows W H W W H W W. The harmonic minor raises the seventh degree to create a strong leading tone; the melodic minor raises the sixth and seventh when ascending. Pentatonic scales (five notes) avoid half steps, which is why they sound good over many chords and appear in folk, blues, rock and music across many cultures. The blues scale adds a "blue note" (the flat fifth) to the minor pentatonic.

Modes. Starting the major scale pattern on each of its notes produces the seven modes: Ionian (major), Dorian, Phrygian, Lydian, Mixolydian, Aeolian (natural minor) and Locrian. Each has a characteristic note: Dorian's raised sixth (bright minor, used in funk and much film music), Lydian's raised fourth (dreamy, used often in film and TV scores), Mixolydian's lowered seventh (rock and blues).

The circle of fifths. Arranging keys by fifths shows which keys share the most notes. Each step clockwise adds a sharp (in the order F, C, G, D, A, E, B); each step counterclockwise adds a flat (B, E, A, D, G, C, F). Neighboring keys on the circle share six of seven notes, which is why songs often modulate to them smoothly. Each major key has a relative minor (three half steps lower) that shares the same key signature: C major and A minor.

Function, not just names. Musicians refer to scale degrees by number (1 to 7) or by solfège syllables (do, re, mi...), which lets them describe melodies in any key. The tonic (1) feels like home, the dominant (5) creates expectation, and the leading tone (7) pulls strongly to 1. Thinking in degrees is what makes transposition and ear training possible.""",
"practice": [
{"task": """Write out the notes of E major and D minor (natural) using the step patterns, and give each key's signature.""",
"answer": """E major: E F# G# A B C# D# E, with four sharps (F#, C#, G#, D#). D natural minor: D E F G A Bb C D, with one flat (Bb), the same signature as its relative major, F major. A strong answer shows the whole and half steps used to derive each note."""},
{"task": """Calculate the frequency of A3, A5 and the E above A4 in equal temperament (seven half steps up), given A4 = 440 Hz.""",
"answer": """A3 = 220 Hz and A5 = 880 Hz (octaves halve and double). E5 is seven half steps above A4: 440 × 2^(7/12) ≈ 440 × 1.4983 ≈ 659.3 Hz. A pure (just) fifth would be exactly 1.5 × 440 = 660 Hz, so the equal-tempered fifth is very slightly flat, about 2 cents. This is the compromise that makes all keys usable."""},
{"task": """Play or sing a C major scale, then a C Dorian scale (C D Eb F G A Bb C) and C Lydian (C D E F# G A B C). Describe the mood of each and name the characteristic note.""",
"answer": """Major sounds bright and settled. Dorian sounds minor but warmer and less sad than natural minor because of its raised sixth (A natural in C Dorian). Lydian sounds bright, floating or magical because of its raised fourth (F#). The skill is linking each mode's characteristic note to its emotional color so you can choose a mode on purpose."""}
],
"sources": [
["musictheory.net: Scales, key signatures and the circle of fifths", "https://www.musictheory.net/lessons"],
["Open Music Theory (free open textbook)", "https://viva.pressbooks.pub/openmusictheory/"],
["Berklee Online: Take Note music theory articles", "https://online.berklee.edu/takenote/"],
["Physics Classroom: Sound waves and music", "https://www.physicsclassroom.com/class/sound"]
]
},

"Chords and progressions": {
"deeper": """Harmony works because chords have functions: some feel stable, some create tension and some move between the two. Once you hear function, progressions stop being lists of chords and become stories of tension and release.

Diatonic chords. Building triads on each degree of a major scale gives the "family" of chords in a key, written in Roman numerals: I, ii, iii, IV, V, vi and vii° (uppercase major, lowercase minor, ° diminished). In C major: C, Dm, Em, F, G, Am and B°. In a minor key, the V is usually made major by raising the leading tone (E major in A minor), which strengthens the pull back to the tonic.

Three functions:
- Tonic (I, sometimes vi or iii): home, stable.
- Predominant or subdominant (IV, ii): moving away, preparing tension.
- Dominant (V, vii°): tension that wants to resolve to I.
The V7 chord contains a tritone (in G7, the notes B and F) that resolves inward to C and E, which is why V7 to I sounds so final.

Common progressions and why they work:
- I–IV–V–I: the basic tonic, predominant, dominant cycle in blues, rock and folk.
- ii–V–I: the backbone of jazz harmony, moving by descending fifths.
- I–V–vi–IV: used in countless pop songs; it moves between stable and unstable chords without a strong final cadence, creating a loop that never quite settles.
- vi–IV–I–V: the same chords starting on the minor chord, which sounds more melancholy.
- The 12-bar blues uses I, IV and V, usually as dominant seventh chords.

Color and surprise:
- Seventh chords (maj7, m7, 7) add richness; ninths and other extensions add more color.
- Secondary dominants: the V of a chord other than I (for example, A7 leading to Dm in C major, written V/ii) add momentum.
- Borrowed chords (modal interchange): taking chords from the parallel minor, such as iv (F minor in C major) or bVII (Bb), adds emotional depth; the minor iv is a classic "bittersweet" sound.
- Inversions put a chord tone other than the root in the bass, creating smooth basslines.

Voice leading. Moving each note of one chord to the nearest note of the next chord produces smooth, professional-sounding progressions, whether in a choir, a string arrangement or a synth pad. Keep common tones, move the others by step, and avoid big jumps in inner voices.""",
"practice": [
{"task": """Write the diatonic triads of G major with Roman numerals, then write a I–V–vi–IV and a ii–V–I progression in G.""",
"answer": """G major chords: I G, ii Am, iii Bm, IV C, V D, vi Em, vii° F#dim. I–V–vi–IV: G, D, Em, C. ii–V–I: Am (or Am7), D (or D7), G (or Gmaj7). A strong answer lists the chords in order and identifies which are major, minor and diminished."""},
{"task": """Voice-lead the progression C–Am–F–G7–C on piano or in notation so that no voice moves more than a step or two, keeping common tones.""",
"answer": """One smooth voicing (lowest to highest, above a bass of the root): C (C E G), Am (C E A: only G moves up to A), F (C F A: E moves up to F), G7 (B D F G or B F G with D: C moves down to B, A moves to G), C (C E G: B up to C, F down to E). The tritone B–F in G7 resolves inward to C–E. Strong answers keep common tones and move by step."""},
{"task": """Take a four-chord loop in C major (C–Am–F–G). Create a more emotional version by adding one borrowed chord and one secondary dominant. Describe the effect.""",
"answer": """Example: C–E7–Am–F–Fm–C. E7 is V/vi, a secondary dominant that pulls strongly toward Am. Fm is iv borrowed from C minor, adding a bittersweet shift before returning home. The result feels more dramatic and nostalgic than the plain loop. Any correct use of a secondary dominant and borrowed chord with a clear description of the effect is a strong answer."""}
],
"sources": [
["musictheory.net: Chords, Roman numerals and cadences", "https://www.musictheory.net/lessons"],
["Open Music Theory: Harmony and voice leading", "https://viva.pressbooks.pub/openmusictheory/"],
["Hooktheory: Chord progression analysis", "https://www.hooktheory.com/theorytab"],
["Berklee Online: Harmony articles", "https://online.berklee.edu/takenote/"]
]
},

"Ear training and arranging": {
"deeper": """Ear training connects what you hear to what you know, and arranging is where that skill pays off: deciding who plays what, where and when.

Functional ear training. Rather than memorizing intervals in isolation, experts learn to hear each note's relationship to the key center. Movable-do solfège, used in many conservatories and the Kodály method, assigns syllables (do, re, mi, fa, sol, la, ti) to scale degrees in any key. Singing melodies in solfège trains the ear to recognize the "pull" of each degree: ti wants to go to do, fa leans toward mi.

Practical ear training routine (10 to 15 minutes daily):
- Sing scales and arpeggios with solfège or numbers.
- Identify intervals using reference songs, then progress to hearing them in context.
- Identify chord qualities (major, minor, diminished, augmented, seventh chords).
- Hear bass movement and chord functions in progressions (I, IV, V, vi).
- Transcribe: learn melodies, basslines and solos by ear from recordings, then check against sheet music or tutorials. Transcription is the single most effective exercise many professional musicians recommend.

Arranging principles. An arrangement decides the role of each part so that the song is clear and emotional.
- Roles: melody (lead), harmony (pads, chords), bass, rhythm (drums, percussion, rhythmic guitar or keys) and counter-melody or fills.
- Register: give each part its own range so parts do not compete. Bass in the low register, chords in the middle, melody prominent and sparkle on top. Instruments sharing the same range at the same time cause muddiness.
- Contrast and development: verses usually feel sparser than choruses. Producers add or remove elements section by section, building energy toward the chorus and creating space before key moments.
- Call and response: a phrase answered by another instrument or voice, rooted in African American musical traditions such as gospel and blues.
- Arrangement arc: map energy from 1 to 10 across the song; most strong pop arrangements build, drop briefly (for a breakdown or bridge) and peak at the final chorus.

Reference tracks. Professional arrangers and producers study reference songs: count when each instrument enters and exits, which register each occupies and how energy changes. Making an arrangement map of a hit is one of the fastest ways to improve.""",
"practice": [
{"task": """Pick a song you know. Without an instrument, sing the first line of the melody using scale-degree numbers or solfège. Then check it on an instrument.""",
"answer": """For example, "Happy Birthday" in solfège begins sol sol la sol do ti (5 5 6 5 1 7). A strong answer shows the process: find the tonic by humming the note that sounds like home, sing the melody against it, then check on an instrument and correct errors. Repeating with new melodies builds functional hearing."""},
{"task": """Create an arrangement map of a popular song: list each section with timestamps and the instruments playing, and rate the energy from 1 to 10.""",
"answer": """A strong map looks like: "0:00 intro, piano and vocal chop (3); 0:10 verse 1, piano, kick and bass (4); 0:40 pre-chorus, add claps and rising synth (6); 0:55 chorus, full drums, synth pads, backing vocals (8); 1:25 verse 2 adds a counter-melody (5)... 2:50 final chorus with ad-libs and extra percussion (10)." The skill is noticing additions and subtractions that create contrast."""},
{"task": """Arrange a four-chord loop (C–G–Am–F) for five parts, giving each a role and register. Describe how the arrangement changes from verse to chorus.""",
"answer": """Example: Bass: root notes in octave 2, simple quarter notes in the verse, syncopated eighths in the chorus. Pad: sustained chords in octave 4, low-pass filtered in the verse and opened in the chorus. Piano: rhythmic chord stabs in octave 3 to 4, chorus only. Lead melody: octave 4 to 5. Drums: kick and rim in verse, full kit with crash at chorus start. Counter-melody: a high synth line in octave 5 or 6, final chorus only. A strong answer separates registers and builds contrast."""}
],
"sources": [
["Teoria: Free ear training exercises", "https://www.teoria.com/"],
["musictheory.net: Ear training exercises", "https://www.musictheory.net/exercises"],
["Open Music Theory (free open textbook)", "https://viva.pressbooks.pub/openmusictheory/"],
["Organization of American Kodály Educators", "https://www.oake.org/"]
]
},

"Song structure": {
"deeper": """Structure manages attention and memory. A listener should always know where they are in a song and want to stay for what comes next.

Main forms:
- Verse-chorus form dominates modern pop, rock, country and R&B. Verses tell the story with changing lyrics; the chorus repeats the main message and hook.
- AABA form, also called 32-bar song form, was the standard for Tin Pan Alley and many jazz standards: three verses with the title, and a contrasting bridge (B section).
- Strophic form repeats the same music for each verse, common in folk songs and hymns.
- Twelve-bar blues has its own cyclic structure.
- Electronic dance music often uses build-ups and drops rather than traditional verses and choruses.

The functions of each section:
- Verse: detail, story, lower energy and lower melodic range.
- Pre-chorus: building tension and anticipation, often with rising melody or harmony that avoids the tonic.
- Chorus: the emotional and melodic peak, often higher in pitch, with the title and the most memorable hook.
- Post-chorus: a short repeated hook after the chorus (often a chant or instrumental hook), very common in modern pop.
- Bridge: contrast in melody, harmony, lyrics or energy before the final chorus; often a new perspective on the story.

Contrast is the key principle. Each new section should change at least one element: melody range, rhythm, harmony, density, lyrics or production. If the chorus does not feel different from the verse, it will not land.

Attention in the streaming era. Research by music theorist Hubert Léveillé Gauvin, published in 2018, found that the average instrumental intro of U.S. top 10 hits shrank from more than 20 seconds in the mid-1980s to about 5 seconds by the mid-2010s, and that the title tended to appear earlier. Streaming platforms often count a play after about 30 seconds, and skips happen fast, so many writers aim to get to the voice and the hook quickly. That is a commercial consideration, not a rule; many successful songs break it.

Time to the chorus. A common guideline in commercial pop is to reach the first chorus within about 45 to 60 seconds. Writers can open with the chorus, shorten verse 1 or use a pre-chorus to accelerate.

Song length. Average hit lengths have fallen in recent years, with many streaming-era hits under three minutes. Again, the right length is the length the song needs; repeated sections must keep developing.""",
"practice": [
{"task": """Analyze the structure of three songs you like. For each, write the sections with timestamps, the time to the first chorus and one way each section contrasts with the one before.""",
"answer": """A strong analysis lists sections (intro, verse 1, pre-chorus, chorus, post-chorus, verse 2, chorus, bridge, final chorus, outro) with timestamps, identifies time to first chorus (for example 0:42), and names contrasts such as "pre-chorus raises the melody a fourth and drops the kick," "bridge moves to the relative minor and halves the drum pattern." Comparing three songs often reveals a shared template in a genre."""},
{"task": """You have a song with a 25-second intro, two 16-bar verses before the first chorus and a total length of 4:20. Propose a restructure that reaches the hook faster.""",
"answer": """Options: cut the intro to 4 to 8 seconds or open with a hook fragment; shorten verse 1 to 8 bars or move straight from verse 1 to the chorus; add a pre-chorus to build quickly; trim the second verse, repeat fewer choruses at the end or cut an instrumental section. Target: first chorus by about 0:45 to 0:55 and a length around 3:00 to 3:30, unless the genre or story calls for more."""},
{"task": """Write a bridge for a song whose verses and choruses are in G major with a busy drum groove. Describe three ways your bridge creates contrast.""",
"answer": """Example: the bridge moves to E minor (the relative minor) using Em–C–D–Bm; the drums drop to half-time or out entirely, with only a piano and a filtered pad; and the lyric shifts from "I" to "you," revealing the other person's side. It ends on D (the V chord) to set up the final chorus. Any bridge that changes harmony, rhythm and lyrical perspective clearly is a strong answer."""}
],
"sources": [
["Léveillé Gauvin, Drawing listener attention in popular music (Musicae Scientiae, 2018)", "https://journals.sagepub.com/doi/10.1177/1029864917698010"],
["Berklee Online: Songwriting articles", "https://online.berklee.edu/takenote/"],
["Songwriters Hall of Fame: Songwriting resources", "https://www.songhall.org/"],
["Nashville Songwriters Association International", "https://www.nashvillesongwriters.com/"]
]
},

"Hooks and melody": {
"deeper": """Memorable melodies balance predictability and surprise, repetition and variation. Many principles behind them have been studied by music cognition researchers.

Contour and range. The overall shape of a melody (rising, falling, arching) is what listeners remember first. Many memorable melodies move mostly by step, with occasional leaps that are often followed by a step in the opposite direction (sometimes called "gap fill"). Choruses often sit higher than verses, raising energy. Write in a range the singer can deliver powerfully; a strong melody in the wrong key loses its power.

Repetition with variation. Hooks repeat; that is what makes them hooks. But exact repetition becomes boring. Experts repeat a rhythmic or melodic motif and vary one element: the last note, the rhythm, the harmony underneath or the lyric. The common pattern of "statement, repeat, variation, resolution" (AABA or AABC within a phrase) works because it builds an expectation and then plays with it.

Rhythm is often the hook. Listeners frequently remember a melody's rhythm more than its exact pitches. Syncopated, speech-like rhythms and distinctive rests make hooks stick. Try clapping your melody's rhythm alone; if it is not interesting, the melody may not be either.

Tension and resolution. Ending phrases on stable notes (the tonic or the third of a chord) feels conclusive; ending on unstable notes (the second, fourth or seventh) feels unresolved and pushes forward. Writers place unresolved endings at the end of verses and pre-choruses and resolved endings at the end of choruses.

Prosody. Berklee professor Pat Pattison uses this term for the fit between words and music. Stressed syllables should land on strong beats or longer notes; important words should sit on high or long notes; the melodic shape should match the meaning. A melody that rises on "falling" works against the lyric unless the contrast is deliberate.

Types of hooks working together. Many hit songs layer several hooks: a vocal title hook, an instrumental riff, a rhythmic or production hook (a distinctive drum sound or vocal chop) and a lyrical hook. Some writers aim to have something catchy happening in every section.

Write many, keep few. Professional topliners often improvise many melodic ideas over a track, record everything and then pick the best fragments. Melody writing is often more editing than inspiration.""",
"practice": [
{"task": """Write a four-bar melody using only five notes (a pentatonic scale) that follows the pattern statement, repeat, variation, resolution. Describe the contour.""",
"answer": """A strong answer uses a short motif (for example, three notes in a rising step pattern), repeats it, varies it (changes the last note or rhythm) and resolves on the tonic. Example in C major pentatonic: bar 1 E-G-A; bar 2 E-G-A; bar 3 E-G-C (leap up); bar 4 A-G-C (resolves). Contour: arch rising to a peak in bar 3 and settling in bar 4."""},
{"task": """Take the lyric "I keep calling but you never pick up." Mark the naturally stressed syllables, then write a rhythm that puts them on strong beats.""",
"answer": """Natural stresses: "I KEEP CALL-ing but you NEV-er pick UP." Place KEEP on beat 1, CALL on beat 2, NEV on beat 3 and UP on beat 4, with unstressed syllables on offbeats. A strong answer avoids stressing "but" or "you" on downbeats and might put "never" on a longer or higher note to emphasize the emotional point, demonstrating good prosody."""},
{"task": """Clap the rhythm of a famous chorus without singing it. Can someone guess the song? Then do the same with a melody you wrote and evaluate its rhythm.""",
"answer": """Famous hooks are often recognizable from rhythm alone, proving how much rhythm carries identity. If your own melody's rhythm is all even eighth notes and hard to recognize, add syncopation, rests and longer notes on key words. A strong answer revises the rhythm and explains what changed."""}
],
"sources": [
["Berklee Online: Pat Pattison songwriting resources", "https://online.berklee.edu/takenote/"],
["David Huron, Sweet Anticipation: Music and the Psychology of Expectation (MIT Press)", "https://mitpress.mit.edu/"],
["Hooktheory: Melody and chord analysis of popular songs", "https://www.hooktheory.com/theorytab"],
["Open Music Theory: Melody", "https://viva.pressbooks.pub/openmusictheory/"]
]
},

"Writing lyrics": {
"deeper": """Professional lyricists combine specific detail, a clear point of view and craft in sound and structure. Many of the most useful techniques come from Pat Pattison's teaching at Berklee and from Nashville's co-writing culture, where lyric craft is highly developed.

Object writing. Pattison recommends a daily 10-minute exercise: choose an object and write about it using all seven senses (sight, sound, smell, taste, touch, body sense and motion). This builds a store of specific, sensory images. Specific details ("your cracked phone screen," "the radio stuck on the oldies station") create pictures; general words ("love," "pain," "forever") describe feelings without making listeners feel them.

Show, don't tell. Verses usually show through detail and action; choruses tell, summarizing the emotion or message in the title. The verse earns the chorus.

Point of view and tense. Choose first person (intimate), second person (addressing someone, often confrontational or tender) or third person (storytelling). Keep tense and perspective consistent unless the change is meaningful, such as shifting from past to present tense in the bridge to show the story catching up to now.

Title placement. Common practice places the title in the first or last line of the chorus, or both, so listeners know what to search for.

Rhyme types and their effects:
- Perfect rhyme (love/above): strong closure.
- Family rhyme (cup/rub: similar consonant sounds of the same type): softer, more natural.
- Additive and subtractive rhyme (play/places): one word adds consonants.
- Assonance (same vowel: fight/slide) and consonance (same consonants: blood/bad).
Perfect rhymes create resolution; looser rhymes keep lines moving. Rhyme scheme can also support meaning: a missing rhyme where you expect one can create a feeling of loss or instability.

Line length and structure. Matching line lengths creates stability; a shorter or longer line stands out. Balanced, repeating patterns in a chorus make it singable.

Avoid clichés by changing angle, not just words. Instead of "my heart is broken," find the specific moment of heartbreak ("I still set out two coffee cups"). Read your lyric aloud without music; it should make sense and sound natural.

Rewrite ruthlessly. Professional songwriters often revise lines many times. Test each line: does it move the story or emotion forward? Could a listener picture it? Is it true to the singer?""",
"practice": [
{"task": """Do a 10-minute object writing exercise on "a hospital waiting room," using all seven senses. Underline your three most specific images.""",
"answer": """A strong page includes concrete sensory detail across senses, such as "the vending machine's broken coil holding one bag of pretzels hostage" (sight), "a TV murmuring a game show no one watches" (sound), "lemon disinfectant over something sour" (smell), "the plastic chair's ridge in the back of my legs" (touch), "my knee bouncing" (body), "the clock's second hand jerking" (motion). Underlined images should be ones no one else would write."""},
{"task": """Rewrite these cliché lines with specific detail: (a) "I miss you so much." (b) "We were young and free." (c) "My heart is broken." """,
"answer": """(a) "I still leave your side of the bed made." (b) "Sneaking into the drive-in through the hole in the fence, your dad's old Chevy running on fumes." (c) "I deleted every photo, then searched the trash folder at 2 a.m." Each version shows the emotion through an image the listener can see."""},
{"task": """Write a four-line chorus with the title in the first and last lines. Use one perfect rhyme and one family rhyme, and mark the stressed syllables.""",
"answer": """Example: "Leave the light on (title), I'll find my way / Through the rain and the long gray miles / I've been gone, but I'm coming home today / Leave the light on." Way/today is a perfect rhyme; miles could pair with a family rhyme such as "times" in the verse. A strong answer places the title at both ends, keeps lines singable and marks stresses so they can fall on strong beats."""}
],
"sources": [
["Berklee Online: Lyric writing resources (Pat Pattison)", "https://online.berklee.edu/takenote/"],
["Nashville Songwriters Association International", "https://www.nashvillesongwriters.com/"],
["Songwriters Hall of Fame", "https://www.songhall.org/"],
["Poetry Foundation: Glossary of poetic terms (rhyme, meter)", "https://www.poetryfoundation.org/learn/glossary-terms"]
]
},

"Co-writing and split sheets": {
"deeper": """Co-writing is how much of today's popular music is made. Collaboration multiplies skills, but unclear ownership is one of the most common sources of disputes in the music business.

The legal default. Under U.S. copyright law, when two or more authors create a work intending their contributions to be merged into a single whole, the result is a "joint work." Unless they agree otherwise in writing, joint authors generally share equal, undivided ownership interests, no matter how much each contributed. A writer who added one line can, by default, own the same share as the one who wrote everything else. That is why written agreements matter.

The split sheet. Fill it out at the end of every writing session, while everyone remembers who did what. A split sheet typically includes:
- Song title (and working titles), date and session location.
- Each writer's legal name, contact information and role.
- Each writer's ownership percentage of the composition (totaling 100 percent).
- Each writer's performing rights organization (PRO) affiliation (such as ASCAP, BMI, SESAC or GMR) and IPI/CAE number.
- Each writer's publisher and its share, if they have one.
- Samples or interpolations used, if any.
- Signatures from every writer.

Common splitting customs. Many writing rooms, especially in Nashville and in pop sessions, split equally among everyone present regardless of individual contribution, which encourages generosity and avoids arguments. Others split by contribution. There is no single rule; agree before or during the session and write it down.

Composition and master are separate. A producer who creates the beat and helps write may earn a share of the composition (publishing) and also be paid for producing the recording, often through a fee and "points," a percentage royalty on the master. Topliners (who write the melody and lyrics over a track) usually receive composition shares. Be clear about which copyright each agreement covers.

Registration. After the song is finished, each writer (or their publisher) registers it with their PRO using the agreed splits, and the song should be registered with The MLC for U.S. streaming mechanical royalties. Mismatched registrations, where splits add up to more than 100 percent, delay payments for everyone.

Professional etiquette. Arrive with ideas and an open mind, save every voice memo and session file, respect the "no bad ideas" phase of writing, and keep confidentiality about unreleased songs.""",
"practice": [
{"task": """Create a split sheet for a session where three writers wrote a song: one wrote the beat, one the melody and one the lyrics, and they agreed to split equally.""",
"answer": """A strong split sheet lists: title, date, location; Writer A (beat/music, 33.34 percent, BMI, IPI number, publisher if any); Writer B (melody, 33.33 percent, ASCAP...); Writer C (lyrics, 33.33 percent, SESAC...); totals 100 percent; notes on any samples; and signatures from all three. Many people round as 33.34/33.33/33.33. If a producer also produced the master, note that the master deal is separate."""},
{"task": """Explain what could happen if two writers never sign a split sheet and one later claims to have written 90 percent of the song.""",
"answer": """Under U.S. law, if the song is a joint work and there is no written agreement, the default is generally equal ownership, so a 90 percent claim would conflict with that default; disputes can lead to delayed royalties, conflicting PRO registrations and expensive legal fights. Questions of whether a contribution was significant enough for joint authorship can also arise. A signed split sheet prevents most of this."""},
{"task": """You are a producer invited to a session with an artist. List the questions you should ask before or during the session about ownership and payment.""",
"answer": """Will I receive a share of the composition, and what percentage? Who owns the master recording? Is there a production fee, and how many points on the master? Who pays for studio time? If the artist is signed to a label, who issues the producer agreement? How will samples be cleared? Who registers the song with PROs and The MLC? Will I be credited, and how? Answers should be written down in a split sheet and a producer agreement."""}
],
"sources": [
["U.S. Copyright Office: Joint works and copyright ownership (Circular 1)", "https://www.copyright.gov/circs/circ01.pdf"],
["The MLC: Registering works and shares", "https://www.themlc.com/"],
["ASCAP: Registering your music", "https://www.ascap.com/help"],
["BMI: Songwriter resources", "https://www.bmi.com/creators"]
]
},

"Setting up a home studio": {
"deeper": """A home studio is a signal chain plus a room. Spend money where it improves what you hear and what you capture, in this order: monitoring and room treatment, then a quality microphone and interface, then everything else.

Digital audio basics. An audio interface converts analog signals to digital and back. Sample rate determines how many samples per second are recorded; by the Nyquist theorem, it must be more than twice the highest frequency you want to capture. Human hearing reaches about 20 kHz, so 44.1 kHz (CD standard) and 48 kHz (video standard) both capture the full range. Higher rates mostly increase file size and processing demand. Bit depth sets the dynamic range: 24-bit recording offers about 144 dB of theoretical range, far more than needed, giving plenty of headroom without noise. Many modern interfaces and recorders also support 32-bit float, which makes digital clipping during recording much less likely.

Latency and buffer size. The computer processes audio in blocks; larger buffers give the processor more time (fewer clicks and dropouts) but add delay. When recording, use a small buffer (about 64 to 128 samples) or direct monitoring through the interface, so performers hear themselves without delay. When mixing, increase the buffer to run more plugins.

Monitoring. Studio monitors aim for an accurate rather than flattering sound. Place them to form an equilateral triangle with your head, tweeters at ear height, with the desk centered on the room's width so reflections are symmetrical. Many engineers start with the listening position at roughly 38 percent of the room's length from the front wall, a common rule of thumb for avoiding severe bass cancellations. Use decoupling pads or stands, and check mixes on headphones, earbuds, car and phone speakers.

Headphones. Closed-back headphones prevent sound from leaking into microphones when recording. Open-back headphones are usually more natural for mixing. Room correction software can help with headphone and speaker frequency response, but it cannot fix timing problems like echo.

Gain and levels. Set input gain so that the loudest parts peak well below 0 dBFS; with 24-bit audio, average levels around −18 dBFS and peaks around −10 to −6 dBFS are plenty. Turning up the gain does not improve quality in digital recording; it only increases the risk of clipping.

Workflow habits. Use templates for common sessions, consistent file naming, and backups (the 3-2-1 rule: three copies, two media, one offsite). Keep cables labeled and the space comfortable, because creativity suffers in frustrating setups.""",
"practice": [
{"task": """Plan a home studio on a budget of about $600. List each item, its purpose and an approximate price, and explain your priorities.""",
"answer": """Example: two-input audio interface ($120 to $180); large-diaphragm condenser or dynamic microphone ($100 to $150); closed-back headphones ($100); small studio monitors ($200 to $300 a pair), or skip monitors at first and use good headphones; mic stand, pop filter and cable ($40); free or included DAW; homemade acoustic panels ($50 to $100). A strong answer prioritizes room treatment and monitoring, explains choices (a dynamic mic in an untreated room picks up less reflection) and avoids spending on plugins first."""},
{"task": """A singer hears an echo of their own voice in headphones while recording. Explain the cause and two solutions.""",
"answer": """The delay is latency: the signal goes through the computer's processing buffer and plugins before returning to the headphones. Solutions: lower the buffer size (for example, to 64 or 128 samples) while recording, disable heavy plugins on the record track or use direct monitoring on the interface (hearing the input before the computer). Some DAWs have low-latency monitoring modes. Raise the buffer again when mixing."""},
{"task": """Calculate how much storage a 4-minute stereo song with 24 tracks needs at 48 kHz and 24-bit (mono tracks).""",
"answer": """Each mono track: 48,000 samples per second × 3 bytes (24 bits) = 144,000 bytes per second, about 8.64 MB per minute. Four minutes ≈ 34.6 MB per track. Twenty-four tracks ≈ 830 MB, before alternate takes, which can multiply that. At 96 kHz, it doubles. A strong answer shows the calculation and notes backups double or triple storage needs."""}
],
"sources": [
["Sound On Sound: Recording and studio technique articles", "https://www.soundonsound.com/techniques"],
["Audio Engineering Society: Education resources", "https://www.aes.org/education/"],
["Berklee Online: Music production articles", "https://online.berklee.edu/takenote/"],
["CISA: Data backup options", "https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf"]
]
},

"Acoustics and microphone technique": {
"deeper": """A room adds its own sound to everything you record and hear. Understanding how sound behaves lets you treat a room effectively and place microphones for the result you want.

Sound in rooms. Sound travels at about 343 meters per second in air at room temperature. Wavelength equals speed divided by frequency: a 100 Hz wave is about 3.4 meters long, while a 10 kHz wave is about 3.4 centimeters. This is why thin foam absorbs high frequencies but does almost nothing to low frequencies. Porous absorbers work best when they are at least about a quarter of a wavelength thick (or spaced from the wall), so treating bass requires thick panels and corner bass traps.

Room problems:
- Early reflections from nearby walls, desk and ceiling arrive just after the direct sound and blur stereo imaging and tone.
- Flutter echo: rapid repeating echoes between parallel hard surfaces.
- Room modes (standing waves): bass frequencies that build up or cancel in certain spots, depending on room dimensions. They make bass sound different in different places.
- Reverberation time (RT60): how long sound takes to decay by 60 dB. Small home rooms often have uneven decay, too long in the bass.

Treatment priorities:
1. Absorb first reflection points on the side walls and ceiling between monitors and listener. Use the mirror trick: sit at the listening position while a friend moves a mirror along the wall; wherever you see a speaker, place a panel.
2. Bass traps in corners, where bass pressure builds up.
3. A panel behind the listening position or diffusion on the rear wall.
4. For recording vocals, surround the singer's area with absorption (a reflection filter, blankets or a closet full of clothes).

Microphone types. Dynamic microphones are durable, handle loud sources and pick up less room sound at a distance. Condenser microphones are more sensitive and detailed, great in treated rooms. Ribbon microphones offer smooth highs and a figure-8 pattern.

Polar patterns. Cardioid rejects sound from behind; supercardioid and hypercardioid are tighter, with a little rear pickup; omnidirectional hears all directions, capturing room sound; figure-8 picks up front and back while rejecting sides.

Placement techniques:
- Proximity effect: directional microphones boost bass as the source gets closer. Use it for warmth, or step back to reduce boominess.
- The 3:1 rule: when using multiple microphones, place them at least three times as far from each other as from their sources to reduce phase problems.
- Move the mic before reaching for EQ. Small changes in position and angle change tone dramatically.
- Check phase when combining mics on one source (such as top and bottom of a snare or two mics on a guitar amp); flipping polarity can restore lost bass.""",
"practice": [
{"task": """Calculate the wavelengths of 80 Hz, 1 kHz and 8 kHz in air, and explain what they imply for room treatment.""",
"answer": """Wavelength = 343 ÷ frequency. 80 Hz ≈ 4.3 m; 1 kHz ≈ 0.34 m; 8 kHz ≈ 4.3 cm. Thin foam (2 to 5 cm) can absorb 8 kHz well and somewhat at 1 kHz, but it barely affects 80 Hz, where a quarter wavelength is over a meter. Low-frequency control needs thick absorbers, air gaps and corner bass traps, and placement to avoid room mode peaks and nulls."""},
{"task": """Use the mirror trick (or a diagram) to identify first reflection points in a room where you listen to music. Describe where you would place four panels.""",
"answer": """A strong answer describes: one panel on each side wall at the point where the mirror shows the monitor from the listening position (often a bit in front of the listener); one on the ceiling between monitors and listener (a "cloud"); and one on the front wall behind the monitors or a bass trap in a front corner. It also notes treating the rear wall with absorption or diffusion if possible and centering the setup on the room's width."""},
{"task": """You record an acoustic guitar with one mic and it sounds boomy. List four adjustments you would try before using EQ.""",
"answer": """1) Move the mic away from the sound hole toward where the neck meets the body (around the 12th to 14th fret). 2) Increase distance to reduce proximity effect. 3) Change the angle so the mic is not pointed straight into the sound hole. 4) Try a different microphone or pattern (for example, a small-diaphragm condenser or omnidirectional pattern, which has no proximity effect). Also check the room position: moving the player away from corners and walls can reduce bass buildup."""}
],
"sources": [
["Sound On Sound: Studio acoustics and room treatment articles", "https://www.soundonsound.com/techniques"],
["Shure: Microphone techniques for recording (educational guide)", "https://www.shure.com/"],
["Audio Engineering Society: Education resources", "https://www.aes.org/education/"],
["Physics Classroom: Sound waves and wavelength", "https://www.physicsclassroom.com/class/sound"]
]
},

"Recording vocals and instruments": {
"deeper": """Great recordings come from preparation, a comfortable performer and a clean capture. The engineer's job is to make the technology disappear so that the artist can perform.

Preparation:
- Lock the key, tempo and arrangement first. Changing them after recording wastes performances.
- Make a "scratch" or guide track and a click track or drum loop.
- Prepare lyric sheets with bar numbers and a session plan listing the takes you need.
- Warm up the singer's voice with exercises before recording, and keep water at room temperature nearby.
- Check the headphone mix: performers sing and play better when they hear themselves clearly and a little reverb.

Vocal recording technique:
- Distance: about 15 to 30 centimeters (6 to 12 inches) from a condenser microphone is a common starting point; closer for intimacy and warmth, farther for loud singers.
- Use a pop filter to reduce plosive "p" and "b" sounds and a shock mount to reduce floor noise.
- Angle the mic slightly off-axis if sibilance ("s" sounds) is harsh.
- Ask singers to back off for loud notes or use their body to manage dynamics, which saves compression later.
- Keep the gain conservative: peaks well below 0 dBFS.

Instruments:
- Acoustic guitar: one mic near the 12th to 14th fret, or a stereo pair.
- Electric guitar amp: a dynamic microphone close to the speaker grille, positioned between the center of the cone (bright) and the edge (darker). Record a clean DI (direct input) signal too, so that you can "reamp" or change tones later.
- Bass: often recorded both through DI and an amp mic, blended in the mix.
- Drums: from one overhead pair up to many close mics; check phase between mics.

Takes and comping. Record multiple full takes, then "comp" (compile) the best phrases into one performance. Punch-ins re-record small sections. Producers take notes during takes (for example, "take 3, line 2, great") to speed up comping. Don't over-edit: perfect pitch and timing can remove the emotion that makes a performance special.

Producing performances. Experienced producers coach through specific, encouraging feedback: "Lean into the last word of the line," "Imagine you're telling a friend." They recognize fatigue and schedule demanding parts early. Recording the first few takes, even warm-ups, often captures something magic.

Doubling and layering. Double-tracking (recording the same part twice) and harmonies add width and richness. Real doubles sound more natural than copies of the same take, which produce phasing.""",
"practice": [
{"task": """Write a session plan for recording lead vocals, doubles and harmonies for a three-minute song in a three-hour session.""",
"answer": """Example: 0:00 to 0:20 setup, sound check and headphone mix; 0:20 to 0:35 vocal warm-up; 0:35 to 1:35 lead vocal, four to six full takes, then section punches; 1:35 to 1:50 break; 1:50 to 2:20 doubles for choruses; 2:20 to 2:45 harmonies and ad-libs; 2:45 to 3:00 backup files and notes on best takes. A strong answer puts the most demanding work while the voice is fresh and includes breaks and backups."""},
{"task": """A singer's vocal has harsh "s" sounds and loud "p" pops. List three recording fixes and one mixing fix for each problem.""",
"answer": """Sibilance: angle the mic slightly off-axis; move the mic slightly higher or lower; try a darker microphone. Mixing fix: a de-esser. Plosives: use a pop filter; place the mic slightly to the side of the mouth; increase distance. Mixing fix: a high-pass filter and clip-gain or editing to reduce individual pops. Good answers prefer fixing at the source."""},
{"task": """Record or imagine three takes of a vocal line. Explain how you would comp them and what you would avoid.""",
"answer": """Listen to each phrase across takes, mark the best version of each line for emotion first and technical accuracy second, then assemble them on a comp track with short crossfades at edit points, preferably at breaths or consonants. Check that the tone and energy stay consistent between phrases. Avoid choosing purely for pitch correctness, over-editing breaths away or stitching words from different takes where the tone changes noticeably."""}
],
"sources": [
["Sound On Sound: Vocal and instrument recording techniques", "https://www.soundonsound.com/techniques"],
["Shure: Recording insights", "https://www.shure.com/"],
["Berklee Online: Music production articles", "https://online.berklee.edu/takenote/"],
["Audio Engineering Society: Education resources", "https://www.aes.org/education/"]
]
},

"MIDI, beats and sampling": {
"deeper": """MIDI and sampling sit at the center of modern production, and both have technical and legal sides every producer must understand.

MIDI in depth. MIDI 1.0, introduced in 1983, sends performance data: note numbers, velocity (how hard, 0 to 127), note length, pitch bend, modulation and control changes such as sustain. It uses 16 channels per port. MIDI 2.0, adopted in 2020, adds higher resolution (much finer velocity and control data), per-note expression and two-way communication between devices. MPE (MIDI Polyphonic Expression) lets controllers send expression separately for each note, used by expressive keyboards and controllers.

Making programmed parts feel human:
- Velocity variation: real drummers do not hit every note the same way. Vary hi-hat velocities and accent downbeats.
- Timing: use quantization strength under 100 percent, swing or groove templates extracted from real performances.
- Ghost notes: quiet notes between main hits add groove in drums and bass.
- Note lengths and articulation matter in virtual instruments, especially strings and brass. Use keyswitches to change articulations (legato, staccato) and modulation for dynamics.
- Write for the instrument's real range and technique; a violin cannot play below its lowest string.

Sound selection. Choose sounds that fit the mix's frequency ranges and the genre's expectations. A powerful 808 bass and a sharp kick need to share the low end, often by tuning the 808 to the song's key and using sidechain compression.

Sampling law. A recording you sample has two copyrights: the master recording (usually owned by the label) and the underlying composition (owned by publishers). Using a sample requires a license from both. An interpolation (re-recording part of a song yourself) avoids the master license but still requires permission for the composition. U.S. courts have differed on whether very short samples need a license: the Sixth Circuit's 2005 Bridgeport Music v. Dimension Films decision said "get a license or do not sample," while the Ninth Circuit in 2016 (VMG Salsoul v. Ciccone) held that a tiny, unrecognizable sample could be de minimis. Because of this uncertainty, professional practice is to clear samples before release. Uncleared samples can cause takedowns, lost royalties and lawsuits.

Sample clearance in practice. Identify the owners (label and publishers), request permission with details of the use, and negotiate fees or a share of the composition. Clearance can take weeks or months, so start early.

Royalty-free sample packs and loops. Most packs license you to use sounds in your own music, but read the terms: some prohibit using samples in other sample packs, and some loops from certain sources have caused disputes when used in hit songs. Keep records of where each sample came from.""",
"practice": [
{"task": """Program a four-bar drum pattern and humanize it: vary velocities, add ghost notes, and use 85 percent quantize strength with slight swing. Compare it with the robotic version.""",
"answer": """A strong answer describes concrete changes: hi-hats alternating velocities (for example 100, 70, 90, 65), accented downbeats, two ghost snare notes at low velocity (around 30 to 40) before beat 2 or 4, a kick slightly varied in timing, and 55 percent swing on sixteenths. The humanized version should feel more alive and groovy, while the robotic version feels stiff. Recording both and comparing them is the key learning."""},
{"task": """You want to use a two-second guitar riff from a 1970s soul record in your beat. List the steps to clear it and an alternative if clearance fails.""",
"answer": """Steps: 1) Identify the master owner (label) and the composition owners (publishers), using PRO databases and label information. 2) Prepare a request describing your use, the length and the release plan. 3) Request a master use license and composition license (or a share of the new song's publishing). 4) Negotiate fees or splits and get signed agreements before release. Alternatives: replay the riff yourself (interpolation, which still requires composition permission), commission a similar original riff that does not copy the protected elements, or use a licensed sample from a library."""},
{"task": """Tune an 808 bass to your song's key. If the song is in A minor, which note would you tune the 808's root to, and why?""",
"answer": """Tune the 808 to A (often A1, about 55 Hz) so its pitch matches the tonic, then play other notes following the chord roots or bassline. Tuning avoids clashing with the harmony and helps the low end sound full and clear. A strong answer also mentions checking that the kick and 808 do not overlap destructively, using sidechain compression or arrangement so they share the low frequencies."""}
],
"sources": [
["MIDI Association: MIDI 2.0 and MIDI basics", "https://midi.org/"],
["U.S. Copyright Office: Copyright and the music marketplace", "https://www.copyright.gov/policy/musiclicensingstudy/"],
["U.S. Copyright Office: Sound recordings and musical works (Circular 56A)", "https://www.copyright.gov/circs/circ56a.pdf"],
["Sound On Sound: Programming and sampling techniques", "https://www.soundonsound.com/techniques"]
]
},

}
