#!/usr/bin/env python3
"""The moving words of the profile: the intro, the three areas, the result lines and the dividers.

    python scripts/words.py

Same packages as figures.py. Readers who switch animations off see the finished text.
"""
import math
import random
import re

import svgkit as kit
from svgkit import n
from figures import THEMES, W, mix, n4

RESULTS = {  # file name: (text, colour)
    "result-omninav": ("40 of 40 runs reached the goal", "green"),
    "result-flamingo": ("Translation won on all 4 metrics", "rose"),
    "result-narrative": ("From 69.25% to 77.75% accuracy", "rose"),
    "result-paysim": ("21% of the frauds, 51% of the money", "rose"),
}
STILL = ".still{display:none}@media(prefers-reduced-motion:reduce){.move{display:none}.still{display:inline}}"


def shade(t, name):
    """Amber is too pale for text on a white page."""
    return "#b36b00" if name == "amber" and not t["night"] else t[name]


def frames(face, string, size, start, step, leave, back):
    """(time, width) pairs of a line that is typed, rests, and is deleted again."""
    widths = [face.width(string[:i], size) for i in range(1, len(string) + 1)]
    widths[-1] += 2                             # room for the edge of the last letter
    out = [(start + i * step, w) for i, w in enumerate(widths)]
    out += [(leave + i * back, w) for i, w in enumerate(widths[-2::-2])]
    return out + [(out[-1][0] + back, 0)]


def animate(attribute, keys, total, shift=0):
    if keys[0][0] > 0:
        keys = [(0, 0)] + keys
    return (f'<animate attributeName="{attribute}" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
            f'keyTimes="{";".join(n4(k / total) for k, _ in keys)}" values="{";".join(n(v + shift) for _, v in keys)}"/>')


# ------------------------------------------------------------------- intro

def robot_scene(t, clock):
    halo = mix(t["page"], t["green"], .3)
    for_all = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" transform="rotate({r} {x + w / 2} {y + h / 2})"/>'
                      for x, y, w, h, r in ((52, 70, 34, 34, 0), (92, 1, 26, 34, 12), (142, 69, 44, 22, -14), (186, 12, 30, 30, 0),
                                            (226, 74, 24, 40, 8), (12, 14, 38, 18, 0)))
    road = "M14 122C36 126 30 60 64 56S112 62 122 96S180 114 194 92S222 58 240 56S276 46 288 22"
    drive = clock([(.02, 0), (.1, 0), (.8, 1), (1, 1)])
    return (f'<g fill="none" stroke="{halo}" stroke-width="9" stroke-linejoin="round">{for_all}</g><g fill="{t["faint"]}">{for_all}</g>'
            f'<circle cx="288" cy="22" r="7" fill="none" stroke="{t["amber"]}" stroke-width="3"/>'
            f'<path id="road" d="{road}" fill="none" stroke="{t["green"]}" stroke-width="2" stroke-dasharray="1 5" stroke-linecap="round"/>'
            f'<path d="{road}" pathLength="1" fill="none" stroke="{t["green"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1" '
            f'stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" {drive(lambda v: 1 - v)}/></path>'
            f'<g><path d="M0 0L26 -12A29 29 0 0 1 26 12Z" fill="{t["green"]}" opacity=".35"/><circle r="7.5" fill="{t["ink"]}"/>'
            f'<circle cx="3" r="2.4" fill="{t["green"]}"/>'
            f'<animateMotion rotate="auto" {drive(None)}><mpath href="#road"/></animateMotion></g>')


def photo_scene(t, clock):
    out = [f'<rect x="8" y="6" width="138" height="122" rx="5" fill="{t["ground"]}" stroke="{t["muted"]}" stroke-width="2"/>'
           f'<circle cx="118" cy="32" r="10" fill="{t["amber"]}"/>'
           f'<path d="M10 100H144M24 109H62M92 111H130M40 118H76" stroke="{mix(t["page"], t["muted"], .55)}" stroke-width="2" stroke-linecap="round"/>'
           f'<g fill="none" stroke="{t["rose"]}" stroke-linecap="round" stroke-linejoin="round">'
           f'<path d="M78 74V106M84 74L95 84L83 90" stroke-width="2.4"/>'
           f'<path d="M64 63C44 58 64 42 55 30C50 22 39 25 40 33" stroke-width="5.5"/></g>'
           f'<path d="M59 62C64 48 90 48 106 62C96 80 66 82 59 62Z" fill="{t["rose"]}"/>'
           f'<path d="M39.5 33L36.5 41" stroke="{t["ink"]}" stroke-width="4" stroke-linecap="round"/>']
    # the caption appears piece by piece, as a language model writes it
    x, y, i = 166, 26, 0
    for row in ((34, 58, 26), (48, 30, 40), (22, 66), (52, 34)):
        for w in row:
            on = clock([(0, 0), (.1 + i * .055, 1), (1, 1)], discrete=True)
            fill = t["rose"] if i in (1, 5) else t["faint"]
            out.append(f'<rect x="{x}" y="{y}" width="{w}" height="15" rx="3" fill="{fill}"><animate attributeName="opacity" {on(None)}/></rect>')
            x, i = x + w + 6, i + 1
        x, y = 166, y + 23
    return "".join(out)


