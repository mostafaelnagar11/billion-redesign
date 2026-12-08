"""Build a local-only branded copy of the Billion mock-up.

Reads ../index.html (the published, unbranded page) and writes
../index-embabi.html with the studio logo added: a launch splash,
the logo next to the game wordmark on the card deal screen, and in
the page header. Run again after any change to index.html:

    python3 brand/build_local.py

The branded copy is for showing the studio; it is not published.
"""
import base64
import pathlib

here = pathlib.Path(__file__).resolve().parent
src = here.parent / "index.html"
out = here.parent / "index-embabi.html"
logo = "data:image/jpeg;base64," + base64.b64encode((here / "logo-360.jpg").read_bytes()).decode()

s = src.read_text(encoding="utf-8")


def rep(old, new):
    global s
    if s.count(old) != 1:
        raise SystemExit(f"build_local: expected one match for {old[:60]!r}")
    s = s.replace(old, new)


css = """
.blogo{display:block;flex:none;aspect-ratio:420/387;background:url(LOGO) center/contain no-repeat;-webkit-mask-image:radial-gradient(ellipse 72% 72% at 50% 50%,#000 74%,transparent);mask-image:radial-gradient(ellipse 72% 72% at 50% 50%,#000 74%,transparent)}
.brandrow{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:-4px}
.brandrow .blogo{height:64px;width:69px}
.brandrow .logo{margin:0}
.top>div:first-child{display:flex;align-items:center;gap:14px}
.top .blogo{height:64px;width:69px}
.hand6 .k{aspect-ratio:5/8.2}
.splash{position:absolute;inset:0;z-index:20;display:grid;place-items:center;background:radial-gradient(circle at 50% 50%,#123a7a,#060f24 70%);animation:spl 2s forwards;pointer-events:none}
.splash .blogo{width:270px;height:249px}
@keyframes spl{0%,72%{opacity:1}100%{opacity:0;visibility:hidden}}
@media(prefers-reduced-motion:reduce){.splash{display:none}}
</style>"""
rep("</style>", css.replace("LOGO", logo))
rep("<title>Billion Studio Redesign</title>", "<title>Billion, Embabi Games</title>")
rep('<div class="logo"><b>BILLION</b><span>المليار</span><i></i></div>',
    f'<div class="brandrow"><span class="blogo" role="img" aria-label="Embabi Games"></span><div class="logo"><b>BILLION</b><span>المليار</span><i></i></div></div>')
rep('<div><h1>Billion, studio edition</h1>',
    f'<div><span class="blogo" role="img" aria-label="Embabi Games"></span><div><h1>Billion, studio edition</h1>')
rep('Tap through a live round.</p></div>', 'Tap through a live round.</p></div></div>')
rep('<div class="status">', f'<div class="splash"><span class="blogo"></span></div>\n      <div class="status">')

out.write_text(s, encoding="utf-8")
print(f"wrote {out.name} ({len(s) // 1024} KB)")
