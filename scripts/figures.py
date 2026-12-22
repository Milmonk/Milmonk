#!/usr/bin/env python3
"""Project pictures for the profile README, each drawn from the project's own data.

    pip install fonttools uharfbuzz
    python scripts/figures.py
"""
import json
import math
import random

import svgkit as kit
from svgkit import n

W, SIDE_W = 846, 380      # full-width pictures, and pictures that sit beside the text
THEMES = {
    "dark": dict(page="#0d1117", ink="#e9eef0", muted="#8d9aa1", faint="#2a333a", ground="#141b20", rose="#f05478",
                 deep="#3e1426", pale="#ffdfe5", green="#3ddc97", amber="#ffc846", night=True),
    "light": dict(page="#ffffff", ink="#181a1e", muted="#5b666b", faint="#dde4e3", ground="#edf3ef", rose="#e8476b",
                  deep="#fbdde3", pale="#5c0e2e", green="#149e6a", amber="#e08a00", night=False),
}


def data(name):
    return json.loads((kit.ROOT / "data" / name).read_text(encoding="utf-8"))


def mix(a, b, t):
    ca, cb = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * t) for x, y in zip(ca, cb))


# ------------------------------------------------------------- bp-flamingo

# Captions that came out in the requested language, of 1,000 (evaluation_test_2016_flickr.json)
LANGUAGES = [("German", 637, 998), ("French", 828, 988)]


def flamingo(t, F):
    svg = kit.SVG(SIDE_W, 238, "Every dot is one of 1,000 captions, red if it came out in the wrong language. " + " ".join(
        f"{name}: {a} right when written directly, {b} when translated from English." for name, a, b in LANGUAGES))
    cols, rows, pitch = 50, 20, 3.6
    right_x = SIDE_W - cols * pitch
    svg.text(F["bold"], "Written directly", 0, 14, 15, t["ink"])
    svg.text(F["bold"], "Via English", right_x, 14, 15, t["ink"])
    calm = "#46535b" if t["night"] else "#b4c0c1"
    y = 26
    for name, *counts in LANGUAGES:
        for x0, good in zip((0, right_x), counts):
            paths = {True: "", False: ""}
            for c in range(cols):
                split = min(rows, max(0, good - c * rows))
                for ok, r0, r1 in ((True, 0, split), (False, split, rows)):
                    if r1 > r0:
                        paths[ok] += f"M{n(x0 + (c + .5) * pitch)} {n(y + (r0 + .5) * pitch)}v{n((r1 - r0 - 1) * pitch + .01)}"
            for ok, d in paths.items():
                svg.add(f'<path d="{d}" stroke="{calm if ok else t["rose"]}" stroke-width="2.7" stroke-linecap="round" '
                        f'stroke-dasharray="0 {pitch}"/>')
            svg.text(F["regular"], f"{good / 10:.1f}% in {name}", x0, y + rows * pitch + 18, 14.5, t["muted"])
        y += rows * pitch + 36
    return svg


# ----------------------------------------------------------------- skydesk

PLANE = ("M11 0C11 1 9.6 1.5 8 1.5L3 1.5L-2.4 10L-4.6 10L-1.8 1.5L-6.4 1.3L-8.4 4L-10 4L-8.8 0"
         "L-10 -4L-8.4 -4L-6.4 -1.3L-1.8 -1.5L-4.6 -10L-2.4 -10L3 -1.5L8 -1.5C9.6 -1.5 11 -1 11 0Z")