def cloud_scene(t, clock):
    a = shade(t, "amber")
    out = [f'<path d="M108 56C86 56 84 28 108 26C110 2 146 -4 158 14C172 0 204 8 202 32C226 32 226 56 204 56Z" fill="{t["ground"]}" '
           f'stroke="{a}" stroke-width="2.6" stroke-linejoin="round"/>']
    for i, (x, bend) in enumerate(((44, 122), (156, 156), (268, 190))):
        way = f"M{x} 98C{x} 76 {bend} 84 {bend} 58"
        out.append(f'<path id="way{i}" d="{way}" fill="none" stroke="{t["muted"]}" stroke-width="1.6" stroke-dasharray="1 5" stroke-linecap="round"/>')
        for k in range(3):
            out.append(f'<circle r="3.4" fill="{a}"><animateMotion dur="1.8s" begin="{n(-k * .6 - i * .25)}s" repeatCount="indefinite">'
                       f'<mpath href="#way{i}"/></animateMotion></circle>')
    box = f'fill="{t["page"]}" stroke="{t["muted"]}" stroke-width="2"'
    out.append(f'<rect x="12" y="98" width="64" height="36" rx="4" {box}/><path d="M12 107H76" stroke="{t["muted"]}" stroke-width="2"/>'
               f'<path d="M20 116H48M20 124H60" stroke="{t["faint"]}" stroke-width="4" stroke-linecap="round"/>'
               f'<path d="M134 103V128C134 137 178 137 178 128V103" {box}/><ellipse cx="156" cy="103" rx="22" ry="6" {box}/>'
               f'<path d="M134 116C134 124 178 124 178 116" fill="none" stroke="{t["muted"]}" stroke-width="2"/>'
               f'<rect x="254" y="98" width="28" height="38" rx="5" {box}/><path d="M264 130H272" stroke="{t["muted"]}" stroke-width="2.4" stroke-linecap="round"/>'
               f'<path d="M261 108H275M261 116H271" stroke="{t["faint"]}" stroke-width="4" stroke-linecap="round"/>')
    return "".join(out)


def intro(t, F):
    lines = [("robots that find their way", "green", robot_scene), ("models that describe photos", "rose", photo_scene),
             ("apps that run in the cloud", "amber", cloud_scene)]
    slot, size, y = 6, 34, 104
    total = slot * len(lines)
    svg = kit.SVG(W, 156, "I work on " + ", ".join(text for text, _, _ in lines) + ".")
    svg.css = STILL
    svg.text(F["regular"], "I work on", 2, 58, 23, t["muted"])
    cursor = []
    for i, (text, color, scene) in enumerate(lines):
        start, fill = i * slot, shade(t, color)
        keys = frames(F["bold"], text, size, start + .35, .062, start + slot - .75, .035)
        cursor += keys

        def clock(points, discrete=False):
            """Timing within this line's slot, spread over the whole loop."""
            spread = [(0, points[0][1])] * (i > 0) + [((start + p * slot) / total, v) for p, v in points] + [(1, points[-1][1])] * (i < len(lines) - 1)
            if spread[0][0] > 0:
                spread.insert(0, (0, points[0][1]))
            head = f'dur="{total}s" repeatCount="indefinite" calcMode="{"discrete" if discrete else "linear"}" keyTimes="{";".join(n4(p) for p, _ in spread)}" '
            return lambda f: head + (f'values="{";".join(n4(f(v) if f else v) for _, v in spread)}"' if f or discrete
                                     else f'keyPoints="{";".join(n4(v) for _, v in spread)}"')

        svg.add(f'<clipPath id="line{i}"><rect y="{y - 36}" width="{W if i == 0 else 0}" height="50">{animate("width", keys, total, 2)}</rect></clipPath>')
        svg.add(f'<g class="move" clip-path="url(#line{i})">')
        svg.text(F["bold"], text, 2, y, size, fill)
        svg.add("</g>")
        if i == 0:
            svg.add('<g class="still">')
            svg.text(F["bold"], text, 2, y, size, fill)
            svg.add("</g>")
        fade = [(0, 0), (.05, 1), (.93, 1), (1, 0)]
        shown = clock(fade)
        svg.add(f'<g transform="translate({W - 306} 9)"><g opacity="{int(i == 0)}"{"" if i == 0 else " class=" + chr(34) + "move" + chr(34)}>'
                f'<animate attributeName="opacity" {shown(lambda v: v)}/>{scene(t, clock)}</g></g>')
    svg.add(f'<g class="move"><rect x="6" y="{y - 28}" width="3.5" height="35" fill="{t["ink"]}">{animate("x", cursor, total, 6)}'
            f'<animate attributeName="opacity" dur="1s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;.55" values="1;0"/></rect></g>')
    return svg


