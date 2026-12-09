# Why-not rationales generated from bank2.py.
WHY = {
'Gain staging aims to': {
  'Make every track as loud as possible': 'Making every track as loud as possible leaves no headroom and risks clipping.',
  'Remove all effects': 'Gain staging sets levels; it does not remove effects.',
  'Change the key': 'Gain staging does not change the key.',
},
'Doubled rhythm guitars are often panned': {
  'Both center': 'Both in the center makes the doubled parts pile up instead of widening the mix.',
  'Both left': 'Both on one side unbalances the mix.',
  'Muted': 'Muting removes the parts entirely.',
},
'Checking a mix in mono reveals': {
  'Tempo errors': 'Tempo errors show up in any playback, not specially in mono.',
  'Lyric mistakes': 'Lyric mistakes are heard in any playback.',
  'Metadata errors': 'Metadata is not audio.',
},
'A high-pass filter removes': {
  'High frequencies': 'A high-pass filter lets highs pass and cuts lows. A low-pass filter removes highs.',
  'Mid frequencies': 'Mids are cut with EQ bands, not a high-pass filter.',
  'Reverb': 'Reverb is an effect, not a frequency range.',
},
'Harsh S sounds are reduced with a': {
  'Gate': 'A gate cuts sound below a threshold; it does not target "s" sounds.',
  'Chorus': 'Chorus is a modulation effect.',
  'Flanger': 'A flanger is a modulation effect.',
},
'Making the bass duck when the kick hits uses': {
  'Reverb': 'Reverb adds space; it does not duck the bass.',
  'Panning': 'Panning sets left-right position.',
  'Pitch correction': 'Pitch correction tunes notes.',
},
'With a 2:1 ratio, a signal 6 dB over the threshold comes out': {
  '6 dB over': '6 dB over is no compression at all. At 2:1, 6 dB over becomes 3 dB.',
  '2 dB over': '2 dB over would be a 3:1 ratio.',
  '12 dB over': '12 dB over doubles the overage instead of halving it.',
},
'Sending several tracks to one reverb on an aux bus': {
  'Wastes CPU': 'One shared reverb saves CPU compared with many separate reverbs.',
  'Clips the master': 'A reverb bus does not clip the master by itself.',
  'Removes panning': 'Each track keeps its panning.',
},
"Riding a vocal's volume through the song is done with": {
  'Quantize': 'Quantizing fixes timing, not volume.',
  'ISRC': "An ISRC is a recording's code.",
  'Split sheets': 'Split sheets record ownership.',
},
'Spotify normalizes playback to roughly': {
  '−6 LUFS': "−6 LUFS is much louder than Spotify's target.",
  '−30 LUFS': '−30 LUFS is far quieter than the target.',
  '0 LUFS': '0 LUFS is not a playback target.',
},
'Mastering limiters mainly': {
  'Add reverb': 'Limiters control peaks; they do not add reverb.',
  'Change lyrics': 'Limiters cannot change lyrics.',
  'Tune vocals': 'Pitch correction tunes vocals.',
},
'Comparing your mix with a level-matched reference track helps': {
  'Copy the song': 'References guide your mix; they are not for copying.',
  'Avoid mastering': 'Referencing does not replace mastering.',
  'Register copyright': 'Referencing has nothing to do with copyright.',
},
'Every recorded song contains which two copyrights?': {
  'Lyrics and artwork': "Artwork is a separate creative work, not one of a song's two copyrights.",
  'Melody and tempo': 'Tempo is not copyrightable on its own.',
  'Title and genre': 'Titles and genres are not copyrighted.',
},
'The composition is usually owned by': {
  'The streaming service': 'Streaming services license songs; they do not own the composition.',
  'The mastering engineer': 'The mastering engineer is paid for services and does not own the song.',
  'The venue': 'A venue does not own the songs played there.',
},
'Chord progressions are generally': {
  'Strongly protected by copyright': 'Common progressions are building blocks, so they get little protection on their own.',
  'Trademarked': 'Trademarks protect brand names, not chords.',
  'Patented': 'Patents protect inventions, not music.',
},
'A writer can belong to how many U.S. PROs at a time?': {
  'Two': 'A writer can join only one U.S. PRO at a time.',
  'Three': 'Only one PRO is allowed at a time.',
  'All of them': 'Writers choose one PRO.',
},
'Performance royalties are generated when a song is': {
  'Written': 'Writing a song creates a copyright but no performance royalties.',
  'Mixed': 'Mixing does not create royalties.',
  'Mastered': 'Mastering does not create royalties.',
},
'Physical copies, downloads and interactive streams generate': {
  'Sync fees only': 'Sync fees come from placing music in film or TV.',
  'Neighboring rights only': 'Neighboring rights are performance rights for recordings, mostly outside the U.S.',
  'No royalties': 'These uses do generate royalties: mechanicals.',
},
'The Music Modernization Act of 2018 created': {
  'ASCAP': 'ASCAP was founded in 1914.',
  'SoundExchange': 'SoundExchange was formed in 2003.',
  'BMI': 'BMI was founded in 1939.',
},
'In the U.S., AM/FM radio generally pays royalties for': {
  'Sound recordings and compositions': 'AM/FM radio in the U.S. does not pay for sound recordings.',
  'Sound recordings only': 'It is the reverse: compositions only.',
  'Nothing': 'Radio does pay for compositions, through PROs.',
},
'SoundExchange collects for': {
  'Sheet music': 'Sheet music royalties are print royalties.',
  'Live concerts': 'Live performance royalties go through PROs.',
  'Sync fees': 'Sync fees are negotiated directly.',
},
'Using a song in a film requires': {
  'Only a PRO license': 'A PRO license covers public performance, not use in a film.',
  'Only a mechanical license': 'Mechanical licenses cover reproductions, not syncing to video.',
  'No license': 'Film use always needs licenses.',
},
'An advance from a label is usually': {
  'Never repaid': "Advances are recouped from the artist's royalties.",
  'Paid by the fans': 'Labels pay advances, not fans.',
  'A loan from a bank': 'The label pays the advance; it is not a bank loan.',
},
'A license deal, compared with a traditional deal, usually lets the artist': {
  'Give up ownership forever': 'Giving up ownership is typical of a traditional deal, not a license deal.',
  'Avoid all contracts': 'A license deal is still a contract.',
  'Skip distribution': 'The label still distributes the music.',
},
'A UPC identifies': {
  'A recording': 'An ISRC identifies a recording.',
  'A composition': 'An ISWC identifies a composition.',
  'A songwriter': 'An IPI number identifies a songwriter.',
},
'Most streaming platforms require cover art of about': {
  '500 x 500 pixels': '500 x 500 is too small for most platforms.',
  'Any size': 'Platforms set minimum sizes.',
  '1920 x 1080 pixels': '1920 x 1080 is a video frame, not square cover art.',
},
'Claiming your artist profile on platforms lets you': {
  "Change other artists' songs": 'You can change only your own profile.',
  'Avoid distribution': 'Claiming a profile does not replace distribution.',
  'Collect PRO royalties': 'PRO royalties come from your PRO, not your artist profile.',
},
'A pre-save campaign': {
  'Sells merch': 'Pre-saves do not sell merch.',
  'Registers copyright': 'Pre-saves do not register copyright.',
  'Masters songs': 'Pre-saves do not master songs.',
},
'Paying for guaranteed playlist placements': {
  'Is encouraged': 'Platforms forbid paid placement.',
  'Is required': 'Paid placement is not required.',
  'Improves royalties safely': 'It risks removal of your music and royalties.',
},
'Short-form video helps music discovery mainly by': {
  'Hiding the hook': 'Hiding the hook works against discovery.',
  'Replacing audio': "Video uses the song's audio; it does not replace it.",
  'Avoiding social media': 'Short-form video is social media.',
},
'A door deal pays the artist': {
  'A flat fee only': 'A flat fee is a guarantee, not a door deal.',
  'Nothing': 'A door deal pays a share of ticket sales.',
  'Merch income only': 'Merch is separate from a door deal.',
},
'A stage plot shows': {
  'Lyrics': 'Lyrics are not in a stage plot.',
  'Royalty splits': 'Royalty splits are business documents.',
  'Merch prices': 'Merch prices are not in a stage plot.',
},
'Many independent musicians earn': {
  'Only from streaming': 'Streaming alone rarely pays enough for most independent artists.',
  'Only from labels': 'Many independents have no label.',
  'Only from grants': 'Grants are only one possible source.',
},
'Music income without tax withholding means you should': {
  'Ignore taxes': 'Taxes are owed even without withholding.',
  'Only use cash': 'Paying in cash does not remove taxes.',
  'Stop releasing music': 'Releasing music is not the problem. Set money aside for taxes.',
},
'A manager is usually paid through': {
  'A flat lifetime fee': 'Managers are usually paid a commission, not a lifetime fee.',
  'PRO royalties only': "Managers take a commission on the artist's income, not only PRO royalties.",
  'Streaming platforms': 'Streaming platforms do not pay managers.',
},
'Releasing singles every few weeks mainly helps': {
  'Avoid metadata': 'Each release still needs accurate metadata.',
  'Lower audio quality': 'Release timing does not change audio quality.',
  'Skip marketing': 'Each single still needs marketing.',
},
}
