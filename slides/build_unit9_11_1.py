"""Unit 9, section 11.1: Facts About the Chi-Square Distribution.

OpenStax Introductory Statistics 2e, section 11.1. The facts (nonnegative, right skewed, mean = df,
standard deviation = sqrt(2 df), peak at df - 2, close to normal for large df) are from the book.
The practice problems are written for the class and every number is computed here with chisq.py,
then checked against the standard chi-square table.
"""

import math
import shutil
from statistics import NormalDist

import build_2_2_to_2_7 as b
import build_6 as s
import build_9 as u
import chisq
from build_9 import LABEL, answer, calc_line, head, line
from build_9 import card as _card

UNIT = "Unit 9 · Chi-square tests"
MUTED = "#5d6670"
TEAL = "#2a6f7a"
AMBER = "#d9822b"
PURPLE = "#6c5ba7"
BRICK = "#b23a48"
Z = NormalDist()

# Set to the saved Desmos graph (built from desmos_graph_11_1.js) once it is saved in the
# instructor's account. While it says PLACEHOLDER, no slide links to a graph and the
# closing slide shows a plain "link coming" card.
CLASS_GRAPH = "https://www.desmos.com/calculator/f4dfsnalnt"
b.GRAPHS["11.1"] = CLASS_GRAPH
G = "11.1"


def card(label, inner, left, top, width, height, fragment=None):
    if label:
        inner = '<div style="height:6px;"></div>' + inner
    return _card(label, inner, left, top, width, height, fragment)


def f(v, d=3):
    return f"{v:.{d}f}".replace("-", "−")


def check(label, got, want, tol=0.0005):
    if abs(got - want) > tol:
        raise SystemExit(f"{label}: computed {got}, expected {want}")


def small(text, top=8, color=MUTED, size=18):
    return line(text, size, color, top=top)


def note_line(text, top, left=64, width=1150, size=20, color=MUTED, weight=None):
    return b.text_block(line(text, size, color, top=0, weight=weight), left, top, width)


def chi2(df):
    return s.m(r"\chi^2_{" + str(df) + "}")


X2 = s.m(r"\chi^2")
H0 = u.H0
HA = u.HA


# ---------------------------------------------------------------- numbers

CRIT = {(df, a): chisq.critical(a, df) for df in range(1, 31) for a in (0.10, 0.05, 0.025, 0.01, 0.005)}
# Standard chi-square table, right-tail areas (three decimals).
for (df, a), want in {
    (1, 0.05): 3.841, (2, 0.05): 5.991, (3, 0.10): 6.251, (4, 0.05): 9.488, (5, 0.05): 11.070,
    (6, 0.05): 12.592, (6, 0.025): 14.449, (8, 0.01): 20.090, (10, 0.05): 18.307, (9, 0.05): 16.919,
    (20, 0.025): 34.170, (20, 0.01): 37.566, (10, 0.10): 15.987, (30, 0.10): 40.256,
}.items():
    check(f"table {df},{a}", round(CRIT[(df, a)], 3), want, 0.0011)

P_Z2_1 = chisq.upper(3.841, 1)
check("Z squared 3.841", P_Z2_1, 0.05, 0.0001)
check("Z squared 1.96^2", chisq.upper(1.96 ** 2, 1), 2 * (1 - Z.cdf(1.96)), 1e-9)
check("Z squared 1", chisq.upper(1, 1), 2 * (1 - Z.cdf(1)), 1e-9)
P_6_14 = chisq.upper(14.0, 6)
check("df 6, 14.0", P_6_14, 0.0296, 0.00005)
P_10_10 = chisq.upper(10.0, 10)
check("df 10, 10", P_10_10, 0.4405, 0.00005)
P_20_35 = chisq.upper(35.0, 20)
check("df 20, 35", P_20_35, 0.0201, 0.00005)
P_5_132 = chisq.upper(13.2, 5)
P_5_84 = chisq.upper(8.4, 5)
check("df 5, 13.2", P_5_132, 0.0216, 0.00005)
check("df 5, 8.4", P_5_84, 0.1355, 0.00005)
P_1000 = chisq.upper(1050, 1000)
P_1000_Z = 1 - NormalDist(1000, math.sqrt(2000)).cdf(1050)
P_30 = chisq.upper(40.256, 30)
P_30_Z = 1 - NormalDist(30, math.sqrt(60)).cdf(40.256)
check("df 1000", P_1000, 0.1325, 0.00005)
check("df 30 normal", P_30_Z, 0.0927, 0.00005)
LEFT_6_14 = chisq.cdf(14.0, 6)
SD = {df: math.sqrt(2 * df) for df in (1, 2, 3, 5, 7, 10, 12, 20, 30, 50, 1000)}
check("sd 7", SD[7], 3.742, 0.0005)
check("sd 12", SD[12], 4.899, 0.0005)
check("sd 1000", SD[1000], 44.721, 0.0005)

COLORS = [TEAL, AMBER, PURPLE, BRICK]


# ---------------------------------------------------------------- pictures

def _nice_step(span):
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200):
        if span / step <= 8:
            return step
    return 500