# ------------------------------------------------------------- three areas

def learning(t):
    """Points of two kinds; a boundary slides in between them until it separates them."""
    rnd, line, out = random.Random(11), lambda x: 47 - 20 * math.sin((x - 60) / 28), []
    while len(out) < 34:
        x, y = rnd.uniform(44, 216), rnd.uniform(8, 82)
        if abs(y - line(x)) > 9 and all(math.dist((x, y), q[:2]) > 11 for q in out):
            out.append((x, y, y < line(x)))
    curve = "M" + "L".join(f"{x} {n(line(x))}" for x in range(38, 223, 4))
    dots = "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="3.6" fill="{t["rose"] if up else mix(t["page"], t["muted"], .55)}"/>' for x, y, up in out)
    move = ('<animate attributeName="stroke-dashoffset" dur="9s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.3;.9;1" '
            'values="1.1;0;0;-1.1" keySplines=".4 0 .2 1;0 0 1 1;.4 0 .2 1"/>')
    return dots + (f'<path d="{curve}" pathLength="1" fill="none" stroke="{t["ink"]}" stroke-width="2.4" stroke-linecap="round" '
                   f'stroke-dasharray="1 1.2">{move}</path>')


def robotics(t):
    """The robot from above: four cameras that together see all the way round."""
    cone = f'M0 0L{n(38 * math.cos(math.radians(-40)))} {n(38 * math.sin(math.radians(-40)))}A38 38 0 0 1 {n(38 * math.cos(math.radians(40)))} {n(38 * math.sin(math.radians(40)))}Z'
    cones = "".join(f'<path d="{cone}" transform="rotate({a})" fill="{t["green"]}" opacity="{o}"/>' for a, o in ((0, .5), (90, .22), (180, .3), (270, .22)))
    lenses = "".join(f'<circle cx="8.5" r="2.6" transform="rotate({a})" fill="{t["green"]}"/>' for a in (0, 90, 180, 270))
    blocks = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{t["faint"]}"/>'
                     for x, y, w, h in ((44, 14, 26, 18), (58, 60, 22, 22), (188, 10, 22, 26), (180, 62, 34, 16)))
    spin = '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/>'
    return (f'{blocks}<g transform="translate(130 45)"><circle r="38" fill="none" stroke="{t["green"]}" stroke-width="1.4" stroke-dasharray="1 5" '
            f'stroke-linecap="round"/><g>{spin}{cones}<circle r="13" fill="{t["ink"]}"/>{lenses}</g></g>')


def web(t):
    """Database, server and browser, with data on its way to the reader."""
    a, box = shade(t, "amber"), f'fill="{t["page"]}" stroke="{t["muted"]}" stroke-width="2"'
    dots = "".join(f'<circle r="3.2" fill="{a}"><animateMotion dur="3.6s" begin="{n(-i * .9)}s" repeatCount="indefinite" path="M60 46H160"/></circle>' for i in range(4))
    bars = "".join(f'<rect x="{x}" y="{70 - h}" width="8" height="{h}" rx="1.5" fill="{a}" opacity="{o}"/>'
                   for x, h, o in ((168, 14, .55), (180, 24, .75), (192, 19, .65), (204, 32, 1)))
    return (f'<path d="M60 46H160" stroke="{t["muted"]}" stroke-width="1.6" stroke-dasharray="1 5" stroke-linecap="round"/>{dots}'
            f'<path d="M28 28V64C28 73 66 73 66 64V28" {box}/><ellipse cx="47" cy="28" rx="19" ry="6" {box}/>'
            f'<path d="M28 46C28 54 66 54 66 46" fill="none" stroke="{t["muted"]}" stroke-width="2"/>'
            f'<rect x="93" y="26" width="38" height="17" rx="3" {box}/><rect x="93" y="48" width="38" height="17" rx="3" {box}/>'
            f'<circle cx="101" cy="34.5" r="2.4" fill="{a}"/><circle cx="101" cy="56.5" r="2.4" fill="{a}"/>'
            f'<path d="M109 34.5H123M109 56.5H123" stroke="{t["faint"]}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<rect x="158" y="14" width="66" height="63" rx="5" {box}/><path d="M158 26H224" stroke="{t["muted"]}" stroke-width="2"/>'
            f'<circle cx="165" cy="20" r="1.8" fill="{t["muted"]}"/><circle cx="171.5" cy="20" r="1.8" fill="{t["muted"]}"/>{bars}')


