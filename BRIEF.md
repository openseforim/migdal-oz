# Brief for the translator of one part

Work: Moses Ḥayyim Luzzatto (Ramḥal), *Migdal Oz* ("Tower of Strength"), also named *Tummat Yesharim*, a Hebrew
verse drama in four acts, written about 1727 for the wedding of Israel Benjamin Bassan. Part 1 (the dedication, the
story of the parable in prose, the speakers, the prologue) is the model: read `data\part-01.en.txt`,
`data\part-01.notes.json` and `data\part-01.ed.en.json` before you start. **Read the story of the parable in part 1
with care: it is the plot of the whole play.**

Project folder: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\migdal-oz\`. Run all commands from it.
Python: `py -3.13`. Each script already sets UTF-8 output. Write files with the Write tool, not with shell heredocs.

## Your output: three or four files for part NN (NN = 02 … 17), and nothing else

Do not change any other file. Do not run git. Do not run `build_site.py` without `--show` or `--check`
(other translators work in this folder at the same time).

1. `data\part-NN.en.txt`: the English, one line for each Hebrew line, a blank line between blocks.
2. `data\part-NN.notes.json`: the ⚠ notes: `{"1": {"he": "the Hebrew words", "note": "English note"}, …}`.
   If there is no ⚠ note, write `{}`.
3. `data\part-NN.ed.en.json`: English of the notes of the edition that are called in your part: `{"15": "…", …}`.
4. `data\part-NN.fixes.json`, only when you found a clear typing fault: `{"fixes": [["wrong Hebrew", "right Hebrew"]]}`
   (see "Typing faults").

## The Hebrew

- `py -3.13 scripts\build_site.py --show NN` prints the blocks of your part as the builder sees them. Each block has
  a kind (act, scene, speaker, stage, verse), its lines, and the calls of the notes of the edition
  (index of the line inside the block, counted from 0, and the number of the note).
- The English file must have the same number of blocks, and each block the same number of lines. One English line
  for one Hebrew line, in the same order. Do not join or split lines. When English word order needs a word from the
  next line, keep the change as small as possible.
- One line of verse is often divided between two speakers; the typed text then has a short row for each speaker.
  Translate each row as it stands.
- `py -3.13 scripts\build_site.py --check NN` checks the counts, the note calls and the ⚠ marks. It writes no
  file. Run it until it passes.
- `py -3.13 scripts\show_notes.py 15 16 17` prints the Hebrew of the notes of the edition with those numbers.

## Translation rules (the owner's rules)

- Close, literal, academic English. No rhyme, no metre, no added ornament. Plain modern English, not King James
  ("you", not "thou"). Keep the image of the Hebrew; do not explain it inside the line.
- Ramḥal writes in biblical phrases. When a line takes a phrase from a verse, put the reference in square brackets
  at the end of the phrase or the line: `[Prov 5:19]`, `[Ps 149:8; Ps 107:10]`. The page shows these in gray, and a
  reader can open the verse.
  - **Check every reference against the Tanakh on disk, never from memory:**
    `py -3.13 scripts\verses.py show "Judg 14:3"` prints the verse; `py -3.13 scripts\verses.py find "יעלת חן"`
    searches a phrase (without vowel points) in the whole Tanakh; `py -3.13 scripts\verses.py check data\part-NN.en.txt`
    checks that each reference in the file exists. The verse numbers are those of the Hebrew Bible (Sefaria's count).
  - Use `find` often: for each line, search its marked phrases. A reference is right only when the words of the
    line are in the verse (two or more words in the same form, or one rare word). A shared common word is not a
    reference.
  - The short names of the books are those in part 1 (Gen, Exod, Lev, Num, Deut, Josh, Judg, 1 Sam, 2 Sam, 1 Kgs,
    2 Kgs, Isa, Jer, Ezek, Hos, Joel, Amos, Obad, Jonah, Mic, Nah, Hab, Zeph, Hag, Zech, Mal, Ps, Prov, Job, Song,
    Ruth, Lam, Eccl, Esth, Dan, Ezra, Neh, 1 Chr, 2 Chr).
  - When the line uses a verse, translate the phrase close to the verse's plain sense, in your own words.
- Rabbinic allusions (Mishnah, Talmud, Midrash, Zohar) can be given, as `[Pesachim 49a]` in the line or in a ⚠ note,
  only when you found the words in `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria\` (Bavli: `Bavli\<tractate>.json`;
  see `C:\Users\ezrab\Ezra Brandt\Claude\judaica\AGENTS.md` for the format). Do not cite from memory.
- **Quotation marks at the start of a line** (`"כִּי עָשׁ לְבֶגֶד`) are in the edition: they mark sayings and maxims
  (note 69 of the edition says that they are sayings from Italian). Keep the mark `"` at the start of the English
  line, with no closing mark, as the Hebrew has it.
