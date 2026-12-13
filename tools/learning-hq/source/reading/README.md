# Reading Room content

`books.json` is everything the in-app Reading Room (#reading) shows. Edit it to change or add a book.

- `site`: the public Reading Room (links open in a new tab; hidden for under-13 accounts).
- Each book: `id`, `title`, `label` (e.g. "Coming soon"), `eyebrow`, `ch` (chapter line), `hook`, `pitch`, `quote`, `who`,
  `cover` (put the image in `learn/books/covers/`), `paras` (the sample, one string per paragraph; `null` is a scene break;
  `<em>` is allowed), `songs` (`t` title, `w` where it appears, `f` mp3 path on this site), `teen` (true hides the book
  for under-13 accounts), `skills` (one label per question), `qs` (`q`, `choices`, `answer` = index of the right choice,
  `why`), `write` (the "Write about it" prompt) and `words` (`[word, meaning]` pairs).
- Keep the right answer about the same length as the others, and spread right answers across A-D.

After editing, rebuild the app (`python3 -I buildpage.py ../../../learn/index.html`), bump VERSION in learn/sw.js,
run tests/run29-reading.js, and push.