def skydesk(t, F):
    a, H, T = data("airport.json"), 330, 28
    svg = kit.SVG(W, H, "Košice Airport. An aircraft lands on runway 01 and taxies to stand 8N. Then the wind turns, "
                  "snow starts and the next flight departs from runway 19.")
    k, x0, y0 = W / 3500, 26, 200
    at = lambda p: (x0 + (3100 - p[1]) * k, y0 + p[0] * k)       # north to the right
    line = lambda pts: "M" + "L".join(f"{n(x)} {n(y)}" for x, y in map(at, pts))
    svg.css = (
        "@keyframes fall{to{transform:translate(-46px,360px)}}.f{animation:fall linear infinite}.still{display:none}"
        "@media(prefers-reduced-motion:reduce){.move{display:none}.still{display:inline}}"
    )
    svg.add(f'<path d="{line(a["boundary"])}Z" fill="{t["ground"]}"/>')
    for apron in a["aprons"]:
        svg.add(f'<path d="{line(apron)}Z" fill="{t["faint"]}"/>')
    for b in a["buildings"]:
        svg.add(f'<path d="{line(b)}Z" fill="{t["muted"]}"/>')
    taxi = "".join(line(e) for e in a["taxi"])
    (rx0, ry), (rx1, _) = at((0, 3100)), at((0, 0))
    dots = lambda d, color, r, gap, extra="": (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{r}" '
                                               f'stroke-linecap="round" stroke-dasharray="0 {gap}"{extra}/>')
    if t["night"]:
        svg.add(f'<path d="{taxi}" stroke="#1b242b" stroke-width="6" stroke-linecap="round"/>')
        # blue lights along the taxiways, white ones along the runway
        chain, ways = [], []
        for e in a["taxi"]:
            if chain and chain[-1] == e[0]:
                chain.append(e[1])
            else:
                ways.append(chain)
                chain = list(e)
        ways = [w for w in ways + [chain] if w]
        svg.add(dots("".join(line(w) for w in ways), "#4a8dff", 2, 7))
        svg.add(f'<rect x="{n(rx0)}" y="{n(ry - 6)}" width="{n(rx1 - rx0)}" height="12" fill="#05080b"/>')
        for dy in (-7, 7):
            svg.add(dots(f"M{n(rx0)} {n(ry + dy)}H{n(rx1)}", "#fff6d8", 2.6, 15))
        svg.add(dots(f"M{n(rx0 + 8)} {n(ry)}H{n(rx1 - 8)}", "#ffffff", 1.5, 7.5, ' opacity=".7"'))
    else:
        svg.add(f'<path d="{taxi}" stroke="#aebabb" stroke-width="6" stroke-linecap="round"/>')
        svg.add(f'<path d="{taxi}" stroke="#ffffff" stroke-width="1"/>')
        svg.add(f'<rect x="{n(rx0)}" y="{n(ry - 6)}" width="{n(rx1 - rx0)}" height="12" fill="{t["ink"]}"/>')
        svg.add(f'<path d="M{n(rx0 + 34)} {n(ry)}H{n(rx1 - 34)}" stroke="#ffffff" stroke-width="1.6" stroke-dasharray="12 9"/>')

    # lights at the two ends swap when the runway in use changes: green to land over, red at the far end
    swap = lambda first: (f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" '
                          f'keyTimes="0;.5" values="{"1;0" if first else "0;1"}"/>')
    for first, (cl, cr) in ((True, (t["green"], "#ff4d3d")), (False, ("#ff4d3d", t["green"]))):
        svg.add(f'<g opacity="{1 if first else 0}">{swap(first)}')
        for x, c in ((rx0 - 4, cl), (rx1 + 4, cr)):
            svg.add(f'<path d="M{n(x)} {n(ry - 7)}v14" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-dasharray="0 4.7"/>')
        svg.add("</g>")

    # two flights: (id, path, colour, [(time share, path share)])
    def share(points, count):
        d = [math.dist(p, q) for p, q in zip(points, points[1:])]
        return sum(d[:count]) / sum(d)
    arrival = [(0, 3520)] + [p for p in a["arrival"]]
    departure = a["departure"] + [(0, 3520)]
    touch = next(i for i, p in enumerate(arrival) if p[0] != 0)
    s1, s2 = share(arrival, touch), share(departure, len(departure) - 2)
    flights = [
        ("in", arrival, t["rose"], [(0, 0), (.02, 0), (.09, s1 * .62), (.17, s1), (.43, 1), (1, 1)], (0, .96)),
        ("out", departure, t["amber"], [(0, 0), (.5, 0), (.78, s2), (.8, s2), (.86, s2 + (1 - s2) * .22), (.94, 1), (1, 1)], (.47, .96)),
    ]
    for name, points, color, keys, (t0, t1) in flights:
        times, values = ";".join(n4(x) for x, _ in keys), ";".join(n4(v) for _, v in keys)
        clock = f'dur="{T}s" repeatCount="indefinite" calcMode="linear" keyTimes="{times}"'
        show = (f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="linear" '
                f'keyTimes="0;{n4(max(t0, .001))};{n4(t0 + .02)};{n4(t1)};{n4(t1 + .03)};1" values="0;0;1;1;0;0"/>')
        svg.add(f'<path id="{name}" d="{line(points)}" fill="none"/>')
        svg.add(f'<g class="move" opacity="0">{show}<path d="{line(points)}" pathLength="1" fill="none" stroke="{color}" '
                f'stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="1">'
                f'<animate attributeName="stroke-dashoffset" {clock} values="{";".join(n4(1 - v) for _, v in keys)}"/></path>'
                f'<g><path d="{PLANE}" fill="{color}" stroke="{t["page"]}" stroke-width="1.2" paint-order="stroke"/>'
                f'<animateMotion {clock} keyPoints="{values}" rotate="auto"><mpath href="#{name}"/></animateMotion></g></g>')
        if name == "in":
            ex, ey = at(points[-1])
            svg.add(f'<g class="still"><path d="{line(points)}" fill="none" stroke="{color}" stroke-width="2.4"/>'
                    f'<path d="{PLANE}" transform="translate({n(ex)} {n(ey)}) rotate(180)" fill="{color}"/></g>')

    rnd = random.Random(3)
    svg.add(f'<g class="move" opacity="0"><animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" '
            f'keyTimes="0;.44;.54;.94;1" values="0;0;1;1;0"/>')
    flake = "#ffffff" if t["night"] else "#9fb0b8"
    for _ in range(90):
        r, x = rnd.uniform(.8, 2.1), rnd.uniform(10, W + 40)
        svg.add(f'<circle class="f" cx="{n(x)}" cy="-14" r="{n(r)}" fill="{flake}" opacity="{n(rnd.uniform(.45, .95))}" '
                f'style="animation-duration:{n(13 - r * 3)}s;animation-delay:-{n(rnd.uniform(0, 13))}s"/>')
    svg.add("</g>")

    # windsock and the runway in use
    wx, wy = 52, 40
    svg.add(f'<path d="M{wx} {wy + 24}V{wy - 8}" stroke="{t["muted"]}" stroke-width="2.4" stroke-linecap="round"/>')
    svg.add(f'<g transform="translate({wx} {wy - 6})"><g><animateTransform attributeName="transform" type="scale" dur="{T}s" '
            f'repeatCount="indefinite" keyTimes="0;.44;.5;.97;1" values="-1 1;-1 1;1 1;1 1;-1 1"/>')
    for i, c in enumerate((t["rose"], t["page"], t["rose"], t["page"], t["rose"])):
        x1, x2, h1, h2 = i * 8, (i + 1) * 8, 7 - i * .8, 7 - (i + 1) * .8
        svg.add(f'<path d="M{x1} {n(-h1)}L{x2} {n(-h2)}V{n(h2)}L{x1} {n(h1)}Z" fill="{c}" stroke="{t["rose"]}" stroke-width=".8"/>')
    svg.add("</g></g>")
    for first, text in ((True, "Wind from the north, runway 01"), (False, "Wind from the south, runway 19")):
        svg.add(f'<g opacity="{1 if first else 0}">{swap(first)}')
        svg.text(F["bold"], text, 108, 42, 19, t["ink"])
        svg.add("</g>")
    svg.text(F["bold"], "01", rx0 - 6, ry - 16, 17, t["ink"])
    svg.text(F["bold"], "19", rx1 + 6, ry - 16, 17, t["ink"], anchor="end")
    svg.text(F["regular"], "Map © OpenStreetMap contributors", W - 4, H - 8, 13, t["muted"], anchor="end")
    return svg


