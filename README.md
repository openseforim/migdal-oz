# Moses Ḥayyim Luzzatto (Ramḥal), *Migdal Oz*: Hebrew and English

A reader of Ramḥal's allegorical wedding play *Migdal Oz* ("Tower of Strength"), or *Tummat Yesharim* (written about
1727): the Hebrew verse with an English translation line by line, and the notes of the edition in Hebrew and
English. Part of [Open Seforim](https://openseforim.org/). Candidate issue:
[openseforim/candidates#1](https://github.com/openseforim/candidates/issues/1).

State on 11-Dec-2026: project set up; part 1 of 17 translated (the dedication, the story of the parable, the
speakers, the prologue); parts 2–17 (the four acts) are in translation. Reader: <https://openseforim.org/migdal-oz/>.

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

1. **The printed edition.** Who edited the edition that Project Ben-Yehuda typed (Berlin: Schocken, 1934), and
   whether the editor's own notes are in the public domain. The text and the notes of the manuscript, of Shadal and
   of Letteris are in the public domain.
2. **No scan compared yet.** Candidates: Leipzig 1837 (HathiTrust 000982530, 012479154); HebrewBooks 44071
   (edition not checked). Until then: no page numbers, no scan view, and typing faults are corrected only when
   they are certain from the Hebrew itself.
3. **Note calls.** In the typed text five note numbers were called two times (39, 159, 204, 211, 265), and some
   calls had left-over brackets. `CALL_FIXES` in `extract_hebrew.py` keeps each call at the line that its note
   explains. The five calls that were taken out may stand for notes that are missing from the typed text.
4. **Speaker headings** `הר:` (Act 4, scene 4) and `שם:` (Act 4, scene 5): most likely typing faults for `רם:`.
5. **Names.** The reader uses Shalom, Shelomit, Zifah, Ayah, Adah, Eri, Ram (not the forms of the English Bible:
   Shelomith, Ziphah, Aiah). The owner can change this in one place before the other parts are translated.
6. The introduction (`BACKGROUND.md`), the blog post and the Zenodo record are not started.