def area(title, color, scene):
    def build(t, F):
        svg = kit.SVG(260, 122, title)
        svg.css, moving = STILL, scene(t)
        resting = re.sub(r"<circle[^>]*><animateMotion[^>]*/></circle>|<animate[^>]*/>", "", moving)
        svg.add(f'<g class="move">{moving}</g><g class="still">{resting}</g>')
        svg.text(F["bold"], title, 130, 114, 21, shade(t, color), anchor="middle")
        return svg
    return build


# ------------------------------------------------------------ result lines

def result(text, color):
    def build(t, F):
        total, size, x, y = 16, 19, 30, 21
        svg = kit.SVG(round(x + F["bold"].width(text, size)) + 8, 30, text)
        svg.css, fill = STILL, shade(t, color)
        keys = frames(F["bold"], text, size, .8, .055, total - 1, .03)
        done = .8 + len(text) * .055 + .8
        svg.add(f'<text y="{y}" font-size="18">🎯</text>')
        svg.text(F["bold"], text, x, y, size, t["muted"])       # always readable, the colour is typed over it
        svg.add(f'<clipPath id="typed"><rect x="{x - 1}" width="{svg.width}" height="30">{animate("width", keys, total)}</rect></clipPath>')
        for cls, clip in (("move", ' clip-path="url(#typed)"'), ("still", "")):
            svg.add(f'<g class="{cls}"{clip}>')
            svg.text(F["bold"], text, x, y, size, fill)
            svg.add("</g>")
        svg.add(f'<g class="move"><rect x="{x}" y="4" width="2.4" height="21" fill="{t["ink"]}" opacity="0">{animate("x", keys, total, x + 1)}'
                f'<animate attributeName="opacity" dur="{total}s" repeatCount="indefinite" calcMode="discrete" '
                f'keyTimes="0;{n4(done / total)}" values="1;0"/></rect></g>')
        return svg
    return build


# ---------------------------------------------------------------- dividers

def divider(t, F):
    svg = kit.SVG(W, 14, "")
    line = mix(t["page"], t["muted"], .6)
    for i, (a, b) in enumerate(((60, W / 2 - 30), (W / 2 + 30, W - 60))):
        near, far = (0, 1) if i == 0 else (1, 0)
        svg.add(f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{a}" x2="{b}" y1="0" y2="0"><stop stop-color="{line}" stop-opacity="{near}"/>'
                f'<stop offset="1" stop-color="{line}" stop-opacity="{far}"/></linearGradient>'
                f'<rect x="{a}" y="6.25" width="{b - a}" height="1.5" fill="url(#g{i})"/>')
    for dx, color in ((-14, "rose"), (0, "green"), (14, "amber")):
        svg.add(f'<circle cx="{W / 2 + dx}" cy="7" r="3" fill="{t[color]}"/>')
    return svg


def main():
    kit.fetch_fonts()
    faces = {"regular": kit.Face("r", "B612-Regular.ttf"), "bold": kit.Face("b", "B612-Bold.ttf")}
    pictures = {"intro": intro, "divider": divider, "area-learning": area("Machine learning", "rose", learning),
                "area-robotics": area("Robotics", "green", robotics), "area-web": area("Web and cloud", "amber", web),
                **{name: result(*args) for name, args in RESULTS.items()}}
    for name, build in pictures.items():
        for theme, tokens in THEMES.items():
            target = kit.OUT_DIR / f"{name}-{theme}.svg"
            target.write_text(build(tokens, faces).render(), encoding="utf-8")
        print(f"{name}  {target.stat().st_size / 1024:.0f} kB")


if __name__ == "__main__":
    main()