def n4(v):
    return "%g" % round(v, 4)


# --------------------------------------------------------------- narrative

def narrative(t, F):
    v = data("votes.json")
    rows, final, total = v["rows"], v["final"], len(v["final"])
    score = [sum(r[i] == 1 for r in rows) - sum(r[i] == 0 for r in rows) for i in range(total)]
    order = sorted(range(total), key=lambda i: (-final[i], -score[i], [r[i] == 0 for r in rows]))
    right = sum(final)
    svg = kit.SVG(SIDE_W, 256, f"All 4,000 votes on 400 stories. Every model has two rows and each wrong answer is a mark. "
                  f"The majority in the last row is right for {right} stories.")
    unit = SIDE_W / total
    quiet = "#1d262c" if t["night"] else "#e6eceb"

    def strip(row, y, h, good, bad):
        svg.add(f'<rect y="{n(y)}" width="{SIDE_W}" height="{h}" fill="{good}"/>')
        d, run = "", None
        for j, i in enumerate(order + [None]):
            wrong = i is not None and row[i] == 0
            if wrong and run is None:
                run = j
            if not wrong and run is not None:
                d += f"M{n(run * unit)} {n(y)}h{n((j - run) * unit)}v{h}h{n(-(j - run) * unit)}z"
                run = None
        svg.add(f'<path d="{d}" fill="{bad}"/>')

    y = 0
    for j, name in enumerate(v["judges"]):
        svg.text(F["regular"], name, 0, y + 12, 14, t["muted"])
        strip(rows[2 * j], y + 17, 8, quiet, t["rose"])
        strip(rows[2 * j + 1], y + 26, 8, quiet, t["rose"])
        y += 40
    svg.text(F["bold"], "Majority vote", 0, y + 14, 15, t["ink"])
    svg.text(F["bold"], f"{right} of {total} right", SIDE_W, y + 14, 15, t["ink"], anchor="end")
    strip(final, y + 21, 26, t["green"], t["rose"])
    return svg