- **Uncertain rendering:** put `⚠n` at the end of the line (n = 1, 2, 3 … in your part) and add note n to the
  notes file: the Hebrew words, the reading you chose, the other possible reading. Use it when the syntax or a word
  is really doubtful, when the notes of the edition give two readings that change the sense, and for a marked word
  play (a name that is also a word: Shalom "peace", Tovah "good"). Not for ordinary choices. Part 1 has 8.
- **The notes of the edition** (311 in the whole play; many are long): where the Hebrew block has a call of note n
  on line i, put `{n}` in the English line i, at the end of the line (after the references) or after the word that
  the note explains. Translate each of these notes into English in `part-NN.ed.en.json`: close and plain; Hebrew
  words that the note discusses in simple transliteration (as in part 1), with the Hebrew in brackets only when the
  point is the spelling; verse references of the note kept as the note gives them, in English form. Marks at the
  end of a note: `(כ"י)` → `(MS.)`; `שד"ל` → `Shadal`; `הוצ' דליטש`, `הוצ' ד'` → `Delitzsch's edition` / `ed. Delitzsch`;
  `לטריס`, `רמה"ל` → `Letteris`; `המערכת` → `The editors.`; `המסדר` → `the editor`. A note with no mark is the editor's.
  When a note explains the sense of a line, your translation of the line follows the note, unless the note is
  clearly wrong (then ⚠).
- Round brackets of the edition stay round brackets.
- Headings: `חלק שני` → `Act 2`; `ענין ג` → `Scene 3` (Ramḥal's words are ḥelek and inyan; the reader says Act and
  Scene). The row under a scene heading that lists who is on stage is translated as it is
  ("Shimei and Shalom", "(Adah and Shelomit in Shelomit's garden)").
- Speaker headings: the name, with the colon when the Hebrew has it (`Shalom:`).
- Names, fixed: רם Ram; שלומית Shelomit; זיפה Zifah; שלום Shalom; איה Ayah; עדה Adah; ערי Eri; ענה Anah; אמר Immer;
  בת־שוע Bat-Shua; כבול Kabul; משמע Mishma; דרדע Darda; צדוק Zadok; בקי Bukki; עזי Uzzi; אסיר Assir; הימן Heman;
  שמעי Shimei; אצבון Ezbon; שוני Shuni; חנן Hanan; חבר שרים The company of princes; משוררים Singers; כלם All;
  אנשי הצבא The men of the army; רעיו His friends; המשל Parable. Places: הר עז Mount Oz; מגדל אין the tower of
  Ayin; קדם the East; ענמים Anamim. God's name: "the Lord"; אלהים "God".
  The typed text has two speaker headings that are in no list, `הר:` (Act 4, scene 4) and `שם:` (Act 4, scene 5):
  most likely typing faults for `רם:`. Decide from the sense of the speech, translate the heading as you decide,
  and add a ⚠ note.
- A few verse lines of the typed text have no vowel points; translate them like the others.

## Typing faults

The Hebrew on the site is the typed text of Project Ben-Yehuda. No scan of the printed edition is on disk yet, so
the text is not compared with the print. Record a fault in `fixes` only when it is certain from the Hebrew itself
(a doubled letter, a missing vowel point that the same word has elsewhere, שולמית for שלומית): `["wrong", "right"]`,
both copied from the `--show` output, long enough that the wrong string is in the whole play exactly one time.
A doubtful reading is a ⚠ note, not a fix.

## Report (your last message, short)

Lines translated; number of references and the result of `verses.py check`; result of `--check`; number of ⚠ notes;
number of notes of the edition translated; fixes found; anything that you could not solve; decisions that the owner
must take.
