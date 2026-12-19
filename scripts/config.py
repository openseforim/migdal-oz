"""Settings of the Migdal Oz reader, used by build_site.py."""

SLUG = "migdal-oz"
TITLE_HE = "מגדל עוז"
BY_ID = 8443
# Anchors on the Project Ben-Yehuda page (read 11-Dec-2026): (act, scene) -> id. The page has anchors for the
# parts of the front matter and for the four acts, not for the scenes.
BY_ANCHORS = {(0, 1): 38, (0, 2): 54, (0, 3): 105, (1, 0): 177, (2, 0): 1357, (3, 0): 3162, (4, 0): 5134}
SCAN = ""          # no scan is compared yet: no page starts, no page links
PDF_OFFSET = 0

# number: (title, subtitle, first (act, scene), last (act, scene)). Act 0 is the front matter (scene 0 the
# dedication and the author's introduction, 1 the plot in prose, 2 the speakers, 3 the prologue); act 5 is the
# author's closing lines.
PARTS = {
    1: ("The dedication, the story of the parable, the speakers, the prologue",
        "Ramḥal's dedication of the play to Israel Benjamin Bassan on his wedding day; the story of the tower in "
        "prose; the list of the speakers; the Parable speaks the prologue",
        (0, 0), (0, 3)),
    2: ("Act 1, scene 1", "Shimei and Shalom", (1, 0), (1, 1)),
    3: ("Act 1, scenes 2–3", "Adah alone; King Ram, Zifah, Shelomit, Anah", (1, 2), (1, 3)),
    4: ("Act 1, scene 4", "Eri the sorcerer", (1, 4), (1, 4)),
    5: ("Act 2, scene 1", "Shimei, and then Adah", (2, 0), (2, 1)),
    6: ("Act 2, scene 2", "Zifah, Kabul, and then Ayah in hunting dress", (2, 2), (2, 2)),
    7: ("Act 2, scene 3", "Adah and Shelomit in Shelomit's garden", (2, 3), (2, 3)),
    8: ("Act 2, scene 4", "Eri, dressed as a poor man, seizes Adah; she leads him to the cave, and he falls into the pit", (2, 4), (2, 4)),
    9: ("Act 3, scene 1", "Shalom and Shimei, and then Shelomit", (3, 0), (3, 1)),
    10: ("Act 3, scene 2", "Shelomit, and then Adah", (3, 2), (3, 2)),
    11: ("Act 3, scenes 3–4", "Ram on his throne and his three wise men, and then Heman the seer: the king's dream; Bat-Shua and Adah", (3, 3), (3, 4)),
    12: ("Act 3, scenes 5–7", "Mishma and Ayah; Adah and Shalom; Zifah and Ayah in Zifah's house", (3, 5), (3, 7)),
    13: ("Act 4, scenes 1–2", "Bat-Shua brings the gift to Zifah and Ram; the king's army seizes Shelomit", (4, 0), (4, 2)),
    14: ("Act 4, scene 3", "Shalom, Shimei, and his three friends, Ezbon and Shuni among them", (4, 3), (4, 3)),
    15: ("Act 4, scene 4", "Shalom walks alone to the square of the city, and the echo answers him; Shelomit is brought out in fetters", (4, 4), (4, 4)),
    16: ("Act 4, scene 5", "Shalom bound in the square before Ram; Heman comes; Zifah is questioned", (4, 5), (4, 5)),
    17: ("Act 4, scenes 6–7, and the author's closing lines", "Adah and Shimei; the singers, and the last chorus; the author's closing lines", (4, 6), (5, 0)),
}
PLAN = ""

PAGES = {}

# Typing faults of the Project Ben-Yehuda text (wrong, right). Each must be found once.
FIXES = [
    ('"הר:"', '"הד:"'),   # Act 4, scene 4: the echo (hed), as notes 268 and 270 of the edition say
    ('"שם:"', '"רם:"'),   # Act 4, scene 5: Ram, as the Königsberg 1860 print has (p. 88)
]

