"""Expert depth for Music units 4-6: a Go deeper section, practice exercises
with model answers, and sources for each lesson. Keys must match lesson titles exactly.
Edit freely; merge.py checks every key, exercise and link when you rebuild.
Rates and thresholds change: check the linked sources each year."""

DEEP = {

"Gain staging, balance and panning": {
"deeper": """Professional mixers often say that 80 percent of a mix is level and panning. Before any plugin, a good static balance should already sound like a record.

Gain staging in a digital world. Modern DAWs use floating-point processing, so internal channels rarely clip. Gain staging still matters for three reasons: many plugins (especially analog emulations) are designed to respond best around a nominal level, commonly about −18 dBFS average, which their designers calibrate to 0 VU; sensible levels leave headroom on the master bus; and consistent levels make faders easier to use. Use clip gain or a trim plugin at the start of each channel to bring raw tracks to similar levels before mixing.

The static mix. Start with all faders down, bring up the most important element (often the lead vocal or the kick and bass in dance music) and build the mix around it. Some engineers start from the drums up; others start with the vocal. The goal is a balance where every element can be heard in its role and the emotion of the song comes through. Take breaks, because ears adapt quickly and lose perspective.

Listening level. Human hearing is less sensitive to bass and treble at low volumes, as described by equal-loudness contours (originally from Fletcher and Munson, now standardized as ISO 226). Mix at a moderate, consistent level, roughly a comfortable conversation volume, and check briefly at louder and quieter levels. Protect your hearing: the U.S. National Institute for Occupational Safety and Health recommends limiting exposure to 85 dBA averaged over 8 hours, with allowable time halving for every 3 dB increase.

Panning strategy:
- Keep the core in the center: kick, snare, bass and lead vocal usually sit in the middle, which keeps low-end energy balanced.
- Spread supporting parts: doubled guitars, keyboards, backing vocals and percussion left and right for width.
- LCR panning (left, center, right only) creates strong, clear stereo images and is favored by some engineers.
- Pan drums from either the drummer's or the audience's perspective, but be consistent.
- Panning law: DAWs adjust level when signals are panned so that loudness stays similar; know your DAW's setting.

Mono compatibility. Many listeners hear music on mono speakers (phones, smart speakers, some venues). Check your mix in mono: if elements disappear or sound hollow, there are phase problems, often from stereo wideners or mismatched microphones.

Reference tracks. Import professionally mixed songs in a similar style, match their loudness to your mix (so the louder one does not seem "better" just because it is louder), and compare balance, tone and width regularly.""",
"practice": [
{"task": """Build a static mix of a song with faders and panning only, no plugins, in 20 minutes. Write down your starting element, the order you added tracks and your panning choices.""",
"answer": """A strong answer explains the process: for example, starting with the lead vocal at a reasonable level, then kick and bass beneath it, then snare, then harmony instruments and finally extras. Panning: kick, snare, bass and vocal centered; doubled guitars hard left and right; keys at about 30 percent left; percussion at 50 percent right; backing vocals spread. The answer should note that the result should already convey the song's emotion before processing."""},
{"task": """Your mix sounds good on studio monitors but the bass disappears on a phone speaker and the chorus guitars vanish in mono. Diagnose and fix.""",
"answer": """Bass on phones: small speakers cannot reproduce sub-bass, so a bass with energy only below about 80 Hz disappears. Add harmonic content in the 100 to 1,000 Hz range through saturation or a midrange layer so listeners perceive the bass. Guitars vanishing in mono: likely phase cancellation from a stereo widener, a short delay used for width or mics out of phase. Check correlation, reduce the widener, use real double-tracked parts or adjust timing and polarity. Always check in mono and on small speakers."""},
{"task": """Calculate how long, by the NIOSH guideline, you can safely listen at 91 dBA and at 94 dBA.""",
"answer": """The guideline allows 8 hours at 85 dBA and halves the time for every 3 dB increase. 88 dBA: 4 hours; 91 dBA: 2 hours; 94 dBA: 1 hour. This is why engineers mix at moderate levels and take breaks. Persistent ringing ears are a sign of overexposure."""}
],
"sources": [
["NIOSH: Occupational noise exposure and hearing loss prevention", "https://www.cdc.gov/niosh/noise/"],
["Sound On Sound: Mixing technique articles", "https://www.soundonsound.com/techniques"],
["Audio Engineering Society: Education resources", "https://www.aes.org/education/"],
["Berklee Online: Mixing articles", "https://online.berklee.edu/takenote/"]
]
},

"EQ and compression": {
"deeper": """EQ shapes tone across frequencies; compression shapes dynamics over time. Expert mixers use both to solve specific problems or to create a character, and they always compare processed and unprocessed versions at the same loudness, because louder almost always sounds "better" at first.

EQ tools and how to use them:
- High-pass (low-cut) filters remove unnecessary low frequencies from non-bass instruments (vocals, guitars, hats), clearing space for kick and bass. Set them by ear; over-filtering makes a mix thin.
- Bell (peaking) filters boost or cut a band; Q sets the width. Narrow cuts remove resonances; wide boosts add tone.
- Shelving filters raise or lower everything above or below a point, useful for "air" or warmth.
- Cut before you boost. Removing what is masking often works better than boosting what is missing.
- Masking: when two instruments share the same frequencies, one hides the other. Make complementary moves: if the kick's punch sits around 60 Hz, cut a little there in the bass, and vice versa for the bass's body.
- Dynamic EQ cuts a frequency only when it becomes too loud, useful for harshness or boomy notes.

Compressors and their controls:
- Threshold: the level above which compression starts.
- Ratio: how much the signal is reduced above the threshold (4:1 means that for 4 dB above the threshold, 1 dB comes out).
- Attack: how quickly the compressor reacts. Slower attack lets transients (the initial hit) through, keeping punch; fast attack tames peaks.
- Release: how quickly it stops compressing. Set it to breathe with the tempo.
- Knee: soft or hard onset of compression.
- Makeup gain: restores level after compression.
Gain reduction meters show how much compression is happening; around 3 to 6 dB on a vocal is a common starting point.

Compression types. Different designs have different characters: VCA (precise and punchy, often on drums and buses), FET (fast and aggressive, classic on vocals and drums), optical (smooth and musical, classic on vocals and bass) and variable-mu (gentle glue, often on the mix bus).

Advanced techniques:
- Parallel compression: blend a heavily compressed copy with the original, adding density while keeping transients. Common on drums and vocals.
- Serial compression: two compressors each doing a little work, often smoother than one doing a lot.
- Sidechain compression: a compressor on one track triggered by another. Ducking the bass slightly with the kick clears the low end; extreme sidechaining creates the "pumping" effect in dance music.
- Multiband compression controls dynamics in separate frequency ranges.""",
"practice": [
{"task": """Write an EQ plan for a muddy mix where kick, bass, guitars and vocals all compete in the low mids (200 to 500 Hz).""",
"answer": """A strong plan: high-pass guitars around 80 to 120 Hz and vocals around 80 to 100 Hz (by ear); cut a few dB in the 250 to 400 Hz range on guitars and keys with a wide bell; carve a small complementary dip in the bass where the kick's punch sits (and vice versa); reduce boxiness in the kick around 300 to 500 Hz; check the vocal's body around 150 to 250 Hz but avoid heavy boosts. Compare at matched loudness and solo only to find problems, not to judge the result."""},
{"task": """Set up a vocal compressor: the vocal peaks 12 dB above its quiet parts. Choose threshold, ratio, attack and release, and explain your choices.""",
"answer": """Example: ratio 3:1 to 4:1; threshold set so that louder phrases show 3 to 6 dB of gain reduction; medium-fast attack (around 10 to 20 ms) to control peaks while keeping some consonant definition; release around 50 to 150 ms, adjusted so the compressor recovers between phrases; then makeup gain to match bypassed loudness. Often a second, faster compressor or a limiter catches remaining peaks, and clip gain or volume automation handles big jumps first. Strong answers explain the purpose behind each setting."""},
{"task": """Explain parallel compression on drums and why it keeps punch better than heavy compression on the original track.""",
"answer": """Send the drums to an auxiliary bus with heavy compression (high ratio, fast attack, a lot of gain reduction), then blend that bus quietly under the original. The original keeps the natural transients (punch) while the compressed copy raises the quieter detail and sustain, making the drums sound fuller and more energetic. Heavy compression on the original alone would squash the transients, reducing punch."""}
],
"sources": [
["Sound On Sound: EQ and compression technique articles", "https://www.soundonsound.com/techniques"],
["Audio Engineering Society: Education resources", "https://www.aes.org/education/"],
["Berklee Online: Mixing and production articles", "https://online.berklee.edu/takenote/"],
["ISO 226: Normal equal-loudness-level contours (standard listing)", "https://www.iso.org/standard/83117.html"]
]
},

"Effects, space and automation": {
"deeper": """Effects place sounds in an imaginary space and create movement over time. The expert's question is always: what does this effect do for the song?

Building depth. Think of a mix in three dimensions: left to right (panning), front to back (depth) and low to high (frequency). Sounds feel closer when they are louder, brighter, drier and have more transient detail. They feel farther away when they are quieter, darker, more reverberant and softer in attack. Keep the lead vocal close and put supporting parts slightly behind it.

Reverb in detail:
- Types: room (natural, short), plate (smooth, dense, classic on vocals and snare), hall (large, lush), chamber (rich, lively) and spring (twangy, used in guitar amps).
- Pre-delay: the gap before the reverb starts. A pre-delay of about 20 to 60 milliseconds separates the dry signal from the reverb, keeping vocals clear while still adding space.
- Decay time (RT60): how long the reverb lasts. Shorter decays keep fast songs clear; longer ones suit ballads.
- Use reverb on send (auxiliary) buses so that several tracks share the same space, which makes the mix cohesive. EQ the reverb return, often cutting lows and some highs, to avoid mud and harshness.

Delay timing. Delays timed to the song's tempo feel musical. A quarter note lasts 60,000 ÷ BPM milliseconds; an eighth note is half of that. At 120 BPM, a quarter note is 500 ms and an eighth note is 250 ms. Dotted eighth delays (375 ms at 120 BPM) create rhythmic echoes associated with many guitar sounds. Very short delays (under about 30 to 40 ms) are not heard as echoes; because of the precedence (Haas) effect, they fuse with the original and can create width, but they can cause phase problems in mono.

Modulation and character effects. Chorus, flanger and phaser create movement by modulating delays or phase. Saturation and distortion add harmonics, making sounds feel warmer, louder or more aggressive, and help sounds cut through on small speakers.

Automation brings mixes to life. Automate volume to keep vocals at a consistent level in context (often more natural than heavy compression), raise elements into choruses, mute parts between phrases, add delay throws on the last word of a line, open filters during build-ups, and gradually increase reverb or width in the final chorus. Many professional mixes contain extensive volume automation on the lead vocal.

Less is often more. Too many effects push sounds back and blur the mix. Try muting each effect and asking whether the mix is better with it. Effects should support emotion and clarity.""",
"practice": [
{"task": """Calculate quarter-note, eighth-note and dotted-eighth delay times for a song at 96 BPM and at 140 BPM.""",
"answer": """At 96 BPM: quarter = 60,000 ÷ 96 = 625 ms; eighth = 312.5 ms; dotted eighth = 1.5 × 312.5 = 468.75 ms. At 140 BPM: quarter ≈ 428.6 ms; eighth ≈ 214.3 ms; dotted eighth ≈ 321.4 ms. Most DAWs sync delays automatically, but knowing the math helps with manual settings and pre-delay choices."""},
{"task": """Design a reverb and delay setup for a pop vocal that should sound close and clear in the verse but bigger in the chorus.""",
"answer": """Create two send buses: a short plate (about 1.2 to 1.6 seconds decay, 30 to 50 ms pre-delay, high-passed around 200 to 300 Hz) and a tempo-synced eighth or quarter-note delay filtered to be darker. In the verse, keep sends low and the vocal dry and present. In the chorus, automate higher sends, maybe add a longer hall at a low level and use delay throws on the end of lines. Use ducking (sidechain compression on the effects) so effects swell between phrases without clouding the words."""},
{"task": """List six automation moves that would add excitement to the final chorus of a song.""",
"answer": """1) Raise the overall level of drums and backing vocals by 1 to 2 dB. 2) Open a low-pass filter on pads during the pre-chorus build. 3) Add a delay throw on the last word before the chorus. 4) Increase stereo width of backing elements. 5) Bring in an extra percussion or synth layer. 6) Automate a reverse cymbal or riser into the downbeat and briefly mute everything before the drop for impact. Strong answers explain how each move contrasts with earlier sections."""}
],
"sources": [
["Sound On Sound: Reverb, delay and automation techniques", "https://www.soundonsound.com/techniques"],
["Audio Engineering Society: Education resources", "https://www.aes.org/education/"],
["Berklee Online: Production articles", "https://online.berklee.edu/takenote/"],
["Physics Classroom: Sound reflection and echoes", "https://www.physicsclassroom.com/class/sound"]
]
},

"Mastering and preparing for release": {
"deeper": """Mastering is quality control and translation: making a mix sound its best on every playback system and preparing it to the technical requirements of each format.

Loudness measured properly. Modern loudness measurement uses LUFS (loudness units relative to full scale), defined in the ITU-R BS.1770 standard, which weights frequencies roughly the way people hear. Integrated LUFS measures the whole song; short-term and momentary values show sections. True peak (dBTP) estimates peaks between digital samples, which can clip after conversion to formats such as AAC or MP3.

Platform normalization. Streaming services adjust playback volume toward a reference level. Spotify and YouTube use a reference of about −14 LUFS; Apple Music uses about −16 LUFS. A master louder than the reference is turned down, so extreme loudness gains nothing on these platforms and may sound flatter than a more dynamic master. Spotify's guidance suggests keeping true peaks below −1 dBTP, or about −2 dBTP for masters louder than −14 LUFS. Many genres are still mastered louder (−9 to −6 LUFS for some EDM, hip-hop and rock) because of genre expectations, club playback or the sound of limiting; the choice should be deliberate.

The mastering chain often includes subtle corrective EQ, compression or multiband compression for cohesion, saturation for color, stereo adjustments, and a limiter to control peaks and set loudness. Experienced mastering engineers make small changes, often fractions of a decibel. Problems in the mix (a harsh vocal, a boomy bass) are better fixed in the mix.

Album mastering. For an EP or album, mastering sets consistent tone and relative loudness across songs, sequences them and sets gaps or crossfades. Ballads should feel quieter than up-tempo tracks, as they would in a live show.

Dither. When reducing bit depth, for example from a 32-bit float session to a 16-bit CD master, apply dither once, as the final step, to reduce quantization distortion. Do not dither more than once.

Deliverables:
- High-resolution WAV master (24-bit, at the session sample rate, often 44.1 or 48 kHz).
- 16-bit, 44.1 kHz WAV for CD and some distributors, or a DDP image for CD replication.
- Instrumental, clean (edited for explicit lyrics), a cappella and TV mix (music without lead vocal) versions for sync and performance.
- Embedded or supplied metadata: ISRC for each recording, track titles, artist names and credits.
Some platforms offer quality badges for masters delivered at high resolution and to their specifications, such as Apple Digital Masters; check current requirements.

Listen on multiple systems. Before approving a master, listen on studio monitors, headphones, earbuds, a car and a phone. Compare with references at matched loudness, listen for clicks or distortion and check the start and end of the file.""",
"practice": [
{"task": """Your master measures −7 LUFS integrated with a true peak of +0.4 dBTP. Explain what will happen on Spotify and Apple Music, and what you would change.""",
"answer": """Spotify will turn it down by about 7 dB toward −14 LUFS and Apple Music by about 9 dB toward −16 LUFS, so its loudness advantage disappears, while heavy limiting may make it sound flatter than dynamic masters. The positive true peak risks clipping after lossy encoding. Fixes: lower the limiter ceiling to around −1 dBTP (or −2 dBTP at this loudness) and consider backing off the limiting to regain dynamics, unless the genre requires the dense sound. Compare at matched loudness with references."""},
{"task": """List the files and metadata you would deliver to a distributor and a sync library for one song.""",
"answer": """Distributor: 24-bit WAV master (or 16-bit/44.1 kHz if required), clean version if needed, cover art at the required size, ISRC, track title, artist names, songwriters, producers, explicit content flag, genre, release date, label name and copyright lines (the ℗ and © lines). Sync library: master, instrumental, clean, a cappella and TV mix, stems if requested, ISRC and ISWC, writer and publisher splits with PRO affiliations, tempo, key and mood tags. A strong answer separates composition and master metadata."""},
{"task": """Explain to a beginner why you apply dither only once, at the end.""",
"answer": """Dither adds a tiny amount of noise to mask the distortion created when reducing bit depth (for example, from 24 or 32-bit to 16-bit). Each time you dither, you add noise. Applying it once as the final step, after all processing and at the final bit depth, gives the cleanest result. If the export stays at 24-bit or 32-bit float, dither is often unnecessary or optional."""}
],
"sources": [
["Spotify for Artists: Loudness normalization", "https://support.spotify.com/us/artists/article/loudness-normalization/"],
["ITU-R BS.1770: Algorithms to measure audio programme loudness and true-peak audio level", "https://www.itu.int/rec/R-REC-BS.1770"],
["Apple: Apple Digital Masters", "https://www.apple.com/apple-music/apple-digital-masters/"],
["Sound On Sound: Mastering technique articles", "https://www.soundonsound.com/techniques"]
]
},

"The two copyrights in a song": {
"deeper": """Almost every music business question comes back to one distinction: the composition (the song) versus the sound recording (the master). Each has its own owners, registrations, rights and income streams.

The composition (musical work) consists of the melody, harmony and lyrics. Its authors are songwriters and composers, and owners are often publishers through publishing agreements. The U.S. Copyright Office registers it as a work of the performing arts (Form PA in the paper system). It earns performance royalties (through PROs), mechanical royalties (for reproductions such as streams, downloads and CDs), print royalties and sync fees.

The sound recording (master) is the specific fixed recording of performances. Owners are usually the label or the artist if independent. It is registered as a sound recording (Form SR). It earns money from sales, streams, digital radio performances (through SoundExchange in the U.S.), neighboring rights abroad and master-use fees in sync deals.

If the same person or entity owns both, the Copyright Office allows one registration covering both on a sound recording application.

Exclusive rights. Under U.S. law (17 U.S.C. § 106), copyright owners control reproduction, distribution, derivative works, public performance and public display. For sound recordings, the public performance right is limited to digital audio transmissions; in the U.S., AM and FM radio stations pay songwriters and publishers but not the owners of the recording or the performers, unlike most other countries.

Why register? Copyright exists automatically once a work is fixed, but registration offers major benefits: registration is generally required before suing over a U.S. work; and if you register before an infringement starts or within three months of publication, you can seek statutory damages (up to $150,000 per work for willful infringement) and attorney's fees. Registration also creates a public record.

Duration. For works created since 1978 by individual authors, copyright lasts for the author's life plus 70 years. Works made for hire and anonymous works last 95 years from publication or 120 years from creation, whichever ends first. Sound recordings made before 1972 are now covered by federal protections under the Music Modernization Act of 2018, with specific end dates.

Termination rights. Section 203 of the Copyright Act allows authors (not works made for hire) to terminate transfers and licenses after 35 years, within a defined window and with advance notice. Songwriters and recording artists have used this right to reclaim rights to older works. Whether recordings made under label contracts are works made for hire is a contested issue.""",
"practice": [
{"task": """For a song you wrote and recorded yourself, then licensed to a TV show, list who owns each copyright and the licenses the show needs.""",
"answer": """You own both the composition (as writer, and as your own publisher unless you signed a publishing deal) and the master (as the recording's owner unless a label owns it). The TV show needs a synchronization license for the composition and a master use license for the recording, which can be combined in one agreement when one person owns both. Public performances of the show will also generate performance royalties for the composition, collected by your PRO."""},
{"task": """Explain to a new artist why a song played on U.S. FM radio pays the songwriter but not the recording artist, and how that differs for digital radio.""",
"answer": """In the U.S., sound recordings have only a limited public performance right covering digital audio transmissions. Terrestrial AM/FM stations pay performance royalties for compositions through PROs, so songwriters and publishers earn, but no royalty is owed to the owners of the master or the performers. Non-interactive digital radio services (such as satellite and internet radio) do pay for the sound recording under a statutory license administered by SoundExchange. Most other countries pay performers and labels for radio play through neighboring rights."""},
{"task": """When should you register your song and master with the Copyright Office to protect your ability to claim statutory damages?""",
"answer": """Register before any infringement begins, or within three months of the work's first publication (release). If registration occurs after infringement starts and beyond that three-month window, you can generally recover only actual damages and profits, not statutory damages or attorney's fees. Many independent artists register each release on or shortly after release, sometimes using a group registration option for unpublished works or for albums where available."""}
],
"sources": [
["U.S. Copyright Office Circular 56A: Musical works and sound recordings", "https://www.copyright.gov/circs/circ56a.pdf"],
["U.S. Copyright Office: Music Modernization Act", "https://www.copyright.gov/music-modernization/"],
["U.S. Code, 17 U.S.C. § 106: Exclusive rights", "https://www.law.cornell.edu/uscode/text/17/106"],
["U.S. Code, 17 U.S.C. § 203: Termination of transfers", "https://www.law.cornell.edu/uscode/text/17/203"]
]
},

"Performance and mechanical royalties": {
"deeper": """Compositions earn through a network of collection organizations. Understanding how money flows, and registering correctly with each organization, is what turns streams and airplay into income.

Performance royalties. When a song is performed publicly, on radio, TV, streaming services, in venues, restaurants and stores, the user pays a license fee to a performing rights organization. In the U.S. there are four: ASCAP and BMI (which operate under Department of Justice consent decrees), and SESAC and GMR (which are invitation-based and privately owned). A writer joins only one PRO at a time. PROs typically split royalties into a writer's share and a publisher's share, generally paid separately; a self-published writer should also register a publishing entity or use an administrator to collect the publisher's share. Writers can report live performances (setlists) to their PRO to earn for concerts.

Mechanical royalties are paid for reproducing a composition in recordings: physical copies, downloads and interactive (on-demand) streams. In the U.S., the rates are set by the Copyright Royalty Board.
- Physical and permanent downloads: for 2026, the statutory rate is 13.1 cents per song, or 2.52 cents per minute for songs over five minutes, whichever is greater. The rate is adjusted annually for inflation under the current Phonorecords IV period (2023 to 2027).
- On-demand streaming: under Phonorecords IV, the main ("headline") rate is a percentage of service revenue that rises from 15.1 percent in 2023 to 15.35 percent in 2027 (15.3 percent in 2026), with complex minimums. This "all-in" amount covers both performance and mechanical royalties; the mechanical part is what remains after performance royalties are subtracted.
- Rates for 2028 to 2032 (Phonorecords V) were being decided in 2026, so check the CRB for current rates.

The MLC. The Music Modernization Act of 2018 created a blanket license for digital mechanical rights in the U.S., administered by The Mechanical Licensing Collective (The MLC), which began operating in 2021. Streaming services pay The MLC, which pays publishers and self-administered songwriters. Songwriters who are not with a publisher or administrator should register directly with The MLC; otherwise mechanical royalties can remain unclaimed.

Cover songs. Anyone can record and release a cover of a song that has already been released, using the compulsory mechanical license under Section 115, as long as they pay the statutory rate and follow the notice requirements. Many artists use licensing services to do this. A cover license does not allow changing the song's fundamental character, and it does not cover sync uses in videos.

International collection. Outside the U.S., collective management organizations collect both performance and mechanical royalties. Publishers and administrators register songs worldwide through sub-publishing or direct membership. Correct metadata (writer names, IPI numbers, ISWC codes and ISRCs for recordings) is critical to getting paid.""",
"practice": [
{"task": """A self-released song sells 2,000 downloads in the U.S. in 2026. It is 3:45 long. Calculate the mechanical royalties owed, and identify who pays them.""",
"answer": """The 2026 statutory rate is 13.1 cents per song for songs of five minutes or less, so 2,000 × $0.131 = $262. For downloads, the store or the distributor usually handles payment (often through licensing agencies), or the label (here, the artist) pays the songwriter. If the songwriter and artist are the same person, they are effectively paying themselves, but they still need to collect correctly through their publisher or administrator, especially if co-writers are involved."""},
{"task": """Make a registration checklist for an independent songwriter who self-publishes, so that they collect all composition royalties for a new song.""",
"answer": """1) Join a PRO as a writer (ASCAP, BMI or apply to SESAC/GMR) and register the song with correct splits. 2) Set up a publishing entity with a PRO or use a publishing administrator to collect the publisher's share. 3) Register the song with The MLC for U.S. streaming mechanicals (or through an administrator). 4) Get or confirm the ISWC (assigned through PRO registration). 5) Report live performances through the PRO's setlist program. 6) Consider an administrator for international collection. 7) Register copyright with the U.S. Copyright Office. Correct metadata, matching splits and IPI numbers prevent unpaid royalties."""},
{"task": """Explain why "all-in" streaming royalty rates make it hard to state a fixed per-stream mechanical rate.""",
"answer": """Under the current system, streaming services pay a percentage of revenue (with minimums), not a fixed amount per stream. The total for compositions is "all-in," covering both performance and mechanical royalties; performance royalties paid to PROs are subtracted to find the mechanical amount. The final per-stream amount depends on the service's revenue, number of subscribers, total streams and the song's share of those streams, so it varies by service, country and month."""}
],
"sources": [
["Copyright Royalty Board: Rates and determinations", "https://www.crb.gov/"],
["Federal Register: 2026 cost-of-living adjustment to mechanical royalty rates (Dec 1, 2025)", "https://www.govinfo.gov/content/pkg/FR-2025-12-01/html/2025-21695.htm"],
["The MLC: How it works", "https://www.themlc.com/"],
["U.S. Copyright Office: Music Modernization Act", "https://www.copyright.gov/music-modernization/"],
["BMI: How we pay royalties", "https://www.bmi.com/creators"]
]
},

"Master royalties, neighboring rights and sync": {
"deeper": """The master side of the music business earns from sales, streams, digital radio, international performance and licensing. Independent artists who own their masters keep a larger share of this income.

Streaming income for masters. Most on-demand streaming services pay a share of their revenue, commonly said to be around half to master owners collectively (via labels and distributors), distributed according to each recording's share of streams in a market and month (the "pro-rata" model). There is no fixed per-stream rate; average amounts vary by service, country, subscription type and month. Since 2024, Spotify requires a track to reach at least 1,000 streams in the previous 12 months before it generates recorded-music royalties, and it penalizes labels and distributors for detected artificial streaming. Other services have introduced their own "artist-centric" adjustments. Check each service's current policy.

Distributor deals. Independent artists use digital distributors, which take an annual fee, a per-release fee or a percentage (often 10 to 20 percent) of master income. Read the terms: some take a commission and offer services such as advances or marketing.

SoundExchange. In the U.S., non-interactive digital radio services (satellite radio, internet radio, cable music channels) pay for sound recordings under statutory licenses administered by SoundExchange. By law, royalties are split: 50 percent to the copyright owner of the recording (often the label), 45 percent to the featured artist and 5 percent to non-featured musicians and vocalists (through a fund administered with the musicians' and actors' unions). Featured artists must register directly with SoundExchange to receive their share, even if a label owns the master.

Neighboring rights abroad. In most countries, broadcasters and venues pay for public performances of sound recordings, split between labels and performers, collected by organizations such as PPL in the United Kingdom. U.S. artists may collect international neighboring rights through SoundExchange or a specialized neighboring rights agency, depending on country agreements.

Sync licensing. A synchronization license allows music to be used with visual media: films, TV, ads, video games and trailers. Two licenses are required, sync (composition) and master use (recording). Fees vary widely, from free or a few hundred dollars for small projects to large amounts for major advertising campaigns. Factors include the media, territory, term, prominence of the use (background versus featured) and the song's fame. "Most favored nations" (MFN) clauses commonly require the master fee to match the composition fee. Sync placements also earn performance royalties when the media is broadcast or streamed, reported through cue sheets.

Getting sync placements. Music supervisors look for songs that fit a scene's mood and are easy to clear. Having one-stop clearance (where one party controls both copyrights), instrumental versions, clean metadata and quick responses makes your music more attractive. Sync libraries and agencies pitch catalogs, often taking a share of fees; read exclusivity and retitling terms carefully.""",
"practice": [
{"task": """A featured artist's song earned $10,000 from U.S. non-interactive digital radio in a year. Using the statutory split, how is it divided, and what must the artist do to receive their share?""",
"answer": """Copyright owner (label or self-owned master): $5,000 (50 percent). Featured artist: $4,500 (45 percent). Non-featured musicians and vocalists: $500 (5 percent), distributed through the union-administered fund. The artist must register directly with SoundExchange to receive the featured artist share; it is not paid through the label or distributor. If the artist owns the master, they register as both owner and artist."""},
{"task": """A TV show wants to use 30 seconds of your song as background music in one scene, worldwide, in perpetuity, for all media. You own the composition and the master. List the questions you would ask and terms you would check.""",
"answer": """Questions: Is the use background or featured? Is it vocal or instrumental? What is the fee for sync and master (and is there an MFN clause)? Which media, territory and term (here all, worldwide, perpetual)? Will the show be used in promotional materials or trailers, which may require additional fees? Will they submit a cue sheet so you earn performance royalties? Credit? Do you keep all other rights? Check payment timing and that you are not granting exclusivity. One-stop clearance makes you attractive; respond promptly."""},
{"task": """Explain to an independent artist why "pay-for-play" playlist services and bots can hurt more than help.""",
"answer": """Artificial streams violate the terms of service of streaming platforms; detected fraud can result in removed tracks, withheld royalties and penalties charged to distributors, who may then remove the artist. Fake listeners also distort data, damaging algorithmic recommendations because bots do not save or share songs. Genuine fans, editorial pitching and honest marketing build sustainable listening."""}
],
"sources": [
["SoundExchange: How royalties work and registration", "https://www.soundexchange.com/"],
["Spotify Loud & Clear: How royalties work", "https://loudandclear.byspotify.com/"],
["U.S. Code, 17 U.S.C. § 114: Exclusive rights in sound recordings", "https://www.law.cornell.edu/uscode/text/17/114"],
["PPL (UK): Neighbouring rights for performers and recording rightsholders", "https://www.ppluk.com/"]
]
},

"Music contracts and protecting yourself": {
"deeper": """Contracts allocate rights, money and control, often for years. Before signing, understand what is being granted, for how long and what you get back.

Recording agreements. Traditional label deals give the label ownership of masters, often for the full copyright term, in exchange for advances, recording budgets, marketing and distribution. The artist receives a royalty on sales and streams, historically about 15 to 25 percent for new artists, though structures vary. Key terms:
- Recoupment: the label recovers advances and many costs from the artist's royalties before paying more. A song can be profitable for the label while the artist's account remains unrecouped.
- Cross-collateralization: costs from one album can be recouped from royalties on another (and sometimes from other income in broader deals).
- Term and options: the number of albums or years the label can demand; options are usually at the label's choice.
- Controlled composition clause: may reduce the mechanical rate paid for songs written by the artist, often to 75 percent of the statutory rate, with caps per album.
- 360 deals: the label shares in other income such as touring, merchandise and publishing.
- License or distribution deals: the artist keeps masters and licenses them for a period, usually with a larger share of income.

Publishing agreements:
- Traditional publishing: the publisher owns a share of the copyright and keeps a share of income, often 50 percent of total income.
- Co-publishing: the writer co-owns the copyright; the writer often keeps about 75 percent of total income (the full writer's share plus half of the publisher's share).
- Administration deals: the writer keeps ownership; the administrator collects for a fee, often around 10 to 20 percent, for a limited term.

Management and other professionals. Personal managers commonly take 15 to 20 percent of gross income from areas they handle. Look for clear definitions of what is commissionable, a reasonable term, a key-person clause and a "sunset clause" limiting post-term commissions. In some states such as California and New York, agents who book work must be licensed, and managers cannot legally act as unlicensed agents.

Producer agreements. Producers often receive a fee (sometimes an advance) and points, a royalty on the master, typically around 3 to 4 percent of the retail-equivalent price for established producers, paid from record one after recoupment of recording costs. Contracts also cover credits and whether the producer shares in publishing.

Protecting yourself:
- Read everything, ask for explanations and take time; urgent pressure to sign is a warning sign.
- Hire an experienced music attorney for significant deals. Volunteer Lawyers for the Arts organizations can help artists with limited income.
- Negotiate reversion clauses that return rights if the other party fails to release or exploit the work.
- Ask for audit rights and clear accounting statements.
- Keep copies of all contracts, splits, registrations and correspondence.""",
"practice": [
{"task": """An artist receives a $50,000 advance and an 18 percent royalty. Recording and marketing costs charged to the artist total $30,000 more. If the album earns the label $200,000 in revenue, and the artist's royalty applies to that amount, how much does the artist receive?""",
"answer": """Artist royalties: 18 percent of $200,000 = $36,000. Recoupable amounts: $50,000 advance + $30,000 costs = $80,000. Royalties are credited against that balance, leaving the account unrecouped by $44,000, so the artist receives no further payment, although they kept the $50,000 advance. The label has meanwhile earned much of the $200,000. (Real calculations vary: royalties may be based on different prices or deductions.) This shows why advances are loans against future royalties, and why owning masters or negotiating better terms matters."""},
{"task": """Compare a traditional publishing deal, a co-publishing deal and an admin deal for a songwriter whose songs earned $100,000 in total income. Estimate what the writer keeps in each.""",
"answer": """Traditional (publisher takes about 50 percent of total income and owns the copyright): writer keeps about $50,000. Co-publishing (writer keeps writer's share plus half of publisher's share, about 75 percent): about $75,000, and the writer co-owns copyrights. Admin deal with a 15 percent fee: about $85,000, and the writer keeps full ownership. The trade-off is what the publisher provides: advances, song placement, co-writing opportunities and pitching."""},
{"task": """List eight clauses to check in a management contract and what you want each to say.""",
"answer": """1) Commission rate (15 to 20 percent) and what income is commissionable (gross or net, excluding recording costs and tour support). 2) Term with performance milestones. 3) Sunset clause: reduced commission on deals made during the term, for a limited time after it ends. 4) Key-person clause if a specific manager leaves. 5) Expenses: approval needed above a limit. 6) Accounting and audit rights. 7) No booking as an unlicensed agent where state law requires licensing. 8) Termination rights for breach. A strong answer favors clarity and fairness to both sides."""}
],
"sources": [
["Volunteer Lawyers for the Arts (New York)", "https://vlany.org/"],
["Future of Music Coalition: Artist revenue and contract resources", "https://www.futureofmusic.org/"],
["U.S. Copyright Office: Copyright and the music marketplace report", "https://www.copyright.gov/policy/musiclicensingstudy/"],
["California Labor Commissioner: Talent agency licensing", "https://www.dir.ca.gov/dlse/"]
]
},

"Distribution, codes and metadata": {
"deeper": """Distribution gets music onto platforms, but metadata determines whether listeners find it and whether everyone gets paid. A large share of unpaid royalties in the industry comes from missing or inconsistent data.

How distribution works. A distributor delivers audio, cover art and metadata to digital services using industry standards (such as DDEX messages), collects master royalties from platforms and pays the artist or label. Distributors vary in fees, payout schedules, royalty splitting tools, support for publishing administration and extras such as pre-saves, video distribution and content ID.

Identifiers and what they track:
- ISRC (International Standard Recording Code): a 12-character code identifying each specific recording. A remix, live version or remaster gets its own ISRC; the same recording on a single and an album keeps the same one. ISRCs are managed by national agencies (in the U.S., RIAA is the ISRC agency); many distributors assign them for free.
- UPC or EAN: a barcode identifying the release (product) as a whole, such as a single or an album.
- ISWC (International Standard Musical Work Code): identifies the composition, assigned through PRO or publisher registration.
- IPI/CAE numbers: identify writers and publishers in collective management databases.
- ISNI and other identifiers help connect artists' names across databases.
Linking ISRCs (recordings) to ISWCs (compositions) is how streams turn into songwriter royalties.

Metadata best practices:
- Use the exact same artist name, spelling and capitalization everywhere.
- Credit all songwriters, producers and featured artists correctly, and follow each platform's style guide for titles (for example, "feat." formatting).
- Choose accurate genres and mark explicit content correctly.
- Keep a master spreadsheet for every release with ISRCs, UPCs, ISWCs, splits, credits, release dates and file locations.

Release planning. Many artists deliver music to distributors four or more weeks before release, which allows time for pitching and pre-saves. On Spotify for Artists, an unreleased track can be pitched to editors; pitching at least seven days before release also gets the track into followers' Release Radar playlists. Friday is the global release day across most markets, which helps chart and playlist timing.

Content ID and video platforms. Video platforms identify music through fingerprinting systems (such as YouTube's Content ID), allowing owners to monetize uploads that use their recordings. Be careful: registering music that contains licensed beats, samples or public domain material can cause false claims and account penalties.

Artist profiles. Claim artist profiles on major platforms to update images, bios, pitch music and see analytics.""",
"practice": [
{"task": """You are releasing a three-song EP that includes the single you released last month and a new acoustic version of it. How many ISRCs and UPCs do you need?""",
"answer": """UPCs: one for the EP (the single already had its own UPC). ISRCs: the original single keeps its existing ISRC; the acoustic version is a new recording and needs a new ISRC; the third song needs a new ISRC. So two new ISRCs, one reused ISRC and one new UPC. Reusing the original ISRC keeps all streams attached to the same recording."""},
{"task": """Create a metadata sheet for one song with every field a distributor and a publisher would need.""",
"answer": """Recording: song title, version (original, acoustic, remix), primary artist, featured artists, ISRC, duration, explicit flag, genre and subgenre, language, release date, label name, ℗ line (sound recording copyright), © line (artwork or composition, depending on the platform), producer and engineer credits, composer and lyricist names. Composition: writers' legal names, IPI numbers, PRO affiliations, publishers and their IPI numbers, ownership splits, ISWC. Also UPC for the release and lyrics. A strong answer separates recording and composition fields."""},
{"task": """Write a release timeline for a single, starting eight weeks before release day.""",
"answer": """Week −8: finalize master, artwork and metadata; register copyrights and splits. Week −6: deliver to the distributor; secure ISRC and UPC; plan content. Week −5: pitch to playlists on Spotify for Artists and others; set up pre-save. Week −4: announce the release; begin teaser content; send to blogs and radio. Weeks −3 to −1: content series, email list updates, live sessions and press. Release day (Friday): share links, post content, engage fans. Weeks +1 to +4: continue content, pitch to curators, share fan content and analyze data."""}
],
"sources": [
["U.S. ISRC Agency (administered by RIAA)", "https://www.usisrc.org/"],
["International ISRC Agency (IFPI): ISRC handbook", "https://isrc.ifpi.org/"],
["Spotify for Artists: Pitching music to editors", "https://support.spotify.com/us/artists/"],
["DDEX: Digital Data Exchange standards", "https://ddex.net/"]
]
},

"Marketing a release": {
"deeper": """Music marketing works best as a sustained relationship with listeners rather than a single release-day push. The core idea, expressed in Kevin Kelly's influential 2008 essay "1,000 True Fans," is that a creator can earn a living from a modest number of deeply committed fans who buy directly, rather than needing millions of casual listeners.

Owned versus rented audiences. Social media followers are "rented": platforms control who sees your posts. An email list or SMS list is "owned": you can reach fans directly. Build owned channels from the start with a simple sign-up offer, such as an early demo, a free download or exclusive behind-the-scenes content.

Content strategy for musicians. Short-form video has become one of the main ways listeners discover music. Common approaches include:
- Performance clips: singing the hook, acoustic versions, studio sessions.
- Behind the scenes: the story behind a lyric, the making of a beat.
- Trends and formats, adapted to your style rather than copied.
- Consistency: posting regularly over months, testing different hooks and formats, and doubling down on what works.
Treat each post as an experiment, and use analytics to learn which parts of a song resonate (the most used sound or the most replayed section).

Release campaign building blocks:
- A clear identity: visuals, story and message consistent across cover art, video and social profiles.
- Pre-release: teasers, pre-saves and an email to fans.
- Pitching: playlist editors through the platform tools, independent curators, blogs, college and community radio, and local press.
- Release week: direct asks to fans to save and share, live performances, and engaging with comments.
- Post-release: new content from the same song for weeks, such as remixes, live versions and fan content.

Paid promotion. Small, targeted ad campaigns can reach new listeners, but they require clear goals (such as email sign-ups or saves) and testing. Avoid services that guarantee playlist placements or streams for money; these can violate platform rules and lead to fake streams.

Rules and honesty. Under FTC rules, paid partnerships with influencers must be clearly disclosed. In radio, U.S. "payola" laws require disclosure when stations receive payment for airplay.

Measure what matters. Saves, playlist adds by listeners, followers gained, email sign-ups, ticket and merchandise sales and listener retention matter more than raw stream counts. Ask: are these listeners coming back?""",
"practice": [
{"task": """Write a four-week content plan for a new single, with at least three posts a week and one email.""",
"answer": """Week 1 (before release): teaser of the hook, story behind the lyric, studio clip; email announcing release date and pre-save. Week 2 (release): release-day video, acoustic version, fan reaction compilation; email with links. Week 3: making-of the beat, lyric breakdown, collaboration with another artist; email with a behind-the-scenes clip. Week 4: live performance, remix or stripped version, fan-generated content; email asking fans to share. A strong plan varies formats and measures results weekly."""},
{"task": """Using the "1,000 true fans" idea, calculate how many true fans you would need to earn $40,000 a year if each spends $60 a year with you directly, and list three ways to increase their spending.""",
"answer": """$40,000 ÷ $60 ≈ 667 true fans. Ways to increase spending: offer merchandise and limited physical releases; run a membership or patron tier with exclusive content; host intimate shows or online concerts; sell bundles or signed items. Raising average spending to $100 would require only 400 true fans. Strong answers also note that taxes, costs and platform fees reduce net income."""},
{"task": """Write a 100-word pitch to an independent playlist curator for your song.""",
"answer": """A strong pitch is personal, specific and short: greeting by name; one sentence on why the song fits their playlist (naming the playlist and similar artists on it); a short description of the song (genre, mood, tempo, story); one credibility point (press, a live show, a stat); the direct link; and thanks, without demands or payment offers. For example: "Hi Maya, I've loved your Late Night Soul playlist since you added Snoh Aalegra..." """}
],
"sources": [
["Kevin Kelly, 1,000 True Fans (2008)", "https://kk.org/thetechnium/1000-true-fans/"],
["Spotify for Artists: Promotional resources", "https://artists.spotify.com/"],
["FTC: Disclosures 101 for social media influencers", "https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers"],
["FCC: Payola and sponsorship identification", "https://www.fcc.gov/media/radio/payola-rules"]
]
},

"Live performance and income streams": {
"deeper": """For most independent musicians, live performance and merchandise are central to both income and fan building. The economics are learnable.

Common show deals:
- Flat guarantee: a fixed fee regardless of attendance.
- Door deal: the artist receives a percentage of ticket sales, sometimes after the venue's costs.
- Versus deal: the greater of a guarantee or a percentage of net box office after expenses.
- Ticketed shows with a promoter: the promoter covers costs and pays a split after "breaking even."
Always get the deal in writing: date, set times, pay, method of payment, number of guest list spots, sound check time, backline and merchandise terms.

Show preparation:
- A stage plot (where performers and gear go) and input list (microphones and lines) help the venue's sound engineer.
- A technical rider lists equipment needs; a hospitality rider covers food, drinks and green room needs, reasonable for your level.
- Rehearse transitions and the full set, plan the energy curve (open strong, vary dynamics, finish strong) and prepare what you will say between songs, including how to sign up for your email list.

Merchandise economics. Merchandise often provides a significant share of tour income. Calculate costs per item (production, shipping, fees), set prices, and track inventory and sales. Many venues take a percentage of merch sales (commonly about 10 to 25 percent), which should be negotiated in advance. Offer card payments; impulse purchases drop when buyers must find cash.

Other income streams:
- Performance royalties for live shows: songwriters can report their setlists through PRO programs (such as BMI Live or ASCAP's program) to earn from venue performance licenses.
- Teaching, session work, writing for others and production.
- Sync licensing and commissions.
- Fan memberships, crowdfunding and online events.
- Brand partnerships that fit your values (with clear disclosure).

Touring budget. A simple tour budget lists expected income (guarantees, ticket shares, merch) against costs (travel, fuel, lodging, meals, crew, commissions, insurance and equipment). Many first tours lose money; plan routes efficiently, combine shows with radio or press visits, and treat early touring as building an audience in each market.

Health and sustainability. Touring is physically and mentally demanding. Protect your voice and hearing (musician's earplugs), plan rest days, budget for healthy food and seek support when needed. Organizations such as MusiCares offer financial, medical and personal health services to music professionals in need.""",
"practice": [
{"task": """Compare two offers for a show at a 200-capacity venue with $15 tickets: a $400 guarantee, or a versus deal of $300 or 70 percent of net box office after $1,000 of costs, whichever is greater. At what attendance does the versus deal pay more?""",
"answer": """Versus deal pays 0.70 × (15 × attendance − 1,000). It exceeds $300 when 15A − 1,000 > 428.57, so A > about 95 tickets. It exceeds $400 when 15A − 1,000 > 571.43, so A > about 105 tickets. If you expect more than about 105 paid tickets, the versus deal is better; with fewer, take the $400 guarantee. Strong answers show the calculation and note the importance of realistic expectations."""},
{"task": """Price a T-shirt for merch: it costs $9 to produce and $1 to ship to you, the venue takes 20 percent of gross sales and card fees are about 3 percent. What price gives you about $10 profit per shirt?""",
"answer": """Profit = price × (1 − 0.20 − 0.03) − $10 cost. To earn $10: 0.77 × price = $20, so price ≈ $25.97, about $26. At $25, profit ≈ $9.25. Strong answers include all costs and compare with what fans in that market expect to pay."""},
{"task": """Create a stage plot and input list for a four-piece band (vocals, guitar, bass, drums with a keyboard player who also sings).""",
"answer": """Stage plot: drums upstage center on a riser if available; bass stage left of drums; guitar stage right; keyboard player stage left front; lead vocalist center front; monitors in front of each performer. Input list example: 1 kick, 2 snare, 3 hi-hat, 4 rack tom, 5 floor tom, 6–7 overheads, 8 bass DI, 9 guitar amp mic, 10–11 keyboard stereo DI, 12 lead vocal mic, 13 keyboard vocal mic. List monitor mixes and power needs. A strong answer is clear enough for a venue engineer to set up quickly."""}
],
"sources": [
["BMI Live: Earning royalties for live performances", "https://www.bmi.com/creators"],
["ASCAP: Register live performances", "https://www.ascap.com/help"],
["MusiCares: Health and human services for music people", "https://www.musicares.org/"],
["Future of Music Coalition: Artist revenue streams", "https://www.futureofmusic.org/"]
]
},

"Building a sustainable music business": {
"deeper": """A sustainable music career is a small creative business: diverse income, controlled costs, protected rights and a pace you can maintain for decades.

Think in a portfolio. Research by the Future of Music Coalition into how U.S. musicians earn has shown that most rely on several sources at once, such as live performance, teaching, session work, composition, recordings, salaries from ensembles and merchandise. Map your current income by source, its reliability and its growth potential, and decide which to develop.

Financial foundations:
- Separate business and personal accounts and track every income and expense.
- Understand taxes. Self-employed musicians pay self-employment tax (15.3 percent on most net earnings) plus income tax, usually through quarterly estimated payments. Payment platforms and marketplaces may send Form 1099-K; under current law, third-party payment networks generally report when a payee receives more than $20,000 in more than 200 transactions in a year, though rules have changed several times, so check the current IRS guidance. Keep records for deductions such as gear, travel and home studio costs, and consult a tax professional.
- Consider forming an LLC as your business grows, for liability separation and professionalism.
- Insure your instruments and equipment, and consider liability insurance if venues require it.
- Build an emergency fund. Irregular income makes savings essential.

Goals and planning. Use annual goals broken into quarters: releases, shows, audience growth and income targets. Tie each goal to leading activities, such as how many songs written, how many pitches sent and how many shows booked. Review monthly.

Team building. As your career grows, you may add a manager, booking agent, publicist, attorney, accountant and publisher or administrator. Each takes a percentage or fee; add them when their work will increase your income more than their cost.

Protect your rights. Keep organized records of copyrights, splits, contracts and registrations. Rights you own today, especially masters and publishing, can provide income for decades.

Health and longevity. Musicians face high rates of hearing damage, performance-related injuries and mental health challenges. Protect your hearing with musician's earplugs, warm up before performing, learn healthy technique, maintain sleep and boundaries and seek professional help when needed. MusiCares and Performing Arts Medicine Association resources can help.

Grants and community. Arts councils, foundations and community organizations offer grants, residencies and professional development programs. Local and online music communities provide collaboration, gigs and advice. Build real relationships; most opportunities come through people who know and trust your work.""",
"practice": [
{"task": """Map your current or planned music income by source (at least five sources), estimating annual income, reliability (high, medium, low) and growth potential. Which two would you focus on next year?""",
"answer": """Example: teaching guitar, $12,000, high reliability, medium growth; local gigs, $6,000, medium, medium; streaming, $800, low, high if audience grows; merch, $1,500, medium, high with touring; sync, $0 to $3,000, low, high. A reasoned answer might focus on teaching (to stabilize income) and sync (high upside with existing catalog) while building audience. The key skill is matching focus to both stability and growth."""},
{"task": """Estimate quarterly taxes for a musician with $40,000 of net self-employment income (ignore deductions other than half of SE tax). Use 15.3 percent SE tax on 92.35 percent of net earnings and assume about 10 percent effective federal income tax.""",
"answer": """SE tax: 40,000 × 0.9235 = 36,940; × 0.153 ≈ $5,652. Income tax at about 10 percent of income after deducting half of SE tax (≈ $2,826): (40,000 − 2,826) × 0.10 ≈ $3,717. Total ≈ $9,369 a year, about $2,342 a quarter, before any state tax. This is an estimate; actual tax depends on deductions, credits and filing status. Setting aside about 25 to 30 percent of income is a common safety habit."""},
{"task": """Write a one-page annual plan for a music career with four quarterly goals and two leading activities for each.""",
"answer": """Example: Q1, release two singles (write 10 songs, finish two masters). Q2, grow email list to 1,000 (sign-up offer at every show, two content posts a week). Q3, play 15 shows in three cities (send 40 booking pitches, partner with two local artists). Q4, earn $5,000 from sync and merch (pitch 20 music supervisors or libraries, launch a holiday merch bundle). Include a monthly review date and the metrics to track. Strong plans connect every goal to weekly actions."""}
],
"sources": [
["Future of Music Coalition: Artist revenue streams research", "https://www.futureofmusic.org/"],
["IRS: Self-employment tax", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"],
["IRS: Understanding your Form 1099-K", "https://www.irs.gov/businesses/understanding-your-form-1099-k"],
["MusiCares", "https://www.musicares.org/"],
["Performing Arts Medicine Association", "https://www.artsmed.org/"]
]
},

}
