# Rewritten items (2026-12-11): balanced answer lengths, believable wrong choices, more classroom scenarios.
# Each row: (current stem, new stem or None, new key or None, [(wrong choice, why it is wrong)], new explanation or None).
FIX = [
('Solve |x| = 5.', None, 'x = 5 or x = −5', [('x = 5 only, not −5', 'Misses the negative.'), ('No real solution', 'There are two.'), ('x = −5 only, not 5', 'Misses the positive.')], None),
('In which quadrant is the point (−4, −7)?', None, 'Quadrant III', [('Quadrant I', 'Both would be positive.'), ('Quadrant II', 'x negative, y positive.'), ('Quadrant IV', 'x positive, y negative.')], None),
('What are the solutions of x squared = 49?', None, 'x = 7 or x = −7', [('x = 24.5 or x = −24.5', 'Divided by 2 instead of taking the root.'), ('x = 7 only', 'Misses the negative root.'), ('x = 2,401', 'Squared instead of taking the root.')], None),
("In 'The evidence was scant, so the jury acquitted the defendant,' 'scant' most nearly means", None, 'Insufficient', [('Abundant', 'The opposite.'), ('Shocking', 'Doesn\'t fit "so ... acquitted."'), ('Very clear', 'Would not lead to acquittal.'), ('Recent', "Doesn't fit.")], None),
("In 'The scientist's tentative conclusion awaited further testing,' 'tentative' most nearly means", None, 'Provisional', [('Definitive', 'The opposite.'), ('Detailed', 'Not the meaning.'), ('Furious', 'Not the meaning.'), ('Celebrated', 'Not the meaning.')], None),
("In 'The temporary shelter became a permanent fixture,' 'fixture' most nearly means", None, 'Established feature', [('Quick repair', 'Not the meaning.'), ('Lasting problem', 'Not the meaning.'), ('Light fitting', 'Wrong sense here.'), ('Decoration', 'Not the meaning.')], None),
("In 'Her remarks were candid; she spoke openly about her mistakes,' the word 'candid' means", None, 'Frank and honest', [('Secretive', 'The opposite.'), ('Rude and harsh', 'Not implied.'), ('Brief', 'Not the meaning.'), ('Very funny', 'Not the meaning.')], None),
("'The new manager's arrival was a breath of fresh air.' This idiom suggests the manager", None, 'Brought welcome change', [('Was unhealthy', 'Literal misreading.'), ('Left very quickly', 'Not implied.'), ('Worked outdoors', 'Literal misreading.'), ('Was unpopular', 'The opposite.')], None),
("In 'The orator's eloquent speech moved the crowd to tears,' 'eloquent' means", None, 'Moving and expressive', [('Boring and dull', 'The opposite.'), ('Short and quick', 'Not the meaning.'), ('Quiet and soft', 'Not the meaning.'), ('Confusing to follow', 'The opposite.')], None),
]