# ---------------------------------------------------------------- autocena

CAR = ("M3 .6C4 .1 9 .1 10 .6C11.6 1.2 12.2 2.6 12.3 4.6L12.5 9L13.6 9.4L13.6 10.6L12.5 10.6L12.4 24C12.4 26.4 11.6 27.6 10 28"
       "C8.4 28.4 4.6 28.4 3 28C1.4 27.6 .6 26.4 .6 24L.5 10.6L-.6 10.6L-.6 9.4L.5 9L.7 4.6C.8 2.6 1.4 1.2 3 .6Z")
GLASS = "M2 8.6C4.6 7.4 8.4 7.4 11 8.6L10.2 12.2C7.8 11.6 5.2 11.6 2.8 12.2ZM2.9 22.4C5.2 23 7.8 23 10.1 22.4L10.9 25C8.2 25.9 4.8 25.9 2.1 25Z"
SIDE = "M1.5 10.6L2.3 13.2V21.4L1.5 23.6ZM11.5 10.6L10.7 13.2V21.4L11.5 23.6Z"


def autocena(t, F):
    brands = sorted(((sum(b["ads"]), b["brand"]) for b in data("cars.json")), reverse=True)
    total = sum(a for a, _ in brands)
    shown, rest = brands[:9], brands[9:]
    groups = [(name, ads) for ads, name in shown] + [(f"{len(rest)} other brands", sum(a for a, _ in rest))]
    cols, rows, each, size = 25, 5, 2000, .88
    exact = [ads / total * cols * rows for _, ads in groups]
    count = [int(e) for e in exact]
    for i in sorted(range(len(groups)), key=lambda i: count[i] - exact[i])[:cols * rows - sum(count)]:
        count[i] += 1
    pitch, high = SIDE_W / cols, 52
    svg = kit.SVG(SIDE_W, rows * high + 2, f"A car park seen from above. Each of the {cols * rows} cars stands for {each:,} of the {total:,} adverts in "
                  "the catalogue: " + ", ".join(f"{g[0]} {c}" for g, c in zip(groups, count)) + ".")
    svg.css = "@media(prefers-reduced-motion:reduce){.move{display:none}}.still{display:none}@media(prefers-reduced-motion:reduce){.still{display:inline}}"
    svg.defs["car"], svg.defs["glass"], svg.defs["side"] = ("car", CAR), ("glass", GLASS), ("side", SIDE)
    glass = "#0d1117" if t["night"] else "#2b2f36"

    def car(fill):
        return (f'<use href="#car" fill="{fill}"/><use href="#glass" fill="{glass}" opacity=".85"/>'
                f'<use href="#side" fill="{glass}" opacity=".45"/>')

    paints = [t["rose"], mix(t["faint"], t["muted"], .75), mix(t["rose"], t["deep"], .5), mix(t["faint"], t["muted"], .2)]
    rnd = random.Random(5)
    for r in range(rows):                       # painted lines between the spaces
        svg.add(f'<path d="{"".join(f"M{n(c * pitch)} {r * high + 1}v27" for c in range(cols + 1))}" stroke="{t["faint"]}" stroke-width="1.2"/>')
    i, label_end = 0, {}
    for g, ((name, _), c) in enumerate(zip(groups, count)):
        g = 3 if name.endswith("other brands") else g
        for j in range(c):
            r, col = divmod(i, cols)
            if i < cols * rows - 1:
                x, y = (col + .5) * pitch - 6.5 * size + rnd.uniform(-.5, .5), r * high + 2 + rnd.uniform(-1, 1.4)
                svg.add(f'<g transform="translate({n(x)} {n(y)}) rotate({n(rnd.uniform(-1.6, 1.6))} 6 12) scale({size})">{car(paints[g % 4])}</g>')
            if j == 0:
                wide = F["bold"].width(name, 14)
                x = min(col * pitch + 1, SIDE_W - wide)
                if x < label_end.get(r, -9):
                    x = label_end[r]
                svg.text(F["bold"], name, x, r * high + 41, 14, t["ink"] if g % 4 != 3 else t["muted"])
                label_end[r] = x + wide + 9
            i += 1
    # the last space: one more car drives in along the lane and parks
    lx, ly = (cols - .5) * pitch, (rows - 1) * high + 14.5
    road = rows * high - 6
    d = f"M-30 {road}H{n(lx - 22)}Q{n(lx)} {road} {n(lx)} {n(ly)}"
    body = f'<g transform="rotate(90) scale({size}) translate(-6.5 -14)">{car(t["green"])}</g>'
    svg.add(f'<g class="move">{body}<animateMotion path="{d}" dur="12s" repeatCount="indefinite" rotate="auto" calcMode="spline" '
            f'keyTimes="0;.55;1" keyPoints="0;1;1" keySplines=".35 0 .35 1;0 0 1 1"/></g>')
    svg.add(f'<g class="still" transform="translate({n(lx)} {n(ly)}) rotate(-90)">{body}</g>')
    return svg


