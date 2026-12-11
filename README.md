# Moses Ḥayyim Luzzatto (Ramḥal), *Migdal Oz*: Hebrew and English

A reader of Ramḥal's allegorical wedding play *Migdal Oz* ("Tower of Strength"), or *Tummat Yesharim* (written about
1727): the Hebrew verse with an English translation line by line, and the notes of the edition in Hebrew and
English. Part of [Open Seforim](https://openseforim.org/). Candidate issue:
[openseforim/candidates#1](https://github.com/openseforim/candidates/issues/1).

State on 11-Dec-2026: the whole play is translated (17 parts: part 1 by Claude in the session, parts 2–17 by 16
Claude subagents from `BRIEF.md`). Reader: <https://openseforim.org/migdal-oz/>.

## Text

- `source\m8443.txt` (not in the repository): the plain text of Project Ben-Yehuda, work [8443](https://benyehuda.org/read/8443), from its
  public-domain dump (`txt/p167/m8443.txt`, read 11-Dec-2026). The page names the source edition as Berlin: Schocken, 1934.
- Size: 4 acts, 22 scenes, 2,829 rows of verse, 311 notes.
- The notes: the last note (311) explains the marks. `כ"י` = corrections from the manuscript and notes written in
  it (Jewish Theological Seminary, New York); `שד"ל`, `הוצ' ד'` = the notes of S. D. Luzzatto with additions by
  M. Letteris, from the end of the first edition (ed. F. Delitzsch, Leipzig 1837); the others are the editor's.

## Scripts

| Script | Use |
|---|---|
| `scripts\extract_hebrew.py` | splits the typed text into blocks (`data\he_all.json`) and the notes (`data\ed_notes.he.json`) |
| `scripts\build_site.py` | builds `docs\`; `--show NN` prints the Hebrew of a part; `--check NN` checks a part |
| `scripts\config.py` | the parts, the titles, the text of the index page |
| `scripts\verses.py`, `scripts\show_notes.py` | tools for the translator (see `BRIEF.md`) |
| `scripts\serve_preview.py` | local preview on port 8772 (`migdal-oz-preview` in `judaica\.claude\launch.json`) |

The build needs `..\openseforim-site\tools\` (the shared library `oslib.py` and `postbuild.py`).

## Open points

1. **The printed edition.** By their content the 311 notes are those of S. Ginzburg's edition (Tel Aviv: Dvir,
   1927; "המסדר" = Ginzburg, d. 1944; "המערכת" = the Dvir editorial board). See `RESEARCH.md` §1. Not yet
   confirmed from a scan. Project Ben-Yehuda names Schirmann's anthology (Berlin: Schocken, 1934) as its source;
   the contents of that anthology were not seen.
2. **No scan compared yet.** First choice: the Dvir 1927 volume, HathiTrust `uc1.$b387192` (full view in the US
   only; the page viewer refuses an automated browser, so the owner downloads it). Leipzig 1837: HathiTrust
   `uc1.a0001232776`, `nyp.33433020371807` (with Delitzsch's Latin prolegomena). HebrewBooks 44071 is Königsberg
   1860 (on disk; it has the Delitzsch text); 44072 is Lemberg 1862. Scans go to `D:\Claude\judaica\openseforim-scans\scans\ramhal-migdal-oz\`.
   Until then: no page numbers, no scan view, and typing faults are corrected only when they are certain from
   the Hebrew itself.
3. **Note calls.** In the typed text five note numbers were called two times (39, 159, 204, 211, 265), and some
   calls had left-over brackets. `CALL_FIXES` in `extract_hebrew.py` keeps each call at the line that its note
   explains. The five calls that were taken out may stand for notes that are missing from the typed text. Some
   cross-references between the notes do not agree with their numbers (notes 81, 116, 117, 143, 160, 165, 212,
   216, 245, 247), and notes 225 and 291 are damaged; they are translated as they stand.
4. **Speaker headings.** `הר:` (Act 4, scene 4) is corrected to `הד:` (the echo; notes 268 and 270 say so).
   `שם:` (Act 4, scene 5) is translated "Ram:" with a ⚠ note; the Hebrew is not changed. Act 2, scene 3 has two
   places where a heading is missing or one row too low (⚠ notes of part 7).
5. **Names.** The reader uses Shalom, Shelomit, Zifah, Ayah, Adah, Eri, Ram (not the forms of the English Bible:
   Shelomith, Ziphah, Aiah). The owner can change this in one place before the other parts are translated.
6. **End of the typed text.** After the author's closing lines the typed text has the heading of the notes and two
   broken pieces of notes; the reader keeps the heading (with the call of note 311) and leaves out the two pieces.
7. **Typing faults.** 43 faults that are certain from the Hebrew itself are corrected (`data\part-NN.fixes.json`);
   the translators' reports name more doubtful points, which are ⚠ notes.
8. `RESEARCH.md` (source survey) and `BACKGROUND.md` (the reader's background page) were written 11-Dec-2026;
   the answer to `GPT-SEARCH-PROMPT.md` is in `GPT-SEARCH-ANSWER.md`, and its checked items are in `RESEARCH.md` §10. The blog post and the Zenodo record are not started.
