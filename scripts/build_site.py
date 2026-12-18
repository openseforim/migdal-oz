"""Build the Migdal Oz reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 -I scripts/build_site.py              the whole reader
       py -3.13 -I scripts/build_site.py --show NN    print the Hebrew of part NN as the build sees it
       py -3.13 -I scripts/build_site.py --check NN   check part NN (counts, note calls, ⚠ marks); writes no file
       MAXPART=9 py -3.13 -I scripts/build_site.py    only parts 1-9 (while later parts are in translation)
The builder is in the build kit (openseforim/kit, module oskit.play: its first lines describe the files in data/
and the settings). The settings of this reader are in scripts/config.py.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402

FRONT = ["The dedication", "The story of the parable", "The speakers", "The prologue"]


class Builder(play.Builder):
    """This play has front matter (act 0), a prologue and the author's closing lines (act 5); no scan is compared."""

    def verse_label(self, h, n, page):
        where = f"Act {h['act']}, scene {h['scene']}" if 0 < h["act"] < 5 else "The prologue"
        return f"{where}, line {n}" + (f" (p. {page})" if page else "")

    def block_label(self, h, kind, page):
        return (f"Act {h['act']}, scene {h['scene']}, {kind}" if 0 < h["act"] < 5
                else ("The author's closing lines" if h["act"] else FRONT[h["scene"]]))


B = Builder(ROOT, C)
hebrew_blocks = B.hebrew_blocks

if __name__ == "__main__":
    B.run()