# ------------------------------------------------------------------ paysim

def paysim(t, F):
    frauds = data("paysim_frauds.json")
    found, held = sum(f[2] for f in frauds), sum(f[1] for f in frauds if f[2]) / sum(f[1] for f in frauds)
    H, left, mid, reach, gap = 400, 118, 188, 168, 13
    svg = kit.SVG(W, H, f"Every fraud in the test period as a circle, by hour and amount; the area is the amount. Cash withdrawals grow up "
                  f"from the middle, transfers grow down. Filled circles were found by the decision tree: {found} of {len(frauds):,}, "
                  f"holding {held:.0%} of the money. It finds the large withdrawals, and transfers only in the first hours of each simulated day.")
    s0, s1 = 354, 744
    X = lambda s: left + 4 + (s - s0) / (s1 - s0) * (W - left - 14)
    Y = lambda a, down: mid + (1 if down else -1) * (gap + max(0, math.log10(max(a, 1000)) - 3) / 4 * (reach - gap))
    for a, label in ((1e7, "10 million"), (1e6, "1 million"), (1e5, "100,000"), (1e4, "10,000")):
        for down in (0, 1):
            svg.add(f'<path d="M{left} {n(Y(a, down))}H{W}" stroke="{t["faint"]}" stroke-width="1"/>')
            svg.text(F["regular"], label, left - 12, Y(a, down) + 6, 17, t["muted"], anchor="end")
    svg.text(F["regular"], "16 days", left - 12, mid + 6, 17, t["muted"], anchor="end")
    svg.add(f'<path d="{"".join(f"M{n(X(s))} {mid - 4}v8" for s in range(360, 744, 24))}" stroke="{t["muted"]}" stroke-width="1.4"/>')
    rnd = random.Random(1)
    ring, disc = [], []
    for step, amount, hit, down in sorted(frauds, key=lambda f: -f[1]):
        r = max(1.1, 7.4 * math.sqrt(amount / 1e7))
        x, y = X(step + rnd.uniform(-.45, .45)), Y(amount, down)
        d = f"M{n1(x - r)} {n1(y)}a{n1(r)} {n1(r)} 0 1 0 {n1(2 * r)} 0a{n1(r)} {n1(r)} 0 1 0 {n1(-2 * r)} 0"
        (disc if hit else ring).append(d)
    svg.add(f'<g fill="{t["rose"]}" fill-opacity=".8" stroke="{t["page"]}" stroke-width=".5">' + "".join(f'<path d="{d}"/>' for d in disc) + "</g>")
    svg.add(f'<path d="{"".join(ring)}" fill="none" stroke="{t["muted"]}" stroke-width=".9" opacity=".75"/>')
    svg.text(F["bold"], "Withdrawals above, transfers below", left, H - 8, 16, t["ink"])
    lx = W - 4
    for label, color, filled in (("missed", t["muted"], False), ("found", t["rose"], True)):
        w = F["bold"].width(label, 16)
        svg.text(F["bold"], label, lx - w, H - 8, 16, t["ink"])
        style = f'fill="{color}"' if filled else f'fill="none" stroke="{color}" stroke-width="1.4"'
        svg.add(f'<circle cx="{n(lx - w - 13)}" cy="{H - 13.5}" r="6" {style}/>')
        lx -= w + 40
    return svg


def n1(v):
    return "%g" % round(v, 1)


def main():
    kit.fetch_fonts()
    faces = {"regular": kit.Face("r", "B612-Regular.ttf"), "bold": kit.Face("b", "B612-Bold.ttf")}
    for name, build in dict(flamingo=flamingo, skydesk=skydesk, narrative=narrative, autocena=autocena, paysim=paysim).items():
        for theme, tokens in THEMES.items():
            target = kit.OUT_DIR / f"{name}-{theme}.svg"
            target.write_text(build(tokens, faces).render(), encoding="utf-8")
            print(f"{target.name}  {target.stat().st_size / 1024:.0f} kB")


if __name__ == "__main__":
    main()
