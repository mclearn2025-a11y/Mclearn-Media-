# Music practice bank, part 2.
CAT = "Mixing and mastering"
Q = [
("Gain staging aims to", ["Make every track as loud as possible", "Keep healthy levels and headroom at each stage", "Remove all effects", "Change the key"], 1, "Proper levels prevent clipping."),
("Doubled rhythm guitars are often panned", ["Both center", "Hard left and hard right", "Both left", "Muted"], 1, "Wide panning creates width and space."),
("Checking a mix in mono reveals", ["Tempo errors", "Phase problems and parts that disappear", "Lyric mistakes", "Metadata errors"], 1, "Mono exposes phase issues."),
("A high-pass filter removes", ["High frequencies", "Low frequencies below a set point", "Mid frequencies", "Reverb"], 1, "It passes highs and cuts lows."),
("Harsh S sounds are reduced with a", ["Gate", "De-esser", "Chorus", "Flanger"], 1, "De-essers target sibilance."),
("Making the bass duck when the kick hits uses", ["Sidechain compression", "Reverb", "Panning", "Pitch correction"], 0, "The kick triggers compression on the bass."),
("With a 2:1 ratio, a signal 6 dB over the threshold comes out", ["6 dB over", "3 dB over", "2 dB over", "12 dB over"], 1, "6 ÷ 2 = 3 dB."),
("Sending several tracks to one reverb on an aux bus", ["Wastes CPU", "Saves processing and creates a shared space", "Clips the master", "Removes panning"], 1, "Shared effects glue a mix."),
("Riding a vocal's volume through the song is done with", ["Automation", "Quantize", "ISRC", "Split sheets"], 0, "Automation records level changes."),
("Spotify normalizes playback to roughly", ["−6 LUFS", "−14 LUFS", "−30 LUFS", "0 LUFS"], 1, "About −14 LUFS integrated."),
("Mastering limiters mainly", ["Add reverb", "Raise loudness while preventing peaks over a ceiling", "Change lyrics", "Tune vocals"], 1, "Limiters control peaks."),
("Comparing your mix with a level-matched reference track helps", ["Copy the song", "Judge tone and balance against a professional standard", "Avoid mastering", "Register copyright"], 1, "References guide decisions."),
]
CAT2 = "Rights and royalties"
Q2 = [
("Every recorded song contains which two copyrights?", ["Lyrics and artwork", "Composition and sound recording", "Melody and tempo", "Title and genre"], 1, "Composition and master are separate."),
("The composition is usually owned by", ["The streaming service", "Songwriters and their publishers", "The mastering engineer", "The venue"], 1, "Writers and publishers own compositions."),
("Chord progressions are generally", ["Strongly protected by copyright", "Not protectable on their own", "Trademarked", "Patented"], 1, "Common progressions are not protected."),
("A writer can belong to how many U.S. PROs at a time?", ["One", "Two", "Three", "All of them"], 0, "Writers join only one PRO."),
("Performance royalties are generated when a song is", ["Written", "Publicly performed or broadcast", "Mixed", "Mastered"], 1, "Public performance triggers them."),
("Physical copies, downloads and interactive streams generate", ["Mechanical royalties", "Sync fees only", "Neighboring rights only", "No royalties"], 0, "Reproductions earn mechanicals."),
("The Music Modernization Act of 2018 created", ["ASCAP", "The MLC", "SoundExchange", "BMI"], 1, "It established The MLC."),
("In the U.S., AM/FM radio generally pays royalties for", ["Sound recordings and compositions", "Compositions only", "Sound recordings only", "Nothing"], 1, "Terrestrial radio pays only compositions through PROs."),
("SoundExchange collects for", ["Sheet music", "Sound recordings on non-interactive digital radio", "Live concerts", "Sync fees"], 1, "It handles digital performance royalties for recordings."),
("Using a song in a film requires", ["Only a PRO license", "A sync license and a master use license", "Only a mechanical license", "No license"], 1, "Both sides must be licensed."),
("An advance from a label is usually", ["Never repaid", "Recoupable from royalties", "Paid by the fans", "A loan from a bank"], 1, "Advances are recouped."),
("A license deal, compared with a traditional deal, usually lets the artist", ["Give up ownership forever", "Keep ownership of the masters", "Avoid all contracts", "Skip distribution"], 1, "Masters are licensed for a term."),
]
CAT3 = "Release and career"
Q3 = [
("A UPC identifies", ["A recording", "A release as a product", "A composition", "A songwriter"], 1, "UPCs identify products."),
("Most streaming platforms require cover art of about", ["500 x 500 pixels", "3000 x 3000 pixels", "Any size", "1920 x 1080 pixels"], 1, "Square 3000 x 3000 is standard."),
("Claiming your artist profile on platforms lets you", ["Change other artists' songs", "Update your bio and pitch music and view analytics", "Avoid distribution", "Collect PRO royalties"], 1, "Artist tools offer control and data."),
("A pre-save campaign", ["Adds a release to fans' libraries on release day", "Sells merch", "Registers copyright", "Masters songs"], 0, "Pre-saves prepare for release."),
("Paying for guaranteed playlist placements", ["Is encouraged", "Violates platform rules and risks removal", "Is required", "Improves royalties safely"], 1, "Artificial streams are banned."),
("Short-form video helps music discovery mainly by", ["Hiding the hook", "Showcasing the hook and personality quickly", "Replacing audio", "Avoiding social media"], 1, "Short clips feature hooks."),
("A door deal pays the artist", ["A flat fee only", "A share of ticket sales", "Nothing", "Merch income only"], 1, "Door deals split ticket income."),
("A stage plot shows", ["Lyrics", "Your stage setup and technical needs", "Royalty splits", "Merch prices"], 1, "It guides sound engineers."),
("Many independent musicians earn", ["Only from streaming", "From many income streams such as shows, merch and teaching", "Only from labels", "Only from grants"], 1, "Diversified income is common."),
("Music income without tax withholding means you should", ["Ignore taxes", "Set aside money for taxes", "Only use cash", "Stop releasing music"], 1, "Self-employed artists pay their own taxes."),
("A manager is usually paid through", ["A flat lifetime fee", "A commission on the artist's income", "PRO royalties only", "Streaming platforms"], 1, "Commissions are typical, often 15 to 20 percent."),
("Releasing singles every few weeks mainly helps", ["Avoid metadata", "Keep momentum and engagement", "Lower audio quality", "Skip marketing"], 1, "Regular releases maintain attention."),
]
