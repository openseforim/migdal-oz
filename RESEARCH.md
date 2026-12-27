# *Migdal Oz*: source survey

Research of 11-Dec-2026 for the Open Seforim reader. Rule of this file: each fact has a source that was opened in
this session, with what was seen there. A fact that could not be opened is marked **not verified**. A fact taken
over from the survey of Ramḥal's other play (`..\maaseh-shimshon\RESEARCH.md`, 10-Dec-2026) is marked "verified in
the *Ma'aseh Shimshon* survey".

Sites that stopped the automated browser (no check was bypassed; a person can open them by hand):
HathiTrust page images and the HathiTrust catalogue pages (Cloudflare; "ERROR: 403 Access denied" in the page
viewer), Frankfurt's Visual Library ("Browser verification failed"), the Google Books API (HTTP 429). The HathiTrust
catalogue **API** (`catalog.hathitrust.org/api/volumes/...json`) did answer, and the records below come from it.

---

## 1. Which edition the typed text follows (question 1)

### 1.1 What Project Ben-Yehuda says

[Project Ben-Yehuda 8443](https://benyehuda.org/read/8443) (opened in the browser): "פרטי מהדורת מקור: ברלין: שוקן,
תרצ"ד, 1934"; breadcrumb and line "בתוך: מבחר השירה העברית באיטליה"; marked "נחלת הכלל". The collection page
[benyehuda.org/collections/13616](https://benyehuda.org/collections/13616) names the anthology: "מבחר השירה העברית
באיטליה", "בעריכת: חיים שירמן", "ברלין: שוקן; תרצ"ד 1934", "130 מתוך 132 פריטים מכותר זה הועלו למאגר". Under the
heading of Ramḥal it lists the three plays (*Ma'aseh Shimshon*, *Migdal Oz*, *La-Yesharim Tehillah*) and two poems.
Schirmann's introduction is there "מוגש ברשות" (by permission).

### 1.2 What the notes themselves show

From `data\ed_notes.he.json` (the 311 notes of the typed text):

- The editor signs as **"המסדר"** (note 311: "שאר ההערות הן של המסדר"; note 13: "כתב־היד שהוא כעת לנגד עיני
  המסדר"). He speaks in the first person ("ואולם בכה"י אשר לפנֵי", note 13; "ודעתי נוטה", note 36).
- A second hand signs **"המערכת"** (the editorial board) in brackets after the editor's note, often to disagree:
  notes 4, 6, 17, 59, 73, 81, 96, 100, 116, 117, 154, 197, 260, 305, 306 (17 notes contain the word, with 311).
  Note 6: "(ולדעתנו, נוסח דליטש מתוקן מזה של כתב־היד ... המערכת)". Note 81 knows several printed editions: "וכן בכל
  המהדורות הנדפסות", "ויש מהדורות". Note 59: "באשמת מסדר האותיות והמגיה לא הוכנס תקון נכון זה אל הפנים גם הפעם,
  ומצוה לתקן, המערכת" ("through the fault of the typesetter and the proofreader this correct emendation was not put
  into the text this time either").
- Note 3 compares the metre of *Migdal Oz* with that of *La-Yesharim Tehillah* ("שתי תנועות ויתד ... בכל חרוז
  ארוך"), and a note on the "monologue" compares *Migdal Oz* ("דרַמת־נעוריו") with *La-Yesharim Tehillah*
  ("בת־זקוניו"). So the editor worked on more than one of the plays.
- The same Project Ben-Yehuda collection page carries the notes of *Ma'aseh Shimshon*. Its first note (seen on the
  collection page) says that in Ramḥal's "two other dramas, *Migdal Oz* and *La-Yesharim Tehillah*, 'חלק' was put
  for act and 'ענין' for scene by the arrangers (על-ידי המסדרים)"; another uses the same words on the metre ("שתי
  תנועות ויתד בראש כל חרוז"). The *Ma'aseh Shimshon* notes are Ginzburg's 1927 notes and its text agrees with the
  1927 scan (verified in the *Ma'aseh Shimshon* survey, §4).

### 1.3 The Dvir 1927 edition of *Migdal Oz* exists and is on HathiTrust

HathiTrust catalogue API, record **009449138** (opened as JSON, MARC read):
- 245: "Migdal-ʻoz, o, Tumat yesharim / mi-maḥazot Mosheh Ḥayim Lutsaṭo ; yotse la-or mugah u-metuḳan ʻal-pi mekorot
  ṿe-khitve-yad be-tseruf mavo ṿe-heʻarot ʻal-yede Shimʻon Gintsburg." (= "corrected according to sources and
  manuscripts, with an introduction and notes, by Simon Ginzburg").
- 260: "Tel-Aviv : Devir, 787 [1927]". 300: "ix, 142 p. ; 20 cm". 500: "Vocalized text". 700: "Ginzburg, Simon,
  1890-1944".
- One item: **uc1.$b387192** (University of California), rights `pdus`, "Full view" (that is, full view in the
  United States).

HathiTrust record **000982528** (API): *Sefer ha-maḥazot*, "mekhunasim zot ha-paʻam ha-rishonah u-mugahim ʻal-pi
mekọrot ṿe-khitve-yad be-tseruf mavo ṿe-heʻarot, ʻal-yede Shimʻon Gintsburg", Tel Aviv: Hotsa'at "Devir", 687
[1927], xxiii, 270 p., vocalized; contents "1. Maʻaseh Shimshon -- 2. Migdal ʻoz -- 3. La-yesharim tehilah";
three items, all `pdus` "Full view": nyp.33433020371799, uc1.b4225304, mdp.39015024554951.

Ginzburg 1931 (archive.org, bibliography item 19, see §6) lists for *Migdal Oz*: "Tel-Aviv, 1927", Dvir, in two
editions, one separate and one together with items 18 and 20 (the other two plays).

The publisher's note in the 1927 *Ma'aseh Shimshon* is signed "מערכת דביר" and says that Dvir printed all three
plays in one volume and each play alone, with Ginzburg as editor (verified in the *Ma'aseh Shimshon* survey, §1.1).

### 1.4 Conclusion (strong inference, not yet checked against a scan)

The text and notes of Project Ben-Yehuda 8443 are almost certainly those of **S. Ginzburg's Dvir edition, Tel Aviv
1927** (separate volume ix+142 pp., or the same text in *Sefer ha-Maḥazot*, xxiii+270 pp.): "המסדר" = Ginzburg;
"המערכת" = the Dvir editorial board, who sign "מערכת דביר" in the sister volume. Reasons: the edition is "corrected
from sources and manuscripts" by Ginzburg (MARC); the manuscript is at the Jewish Theological Seminary, where
Ginzburg worked with Alexander Marx on Ramḥal's manuscripts (*Ma'aseh Shimshon* survey §1.1–1.2); the notes compare
the three plays; the sister play in the same Ben-Yehuda collection is Ginzburg 1927 word for word.

Whether the 1934 Schocken anthology really reprints the three whole plays with these notes (Project Ben-Yehuda
says so by placing them in that collection): **not verified**. No copy or table of contents of the 1934 anthology
was opened (Open Library [OL5639444W](https://openlibrary.org/works/OL5639444W): "Mivḥar ha-shirah ha-ʻivrit
be-Iṭalyah", Jefim Schirmann, 1934, no scan). Either way the notes are Ginzburg's and Dvir's of 1927.

**The words "this time either" in note 59** may mean that the error was already in an earlier printing (for
example the separate volume before the collected one, or the reverse). Open question; a scan settles it.

### 1.5 Copyright state

- Ginzburg: born 18-Nov-1890, died 12-Jan-1944 (Lexicon of Modern Hebrew Literature,
  [benyehuda.org/lexicon/01114.php](https://benyehuda.org/lexicon/01114.php), read through WebFetch: "בט״ז בטבת
  תש״ד, 12 בינואר 1944"; the page also says he edited "ספר המחזות לרמח״ל, על פי כתבי יד בצירוף מבוא והערות
  (תרפ״ז)"). HathiTrust's MARC gives 1890-1944.
- Published 1927, before 1931: HathiTrust marks both 1927 volumes `pdus` (public domain in the US).
- Project Ben-Yehuda marks the work "נחלת הכלל".
- Ginzburg died more than 70 years ago; the notes of "המערכת" are unsigned notes of a firm, published 99 years ago.
  The exact Israeli rule for each was **not checked** in this session; with the Ben-Yehuda mark and the HathiTrust
  `pdus` mark, publishing the notes looks safe, but that is a judgement, not a verified legal fact.

## 2. The manuscripts (question 2)

### 2.1 The JTS manuscript (the base of Ginzburg's text)

- Note 311: "[גוף המקור הוא בביבליותיקה של בית המדרש לרבנים בניו־יורק]".
- The notes call it "כה"י אשר לפנֵי" and say it has a separate leaf of corrections ("עלה־הגהות מיוחד", note 13).
  The notes written in it speak of "ידידי ... מאיר הלוי לטריס" (notes 111, 168, 196; "ידידי רמה"ל", 129, 305) and
  of "ידידי המשכיל והנבון כמ"ר יוסף אלמנצי" (note 116). Ginzburg guesses that the manuscript belonged to Shadal
  himself (note 116: "שכה"י שייך אולי לשדל גופו") and, in note 71, perhaps to Almanzi ("נוסח כה"י (של אלמנצי ?)").
  Note 36 quotes a note "of the copyist" (המעתיק) who had a still earlier manuscript before him ("בכ"י היה כתוב").
  So the JTS copy is not the autograph: it is a later copy with notes by a friend of Letteris and Almanzi.
- **Found 27-Dec-2026: JTS Ms. 1286, see §11.** The state of 11-Dec-2026 was: shelfmark, catalogue record and images: **not found**. Searches (English and Hebrew) gave no JTS record. The
  *Dizionario Biografico* (Treccani, §6) says only that many of Ramḥal's manuscript works were gathered by Ginzburg
  in the 1930s and are at the Jewish Theological Seminary. News reports in the search results (Times of Israel,
  Forward, Jewish News) speak of JTS selling a Ramḥal manuscript and a letter; they do not name *Migdal Oz*
  (seen in search extracts only; not opened).

### 2.2 The manuscript of the first edition (1837)

- HathiTrust record 000982530, MARC 246 (Latin title): "Migdal-oz; Drama quadripatitum nunc primum ex codice
  Italico editum cum commentariis Sam. Davidis Luzzatti et Meiri Letteris, additis prolegomenis uberrimis, quibus
  linguae poesisque neohebraicae historia illustratur, e codicillis Francisci Delitzschii". So: printed "for the
  first time from an Italian codex".
- Hebrew title page (HathiTrust uc1.a0001232776, seq 7; the owner downloaded the page and the coordinator read it):
  "יצא עתה ראשונה לאור כליל בהדרו, על פי כתב יד יקר כתוב בהגהה מדויקת מאד". The same words are in MARC 500 of
  record 000982530.
- Which manuscript, and where it is now: **not verified**. Ginzburg's note 13 says that "before Shadal there were
  two manuscripts".

### 2.3 The autograph

No source opened in this session names an autograph of *Migdal Oz* or its library. **Not found.**

## 3. Editions (question 3)

| Year | Edition | Seen at | Public domain? |
|---|---|---|---|
| 1837 | Leipzig, "be-otiyot Redelhaim shel ha-madpis Frider" (Lexicon: "דפוס פרידער ניעס"; Kestenbaum and HathiTrust 012479154: "Kuenzel"); first edition, ed. F. Delitzsch and M. Letteris, notes of S. D. Luzzatto; xliv, 4, 100 p. (with the Latin prolegomena) | HathiTrust MARC 000982530; [Kestenbaum lot 96-316](https://www.kestenbaum.net/auction/lot/Auction-96/096-316/) ("pp. xliv, 4, 100", "Introduction by Delitschz in Latin", biography and an additional title-page; "Vinograd, Leipzig 64"); Lexicon 02131 ("ליפסיא ... תקצ״ז 1837") | Yes |
| 1837 | The same, issue without the prolegomena, 100 p. | HathiTrust 012479154 ("Lipsiae: Kuenzel, 1837", 100 p.) and 100004634 ("Lipsae: Frider, 596 [1835 or 1836]", 100 p.; the date is a cataloguer's guess); Ginzburg 1931: "in two editions: one—with Prolegomena by Delitzsch, and one—without" | Yes |
| 1854 | Lvov (Lemberg), "shir ḥizayon la-ḥatunat Yiśraʾel Basan"; Ginzburg 1931: "Leopole, 1854 ... 102 pp." | HathiTrust 011562837 | Yes |
| 1850, 1863 | Lemberg 1850, Warsaw 1863 | Ginzburg 1931, item 19 (listed only) | Yes; not seen |
| 1860 | Königsberg, A. Rosbach, [5]621 = 1860; with Letteris's life of Ramḥal (*Toldot ... u-tekhunat melitsotav*) and notes "מאת חכמי לב"; Ginzburg 1931: "with preface by Letteris and notes by S. D. Luzzatto, XIV+104 pp"; HathiTrust: "xiv, 98 p." | [HebrewBooks 44071](https://hebrewbooks.org/44071) (title page read, see §4); HathiTrust 006630106 | Yes |
| 1862 | Lemberg, N. F. Poremba, 1862: title page says it reprints the notes "and the additions" as printed "בפעם הראשון בליפסיא שנת תקצ"ז" | [HebrewBooks 44072](https://hebrewbooks.org/44072) (catalogued there wrongly as Königsberg תרכב; title page read) | Yes |
| 1862/63 | Warsaw, "Bi-defus A. Ginz", [5]623, 144 p. | HathiTrust 011562828 | Yes |
| 1885 | Warsaw, [5]646 | HathiTrust 100540397 | Yes |
| 1927 | Tel Aviv: Dvir, ed. S. Ginzburg, separate volume, ix+142 p.; and in *Sefer ha-Maḥazot*, xxiii+270 p. | §1.3 | Published before 1931; Ginzburg d. 1944. See §1.5 |
| 1934 | In Schirmann, *Mivḥar ha-Shirah ha-Ivrit be-Italyah*, Berlin: Schocken (per Project Ben-Yehuda) | §1.1; contents **not verified** | Edition after 1931; Schirmann's own matter in copyright |
| 1949 | Jerusalem: Mosad ha-Rav Kook, [5]710, 202 p., 18 cm, "aḥarit davar me-et Yiśraʾel Zemorah" | [Penn catalogue 9924599433503681](https://find.library.upenn.edu/catalog/9924599433503681) | No (afterword by Zemorah) |
| 1972 | Jerusalem: Mosad Bialik, Sifriyat Dorot, ed. Jonah David ("ההדיר, הוסיף מבוא והערות") | Lexicon 02131 (WebFetch); EJ bibliography: "*Migdal Oz*. Critical edition with introduction and commentary (1972)" | No. Use for readings only |

- **Habermann**: no *Migdal Oz* edition by Habermann was found. The 1949 Mosad ha-Rav Kook volume has Zemorah's
  afterword (Habermann edited *Ma'aseh Shimshon* in the same series; *Ma'aseh Shimshon* survey §2.2).
- The JE "Drama, Hebrew" says "edited 100 years later by Franz Delitzsch, with notes by S. D. Luzzatto and M.
  Letteris (Leipsic, 1837)"; the JE "Luzzatto" says "edited by M. Letteris, and published with notes by S. D.
  Luzzatt[o]" (§6). Ginzburg 1931: "published for the first time ... by Delitzsch and Letteris", with Letteris's
  Hebrew preface, Delitzsch's Latin introduction and Shadal's notes.

## 4. Scans (question 4)

| Where | Edition | What was seen | Quality, access |
|---|---|---|---|
| HathiTrust **uc1.$b387192** (record 009449138) | **Dvir 1927, ed. Ginzburg: the edition the typed text follows** | API record only; page viewer gave 403 to the automated browser | `pdus`, full view in the US. **Not verified: owner to open** |
| HathiTrust nyp.33433020371799, uc1.b4225304, mdp.39015024554951 (record 000982528) | Dvir 1927, *Sefer ha-Maḥazot* (all three plays) | API record only | `pdus`, full view in the US. **Not verified: owner to open** |
| HathiTrust **uc1.a0001232776** (record 100004634) | Leipzig 1837 (issue of 100 p.) | Page viewer title: "Migdal-ʻoz : o tumat yesharim ... - Full View"; images 403 for the automated browser. The owner downloaded seq 7 (Hebrew title page; stamp "Public Domain, Google-digitized", original from the University of California); the coordinator read it (§2.2) | Full view (verified by the owner's download). Whole volume: **not verified: owner to open** |
| HathiTrust nyp.33433020371807, mdp.39015024554944 (record 000982530) | Leipzig 1837 with the Latin prolegomena (xliv, 4, 100 p.) | API record | `pd`, full view. Not opened |
| HathiTrust uc1.a0000682518 (record 012479154) | Leipzig 1837, 100 p. | API record | `pd`, full view. Not opened |
| [HebrewBooks 44071](https://hebrewbooks.org/44071) | **Königsberg 1860** (not 1837, not 1927) | Detail page: "קאניגסברג", "תרכ", 1860, 119 pages, source YIVO; PDF 3 MB. Viewer page 1 = title page: "יצא עתה ראשונה לאור כליל בהדרו, על פי כתב יד יקר כתוב בהגהה מדויקת מאד. ונלוו אליו הערות לבאר כל סתום ...", "קאניגסבערג", "שנת תרכ"א", "Königsberg. Gedruckt bei Albert Rosbach. 1860"; page 2 = Letteris's "תולדות הרב ... משה חיים לוצאטו ... ותכונת מליצותיו"; page 3 = p. IV of it | Grayscale, clear. Single pages open at `beta.hebrewbooks.org/pagefeed/hebrewbooks_org_44071_N.pdf` in the browser; WebFetch of a page PDF got 403. Whole PDF not downloaded |
| [HebrewBooks 44072](https://hebrewbooks.org/44072) | **Lemberg 1862** (HebrewBooks says Königsberg תרכב) | Title page: "Migdol Os", "Gedruckt bei N. F. Poremba in Lemberg 1862", "ההערות לבאר כל סתום והתוספות ... כמו שנדפס בפעם הראשון בליפסיא שנת תקצ"ז"; 108 pages | Grayscale, readable, spotted |
| archive.org | none | Advanced search (Luzzatto/Migdal/Tumat yesharim/מגדל עז) found no copy | — |
| Google Books | — | API returned HTTP 429 | **not verified** |
| NLI, Frankfurt | — | Frankfurt: "Browser verification failed"; NLI not tried (behind Cloudflare in the *Ma'aseh Shimshon* survey) | **not verified** |

No scan of the Dvir 1927 edition outside HathiTrust was found (HebrewBooks has the 1927 *Ma'aseh Shimshon*, 44075,
but not the 1927 *Migdal Oz*: the full author list "לוצאטו, משה חיים" on HebrewBooks, 57 titles, was read).

## 5. Other online texts (question 7)

- **Project Ben-Yehuda 8443**: §1.
- **Hebrew Wikisource**: no page for the play. The list of pages beginning "מגדל" has only the Mishneh Torah
  commentary *Migdal Oz* and "מגדל עוז (עמדן)"; a search for "תמת ישרים" finds only Proverbs 11:3 and commentaries.
- **Sefaria**: no text. Its name API gives "Migdal Oz" only as the Mishneh Torah commentary, and "Tummat Yesharim"
  gives nothing.
- **Daat**: not checked.

## 6. Translations (question 5)

- No translation of the play into any language was found: the Online Books Page list of Luzzatto's works
  ([link](https://onlinebooks.library.upenn.edu/webbin/who/Luzzatto%2c%20Moshe%20%26%23x1e24%3bayyim%2c%201707%2d1747))
  has only Hebrew editions of *Migdal Oz* (its German items are *Mesillat Yesharim*); the Lexicon page lists none; a
  web search found none.
- The 1837 Latin matter is Delitzsch's prolegomena (history of Neo-Hebrew language and poetry), not a translation
  (MARC 246; Kestenbaum). Whether the 1837 book has any Latin or German version of lines of the play: **not
  verified** (volume not opened).

## 7. Scholarship (question 6)

R = read (at least the part named), C = only seen cited.

### 7.1 The source of the parable

- **Ramḥal's own preface** (typed text, `source\m8443.txt`): "במדרש הקדוש קדוש מדבר, ידמה במשלו תורת ה' ואשר חפץ
  בה אל נערה בתולה, בת מלך היא ונעלמה בעיני כל חי, במגדל עוז אשר לה חביון חתום, אל אוהבה אחד תגלה ואיש בלתו לא
  ידעה. זאת לקחתי היום ותהי לי למוסדותי". He calls his source "the holy Midrash".
- **Zohar, Mishpatim (Sava de-Mishpatim)**, Sefaria text on disk
  (`corpora\sefaria\Kabbalah\Zohar.json`, `text["Mishpatim"][2][85]`, i.e. section 3, paragraph 86; inline mark
  "(צ"ה ע"א)"): "משל למה הדבר דומה, לרחימתא, דאיהי שפירתא בחיזו ... ואיהי טמירתא בטמירו גו היכלא דילה, ואית לה רחימא
  יחידאה ... הכי הוא מלה דאורייתא, לא אתגליאת, אלא לגבי רחימאה". This is the parable of the beloved hidden in her
  palace who shows herself only to her lover; Ramḥal makes her a king's daughter in a tower. Whether Ramḥal's
  "המדרש הקדוש" means this Zohar passage: likely, but no scholar opened in this session names the Zohar passage.
- **JE "Drama, Hebrew"** (R; R. Gottheil and M. Seligsohn per the *Ma'aseh Shimshon* survey): "as he says in his
  preface, he took the topic from the Midrash, where the Torah is compared to the young daughter of a king hidden in
  a stronghold, who shows herself only to her lover".
- **Treccani** (R): the plot rests on a Midrash that compares the search for the Torah to the search for a king's
  daughter shut in a tower.
- **EJ** (R) and Lexicon (R): "some critics think that the play is in fact a kabbalistic allegory" / "יש הסוברים, כי
  אין היא אלא אלגוריה קבלית". The critics are not named.

### 7.2 The Italian model (Guarini)

- **JE "Drama, Hebrew"** (R, opened in the browser): "He was chiefly inspired by Guarini's 'Pastor Fido'".
- **JE "Luzzatto"** (R, section on Moses Ḥayyim): "a wealth of pleasing imagery reminiscent of Guarini's 'Pastor
  Fido'"; "shows Latin and Italian as well as Biblical influence".
- **I. Abrahams, "Guarini and Luzzatto"**, *By-paths in Hebraic Bookland* (Philadelphia: JPS, 1920), pp. 122–128
  (R, [Gutenberg 70401](https://www.gutenberg.org/ebooks/70401), through WebFetch summary): Luzzatto took his whole
  dramatic inspiration from *Pastor fido*; compares *Migdal Oz* and *La-Yesharim Tehillah* with it in characters,
  scenes, style and metre; Luzzatto simplifies Guarini's plot into an allegory with Midrashic elements. Cited by
  Ginzburg 1931 (bibliography VI.a).
- **Ginzburg 1931**, ch. I, about p. 17 (R, archive.org OCR): "his imitating in one of his dramas, his Migdal Oz, the
  example of the Italian poet Guarini"; he "seems to have known Guarini by heart".
- **Treccani** (R): "influenza del *Pastor fido* di Battista Guarini (1589)"; also influenced by the pastoral drama of
  the time.
- **EJ** (R): "composed in the form of contemporary Italian pastoral drama". Lexicon (R): "במתכונת הדרמות
  הפאסטוראליות האיטלקיות".

### 7.3 Date and occasion

- Dedication (typed text): "שיר ממשל לכבוד המשכיל ונבון כמהח"ר ישראל בנימין, בן הרב ... ישעיהו באסאן ... ביום
  חתונתו"; the preface names the bride: "הבתולה הצנועה מרת טובה בת ... כמוהר"ר מנחם קראקוביה זצוק"ל", and calls the
  groom "דודי ורעי", "the son of my teacher" ("חסדי מורך אביו").
- **Israel Benjamin Bassan**: Penn subject heading "Basan, Yiśraʼel Binyamin ben Yeshaʻyahu, 1701-1790" (Penn record
  above). He is in Schirmann's anthology with a wedding poem ("שִׁיר נִשּׂוּאִן: עוֹטֶה כְסוּת קָרָה בְּבֵית
  הַחֹרֶף", Ben-Yehuda collection 13616). His father **Isaiah Bassan**: d. 1739, rabbi of Cento, Padua, Ferrara and
  Reggio Emilia; Ramḥal was his student, and he became "his friend and champion" ([Posen Library](https://www.posenlibrary.com/node/4395), R).
  The Posen page says Isaiah's son Israel printed some of his responsa.
- **"Uncle"**: JE "Drama, Hebrew" calls the groom "his uncle Israel Basan"; JE "Luzzatto" and Treccani call him a
  friend, "figlio del Bassani". Ramḥal's word "דודי" can mean "my friend" or "my uncle"; the "uncle" reading is not
  supported by any other source seen. Treat as an error of the JE.
- **Date**: Ginzburg 1931, bibliography item 19: "Idyllic drama, in 4 acts, written in Padua 1727". JE "Luzzatto": "In
  the same year [1727] or somewhat later". Treccani: completed in 1727. EJ: "written while he was still in Italy".
  Ginzburg 1931, ch. I, about p. 23: "the wedding of a son of Bassan's and a dear friend of Luzzatto's". The
  wedding's own date: **not found**.

### 7.4 Verse form

- Ginzburg's note 3 (typed text): the metre of *Migdal Oz* is that each line begins with "two vowels and a peg"
  (שתי תנועות ויתד), and again in each long line, "חוק ולא יעבור", a tax Ramḥal paid in his youth to the Spanish
  (Sephardi) metres. Ginzburg's *Ma'aseh Shimshon* note says the same of the two later plays.
- Abrahams (above): a metre similar to Guarini's. No study of the rhyme of *Migdal Oz* was opened.

### 7.5 Reception

- EJ (R): "Luzzatto's works, especially *Migdal Oz*, exercised a strong influence on Haskalah literature, especially
  its poetry and drama". Ginzburg 1931 (about p. 24): "with it modern Hebrew literature really opens"; Delitzsch
  "deservedly praised" it (about p. 23). JE "Drama, Hebrew" names Bresselau and Romanelli as imitators of Luzzatto
  (without naming *Migdal Oz*).
- Lexicon (R): "הגדול והחשוב במחזותיו". Ḥ. Schirmann, "המחזות של משה-חיים לוצאטו", in his *Le-Toldot ha-Shirah
  ve-ha-Drama ha-Ivrit* (Jerusalem: Mosad Bialik, 1979), vol. 2, pp. 161–175 (C, Lexicon bibliography). Y. David,
  *Moses Hayyim Luzzatto's Plays*, a comparative study (1972) (C, EJ).

### 7.6 Other

- **Ginzburg 1931**, *The Life and Works of Moses Hayyim Luzzatto* (Philadelphia: JPS), archive.org
  [IA41547306_0036](https://archive.org/details/IA41547306_0036) (R through WebFetch, OCR): item 19 as above;
  editions §3. Verified also in the *Ma'aseh Shimshon* survey.
- **Ginzburg 1927 introduction to *Migdal Oz*** (ix pp. of the separate volume): **not seen**. It should be the
  chapter on this play of the introduction to *Sefer ha-Maḥazot* (the publisher's note of 1927 says each separate
  play carries its own chapter; *Ma'aseh Shimshon* survey §1.1).
- **Delitzsch**, *Zur Geschichte der jüdischen Poësie* (cited by the JE as "l.c. p. 92" on Luzzatto's language) and
  his 1837 prolegomena: C only.

## 8. Open questions / not found

1. A scan of the Dvir 1927 *Migdal Oz* (HathiTrust uc1.$b387192, or *Sefer ha-Maḥazot*) must confirm §1.4: that the
   typed text and the 311 notes are that edition, that "המערכת" is in it, and its page numbers. Also: Ginzburg's
   introduction to the play (pp. I–IX).
2. Does the 1934 Schocken anthology really carry all three plays with Ginzburg's notes, or did Project Ben-Yehuda put
   the 1927 texts under that collection? (Open a copy or its table of contents.)
3. The JTS manuscript: shelfmark, catalogue record, images. **Answered 27-Dec-2026: Ms. 1286, see §11.**
4. The manuscript of the 1837 edition ("codex Italicus"), and the autograph: not found.
5. The two "missing" notes and the duplicated calls (README point 3): settled only by the 1927 scan.
6. The meaning of "גם הפעם" in note 59 (an earlier printing?).
7. Translations: none found.
8. Daat; Google Books; NLI; Frankfurt: not checked or blocked.

## 9. What this changes for the reader

- **Name of the base edition**: "S. Ginzburg's edition (Tel Aviv: Dvir, 1927), as typed by Project Ben-Yehuda
  (which names Schirmann's anthology, Berlin: Schocken, 1934, as its source)". Change it only after a look at the
  1927 scan; until then "probably Ginzburg 1927" is the honest label.
- **"The editor"** in the index text and README = S. Ginzburg ("המסדר"); "המערכת" = the Dvir editorial board. The
  notes signed "המערכת" are not Ginzburg's and should be marked as such in the English.
- **Best scan to compare**: HathiTrust uc1.$b387192 (Dvir 1927, the same edition; US full view). Second: Leipzig 1837,
  uc1.a0001232776 or nyp.33433020371807 (the edition the "הוצ' ד'" notes compare with). HebrewBooks 44071 is
  Königsberg 1860 and is useful only as a third witness.
- **Publishing the notes**: published 1927, editor died 1944, `pdus` at HathiTrust, "נחלת הכלל" at Ben-Yehuda: the
  English translation of the notes can stay published. (Israeli rule not checked in this session.)
- **Index text**: "Luzzatto says in his introduction that the tower is the Torah and the one who enters it is the
  scholar" goes beyond the preface, which says the Midrash compares "the Torah and the one who desires it" to a
  hidden king's daughter who shows herself to her one lover. "Taken from the Midrash and the Zohar" is fair (Ramḥal:
  "the holy Midrash"; the passage is in the Zohar, Mishpatim), but no scholar opened here names the Zohar.
- **Death year**: the index says "Acre 1746" (EJ, Treccani 6-May-1746); the JE gives 6-May-1747. Keep 1746 and do not
  change it from the JE alone.

## 10. What the GPT search added (11-Dec-2026)

The owner ran `GPT-SEARCH-PROMPT.md`; the answer is in `GPT-SEARCH-ANSWER.md`. Each item below says whether it was
opened again in this session.

**Verified here (page opened in the browser, text read):**

- **The Zohar source is named in print.** F. Lachower, "משל ה'מגדל'" ([Ben-Yehuda 53293](https://benyehuda.org/read/53293)):
  "המשל הזה אינו נמצא במדרש, אבל נמצא ב'מדרש קדוש', כמו שיש וכינו את הזהר ... (זהר משפטים, דף צ"ט, ע"א)"; he reads
  the play as part of Luzzatto's "war for the Kabbalah", with a hero of "the hidden Torah". And "בשער המגדל"
  ([Ben-Yehuda 52650](https://benyehuda.org/read/52650); in *Al Gevul ha-Yashan ve-ha-Ḥadash*, Jerusalem: Mosad
  Bialik, 1951, per GPT): Luzzatto calls the Zohar "מדרש קדוש" in another place too, and his circle's rules use the
  same name; a note gives "זהר ח"ב, דף צ"ט ע"א". This settles §7.1. (The Sefaria file has the mark "(צ"ה ע"א)" inside
  the paragraph; Lachower's leaf, 99a, is the reference to give.)
- **Date.** Lachower, "בשער המגדל", note: the date cannot be fixed while the wedding date is unknown, but the play
  was written "בין שנת תפ"ו לשנת תפ"ט" (1726–1729): the dedication adds זצוק"ל to the name of the bride's father,
  who died in 5486 (Luzzatto's printed elegy, Venice 5486), and a letter of Luzzatto to Isaiah Bassan of 26 Tevet
  5490 is glad about the circumcision of his son's child. So "1727" (Ginzburg) is approximate. Lachower calls the
  groom "רעו של רמח"ל" (his friend).
- **Two manuscripts in 1837.** S. D. Luzzatto, letters to M. Letteris ([Ben-Yehuda 57091](https://benyehuda.org/read/57091)).
  (a) Postscript of a letter of Adar I 5597: Luzzatto has in manuscript "ס' מגדל עוז כעין לישרים תהלה"; two years
  before, a bookseller, "אליעזר שמו וכנויו I. Cohen", brought it to Shadal, who corrected the copying errors, added
  the vowel points and wrote "כשמנים הערות"; he kept no copy; Cohen later sold it to a bookseller in Pressburg or
  Pest. Shadal asks Letteris to find it and print it. (b) A later letter (GPT: 17 Sivan 5597, 20-Jun-1837): Shadal
  did his first work "בשבעה ימים", and now "העתק אחר מס' מגדל עוז מצאתי ביד הרופא דא לא וולטא ממנטובה, ואני משיב יד
  עליו להגיהו". This agrees with Ginzburg's note 13 ("לפני שד"ל היו שני כתבי־יד").
- **The Königsberg 1860 scan** (HebrewBooks 44071; the owner downloaded the PDF; stored as
  `D:\Claude\judaica\openseforim-scans\scans\ramhal-migdal-oz\koenigsberg-1860-hebrewbooks-44071.pdf`, 119
  PDF pages). Seen: title page; Letteris's life of Luzzatto from PDF p. 2; the list of speakers (PDF p. 15); the
  prologue (PDF p. 16 = printed p. 1); Act 1 scene 1 from printed p. 2. It has the Delitzsch text: the prologue ends
  "נְוַת צִדְקֶךָ" (the reading that Ginzburg's note 6 gives for "הוצאת דליטש"). The list of speakers has only "בן המלך
  ענמים" (no "אגמים"), groups Bukki, Uzzi and Assir as "שלשת חכמי המלך" and Shimei, Ezbon and Shuni as "שלשת רעי
  שלום", and ends with "חבר שרים" (without points). The notes are numbered from 1 at the foot of the page.

**Leads from GPT, not opened here:**

- **Vienna, Cod. Hebr. 103** (Goldenthal's 1851 catalogue of the Hofbibliothek, no. 103): a copy of *Migdal Oz*
  (to fol. 68v) with notes in Shadal's hand, and *La-Yesharim Tehillah* copied from print. A candidate for the copy
  of I. Cohen above. The Frankfurt page of the catalogue has a bot check: owner to open.
- **Translated excerpts.** A. B. Rhine, "The Secular Hebrew Poetry of Italy", *JQR* n.s. 2 (1911), 25–53, at 34–35
  (free English verse; [JSTOR](https://www.jstor.org/stable/1451090): bot check here). A French selection by André
  Neher in R. Neher-Bernheim, *Histoire juive, faits et documents*, vol. 1 (Paris 1971), 185–188 (from Neher's
  bibliography; the page range is doubtful). No complete translation.
- **Scholarship.** S. J. Sierra, "The Literary Influence of G. B. Guarini's *Pastor Fido* on M. H. Luzzatto's
  *Migdal Oz*", *JQR* n.s. 50 (1960), 241–255, 319–337. Y. David in *Ha-Sifrut* 1 (1969), 569–576. N. Tamir-Ghez in
  *Ha-Sifrut* 30–31 (1981), 95–100. A. J. Band, *AJS Review* 13 (1988). Lachower on Mapu's *Ahavat Zion* and
  *Migdal Oz*. A. S. Isaacs (1878), appendix "Luzzatto and Guarini" (Fleischer's review of 1839).
- **A wedding broadside** for the same couple, Mantua, about 1727–1729 (Kedem auction listing).
- **The 1927 edition:** Google Books id `6kJBAQAAIAAJ` is a record without pages. HathiTrust shows the 1927 volumes
  as "search only" outside the United States (seen by the owner, 11-Dec-2026). No scan that opens here is known.
- **Schirmann 1934:** GPT's evidence is the Project Ben-Yehuda transcription itself, not the printed book. Still
  not verified.
- **JTS manuscript:** no shelfmark found by GPT either (found 27-Dec-2026, §11).

## 11. The JTS manuscript is Ms. 1286 (27-Dec-2026)

Lead: an email of Baal Shem Tov House Press (baalshemtovhouse.com). Checked here on the NLI's PDF of the microfilm, which the
owner downloaded (`openseforim-scans/scans/ramhal-migdal-oz/jts-ms-1286_nli-ktiv_990001032520205171.pdf`, 89 pages;
[NLI record](https://www.nli.org.il/en/manuscripts/NNL_ALEPH990001032520205171/NLI)).

- The film card (PDF p. 2) reads: M. C. Luzzatto, "מגדל עז או תמת ישרים", No. 1286, Acc. 9903, filmed for the Jewish
  Theological Seminary of America.
- **It is the manuscript that Ginzburg used.** The leaf of corrections is there ("Corrigenda in מגדל עז", PDF pp. 5–7; his
  note 13). The note at the foot of fol. 43r (PDF p. 50) is his note 196, with "וידידי רמה"ל". The five lines of his note 211,
  missing in Delitzsch's edition, are on fol. 47r (PDF p. 54) and in the corrigenda (p. 53, l. 24).
- The press names Shadal as the author of the notes in the manuscript. Ginzburg only guesses that the manuscript was his
  (note 116). Not checked here.
- The press also compared Vienna, Cod. hebr. 103 (§10), and gives its
  [NLI record](https://www.nli.org.il/en/manuscripts/NNL_ALEPH990001706840205171/NLI) (not opened here).
- Our text is not yet compared with this manuscript.
