"""Build index.html from index.src.html: merge the player photos and the crest photo.

    python3 build.py && python3 brand/build_local.py
"""
import pathlib
here = pathlib.Path(__file__).resolve().parent
s = (here / "index.src.html").read_text(encoding="utf-8")
assert s.count("@@PH@@") == 1
ph = (here / "players/ph-script.html").read_text(encoding="utf-8").strip()
me = (here / "me/me-script.html").read_text(encoding="utf-8").strip()
(here / "index.html").write_text(s.replace("@@PH@@", ph + "\n" + me), encoding="utf-8")
print("wrote index.html")