def chi_panel(left, top, width, height, heading, curves, xmax, ymax, shade=None, marks=(),
              label_size=15, pins=True, legend=True, shade_label=None, extras=()):
    """Chi-square curves. curves are (df, color, label). shade is (df, lo, hi) with hi=None for the
    right tail. marks are (x, text, df): a pin on the curve of that df. extras are (x, y_fraction, text)."""
    pad_l, pad_r, pad_t = 30, 20, 40
    pad_b = 58 if marks else 34
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b
    base = pad_t + plot_h

    def X(x):
        return pad_l + x / xmax * plot_w

    def Y(x, df):
        v = min(chisq.pdf(x, df), ymax * 1.02)
        return pad_t + 4 + (1 - v / ymax) * (plot_h - 6)

    steps = 160
    xs = [xmax * i / steps for i in range(steps + 1)]
    xs[0] = xmax * 0.0005
    parts = [
        s._panel(width, height),
        f'<text x="18" y="26" font-size="13" fill="{TEAL}" font-family="{s.FONT}" '
        f'font-weight="700" letter-spacing="1.2">{s._esc(heading)}</text>',
        f'<line x1="{X(0):.1f}" y1="{base:.1f}" x2="{X(xmax):.1f}" y2="{base:.1f}" stroke="#d5e0de" stroke-width="1.6"></line>',
    ]
    step = _nice_step(xmax)
    t = 0
    while t <= xmax + 1e-9:
        parts.append(
            f'<line x1="{X(t):.1f}" y1="{base:.1f}" x2="{X(t):.1f}" y2="{base + 5:.1f}" stroke="#9fb4b1" stroke-width="1.2"></line>'
            f'<text x="{X(t):.1f}" y="{base + 20:.1f}" text-anchor="middle" font-size="12" fill="{MUTED}" '
            f'font-family="{s.FONT}">{t}</text>'
        )
        t += step
    if shade:
        sdf, lo, hi = shade
        hi = xmax if hi is None else hi
        band = [x for x in xs if lo <= x <= hi]
        if lo not in band:
            band.insert(0, lo)
        if hi not in band:
            band.append(hi)
        poly = " ".join(
            [f"{X(band[0]):.1f},{base:.1f}"]
            + [f"{X(x):.1f},{Y(x, sdf):.1f}" for x in band]
            + [f"{X(band[-1]):.1f},{base:.1f}"]
        )
        parts.append(f'<polygon points="{poly}" fill="#d7ebe8"></polygon>')
        parts.append(
            f'<line x1="{X(lo):.1f}" y1="{Y(lo, sdf):.1f}" x2="{X(lo):.1f}" y2="{base:.1f}" stroke="{TEAL}" stroke-width="2"></line>'
        )
        if shade_label:
            mx = min(X(lo) + (X(hi) - X(lo)) * 0.5, X(xmax) - 8)
            parts.append(
                f'<text x="{mx:.1f}" y="{base - 24:.1f}" text-anchor="middle" font-size="{label_size}" '
                f'fill="#1c242c" font-family="{s.FONT}" font-weight="700">{s._esc(shade_label)}</text>'
            )
    for df, color, label in curves:
        pts = " ".join(f"{X(x):.1f},{Y(x, df):.1f}" for x in xs)
        parts.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.6"></polyline>')
    placed = []
    for x, text, df in marks:
        placed.append((X(x), Y(x, df), text))
    placed.sort()
    for i, (px, py, text) in enumerate(placed):
        anchor = "middle"
        if i and px - placed[i - 1][0] < 70:
            anchor = "start"
        if i + 1 < len(placed) and placed[i + 1][0] - px < 70 and anchor == "middle":
            anchor = "end"
        if pins:
            parts.append(
                f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{base:.1f}" stroke="{TEAL}" stroke-width="1.6"></line>'
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{TEAL}"></circle>'
            )
        for j, ln in enumerate(str(text).split("\n")):
            parts.append(
                f'<text x="{px:.1f}" y="{height - 10 - (len(str(text).split(chr(10))) - 1 - j) * (label_size + 3):.1f}" '
                f'text-anchor="{anchor}" font-size="{label_size}" fill="#1c242c" font-family="{s.FONT}" '
                f'font-weight="650">{s._esc(ln)}</text>'
            )
    for ex, ey, text, color in extras:
        parts.append(
            f'<text x="{X(ex):.1f}" y="{pad_t + 4 + (1 - ey) * (plot_h - 6):.1f}" font-size="{label_size}" '
            f'fill="{color}" font-family="{s.FONT}" font-weight="700">{s._esc(text)}</text>'
        )
    return b.drawing(b.svg_wrap("".join(parts), width, height), left, top, width, height)


def normal_panel(left, top, width, height, heading, cut, label):
    """The standard normal with both tails beyond +-cut shaded."""
    pad_l, pad_r, pad_t, pad_b = 30, 20, 40, 34
    plot_w, plot_h = width - pad_l - pad_r, height - pad_t - pad_b
    base = pad_t + plot_h
    z0, z1 = -3.6, 3.6

    def X(z):
        return pad_l + (z - z0) / (z1 - z0) * plot_w

    def Y(z):
        return pad_t + 4 + (1 - math.exp(-0.5 * z * z)) * (plot_h - 6)

    zs = [z0 + i * (z1 - z0) / 120 for i in range(121)]
    parts = [
        s._panel(width, height),
        f'<text x="18" y="26" font-size="13" fill="{TEAL}" font-family="{s.FONT}" font-weight="700" letter-spacing="1.2">{s._esc(heading)}</text>',
        f'<line x1="{X(z0):.1f}" y1="{base:.1f}" x2="{X(z1):.1f}" y2="{base:.1f}" stroke="#d5e0de" stroke-width="1.6"></line>',
    ]
    for lo, hi in ((z0, -cut), (cut, z1)):
        band = [z for z in zs if lo <= z <= hi]
        band = [lo] + band + [hi]
        poly = " ".join([f"{X(band[0]):.1f},{base:.1f}"] + [f"{X(z):.1f},{Y(z):.1f}" for z in band] + [f"{X(band[-1]):.1f},{base:.1f}"])
        parts.append(f'<polygon points="{poly}" fill="#d7ebe8"></polygon>')
        for edge in (lo, hi):
            if abs(edge) == cut:
                parts.append(f'<line x1="{X(edge):.1f}" y1="{Y(edge):.1f}" x2="{X(edge):.1f}" y2="{base:.1f}" stroke="{TEAL}" stroke-width="2"></line>')
    parts.append(f'<polyline points="{" ".join(f"{X(z):.1f},{Y(z):.1f}" for z in zs)}" fill="none" stroke="{TEAL}" stroke-width="2.6"></polyline>')
    for z in (-cut, 0, cut):
        txt = f"{z:g}" if z else "0"
        txt = txt.replace("-", "−")
        parts.append(f'<text x="{X(z):.1f}" y="{base + 20:.1f}" text-anchor="middle" font-size="13" fill="{MUTED}" font-family="{s.FONT}">{txt}</text>')
    for z in (-cut - 0.85, cut + 0.85):
        parts.append(f'<text x="{X(z):.1f}" y="{base - 22:.1f}" text-anchor="middle" font-size="14" fill="#1c242c" font-family="{s.FONT}" font-weight="700">{label}</text>')
    return b.drawing(b.svg_wrap("".join(parts), width, height), left, top, width, height)


def table_html(rows_df, cols, highlight=(), size=18, extra_rows=None):
    """A chi-square table: rows are df, columns are right-tail areas. highlight is a set of (df, area)."""
    head_cells = "".join(
        f'<th style="padding:6px 12px;text-align:right;color:{TEAL};font-weight:700;border-bottom:2px solid #d5e0de;">{a:g}</th>'
        for a in cols
    )
    out = (
        f'<table style="border-collapse:collapse;font-size:{size}px;line-height:1.2;">'
        f'<tr><th style="padding:6px 12px;text-align:left;color:{MUTED};font-weight:700;border-bottom:2px solid #d5e0de;">df</th>{head_cells}</tr>'
    )
    for df in rows_df:
        cells = ""
        for a in cols:
            val = f(CRIT[(df, a)], 3)
            hit = (df, a) in highlight
            style = (
                f"background:{TEAL};color:#ffffff;font-weight:700;border-radius:6px;"
                if hit else "color:#1c242c;"
            )
            cells += f'<td style="padding:6px 12px;text-align:right;{style}">{val}</td>'
        out += (
            f'<tr><td style="padding:6px 12px;text-align:left;font-weight:700;color:#1c242c;border-right:2px solid #d5e0de;">{df}</td>{cells}</tr>'
        )
    return out + "</table>"


def choices(options, top, correct=None, left=72, width=1136, step=88):
    blocks = []
    for i, (letter, text) in enumerate(options):
        y = top + i * step
        if letter == correct:
            html = (
                '<div style="position:relative;">' + b.choice(letter, text, False)
                + '<div class="fragment" data-fragment-index="0" style="position:absolute;left:0;top:0;width:100%;">'
                + b.choice(letter, text, True) + "</div></div>"
            )
        else:
            html = b.choice(letter, text, False)
        blocks.append(b.text_block(html, left, y, width))
    return blocks