ABOUT = """Moses Ḥayyim Luzzatto (Ramḥal; Padua 1707 – Acre 1746), the author of <i>Mesillat Yesharim</i>, wrote
<i>Migdal Oz</i> ("Tower of Strength"), also named <i>Tummat Yesharim</i> ("The Integrity of the Upright"), at about
twenty, as a wedding gift for Israel Benjamin Bassan, the son of his teacher Isaiah Bassan. It is a play in four
acts, in unrhymed Hebrew verse on the Italian pastoral model. Its story is a parable taken from the Midrash and the
Zohar: a king's daughter is promised to the man who finds the gate of a closed tower. Shalom finds it and tells no
one; Zifah finds it open and claims the prize. Luzzatto says in his dedication that the parable likens the Torah, and
the one who desires it, to a king's daughter hidden in a tower, who shows herself to her one lover. The play stayed in
manuscript until 1837."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Typed text:</b> <a href="https://benyehuda.org/read/8443">Project Ben-Yehuda, work 8443</a> (public domain),
with vowel points and 311 notes. By their content, the notes are those of the edition of S. Ginzburg (Tel Aviv: Dvir,
1927). The Project Ben-Yehuda page names as its source Ḥ. Schirmann's anthology of Hebrew poetry in Italy (Berlin:
Schocken, 1934). The text is not yet compared with a scan of the 1927 edition.</li>
<li><b>The notes of the edition</b> are given after the text in Hebrew and English, with their numbers. A small
number in the text is the call of such a note. The last note of the edition explains their marks: a note that ends
with "MS" (כ"י) is a correction from the manuscript or a note written in that manuscript (in the library of the
Jewish Theological Seminary, New York); "Shadal" and "ed. Delitzsch" mark the notes of S. D. Luzzatto, with additions
by M. Letteris, from the end of the first edition (ed. F. Delitzsch, Leipzig 1837); the other notes are the
editor's (Ginzburg). An addition in brackets signed "The editors" (המערכת) is by the editorial board of Dvir.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is one line of verse as the typed text has it; a line of verse that two speakers share has
a row for each speaker. The names of the speakers, the headings and the stage directions have rows of their own.
Ramḥal calls an act <i>ḥelek</i> ("part") and a scene <i>inyan</i> ("matter").</li>
<li><b>English.</b> Close to the Hebrew, line for line; the meter is not kept.</li>
<li><b>Biblical phrases.</b> The verse is built from phrases of the Bible. References in gray brackets identify them;
each was checked against the Hebrew text of the verse. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Quotation marks</b> at the start of a line are in the edition: they mark sayings and maxims.</li>
<li><b>Uncertain renderings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>"""

WORK = {"schema": 1, "slug": SLUG, "order": 27, "kind": "translation",
        "title": "Moses Ḥayyim Luzzatto, *Migdal Oz*", "short_title": "*Migdal Oz*",
        "title_he": TITLE_HE, "author": "Moses Ḥayyim Luzzatto (Ramḥal, 1707–1746)", "source_lang": "Hebrew",
        "status_label": "Complete · 4 acts, 2,829 rows of verse",
        "start": "part-01.html", "start_label": "The dedication",
        "summary": "Ramḥal's allegorical wedding play of the closed tower and the king's daughter: Hebrew verse with "
                   "an English translation line by line.",
        "base_edition": {"label": "Text from Project Ben-Yehuda (ed. S. Ginzburg, Tel Aviv: Dvir, 1927)",
                         "scan_url": "https://benyehuda.org/read/8443"},
        "method": "Line-aligned Hebrew and English, with the notes of the edition.",
        "cite": "Moses Ḥayyim Luzzatto, *Migdal Oz*, Hebrew text with English translation, ed. Ezra Brand. "
                "Open Seforim",
        "url": "https://openseforim.org/migdal-oz/", "repo": "https://github.com/openseforim/migdal-oz", "doi": "10.5281/zenodo.25419273",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

# --- the names and lines of the pages (read by the build kit's play builder, oskit.play) ---
SHORT = 'Luzzatto, Migdal Oz'
TITLE_HTML = 'Moses Ḥayyim Luzzatto, <i>Migdal Oz</i>'
SUBTITLE = 'Tower of Strength, or The Integrity of the Upright: a Hebrew play in verse, with an English translation line by line'
BACKGROUND_BLURB = 'Ramḥal and his wedding play: the author, the form, the plot, the parable and the editions'
ED_NOTE = 'note {n} of the edition'   # the name of one note of the edition
ED_HEAD = 'The notes of the edition'
# "About this text" of a part page; {n} is the number of verse lines
PART_ABOUT = """{n} rows of verse. One row is one line of verse; the names of the speakers and the stage directions
have rows of their own. References in <span class="ref">[gray brackets]</span> are the translator's identifications of
biblical phrases, each checked against the verse. <a class="warn" href="#notes">⚠</a> marks an uncertain rendering.
A small number is the call of a note of the edition (the notes of the manuscript, of S. D. Luzzatto and of the
editor), given at the end of the page in Hebrew and English. Quotation marks at the start of a line are in the
edition: they mark sayings."""
