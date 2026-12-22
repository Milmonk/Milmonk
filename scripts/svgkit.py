"""Small SVG writer: text as outlines, because GitHub shows images without web fonts."""
import io
import pathlib
import urllib.parse
import urllib.request

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT_DIR = pathlib.Path(__file__).resolve().parent / ".fonts"
OUT_DIR = ROOT / "assets"
FONT_BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_FILES = {  # B612 was drawn for Airbus cockpit displays (SIL OFL)
    "B612-Regular.ttf": "b612/B612-Regular.ttf",
    "B612-Bold.ttf": "b612/B612-Bold.ttf",
}

def fetch_fonts():
    FONT_DIR.mkdir(exist_ok=True)
    for name, path in FONT_FILES.items():
        target = FONT_DIR / name
        if not target.exists():
            urllib.request.urlretrieve(FONT_BASE + urllib.parse.quote(path), target)


class Face:
    """A font pinned to one style, able to shape text and hand out outlines."""

    def __init__(self, key, filename, axes=None):
        font = TTFont(FONT_DIR / filename)
        if axes:
            font = instancer.instantiateVariableFont(font, axes)
        buf = io.BytesIO()
        font.save(buf)
        data = buf.getvalue()
        self.key = key
        self.tt = TTFont(io.BytesIO(data))
        self.hb = hb.Font(hb.Face(data))
        self.upm = self.tt["head"].unitsPerEm
        self.glyphs = self.tt.getGlyphSet()

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf)
        return [(i.codepoint, p.x_advance, p.x_offset, p.y_offset)
                for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

    def outline(self, gid):
        pen = SVGPathPen(self.glyphs, ntos=lambda v: "%g" % round(v))
        self.glyphs[self.tt.getGlyphName(gid)].draw(pen)
        return pen.getCommands()

    def width(self, text, size, tracking=0.0):
        units = sum(adv + tracking * self.upm for _, adv, _, _ in self.shape(text))
        return (units - tracking * self.upm) * size / self.upm


def n(value):
    return "%g" % round(value, 2)


class SVG:
    def __init__(self, width, height, title):
        self.width, self.height, self.title = width, height, title
        self.defs, self.body, self.css = {}, [], ""

    def add(self, markup):
        self.body.append(markup)

    def text(self, face, string, x, y, size, fill, anchor="start", tracking=0.0, cls=None):
        """Draw outlined text with its baseline at (x, y); returns the width."""
        width = face.width(string, size, tracking)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        pen_x, uses = 0.0, []
        for gid, adv, dx, dy in face.shape(string):
            d = face.outline(gid)
            if d:
                ref = self.defs.setdefault((face.key, gid), (f"{face.key}{gid}", d))[0]
                pos = f' x="{n(pen_x + dx)}"' if pen_x + dx else ""
                pos += f' y="{n(dy)}"' if dy else ""
                uses.append(f'<use href="#{ref}"{pos}/>')
            pen_x += adv + tracking * face.upm
        k = size / face.upm
        attr = f' class="{cls}"' if cls else ""
        self.add(f'<g{attr} transform="translate({n(x)} {n(y)}) scale({k:.5f} {-k:.5f})" '
                 f'fill="{fill}">{"".join(uses)}</g>')
        return width

    def render(self):
        defs = "".join(f'<path id="{ref}" d="{d}"/>' for ref, d in self.defs.values())
        style = f"<style>{self.css}</style>" if self.css else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" '
                f'width="{self.width}" height="{self.height}" role="img">'
                f"<title>{self.title}</title>{style}<defs>{defs}</defs>{''.join(self.body)}</svg>\n")