def reveal_text(text, left, top, width, size=20):
    return b.text_block(
        f'<p class="fragment" data-fragment-index="0" style="margin:0;color:{TEAL};font-size:{size}px;'
        f'font-weight:650;line-height:1.35;">{text}</p>', left, top, width)


# ---------------------------------------------------------------- slides

def slides_111():
    out = []

    # 1 opening
    out.append(s.opening(
        "Facts about the<br>chi-square distribution",
        "Square a standard normal and you get a chi-square.<br>It is never negative, and it leans to the right.",
        "SECTION 11.1",
        chi_panel(740, 140, 480, 400, "CHI-SQUARE, df = 5 · RIGHT TAIL", [(5, TEAL, "df = 5")], 24, 0.17,
                  shade=(5, CRIT[(5, 0.05)], None), marks=[(5, "mean = 5", 5), (CRIT[(5, 0.05)], "11.070", 5)],
                  shade_label="0.05", label_size=15),
        "Say: today we meet a new curve. Every test in the next three sections ends at this curve, so learn its shape once. "
        "It starts from something you already know: take a z-score and square it. The picture is a chi-square curve with 5 degrees of freedom. "
        "It starts at zero, rises to a peak, and has a long tail on the right. The shaded tail has area 0.05, and the cut-off is 11.070. We will learn to read that number from a table and from a calculator. "
        "Preview of the unit: chi-square tests are always about that right tail.",
        unit_line=UNIT,
    ))

    # 2 where it comes from
    out.append(b.section([
        b.backdrop(),
        head("Where it comes from", "Square a standard normal", 40),
        normal_panel(64, 130, 360, 270, "STANDARD NORMAL · |Z| > 1.96", 1.96, "0.025"),
        chi_panel(444, 130, 360, 270, "Z² · CHI-SQUARE, df = 1", [(1, TEAL, "df = 1")], 8, 1.0,
                  shade=(1, 3.841, None), marks=[(3.841, "3.841", 1)], shade_label="0.05", label_size=15),
        card("SQUARING FOLDS THE CURVE", (
            line("A z of −2 and a z of 2 both give " + s.m(r"z^2=4") + ".", 18, top=10)
            + line("So Z² is never negative.", 18, top=8)
            + answer(s.m(r"1.96^2=3.841") + ". Z² &gt; 3.841 is the same event as |Z| &gt; 1.96.", 18, top=10, fragment=0)
            + answer("Both tails of z, 0.025 + 0.025, become one right tail, 0.05.", 18, top=8, fragment=0)
        ), 824, 130, 392, 270),
        card("CHI-SQUARE WITH 1 DEGREE OF FREEDOM", (
            line(s.m(r"\chi^2_1=Z^2") + " &nbsp; where Z is a standard normal.", 22, top=10)
            + line("P(Z² &gt; 1) = P(|Z| &gt; 1) = " + f(chisq.upper(1, 1), 4) + ". &nbsp; P(Z² &gt; 3.841) = " + f(P_Z2_1, 4) + ".", 20, TEAL, top=10, weight=650)
        ), 64, 420, 1152, 140),
        note_line("The chi-square curve with 1 df does not have a hump. It piles up near 0, because most z-scores are small and small numbers squared are tiny.", 585, size=19),
    ], "Start from what we know. Z is a standard normal. Square it. A z of minus 2 and a z of 2 both give 4, so the negative values fold up onto the positive side. That is why a squared z can never be negative. "
       "The left picture is the normal curve with the two tails beyond 1.96 shaded, 0.025 each. The right picture is Z squared. The event Z squared greater than 3.841 is exactly the event that the absolute value of Z is more than 1.96, because 1.96 squared is 3.841. So the two tails of the normal become one right tail of area 0.05. "
       "Click to show that. Most z-scores are near 0, and squaring a small number gives a smaller number, so the curve piles up near zero. This distribution is the chi-square with 1 degree of freedom. "
       "The likely mistake is thinking the chi-square curve is a bell curve moved to the right. It is not a bell at all for small degrees of freedom."))

    # 3 add squares
    out.append(b.section([
        b.backdrop(),
        head("Where it comes from", "Add k squares, get k degrees of freedom", 38),
        card("ONE SQUARE", (
            line(s.m(r"Z_1^2") + " has " + s.m(r"df=1") + ".", 22, top=8)
            + line("The mean of one Z² is 1.", 19, MUTED, top=8)
        ), 64, 140, 360, 190),
        card("TWO SQUARES", (
            line(s.m(r"Z_1^2+Z_2^2") + " has " + s.m(r"df=2") + ".", 22, top=8)
            + line("Two independent z-scores. The mean is 1 + 1 = 2.", 19, MUTED, top=8)
        ), 460, 140, 360, 190),
        card("k SQUARES", (
            line(s.m(r"Z_1^2+\cdots+Z_k^2") + " has " + s.m(r"df=k") + ".", 22, top=8)
            + line("The mean is k. That is why the mean equals df.", 19, TEAL, top=8, weight=650)
        ), 856, 140, 360, 190),
        card("WHAT DEGREES OF FREEDOM MEANS HERE", (
            line("The degrees of freedom <b>count the independent squared z-scores</b> that were added. There is one chi-square curve for each whole number df = 1, 2, 3, ...", 20, top=8)
            + line("Every term is at least 0, so the sum is at least 0. A sum of squares cannot be negative.", 20, top=10)
        ), 64, 360, 760, 220),
        card("IN THIS UNIT", (
            line("The test statistic will be a sum of squared, scaled gaps. How many gaps are free to vary sets the df, and it is different for each test.", 19, MUTED, top=8)
        ), 856, 360, 360, 220),
    ], "Now add squares. One squared z has 1 degree of freedom. Two independent squared z-scores added together have 2. In general k independent squared z-scores added together give the chi-square with k degrees of freedom. "
       "The mean of one squared z is 1, so the mean of the sum of k of them is k. That is the fact to remember: the mean equals the degrees of freedom. "
       "In this course you will not add up z-scores yourself. The test statistics in the next sections are built from squared gaps, and the degrees of freedom depend on the test. For now, remember that each df gives its own curve, and the sum of squares can never be negative. "
       "The likely mistake is to treat df as the sample size. Sometimes it is close, but each test has its own rule."))

    # 4 five facts
    out.append(b.section([
        b.backdrop(),
        head("The facts to know", "Shape, center, and spread", 40),
        card("THE CURVE", (
            line("<b>1</b> &nbsp; Never negative. It starts at 0 and runs to the right forever.", 21, top=0)
            + line("<b>2</b> &nbsp; Not symmetric. It is <b>skewed right</b>, with a long right tail.", 21, top=12)
            + line("<b>3</b> &nbsp; One curve for each df: " + chi2("df") + ", df = 1, 2, 3, ...", 21, top=12)
            + line("<b>4</b> &nbsp; Mean " + s.m(r"\mu=df") + ", &nbsp; standard deviation " + s.m(r"\sigma=\sqrt{2\,df}") + ".", 21, top=12)
            + line("<b>5</b> &nbsp; For df ≥ 3 the peak is at " + s.m(r"df-2") + ", left of the mean.", 21, top=12)
            + line("<b>6</b> &nbsp; As df grows, the curve is more symmetric and looks normal.", 21, top=12)
        ), 64, 130, 700, 350),
        chi_panel(796, 130, 420, 330, "df = 7 · PEAK AND MEAN", [(7, TEAL, "df = 7")], 24, 0.13,
                  marks=[(5, "peak 5", 7), (7, "mean 7", 7)], label_size=14),
        note_line("The mean is pulled right of the peak by the long tail. Same as the skewed-right histograms from Unit 2.", 480, left=796, width=420, size=18),
        note_line("Chi-square values are not z-scores. A value of 9 is not 9 standard deviations from anything.", 590, size=20, color="#1c242c"),
    ], "Six facts, and they are all in section 11.1. One: the values are never negative. Two: the curve is skewed right. Three: there is one curve for every df. "
       "Four: the mean equals the degrees of freedom, and the standard deviation is the square root of twice the degrees of freedom. So df 7 has mean 7 and standard deviation the square root of 14, which is 3.742. "
       "Five: for df at least 3 the peak is at df minus 2. In the picture the peak is at 5 and the mean is at 7, just right of the peak, because the long right tail drags the mean. This is the skewed-right pattern from Unit 2: the mean is to the right of the highest point. "
       "Six: for large df the curve looks more and more like a normal curve. "
       "The likely mistake is to read a chi-square value like a z-score. It is not a count of standard deviations. It is a sum of squares."))

    # 5 shape changes with df
    out.append(b.section([
        b.backdrop(),
        head("How the shape changes", "Same family, different df", 40),
        chi_panel(64, 130, 690, 410, "CHI-SQUARE CURVES · df = 2, 4, 8, 15",
                  [(2, TEAL, "2"), (4, AMBER, "4"), (8, PURPLE, "8"), (15, BRICK, "15")], 32, 0.55,
                  extras=[(0.7, 0.93, "df = 2", TEAL), (3.1, 0.60, "df = 4", AMBER), (8.3, 0.34, "df = 8", PURPLE), (17.5, 0.20, "df = 15", BRICK)],
                  label_size=15),
        card("AS DF GOES UP", (
            line("<b>The peak moves right.</b> Mean = df, peak = df − 2.", 19, top=8)
            + line("<b>The curve spreads out.</b> The standard deviation " + s.m(r"\sqrt{2\,df}") + " grows.", 19, top=10)
            + line("<b>The peak gets lower and the curve gets more symmetric.</b>", 19, top=10)
        ), 788, 130, 428, 250),
        card("SMALL DF", (
            line("df = 1 and 2: no hump. The curve starts high and falls. From df = 3 on there is a hump.", 19, top=8)
        ), 788, 400, 428, 140),
        note_line("The area under every one of these curves is 1.", 560, size=20, color="#1c242c"),
    ], "Here are four members of the family. df 2 is the tall curve that starts at 0.5 and falls. df 4 has a small hump near 2. df 8 has a hump near 6. df 15 has a hump near 13 and is much flatter. "
       "Watch three things as df increases. The peak moves to the right, because it is at df minus 2. The curve spreads out, because the standard deviation grows like the square root of 2 df. And the peak drops, because the same total area of 1 is spread over a wider range. "
       "For df 1 and df 2 there is no hump. For df 3 and above there is one. "
       "The likely mistake is to think a bigger df means a taller curve. It is the reverse: wider and lower."))

    # 6 four panels
    panel_specs = [(2, 12, 0.56), (3, 14, 0.26), (10, 30, 0.105), (30, 70, 0.06)]
    blocks = [b.backdrop(), head("How the shape changes", "Skewed right, less so as df grows", 38)]
    for i, (df, xmax, ymax) in enumerate(panel_specs):
        left = 64 + (i % 2) * 584
        topy = 130 + (i // 2) * 232
        mode = max(df - 2, 0)
        marks = [(df, f"mean {df}  (no hump)", df)] if df < 3 else []
        if df >= 3:
            marks = [(mode, f"peak {mode}", df), (df, f"mean {df}", df)] if df > 3 else [(1, "peak 1", df), (3, "mean 3", df)]
        blocks.append(chi_panel(left, topy, 568, 216, f"df = {df}", [(df, TEAL, "")], xmax, ymax, marks=marks,
                                label_size=14, extras=[]))
    blocks.append(note_line("df = 30 is already close to a bell. The mean is still a little right of the peak, and the right tail is still a little longer.", 600, size=19, color="#1c242c"))
    out.append(b.section(blocks,
        "Four panels. df 2: the curve is highest at 0 and drops, with no hump. df 3: first with a hump, peak at 1, mean at 3. Notice how far the mean is from the peak. "
        "df 10: peak at 8, mean at 10. The skew is milder. df 30: peak at 28, mean at 30. It looks almost like a bell, but not quite. "
        "The gap between the peak and the mean is always 2, but compared with the spread of the curve it gets smaller and smaller. That is why large df looks normal. "
        "The likely mistake is to say the curve becomes symmetric at some exact df. It only gets closer. The book says that when df is bigger than 90 you can use a normal curve for it."))

    # 7 mean and sd with table
    rows = (
        '<table style="border-collapse:collapse;font-size:20px;line-height:1.2;width:100%;">'
        f'<tr><th style="text-align:left;padding:7px 10px;color:{TEAL};border-bottom:2px solid #d5e0de;">df</th>'
        f'<th style="text-align:right;padding:7px 10px;color:{TEAL};border-bottom:2px solid #d5e0de;">mean = df</th>'
        f'<th style="text-align:right;padding:7px 10px;color:{TEAL};border-bottom:2px solid #d5e0de;">sd = √(2 df)</th>'
        f'<th style="text-align:right;padding:7px 10px;color:{TEAL};border-bottom:2px solid #d5e0de;">peak = df − 2</th></tr>'
    )
    for df in (3, 5, 10, 20, 50):
        rows += (
            f'<tr><td style="padding:7px 10px;font-weight:700;">{df}</td><td style="padding:7px 10px;text-align:right;">{df}</td>'
            f'<td style="padding:7px 10px;text-align:right;">{f(math.sqrt(2 * df), 3)}</td><td style="padding:7px 10px;text-align:right;">{df - 2}</td></tr>'
        )
    rows += "</table>"
    out.append(b.section([
        b.backdrop(),
        head("The facts to know", "Mean, spread, and the normal look-alike", 38),
        b.text_block(b.card_shell('<p style="margin:0;' + LABEL + '">CENTER AND SPREAD</p><div style="height:8px;"></div>' + rows, 340), 64, 130, 600),
        card("LARGE DF", (
            line("When df is large the curve is close to " + s.m(r"N(\mu=df,\ \sigma=\sqrt{2\,df})") + ".", 19, top=8)
            + line("df = 1000: mean 1000, sd " + f(SD[1000], 2) + ".", 19, top=8)
            + line("P(χ² &gt; 1050): exact " + f(P_1000, 4) + ", normal " + f(P_1000_Z, 4) + ".", 19, TEAL, top=10, weight=650)
            + line("df = 30 is too small: P(χ² &gt; 40.256) is 0.1000 exact but " + f(P_30_Z, 4) + " from a normal curve.", 18, MUTED, top=10)
        ), 696, 130, 520, 340),
        note_line("In class we use the table or a calculator for chi-square areas, not the normal curve. The normal look-alike is a fact about the shape, not a shortcut.", 500, size=19, color="#1c242c"),
    ], "The table has the three formulas worked out for five values of df. Mean is df. Standard deviation is the square root of 2 df. Peak is df minus 2. "
       "Check df 10: the mean is 10, the standard deviation is the square root of 20, which is 4.472. "
       "On the right is the idea that large df looks normal. With df 1000 the mean is 1000 and the standard deviation is 44.72. The chance of a value above 1050 is 0.1325 exactly, and the normal curve gives 0.1318. Very close. "
       "With df 30 it is not good enough: the exact tail beyond 40.256 is 0.1000 and the normal curve says 0.0927. The skew is still there. "
       "So in this course we always use the table or the calculator for areas. "
       "The likely mistake is using the normal curve for chi-square areas because the curve looks like a bell."))

    # 8 Try it 1
    out.append(b.section([
        b.activity_head("Your turn · Try It 1 · 3 minutes", "Describe a chi-square curve",
                        "A chi-square distribution has 7 degrees of freedom."),
        card("THE QUESTIONS", (
            line("<b>a.</b> What are the mean and the standard deviation?", 22, top=8)
            + line("<b>b.</b> Where is the peak? Is it left or right of the mean?", 22, top=14)
            + line("<b>c.</b> Can a value of " + s.m(r"\chi^2=-2") + " happen?", 22, top=14)
            + line("<b>d.</b> Which is more skewed to the right, df = 3 or df = 12?", 22, top=14)
        ), 64, 190, 560, 360),
        card("THE WORK", (
            answer("<b>a.</b> Mean = df = 7. " + s.m(r"\sigma=\sqrt{2\cdot7}=\sqrt{14}=" + f(SD[7], 3)), 20, top=0, fragment=0)
            + answer("<b>b.</b> The peak is at " + s.m(r"7-2=5") + ", <b>left</b> of the mean. The tail pulls the mean right.", 20, top=12, fragment=1)
            + answer("<b>c.</b> No. A sum of squares is at least 0.", 20, top=12, fragment=2)
            + answer("<b>d.</b> df = 3. Smaller df, more skew.", 20, top=12, fragment=3)
        ), 656, 190, 560, 360),
        calc_line("sqrt(2*7)", "3.742", 580, graph=G),
    ], "Your turn. Three minutes. A chi-square with 7 degrees of freedom. "
       "Click through. A: the mean is 7 and the standard deviation is the square root of 14, which is 3.742. B: the peak is at 5, to the left of the mean at 7. C: no, a chi-square value cannot be negative, since it is a sum of squares. D: df 3 is the more skewed. Smaller df gives more skew. "
       "Ask for a show of hands on D before you click. The likely mistake on B is saying the peak is at the mean. That is true for a normal curve and false here."))

    # 9 reading the table
    out.append(b.section([
        b.backdrop(),
        head("Reading the table", "Right-tail area, df, and the critical value", 38),
        b.text_block(
            b.card_shell('<p style="margin:0;' + LABEL + '">CHI-SQUARE TABLE · AREA IN THE RIGHT TAIL</p><div style="height:8px;"></div>'
                         + table_html(range(1, 11), (0.10, 0.05, 0.025, 0.01), {(5, 0.05)}, size=17), 430),
            64, 130, 560),
        chi_panel(656, 130, 560, 250, "df = 5 · AREA TO THE RIGHT OF 11.070 IS 0.05", [(5, TEAL, "df = 5")], 24, 0.17,
                  shade=(5, CRIT[(5, 0.05)], None), marks=[(CRIT[(5, 0.05)], "11.070", 5)], shade_label="0.05", label_size=15),
        card("HOW TO READ IT", (
            line("<b>1</b> &nbsp; Go down to the row for df.", 18, top=0)
            + line("<b>2</b> &nbsp; Go across to the column for the right-tail area.", 18, top=6)
            + answer("<b>3</b> &nbsp; The number inside is the <b>critical value</b>: df = 5, area 0.05 gives <b>11.070</b>.", 18, top=6, fragment=0)
        ), 656, 400, 560, 160),
        note_line("The table tells you the right-tail area only. Left tail = 1 − right tail. A chi-square value is never negative, so the table has no negative side.", 580, size=18, color="#1c242c"),
    ], "This is the chi-square table, set up the way our book prints it: each row is a degrees of freedom, each column is the area in the right tail, and the numbers inside are chi-square values. "
       "To find a critical value: go down to the row for the degrees of freedom, go across to the column for the right-tail area, and read the number. With df 5 and a right-tail area of 0.05, the table says 11.070. Click to show the steps. "
       "The picture shows what that means: the area under the curve to the right of 11.070 is 0.05. "
       "Compare with the z table you used earlier. That table gives the area to the left of a z. This one gives the area to the right, so no flipping is needed for a right-tailed test. "
       "The likely mistake is reading the wrong column: the area is the tail to the right, not to the left."))

    # 10 value to area
    out.append(b.section([
        b.backdrop(),
        head("Reading the table", "From a chi-square value to the p-value", 38),
        card("EXAMPLE · df = 6, χ² = 14.0", (
            line("Row 6 of the table: <b>12.592</b> is the 0.05 column and <b>14.449</b> is the 0.025 column.", 19, top=8)
            + answer("14.0 is between them, so the area to its right is <b>between 0.025 and 0.05</b>.", 19, top=10, fragment=0)
            + answer("The calculator gives " + s.m(r"P(\chi^2_6>14.0)=" + f(P_6_14, 4)) + ".", 21, top=12, fragment=1)
        ), 64, 130, 560, 260),
        chi_panel(656, 130, 560, 260, "df = 6 · RIGHT TAIL BEYOND 14.0", [(6, TEAL, "df = 6")], 26, 0.14,
                  shade=(6, 14.0, None), marks=[(14.0, "14.0", 6)], shade_label=f(P_6_14, 4), label_size=15),
        card("LEFT TAIL", (
            line("Area to the left of 14.0 = 1 − " + f(P_6_14, 4) + " = <b>" + f(LEFT_6_14, 4) + "</b>.", 20, top=8)
        ), 64, 410, 560, 100),
        card("EXACTLY ON THE TABLE", (
            line("df = 4, χ² = 9.488 has right-tail area 0.05. df = 3, χ² = 6.251 has area 0.10.", 19, top=8)
        ), 656, 410, 560, 100),
        calc_line("χ²cdf(14,1E99,6)", "0.0296. TI-84: 2nd VARS, 8:χ²cdf(", 535, graph=G),
        note_line("With the table alone you can only bracket the p-value. The calculator gives the number.", 585, size=19, color="#1c242c"),
    ], "Now go the other way. We know the chi-square value and want the area to its right, which will be the p-value in the tests. "
       "Example: df 6 and a chi-square of 14.0. Look in row 6. 12.592 is in the 0.05 column and 14.449 is in the 0.025 column. 14.0 is between those two, so the area to the right is between 0.025 and 0.05. Click. "
       "With a calculator we can be exact: the area is 0.0296. On the TI-84: second VARS, option 8, chi-square cdf, lower bound 14, upper bound a big number like 1 E 99, df 6. Click. "
       "The area to the left is 1 minus that, 0.9704. "
       "A value that sits exactly on a table entry: 9.488 with df 4 is 0.05, and 6.251 with df 3 is 0.10. "
       "The likely mistake is entering the lower bound 0 instead of the value. Chi-square cdf from 0 to 14 is the left tail, not the p-value."))

    # 11 calculators
    out.append(b.section([
        b.backdrop(),
        head("Calculators", "Three ways to get the same area", 40),
        card("TABLE", (
            line("Gives the <b>critical value</b> for the common right-tail areas: 0.10, 0.05, 0.025, 0.01, 0.005.", 19, top=8)
            + line("For a p-value it brackets: between two columns.", 19, MUTED, top=10)
        ), 64, 140, 360, 240),
        card("TI-84", (
            line("<b>2nd VARS</b>, 8:χ²cdf(", 20, top=8)
            + line("χ²cdf(lower, upper, df)", 20, TEAL, top=8, weight=650)
            + line("Right tail: upper = 1E99. The TI-84 has no inverse for chi-square, so for a critical value use the table.", 17, MUTED, top=10)
        ), 460, 140, 360, 240),
        card("DESMOS CLASS GRAPH", (
            line("Slide k for the df. Move c. The shaded right-tail area p shows on screen.", 19, top=8)
            + line("Desmos has no chi-square command, so the graph builds the curve and integrates it.", 17, MUTED, top=10)
        ), 856, 140, 360, 240),
        card("CHECK YOURSELF", (
            line(s.m(r"P(\chi^2_5>11.07)=" + f(chisq.upper(11.07, 5), 4)) + " &nbsp; " + s.m(r"P(\chi^2_{10}>18.307)=" + f(chisq.upper(18.307, 10), 4)), 21, top=8)
            + line("All of these should match the table to three decimals.", 18, MUTED, top=8)
        ), 64, 420, 1152, 110),
        calc_line("χ²cdf(11.07,1E99,5)", "0.0500", 560, graph=G),
    ], "Three tools. The table gives critical values. The TI-84 gives areas with chi-square cdf, in the distribution menu, option 8. Lower bound, upper bound, df. For a right tail, use 1 E 99 as the upper bound. The TI-84 has no inverse chi-square, so for a critical value you use the table, or the class Desmos graph. "
       "Desmos does not have a chi-square command, so our class graph writes the density with a factorial and integrates it. You slide k and c and read the area. "
       "A good habit is to check one answer two ways. The area to the right of 11.07 with df 5 is 0.0500 by both methods. "
       "The likely mistake is typing a small number for the upper bound, like 100. With a large df the curve still has area beyond 100."))

    # 12 Try It 2
    out.append(b.section([
        b.activity_head("Your turn · Try It 2 · 5 minutes", "Critical values and areas",
                        "Use the table, then check with the calculator."),
        card("THE PROBLEMS", (
            line("<b>a.</b> df = 3. Find the value with right-tail area <b>0.10</b>.", 21, top=8)
            + line("<b>b.</b> df = 8. Find the value with right-tail area <b>0.01</b>.", 21, top=14)
            + line("<b>c.</b> df = 10. Find the right-tail area of " + s.m(r"\chi^2=10") + ".", 21, top=14)
            + line("<b>d.</b> df = 20. Bracket the right-tail area of " + s.m(r"\chi^2=35") + ".", 21, top=14)
        ), 64, 190, 560, 340),
        card("THE ANSWERS", (
            answer("<b>a.</b> 6.251", 22, top=0, fragment=0)
            + answer("<b>b.</b> 20.090", 22, top=12, fragment=1)
            + answer("<b>c.</b> Row 10 starts at 15.987 for area 0.10, and 10 is well below it. The area is more than 0.10: calculator " + f(P_10_10, 4) + ".", 19, top=12, fragment=2)
            + answer("<b>d.</b> 34.170 is area 0.025 and 37.566 is area 0.01. So the area is between 0.01 and 0.025: calculator " + f(P_20_35, 4) + ".", 19, top=12, fragment=3)
        ), 656, 190, 560, 340),
        calc_line("χ²cdf(10,1E99,10)", "0.4405 for part c", 560, graph=G),
    ], "Your turn, five minutes, with the table. A: df 3, area 0.10, the table says 6.251. B: df 8, area 0.01, 20.090. "
       "C: df 10 and a chi-square of 10. The first number in row 10 is 15.987 for area 0.10. A value of 10 is smaller, so more area is to its right. The calculator says 0.4405. "
       "D: df 20 and a chi-square of 35. In row 20, 34.170 is the 0.025 column and 37.566 is the 0.01 column. 35 is between them, so the area is between 0.01 and 0.025. The calculator says 0.0201. "
       "The likely mistake on C and D is asking whether the area gets bigger or smaller. Larger chi-square, smaller right-tail area."))

    # 13 why right-tailed
    out.append(b.section([
        b.backdrop(),
        head("Why right-tailed?", "A chi-square test only looks at the right tail", 38),
        chi_panel(64, 130, 640, 340, "df = 5 · SMALL VALUES, LARGE VALUES", [(5, TEAL, "df = 5")], 24, 0.2,
                  shade=(5, CRIT[(5, 0.05)], None), marks=[(CRIT[(5, 0.05)], "critical value 11.070", 5)], shade_label="p-value area", label_size=15,
                  extras=[(0.3, 0.95, "small χ²: data fit H₀", MUTED), (12.6, 0.4, "large χ²: far from H₀", BRICK)]),
        card("WHAT THE STATISTIC DOES", (
            line(s.m(r"\chi^2=\sum\dfrac{(O-E)^2}{E}"), 24, top=6)
            + line("O is the observed count and E is the count expected if " + H0 + " is true.", 18, MUTED, top=8)
            + line("A gap of 3 and a gap of −3 both square to 9. <b>Every term is ≥ 0.</b>", 19, top=10)
        ), 736, 130, 480, 225),
        card("SO THE TAIL IS ON THE RIGHT", (
            line("Small χ²: the data are close to what " + H0 + " predicts.", 18, top=6)
            + line("Large χ²: at least one gap is big. That is evidence <b>against</b> " + H0 + ".", 18, top=8)
        ), 736, 368, 480, 170),
        note_line("Only large values reject. So the p-value is always the area to the <b>right</b> of the test statistic.", 552, size=22, color="#1c242c"),
        note_line("Exception to remember for later: the single-variance test in section 11.2 can also use a left tail. The goodness-of-fit, independence, and homogeneity tests are always right-tailed.", 602, size=17),
    ], "Here is the big idea of the section. The tests in this unit are built from the statistic chi-square equals the sum of observed minus expected, squared, over expected. Observed is what we counted. Expected is what we would count if the null hypothesis were true. "
       "Each gap is squared, so a gap of 3 above and a gap of 3 below both count the same, 9. Every term is zero or positive. "
       "If the data match the null, every gap is small and the statistic is near 0, on the left side of the curve. If the data disagree with the null, some gap is big and the statistic is large, on the right side. Only the right side is evidence against the null. "
       "So the p-value is always the area to the right of the test statistic. We never double it and we never use the left tail. "
       "A note for later: the test of a single variance in section 11.2 is built differently and can have a left tail. The three tests in the rest of the unit, goodness of fit, independence, and homogeneity, are always right-tailed. "
       "The likely mistake is looking for a left-tailed or two-tailed chi-square test in those three. They do not exist."))

    # 14 decision rule
    out.append(b.section([
        b.backdrop(),
        head("Why right-tailed?", "Compare with α, or with the critical value", 38),
        chi_panel(64, 130, 560, 280, "df = 5 · α = 0.05 · CRITICAL VALUE 11.070", [(5, TEAL, "df = 5")], 24, 0.17,
                  shade=(5, CRIT[(5, 0.05)], None), marks=[(8.4, "8.4", 5), (13.2, "13.2", 5)], shade_label="α = 0.05", label_size=14),
        card("TEST STATISTIC 13.2", (
            line(s.m(r"P(\chi^2_5>13.2)=" + f(P_5_132, 4)), 22, top=8)
            + line("13.2 is <b>beyond</b> 11.070, in the shaded tail. p-value " + f(P_5_132, 4) + " ≤ 0.05.", 19, top=8)
            + answer("Reject " + H0 + ".", 22, top=10, fragment=0)
        ), 656, 130, 560, 200),
        card("TEST STATISTIC 8.4", (
            line(s.m(r"P(\chi^2_5>8.4)=" + f(P_5_84, 4)), 22, top=8)
            + line("8.4 is <b>before</b> 11.070. p-value " + f(P_5_84, 4) + " &gt; 0.05.", 19, top=8)
            + answer("Fail to reject " + H0 + ".", 22, top=10, fragment=1)
        ), 656, 350, 560, 200),
        card("TWO WAYS, SAME DECISION", (
            line("<b>p-value ≤ α</b> reject. &nbsp; <b>χ² &gt; critical value</b> reject. Same rule, two views.", 19, top=6)
        ), 64, 430, 560, 120),
        calc_line("χ²cdf(13.2,1E99,5)", "0.0216", 580, graph=G),
    ], "The decision rule you learned in Unit 6 is unchanged. Compare the p-value with alpha. The p-value is the area to the right of the test statistic. "
       "In the picture, df 5, alpha 0.05, and the critical value 11.070. Any test statistic past 11.070 puts the p-value below 0.05. "
       "Test statistic 13.2: the area to the right is 0.0216, which is less than or equal to 0.05, so reject the null. Click. "
       "Test statistic 8.4: the area to the right is 0.1355, which is more than 0.05, so fail to reject. Click. "
       "There is also a second way, compare the statistic with the critical value. They always agree. "
       "The likely mistake is the wording. A test never accepts the null. We reject it, or we fail to reject it."))

    # 15 z, t, chi-square
    out.append(b.section([
        b.backdrop(),
        head("Putting it together", "z, t, and chi-square side by side", 38),
        card("NORMAL · z", (
            line("Symmetric. Can be negative.", 19, top=8)
            + line("Mean 0, sd 1. One curve.", 19, top=8)
            + line("Tails: left, right, or both.", 19, top=8)
            + line("Table gives area to the <b>left</b>.", 19, TEAL, top=10, weight=650)
        ), 64, 140, 360, 330),
        card("STUDENT'S t", (
            line("Symmetric. Can be negative.", 19, top=8)
            + line("Mean 0. One curve for each df.", 19, top=8)
            + line("Tails: left, right, or both.", 19, top=8)
            + line("Table gives the <b>right</b> tail for a t.", 19, TEAL, top=10, weight=650)
        ), 460, 140, 360, 330),
        card("CHI-SQUARE · χ²", (
            line("<b>Never negative.</b> Skewed right.", 19, top=8)
            + line("Mean = df. One curve for each df.", 19, top=8)
            + line("Tail: <b>right only</b> for the tests in this unit.", 19, top=8)
            + line("Table gives the <b>right</b> tail.", 19, TEAL, top=10, weight=650)
        ), 856, 140, 360, 330),
        note_line("All three: a bigger test statistic, a smaller p-value, and the same rule: p-value ≤ α, reject " + H0 + ".", 500, size=21, color="#1c242c"),
        note_line("Chi-square is the first of these that is not symmetric.", 560, size=20),
    ], "Compare with the curves from before. The normal and the t curves are symmetric, can be negative, and can have a left, right, or two-sided tail. Chi-square is not symmetric, cannot be negative, and for our tests has only the right tail. "
       "The table for the normal curve in this course gives area on the left. The chi-square table in the book gives area on the right. "
       "What does not change: a more extreme test statistic means a smaller p-value, and the decision is p-value less than or equal to alpha means reject. "
       "The likely mistake is to carry over the two-tailed habit from z and t."))

    # 16 preview df
    out.append(b.section([
        b.backdrop(),
        head("Looking ahead", "The df comes from the test", 40),
        card("SECTION 11.2 · ONE VARIANCE", (
            line(s.m(r"df=n-1") + ". Compares " + s.m(r"s^2") + " with " + s.m(r"\sigma_0^2") + ".", 20, top=8)
            + line("Can be right, left, or two-tailed.", 18, MUTED, top=8)
        ), 64, 140, 360, 190),
        card("SECTION 11.3 · GOODNESS OF FIT", (
            line(s.m(r"df=") + " number of categories − 1.", 20, top=8)
            + line("Right-tailed. Does the data fit a claimed distribution?", 18, MUTED, top=8)
        ), 460, 140, 360, 190),
        card("SECTION 11.4 · INDEPENDENCE", (
            line(s.m(r"df=(r-1)(c-1)") + ", rows and columns.", 20, top=8)
            + line("Right-tailed. Are two variables related?", 18, MUTED, top=8)
        ), 856, 140, 360, 190),
        card("EVERY CHI-SQUARE TEST", (
            line("<b>1</b> &nbsp; State " + H0 + " and " + HA + ".  <b>2</b> &nbsp; Find the df.  <b>3</b> &nbsp; Compute " + X2 + ".", 20, top=8)
            + line("<b>4</b> &nbsp; p-value = area to the right.  <b>5</b> &nbsp; Compare with α. Write the conclusion.", 20, top=10)
        ), 64, 360, 1152, 140),
        note_line("Today's skills, reading the curve and the table, are step 4.", 530, size=21, color="#1c242c"),
    ], "A preview of where the skills go. In the coming sections each test has its own rule for the degrees of freedom. The single-variance test uses n minus 1. Goodness of fit uses the number of categories minus 1. The test of independence uses rows minus 1 times columns minus 1. "
       "The five steps are the same as in Units 7 and 8. State the hypotheses, find the df, compute the statistic, find the p-value as the area to the right, compare with alpha and write a sentence. Today's skills are step 4. "
       "Check the assignment page in your course for which of these sections are in this unit. "
       "The likely mistake is to use n minus 1 for everything. Each test has its own df rule."))

    # 17 MC 1
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice", "Which value can a chi-square statistic take?", 40),
        card("QUESTION 1", (
            line("A chi-square test statistic has been computed several times. Which values are <b>possible</b>?", 20, top=10)
        ), 64, 130, 1152, 90),
        *choices([
            ("A", "−2.4"),
            ("B", "0"),
            ("C", "5.8"),
            ("D", "Both B and C"),
        ], 240, correct="D", step=76),
        reveal_text("D. A chi-square value is a sum of squares, so it is 0 or more. 0 happens only when every observed count equals its expected count. 5.8 is fine. −2.4 is impossible.", 72, 560, 1136),
    ], "Question one. Which values are possible for a chi-square statistic? Think sum of squares. Minus 2.4 is impossible. Zero is possible but rare: it means every observed count equals the expected count. 5.8 is fine. So D. Click to show. "
       "The likely mistake is choosing C only. Zero is a legal value."))

    # 18 MC 2
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice", "Find the right-tail area and decide", 40),
        card("QUESTION 2", (
            line("df = 6. The test statistic is " + s.m(r"\chi^2=14.0") + ". Use α = 0.05. Which statement is correct?", 20, top=10)
        ), 64, 130, 1152, 90),
        *choices([
            ("A", "p-value = 0.9704, fail to reject " + H0),
            ("B", "p-value = 0.0296, reject " + H0),
            ("C", "p-value = 0.0592, fail to reject " + H0 + " (two-tailed)"),
            ("D", "p-value = 0.0296, fail to reject " + H0),
        ], 240, correct="B", step=76),
        reveal_text("B. The p-value is the area to the right: " + f(P_6_14, 4) + " ≤ 0.05, so reject. A is the left tail. C doubles the tail, which chi-square tests never do. D has the right p-value but the wrong decision.", 72, 560, 1136),
    ], "Question two. df 6 and the statistic 14.0. The p-value is the area to the right of 14.0, 0.0296. It is below 0.05, so reject. B. Click. "
       "A is the left tail, 0.9704. C doubles the area as if it were two-tailed. D has the right p-value and the wrong decision. "
       "The likely mistake is A. When you look up an area for a chi-square test, always look to the right."))

    # 19 quick check
    out.append(b.quick("Chi-square facts, in 30 seconds", [
        ("The mean of a chi-square curve with df = 12 is",
         [("A", "6"), ("B", "10"), ("C", "12")], "C",
         "The mean equals the df."),
        ("The shape of a chi-square curve is",
         [("A", "Symmetric"), ("B", "Skewed right"), ("C", "Skewed left")], "B",
         "Never negative, long right tail."),
        ("A chi-square test statistic is large. The p-value is",
         [("A", "Large"), ("B", "Small"), ("C", "Negative")], "B",
         "Right-tail area gets smaller."),
    ], "Answers: 1C, 2B, 3B. The mean is the degrees of freedom, 12. The curve is skewed right. A large statistic is far into the right tail, so the area to its right, the p-value, is small. "
       "Section 11.1 has no homework of its own in this plan. Use the practice slides and the table."))

    # 20 closing
    out.append(closing_slide())
    return out


