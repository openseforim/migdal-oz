"""Split the Project Ben-Yehuda text of Migdal Oz (source/m8443.txt) into blocks and lines.

Usage: py -3.13 scripts/extract_hebrew.py            writes data/he_all.json, data/ed_notes.he.json; prints sizes
       py -3.13 scripts/extract_hebrew.py --show 1 4  prints act 1 scene 4 with line numbers

"act" and "scene" are the reader's words for Ramḥal's ḥelek and inyan. Act 0 is the front matter:
  scene 0  title, dedication, the author's introduction      scene 1  "the gist of the parable" (the plot in prose)
  scene 2  the list of speakers                              scene 3  the prologue ("the Parable speaks")
Act 5 is the author's closing lines after the play.

Block kinds:
  title   a title or a heading of the front matter   cast    one name of the list of speakers
  prose   a paragraph of prose                       act     "חלק ראשון"
  scene   "ענין א"                                   speaker a speaker's name
  stage   a stage direction                          verse   the lines of one speech
The note calls (digits after a word) are taken out of the lines; "calls" keeps [line index, note number].
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "source" / "m8443.txt"
NIQ = re.compile("[\u05b0-\u05bd\u05bf-\u05c7]")   # vowel points; not the maqaf (U+05BE)
CALL = re.compile(r"\s?(\d+)")
ACTS = {"ראשון": 1, "שני": 2, "שלישי": 3, "רביעי": 4}
ORD = "אבגדהוזחטי"
END_MARK = "את הטקסט[ים] לעיל"

# Faults of the note calls in the typed text (read 11-Dec-2026). Five numbers are called two times, and some calls
# have left-over brackets. The call is kept at the line that its note explains; the other call is taken out.
# What the five calls that are taken out stood for is not known (to compare with the print).
CALL_FIXES = [
    ("[*39]", ""),            # at "ממי תהום"; note 39 explains "על נפש", two lines on
    ("; [70", "; 70"),
    ("; 159\n", ";\n"),       # at "אבדה"; note 159 explains "עתה", later in the scene
    ("! [^204", "!"),         # at "למנוס מות"; note 204 explains "תמותת"
    (".[^211", "."),          # at "הנני מת עתה"; note 211 explains "ומה אמרתי"
    ("{265]", " 265"),        # note 265: the talk of Shalom and his three friends
    (".265 -", ". -"),        # at "רחמים וחסד"
]

# Speaker headings that the typed text lacks (Act 2, scene 3). The Königsberg 1860 print (pp. 34-35) has them.
# (first words of the line, without vowel points; heading to put before it)
HEADING_FIXES = [
    ("ראי נשבעת", "עדה:"),
    ("לו נודעה כזאת", "שלומית:"),
]


def clean(line):
    calls = [int(m.group(1)) for m in CALL.finditer(line)]
    line = CALL.sub("", line)
    line = re.sub(r"\s+([,.;:!?])", r"\1", line)
    return re.sub(r"\s+", " ", line).strip(), calls


def raw_lines():
    text = SRC.read_text(encoding="utf-8")
    for wrong, right in CALL_FIXES:
        if text.count(wrong) != 1:
            sys.exit(f"call fix not found once: {wrong}")
        text = text.replace(wrong, right)
    raw = text.split("\n")
    for start, heading in HEADING_FIXES:
        hits = [i for i, l in enumerate(raw) if NIQ.sub("", l).strip().startswith(start)]
        if len(hits) != 1:
            sys.exit(f"heading fix not found once: {start}")
        raw.insert(hits[0], heading)
    end = next(i for i, l in enumerate(raw) if "↩" in l)
    return [l.strip() for l in raw[:end]]


def parse():
    blocks, act, scene, cur = [], 0, 0, None
    names = set()

    def add(kind, text):
        nonlocal cur
        text, calls = clean(text)
        blocks.append({"kind": kind, "act": act, "scene": scene, "lines": [text], "calls": [[0, c] for c in calls]})
        cur = None

    def verse(text):
        nonlocal cur
        text, calls = clean(text)
        if cur is None:
            cur = {"kind": "verse", "act": act, "scene": scene, "lines": [], "calls": []}
            blocks.append(cur)
        cur["calls"] += [[len(cur["lines"]), c] for c in calls]
        cur["lines"].append(text)

    open_stage = None
    tail_done = False
    after_scene = False   # between a scene heading and its first speaker: the list of who is on stage
    for l in raw_lines():
        if not l:
            continue
        if act == 0 and scene < 3:                      # the front matter in prose
            if not blocks:
                add("title", l)
            elif l == "פתשגן המשל":
                scene = 1
                add("title", l)
            elif l.startswith("ואלה שמות"):
                scene = 2
                add("title", l)
            elif l == "מבוא המשל":
                scene = 3
                add("title", l)
            elif scene == 2:
                add("cast", l)
                names.add(NIQ.sub("", clean(l)[0]).split(",")[0].strip())
            else:
                add("prose", l)
            continue
        m = re.match(r"^חלק (\S+)$", l)
        if m and m.group(1) in ACTS:
            act, scene = ACTS[m.group(1)], 0
            add("act", l)
            continue
        m = re.match(r"^ענין ([א-י])$", l)
        if m:
            scene = ORD.index(m.group(1)) + 1
            add("scene", l)
            after_scene = True
            continue
        if re.fullmatch(r"[–—-]+", l):                  # the rule before the author's closing lines
            act, scene = 5, 0
            continue
        if act == 5:
            if tail_done:        # two broken pieces of the notes, left in the typed text after the heading
                continue
            add("prose", l)
            tail_done = l.startswith("הֶעָרוֹת")   # "Notes to the play": the heading of the notes, with the call of note 311
            continue
        bare = clean(l)[0]
        letters = len(re.findall("[\u05d0-\u05ea]", l))
        pointed = len(NIQ.findall(l)) > 0.3 * max(letters, 1)   # a stage direction can have a few points
        if open_stage is not None:                       # a stage direction that runs over more than one row
            open_stage["lines"][0] += " " + bare
            if ")" in l:
                open_stage = None
            continue
        if not pointed and (bare.endswith(":") or bare in names or bare == "המשל מדבר"):
            add("speaker", l)
            after_scene = False
            continue
        if l.startswith("(") and not pointed:
            add("stage", l)
            if ")" not in l:
                open_stage = blocks[-1]
            continue
        if after_scene and not pointed:
            add("stage", l)
            continue
        verse(l)                                         # also the few verse lines typed without vowel points
    return blocks


def editor_notes():
    """The notes at the end of the typed text: each ends with the mark of a return link."""
    raw = SRC.read_text(encoding="utf-8").split("\n")
    first = next(i for i, l in enumerate(raw) if "↩" in l)
    body = "\n".join(raw[first:])
    body = body[:body.index(END_MARK)]
    notes = [re.sub(r"\s+", " ", n.replace("&nbsp;", " ")).strip() for n in body.split("↩︎")]
    return {str(i + 1): n for i, n in enumerate(n for n in notes if n)}


def main():
    blocks = parse()
    notes = editor_notes()
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "ed_notes.he.json").write_text(json.dumps(notes, ensure_ascii=False, indent=1), encoding="utf-8")
    calls = [c for b in blocks for _, c in b["calls"]]
    print(f"notes: {len(notes)}; calls in the text: {len(calls)}, highest {max(calls)}")
    missing = sorted(set(range(1, len(notes) + 1)) - set(calls))
    twice = sorted({c for c in calls if calls.count(c) > 1})
    print(f"numbers with no call: {missing}; calls used twice: {twice}; calls in order: {calls == sorted(calls)}")
    if "--show" in sys.argv:
        i = sys.argv.index("--show")
        a, s = int(sys.argv[i + 1]), int(sys.argv[i + 2])
        n = 0
        for b in blocks:
            if (b["act"], b["scene"]) != (a, s):
                continue
            print(f"--- {b['kind']}" + (f"  calls {b['calls']}" if b["calls"] else ""))
            for t in b["lines"]:
                n += 1
                print(f"{n:4d} {t}")
        return
    (ROOT / "data" / "he_all.json").write_text(json.dumps(blocks, ensure_ascii=False, indent=1), encoding="utf-8")
    size = {}
    for b in blocks:
        d = size.setdefault((b["act"], b["scene"]), {"verse": 0, "other": 0, "letters": 0, "calls": 0})
        d["verse" if b["kind"] == "verse" else "other"] += len(b["lines"])
        d["letters"] += sum(len(re.sub(r"[^א-ת]", "", t)) for t in b["lines"])
        d["calls"] += len(b["calls"])
    tv = to = tl = 0
    for (a, s), d in size.items():
        print(f"act {a} scene {s}: {d['verse']:4d} verse lines, {d['other']:3d} other rows, {d['letters']:6d} letters, "
              f"{d['calls']:3d} notes")
        tv += d["verse"]; to += d["other"]; tl += d["letters"]
    print(f"total: {tv} verse lines, {to} other rows, {tl} letters, {len(blocks)} blocks")
    odd = [b["lines"][0] for b in blocks if b["kind"] == "speaker"]
    print("speakers:", sorted(set(odd)))
    print("verse lines without vowel points:", [t for b in blocks if b["kind"] == "verse" for t in b["lines"] if not NIQ.search(t)])
    print("stage:", [b["lines"][0] for b in blocks if b["kind"] == "stage"])


if __name__ == "__main__":
    main()
