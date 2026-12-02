"""Génération d'une courbe SVG sans dépendance externe."""


def _aggregate(rows):
    grouped = {}
    for row in rows:
        key = (row["policy"], row["temperature"])
        item = grouped.setdefault(key, {"successes": 0, "attempts": 0})
        item["successes"] += row["successes"]
        item["attempts"] += row["attempts"]
    return {key: value["successes"] / value["attempts"] for key, value in grouped.items()}


def build_temperature_svg(rows):
    rates = _aggregate(rows)
    uniform_rate = rates[("uniforme", "")]
    points = [(0.0, rates[("glouton", 0)])]
    points += [(t, rates[("softmax", t)]) for t in (0.05, 0.15, 0.30, 0.70, 2.0)]
    width, height = 900, 520
    left, right, top, bottom = 85, 35, 55, 80
    plot_w, plot_h = width - left - right, height - top - bottom
    x_pos = lambda value: left + (value / 2.0) * plot_w
    y_pos = lambda value: top + (1.0 - value) * plot_h
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<style>text{font-family:Arial,sans-serif;fill:#1f2937}.grid{stroke:#d1d5db}.axis{stroke:#111827;stroke-width:2}.curve{fill:none;stroke:#2563eb;stroke-width:3}.point{fill:#2563eb}.uniform{stroke:#dc2626;stroke-width:2;stroke-dasharray:8 6}</style>',
        '<text x="450" y="28" text-anchor="middle" font-size="22" font-weight="bold">Taux de succès selon la température</text>',
    ]
    for tick in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        y = y_pos(tick)
        parts.append('<line class="grid" x1="{}" y1="{}" x2="{}" y2="{}"/>'.format(left, y, width-right, y))
        parts.append('<text x="{}" y="{}" text-anchor="end" dominant-baseline="middle" font-size="13">{:.0%}</text>'.format(left-10, y, tick))
    for tick in (0, 0.05, 0.15, 0.30, 0.70, 2.0):
        x = x_pos(tick)
        parts.append('<line class="grid" x1="{}" y1="{}" x2="{}" y2="{}"/>'.format(x, top, x, height-bottom))
        parts.append('<text x="{}" y="{}" text-anchor="middle" font-size="13">{}</text>'.format(x, height-bottom+22, tick))
    parts += [
        '<line class="axis" x1="{}" y1="{}" x2="{}" y2="{}"/>'.format(left, height-bottom, width-right, height-bottom),
        '<line class="axis" x1="{}" y1="{}" x2="{}" y2="{}"/>'.format(left, top, left, height-bottom),
        '<text x="475" y="495" text-anchor="middle" font-size="15">Température T (0 = glouton)</text>',
        '<text x="20" y="247" text-anchor="middle" font-size="15" transform="rotate(-90 20 247)">Taux de succès</text>',
    ]
    uniform_y = y_pos(uniform_rate)
    parts.append('<line class="uniform" x1="{}" y1="{}" x2="{}" y2="{}"/>'.format(left, uniform_y, width-right, uniform_y))
    parts.append('<text x="{}" y="{}" text-anchor="end" font-size="13">Uniforme: {:.2%}</text>'.format(width-right, uniform_y-8, uniform_rate))
    coordinates = " ".join("{:.2f},{:.2f}".format(x_pos(t), y_pos(rate)) for t, rate in points)
    parts.append('<polyline class="curve" points="{}"/>'.format(coordinates))
    for temperature, rate in points:
        x, y = x_pos(temperature), y_pos(rate)
        parts.append('<circle class="point" cx="{}" cy="{}" r="5"/>'.format(x, y))
        parts.append('<text x="{}" y="{}" text-anchor="middle" font-size="12">{:.1%}</text>'.format(x, y-10, rate))
    parts.append('</svg>\n')
    return "".join(parts)


def write_temperature_svg(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_temperature_svg(rows), encoding="utf-8")