def closing_slide():
    notes = (
        "Three things to take away. The curve: never negative, skewed right, mean equal to df. The table and the calculator: the area in the right tail, and the critical value. The reason: every test in this unit uses only the right tail, because the statistic is a sum of squares. "
        "The Desmos class graph lets you slide the df and the cut-off and watch the right-tail area. Next section is the first test that uses this curve."
    )
    lines = [
        "The curve: never negative, skewed right, mean = df, sd = √(2 df).",
        "The table: row = df, column = right-tail area, entry = critical value.",
        "The tests: chi-square is a sum of squares, so only the right tail rejects " + H0 + ".",
    ]
    if u.is_live(G):
        return b.closing("Before you leave", "The chi-square curve, ready to use", lines,
                         ("Next section", "A first chi-square test."),
                         "Practice: the Try It slides and the table in the book's appendix.", notes, graph=G)
    body = "".join(
        f'<p style="margin:0 0 14px;color:#1c242c;font-size:26px;line-height:1.35;">{x}</p>' for x in lines
    )
    return b.section([
        b.backdrop(),
        b.text_block(b.kicker("Before you leave") + b.title("The chi-square curve, ready to use", 46), 72, 56, 1100),
        b.text_block(body, 72, 210, 1080),
        b.text_block(b.card_shell(
            f'<p style="margin:0;color:{TEAL};font-size:14px;font-weight:700;letter-spacing:0.12em;">NEXT</p>'
            f'<p style="margin:10px 0 0;color:#1c242c;font-size:28px;font-weight:650;">Next section</p>'
            f'<p style="margin:8px 0 0;color:{MUTED};font-size:20px;">A first chi-square test.</p>', 130,
        ), 72, 430, 690, 130),
        b.text_block(f'<p style="margin:0;color:{MUTED};font-size:18px;">Practice: the Try It slides and the table in the book\'s appendix.</p>', 72, 590, 690),
        b.text_block(
            '<div style="background:#ffffff;border:2px dashed #2a6f7a;border-radius:18px;padding:18px 22px;'
            'height:190px;box-sizing:border-box;">'
            f'<p style="margin:0;{LABEL}">CLASS GRAPH</p>'
            '<p style="margin:10px 0 0;color:#1c242c;font-size:20px;line-height:1.3;">'
            'The Desmos link and QR code for the chi-square class graph will be posted here.</p></div>',
            792, 430, 416,
        ),
    ], notes)


DECKS = [
    ("11.1-chi-square-distribution", "math117-11-1-chi-square-distribution",
     "MATH 117 · 11.1 Facts about the chi-square distribution",
     "Shape, mean and df, the table and calculator for right-tail areas, and why the tests are right-tailed.",
     slides_111),
]


def publish(folder):
    """Copy the built lesson into docs/ with the shared ../lib paths. Nothing else in docs/ changes."""
    import publish_site as site
    source = site.SLIDES / folder
    target = site.DOCS / folder
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)
    (target / "index.html").write_text(site.rewrite((source / "index.html").read_text()))
    for child in source.iterdir():
        if child.name in ("index.html", "lib") or child.name.startswith("."):
            continue
        dest = target / child.name
        if child.is_dir():
            shutil.copytree(child, dest, ignore=shutil.ignore_patterns(".DS_Store"))
        else:
            shutil.copy2(child, dest)
    print(f"published {target}")


def main():
    for folder, slug, title, description, builder in DECKS:
        b.write_deck(folder, slug, title, description, builder)
        publish(folder)


if __name__ == "__main__":
    main()
