# Moses Ḥayyim Luzzatto (Ramḥal), *Migdal Oz*: Hebrew and English

A reader of Ramḥal's allegorical wedding play *Migdal Oz* ("Tower of Strength"), or *Tummat Yesharim* (written about
1727): the Hebrew verse with an English translation line by line, and the notes of the edition in Hebrew and
English. Part of [Open Seforim](https://openseforim.org/). Candidate issue:
[openseforim/candidates#1](https://github.com/openseforim/candidates/issues/1).

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/migdal-oz](https://openseforim.org/migdal-oz/)**

- **Status:** Complete · 4 acts, 2,829 rows of verse
- **Cite:** Moses Ḥayyim Luzzatto, *Migdal Oz*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/migdal-oz/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/migdal-oz/issues) on this repository.
<!-- end of top block -->

State on 11-Dec-2026: the whole play is translated (17 parts: part 1 by Claude in the session, parts 2–17 by 16
Claude subagents from `BRIEF.md`). Reader: <https://openseforim.org/migdal-oz/>.

## Text

- `source\m8443.txt` (not in the repository): the plain text of Project Ben-Yehuda, work [8443](https://benyehuda.org/read/8443), from its
  public-domain dump (`txt/p167/m8443.txt`, read 11-Dec-2026). The page names the source edition as Berlin: Schocken, 1934.
- Size: 4 acts, 22 scenes, 2,829 rows of verse, 311 notes.
- The notes: the last note (311) explains the marks. `כ"י` = corrections from the manuscript and notes written in
  it (Jewish Theological Seminary, New York, Ms. 1286); `שד"ל`, `הוצ' ד'` = the notes of S. D. Luzzatto with additions by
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
4. **Speaker headings and the 1860 scan.** The doubtful places of the typed text were compared with the
   Königsberg 1860 print on 11-Dec-2026 (`SCAN-CHECK-1860.md`: 34 places, the speaker headings, the doubled note
   calls, and a test of 9 readings that the notes quote from ed. Delitzsch, of which 8 agree). From the scan:
   `שם:` (Act 4, scene 5) is `רם:`; Act 2, scene 3 got the two headings that the typed text lacks (`עדה:` before
   "ראי נשבעת", `שלומית:` before "לו נודעה"); `כבד` there is `כבר`. `הר:` (Act 4, scene 4) is `הד:` from notes
   268 and 270; the 1860 print has no heading at that speech. The ⚠ notes that waited for a print now say what
   the 1860 print has. The 1860 print is the Delitzsch text, not Ginzburg's: where it differs in a reading, the
   Hebrew is not changed. Two footnotes of Letteris in the 1860 print are not among the 311 notes (p. 75 at
   "ילידי עיש", Job 38:32; p. 76 at "ירחם עני", Lam 4:14). At the doubled calls 39, 159, 204 and 211 the 1860
   print has no note. Note 159 says that ed. Delitzsch has אָתָּה; the 1860 print has עָתָּה.
5. **Names.** The reader uses Shalom, Shelomit, Zifah, Ayah, Adah, Eri, Ram (not the forms of the English Bible:
   Shelomith, Ziphah, Aiah). The owner can change this in one place before the other parts are translated.
6. **End of the typed text.** After the author's closing lines the typed text has the heading of the notes and two
   broken pieces of notes; the reader keeps the heading (with the call of note 311) and leaves out the two pieces.
7. **Typing faults.** 43 faults that are certain from the Hebrew itself are corrected (`data\part-NN.fixes.json`);
   the translators' reports name more doubtful points, which are ⚠ notes.
8. `RESEARCH.md` (source survey) and `BACKGROUND.md` (the reader's background page) were written 11-Dec-2026;
   the answer to `GPT-SEARCH-PROMPT.md` is in `GPT-SEARCH-ANSWER.md`, and its checked items are in `RESEARCH.md` §10. The blog post and the Zenodo record are not started.

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
