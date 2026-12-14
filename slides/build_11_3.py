"""Unit 9, section 11.3, Test of independence.

OpenStax Introductory Statistics 2e, section 11.3. The volunteer table is the book's example.
The movie, breakfast, and Try It tables are class examples written for this deck. Every count,
expected value, test statistic, and p-value on a slide is computed here, not typed.

Run from the slides folder:  python3 build_11_3.py
It writes slides/11.3-test-of-independence and docs/11.3-test-of-independence.
"""

import math
import shutil
from pathlib import Path

import build_2_2_to_2_7 as b
import build_6 as s
from build_9 import H0, HA, LABEL, answer, head, line
from build_9 import card as _card

UNIT = "Unit 9 · Chi-square"
ROOT = Path(__file__).resolve().parent.parent
MUTED = "#5d6670"
TEAL = "#2a6f7a"
INK = "#1c242c"

# The saved Desmos class graph. Build it with M117.build("11.3") in desmos_graphs.js, save it in the
# instructor account, and replace the placeholder. While the URL says PLACEHOLDER the deck shows a
# marked placeholder card and no link.
GRAPH_URL = "https://www.desmos.com/calculator/PLACEHOLDER_11_3"
b.GRAPHS["11.3"] = GRAPH_URL


def is_live():
    return "PLACEHOLDER" not in GRAPH_URL


# ---------------------------------------------------------------- numbers

def upper_gamma(a, x):
    """The regularized upper incomplete gamma function Q(a, x)."""
    if x <= 0:
        return 1.0
    if x < a + 1:
        term = total = 1 / a
        n = a
        while True:
            n += 1
            term *= x / n
            total += term
            if abs(term) < abs(total) * 1e-16:
                break
        return 1 - total * math.exp(-x + a * math.log(x) - math.lgamma(a))
    tiny = 1e-300
    bb = x + 1 - a
    c = 1 / tiny
    d = 1 / bb
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        bb += 2
        d = an * d + bb
        d = tiny if abs(d) < tiny else d
        c = bb + an / c
        c = tiny if abs(c) < tiny else c
        d = 1 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-15:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi_p(x, df):
    """P(chi-square with df degrees of freedom > x)."""
    return upper_gamma(df / 2, x / 2)


def chi_pdf(x, df):
    if x <= 0:
        return 0.0
    return math.exp((df / 2 - 1) * math.log(x) - x / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2))


class Test:
    def __init__(self, observed):
        self.O = observed
        self.r, self.c = len(observed), len(observed[0])
        self.row = [sum(r) for r in observed]
        self.col = [sum(c) for c in zip(*observed)]
        self.n = sum(self.row)
        self.E = [[ri * cj / self.n for cj in self.col] for ri in self.row]
        self.X = [[(o - e) ** 2 / e for o, e in zip(ro, re)] for ro, re in zip(observed, self.E)]
        self.chi = sum(sum(r) for r in self.X)
        self.df = (self.r - 1) * (self.c - 1)
        self.p = chi_p(self.chi, self.df)
        self.min_e = min(min(r) for r in self.E)


def check(label, got, want, tol):
    if abs(got - want) > tol:
        raise SystemExit(f"{label}: computed {got}, expected {want}")


def f(v, d=2):
    return f"{v:.{d}f}"


def pf(p):
    """A p-value for a slide: four decimals, or 0.0000 and the real size when it is tiny."""
    return f"{p:.4f}"


# The class example (not from the book): movie preference by age group.
MOVIE_ROWS = ["Under 30", "30 to 49", "50 and over"]
MOVIE_COLS = ["Action", "Comedy", "Drama"]
MOVIE = Test([[52, 38, 20], [41, 45, 44], [22, 37, 61]])
check("movie chi", MOVIE.chi, 33.061, 0.0005)
check("movie p", MOVIE.p, 1.16e-6, 1e-8)

# The book's example: hours volunteered by type of volunteer.
VOL_ROWS = ["Community college students", "Four-year college students", "Nonstudents"]
VOL_COLS = ["1 to 3 hours", "4 to 6 hours", "7 to 9 hours"]
VOL = Test([[111, 96, 48], [96, 133, 61], [91, 150, 53]])
check("volunteer chi", VOL.chi, 12.99, 0.005)
check("volunteer p", VOL.p, 0.0113, 0.00005)

# Class example, 2 by 2: breakfast by housing.
BRK_ROWS = ["Commuter", "Lives on campus"]
BRK_COLS = ["Eats breakfast", "Skips breakfast"]
BRK = Test([[48, 32], [27, 43]])
check("breakfast chi", BRK.chi, 6.857, 0.0005)
check("breakfast p", BRK.p, 0.0088, 0.00005)

# Try It A, 2 by 2.
TA_ROWS = ["Works full time", "Does not work full time"]
TA_COLS = ["Prefers online", "Prefers in person"]
TA = Test([[68, 52], [44, 76]])
check("try A chi", TA.chi, 9.643, 0.0005)
check("try A p", TA.p, 0.0019, 0.00005)

# Try It B, 2 by 3, no evidence.
TB_ROWS = ["Section A", "Section B"]
TB_COLS = ["Cheese", "Pepperoni", "Veggie"]
TB = Test([[34, 41, 25], [38, 36, 26]])
check("try B chi", TB.chi, 0.5665, 0.0005)
check("try B p", TB.p, 0.7533, 0.00005)

# Condition example: a small expected count.
RT_ROWS = ["Morning section", "Evening section"]
RT_COLS = ["Poor", "Fair", "Good", "Great"]
RT = Test([[3, 6, 22, 29], [2, 9, 28, 21]])
RT2 = Test([[9, 22, 29], [11, 28, 21]])
check("rating min E", RT.min_e, 2.5, 1e-9)
check("combined min E", RT2.min_e, 10.0, 1e-9)

# Fixed class example used in the notes: P(Action) and P(Action | under 30).
P_ACTION = MOVIE.col[0] / MOVIE.n
P_ACTION_U30 = MOVIE.O[0][0] / MOVIE.row[0]


# ---------------------------------------------------------------- helpers

def card(label, inner, left, top, width, height, fragment=None):
    if label:
        inner = '<div style="height:6px;"></div>' + inner
    return _card(label, inner, left, top, width, height, fragment)


def small(text, top=8, color=MUTED, size=18):
    return line(text, size, color, top=top)


def note_line(text, top, left=64, width=1150, size=20, color=MUTED, weight=None):
    return b.text_block(line(text, size, color, top=0, weight=weight), left, top, width)


def calc_line(command, how, top, left=64, width=1160):
    tag = '<span style="color:#2a6f7a;font-size:14px;font-weight:700;letter-spacing:0.12em;">DESMOS{}</span>'
    label = (
        '<a href="' + GRAPH_URL + '" target="_blank" style="text-decoration:none;">' + tag.format(" ↗") + "</a>"
        if is_live() else tag.format("")
    )
    return b.text_block(
        '<p style="margin:0;color:#1c242c;font-size:20px;line-height:1.35;">' + label
        + '&nbsp;&nbsp;<span style="font-family:Menlo, Consolas, monospace;">' + command + "</span>"
        '&nbsp;&nbsp;<span style="color:#5d6670;">' + how + "</span></p>",
        left, top, width,
    )


def cell(text, *, head=False, bold=False, color=INK, bg=None, align="center", size=None, border=True):
    style = [f"padding:8px 12px;text-align:{align};color:{color};"]
    if size:
        style.append(f"font-size:{size}px;")
    if head or bold:
        style.append("font-weight:700;")
    if head:
        style.append("font-size:" + str(size or 16) + "px;letter-spacing:0.04em;")
    if bg:
        style.append(f"background:{bg};")
    if border:
        style.append("border:1px solid #e4e1da;")
    return "<td style=\"" + "".join(style) + "\">" + str(text) + "</td>"


def table(row_names, col_names, values, *, corner="", totals=None, size=20, hl=(), hl_bg="#d7ebe8",
          width=None, first_w=200, label_size=None, total_label="Total"):
    """A contingency table. values are strings or numbers, already formatted.
    totals is None, or (row_totals, col_totals, grand) as strings."""
    ls = label_size or size - 2
    head_cells = cell(corner, head=True, color=TEAL, align="left", size=ls, bg="#f3f8f7")
    for cn in col_names:
        head_cells += cell(cn, head=True, color=TEAL, size=ls, bg="#f3f8f7")
    if totals:
        head_cells += cell(total_label, head=True, color=TEAL, size=ls, bg="#f3f8f7")
    rows = "<tr>" + head_cells + "</tr>"
    for i, rn in enumerate(row_names):
        r = cell(rn, bold=True, align="left", size=ls)
        for j, v in enumerate(values[i]):
            bg = hl_bg if (i, j) in hl else None
            r += cell(v, bg=bg, size=size)
        if totals:
            r += cell(totals[0][i], bold=True, size=size, bg="#f7f6f2")
        rows += "<tr>" + r + "</tr>"
    if totals:
        r = cell(total_label, bold=True, align="left", size=ls, bg="#f7f6f2")
        for t in totals[1]:
            r += cell(t, bold=True, size=size, bg="#f7f6f2")
        r += cell(totals[2], bold=True, size=size, bg="#f7f6f2")
        rows += "<tr>" + r + "</tr>"
    w = f"width:{width}px;" if width else "width:100%;"
    return (
        f'<table style="border-collapse:collapse;{w}font-size:{size}px;line-height:1.25;table-layout:auto;">'
        f"{rows}</table>"
    )


def obs_table(t, rows, cols, corner, **kw):
    return table(rows, cols, t.O, corner=corner,
                 totals=([str(x) for x in t.row], [str(x) for x in t.col], str(t.n)), **kw)


def exp_table(t, rows, cols, corner, d=2, **kw):
    return table(rows, cols, [[f(v, d) for v in r] for r in t.E], corner=corner,
                 totals=([str(x) for x in t.row], [str(x) for x in t.col], str(t.n)), **kw)


def contrib_table(t, rows, cols, corner, d=3, **kw):
    mx = max(max(r) for r in t.X)
    hl = {(i, j) for i, r in enumerate(t.X) for j, v in enumerate(r) if v > 0.5 * mx}
    return table(rows, cols, [[f(v, d) for v in r] for r in t.X], corner=corner, hl=hl, **kw)


def tbl_block(html, left, top, width):
    return b.text_block(html, left, top, width)


def chi_curve(left, top, width, height, heading, df, x0, xmax, label, marks=(), label_size=16, label_at=None):
    """A chi-square curve with the area to the right of x0 shaded. df of at least 2."""
    pad_l, pad_r, pad_t, pad_b = 32, 24, 42, 42
    plot_w = width - pad_l - pad_r
    plot_h = height - pad_t - pad_b
    base = pad_t + plot_h
    peak = max(chi_pdf(max(df - 2, 0.0), df), max(chi_pdf(x * xmax / 200, df) for x in range(1, 201)))

    def X(x):
        return pad_l + x / xmax * plot_w

    def Y(x):
        return pad_t + 4 + (1 - chi_pdf(x, df) / peak) * (plot_h - 6)

    xs = [i * xmax / 160 for i in range(161)]
    parts = [
        s._panel(width, height),
        f'<text x="18" y="26" font-size="13" fill="#2a6f7a" font-family="{s.FONT}" font-weight="700" '
        f'letter-spacing="1.2">{s._esc(heading)}</text>',
        f'<line x1="{X(0):.1f}" y1="{base:.1f}" x2="{X(xmax):.1f}" y2="{base:.1f}" stroke="#d5e0de" stroke-width="1.6"></line>',
    ]
    band = [x for x in xs if x >= x0]
    if band:
        poly = " ".join([f"{X(band[0]):.1f},{base:.1f}"] + [f"{X(x):.1f},{Y(x):.1f}" for x in band] + [f"{X(band[-1]):.1f},{base:.1f}"])
        parts.append(f'<polygon points="{poly}" fill="#d7ebe8"></polygon>')
        if x0 < xmax - 0.2:
            parts.append(
                f'<line x1="{X(x0):.1f}" y1="{Y(x0):.1f}" x2="{X(x0):.1f}" y2="{base:.1f}" stroke="#2a6f7a" stroke-width="2"></line>'
            )
        mid = min((x0 + xmax) / 2, x0 + (xmax - x0) * 0.5)
        lx, ly = (X(label_at[0]), base - label_at[1]) if label_at else (X(mid), base - 24)
        parts.append(
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="{label_size}" fill="#1c242c" '
            f'font-family="{s.FONT}" font-weight="700">{s._esc(label)}</text>'
        )
    parts.append(
        f'<polyline points="{" ".join(f"{X(x):.1f},{Y(x):.1f}" for x in xs)}" fill="none" stroke="#2a6f7a" stroke-width="2.6"></polyline>'
    )
    placed = sorted((X(x), Y(x), t) for x, t in marks if 0 <= x <= xmax)
    for px, py, t in placed:
        parts.append(
            f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{base:.1f}" stroke="#2a6f7a" stroke-width="1.6"></line>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="#2a6f7a"></circle>'
            f'<text x="{px:.1f}" y="{height - 12:.1f}" text-anchor="middle" font-size="{label_size}" fill="#1c242c" '
            f'font-family="{s.FONT}" font-weight="650">{s._esc(t)}</text>'
        )
    return b.drawing(b.svg_wrap("".join(parts), width, height), left, top, width, height)


def steps_card(label, rows, left, top, width, height, fragment=None, size=20):
    """Numbered calculator steps."""
    body = ""
    for i, (key, text) in enumerate(rows):
        body += (
            f'<p style="margin:{0 if i == 0 else 9}px 0 0;color:{INK};font-size:{size}px;line-height:1.3;">'
            f'<span style="display:inline-block;min-width:26px;color:{TEAL};font-weight:700;">{key}</span>{text}</p>'
        )
    return card(label, body, left, top, width, height, fragment)


def key(text):
    return (
        '<span style="font-family:Menlo, Consolas, monospace;background:#e7f3f4;color:#1c242c;'
        f'padding:1px 7px;border-radius:6px;font-size:0.92em;font-weight:600;">{text}</span>'
    )


# ---------------------------------------------------------------- slides

CHI = s.m(r"\chi^2")
EQ_E = s.m(r"E=\dfrac{(\text{row total})(\text{column total})}{\text{grand total}}")
EQ_X = s.m(r"\chi^2=\sum\dfrac{(O-E)^2}{E}")
EQ_DF = s.m(r"df=(r-1)(c-1)")


def slides():
    out = []
    M = MOVIE

    # 1. Opening
    out.append(s.opening(
        "A test of<br>independence",
        "Do two categorical variables go together? Compare the counts we see with the counts independence predicts.",
        "SECTION 11.3",
        chi_curve(740, 140, 480, 400, "CHI-SQUARE, df = 4 · RIGHT TAIL", 4, 9.5, 20, "p-value",
                  [(9.5, "χ²")]),
        "Say: so far every test used one or two numbers, a mean or a proportion. Today both variables are categories, like a favorite movie type and an age group, and we ask whether they are related. "
        "The picture is a chi-square curve with 4 degrees of freedom. It is skewed to the right, and the shaded area on the right is the p-value. A test of independence is always right-tailed. "
        "Preview the plan: build a table of the counts we see, build a second table of the counts we would expect if the variables were independent, measure the gap with one number called chi-square, and turn that number into a p-value. "
        "The likely mistake today is treating the counts like percentages. We always use the counts.",
        unit_line=UNIT,
    ))

    # 2. Contingency table
    out.append(b.section([
        b.backdrop(),
        head("Two categories, one table", "Does movie preference depend on age group?", 38),
        tbl_block(obs_table(M, MOVIE_ROWS, MOVIE_COLS, "Age group", size=22, label_size=17), 64, 150, 700),
        card("A CONTINGENCY TABLE", (
            line("A random sample of <b>" + str(M.n) + "</b> adults was asked for a favorite type of movie.", 19, top=8)
            + line("Rows: age group. Columns: movie type. Each cell is a <b>count</b>.", 19, top=10)
            + line("Row totals and column totals go on the edges. The corner is the grand total, " + str(M.n) + ".", 19, MUTED, top=10)
        ), 800, 150, 416, 300),
        note_line("The question: are <b>movie preference</b> and <b>age group</b> independent, or does one depend on the other?", 530, size=22, color=INK),
        note_line("Two categorical variables measured on the same people. No mean, no proportion, no sample standard deviation.", 580, size=19),
    ], "This is a contingency table. A random sample of 360 adults was asked for a favorite type of movie: action, comedy, or drama. They are also sorted into three age groups. Each cell holds a count of people. "
       "Read one cell: 52 adults under 30 picked action. The row totals are 110, 130, and 120, and the column totals are 115, 120, and 125. The grand total is 360. "
       "Notice there is no mean and no standard deviation here. Both variables are categories. The question is whether knowing someone's age group helps you predict their favorite movie type. "
       "The likely mistake is entering percentages instead of counts. This table is the data for the whole section; we will reuse it."))

    # 3. What independent means
    out.append(b.section([
        b.backdrop(),
        head("What independence means", "Knowing one variable tells you nothing about the other", 36),
        card("INDEPENDENT", (
            line("The age group would not change how likely someone is to pick action.", 19, top=8)
            + line(s.m(r"P(\text{action}\mid\text{under }30)=P(\text{action})"), 21, top=12)
            + line("Same chance in every row.", 19, MUTED, top=8)
        ), 64, 150, 368, 250),
        card("DEPENDENT", (
            line("The chance of picking action <b>changes</b> with the age group.", 19, top=8)
            + line("The variables are related, or associated.", 19, top=12)
            + line("Dependent does not mean one causes the other.", 19, MUTED, top=8)
        ), 456, 150, 368, 250),
        card("OUR SAMPLE", (
            line("All adults: " + s.m(rf"P(\text{{action}})=\dfrac{{{M.col[0]}}}{{{M.n}}}={f(P_ACTION, 3)}"), 19, top=8)
            + line("Under 30: " + s.m(rf"\dfrac{{{M.O[0][0]}}}{{{M.row[0]}}}={f(P_ACTION_U30, 3)}"), 19, top=10)
            + answer("Quite different. But samples vary, so we need a test.", 19, top=10, fragment=0)
        ), 848, 150, 368, 250),
        note_line("A test of independence asks: could a gap this big come from chance alone, if the two variables really were independent?", 440, size=21, color=INK),
        note_line("Reject independence only when the gap is too big to blame on chance.", 500, size=20),
    ], "Independent means that knowing one variable tells you nothing about the other. If movie type were independent of age group, the chance of picking action would be the same in every age group. "
       "In our sample, 115 of 360 adults, or 31.9 percent, picked action overall. But among those under 30, 52 of 110, or 47.3 percent, picked action. That looks different. "
       "Click to show the remark: samples vary, so a gap in a sample does not prove a gap in the population. The test tells us whether the gap is bigger than chance would produce. "
       "Dependent means related. It does not mean one variable causes the other. The likely mistake is reading dependent as cause and effect."))

    # 4. Hypotheses
    out.append(b.section([
        b.backdrop(),
        head("Step 1 · The hypotheses", "H0 says independent. Ha says dependent.", 38),
        card("THE PAIR", (
            line(H0 + ": the two variables are <b>independent</b>.", 24, top=10)
            + line(HA + ": the two variables are <b>dependent</b>.", 24, top=12)
            + line("No equal sign, no parameter, no tail to choose. The test is always right-tailed.", 19, MUTED, top=14)
        ), 64, 150, 560, 250),
        card("IN CONTEXT", (
            line(H0 + ": favorite movie type and age group are independent.", 21, top=10)
            + line(HA + ": favorite movie type and age group are dependent.", 21, top=12)
            + line("Always name both variables.", 19, MUTED, top=12)
        ), 656, 150, 560, 250),
        note_line("Why one test for every table: " + H0 + " is a statement about the whole table, so there is no \"less than\" or \"greater than\".", 440, size=21, color=INK),
        note_line("Do not write " + H0 + " with a symbol like " + s.m(r"\mu") + " or " + s.m(r"p") + ". Use words about the two variables.", 500, size=20),
    ], "Step one is the hypotheses. The null says the two variables are independent. The alternative says they are dependent. "
       "Write them in context, naming both variables. For us: favorite movie type and age group are independent, versus they are dependent. "
       "Notice what is missing. There is no mu and no p, no equal sign, and no less than or greater than. The null is a statement about the whole table, so the test has one shape, and the p-value is always the right tail. "
       "The likely mistake is writing symbols like mu or p-hat. Use words."))

    # 5. Expected counts
    first = M.E[0][0]
    out.append(b.section([
        b.backdrop(),
        head("Step 2 · The expected counts", "What independence predicts for each cell", 38),
        card("THE FORMULA", (
            line(EQ_E, 24, top=8)
            + line("Use the row and column totals of the <b>observed</b> table. The result is the count we would see in that cell if " + H0 + " were true.", 18, MUTED, top=10)
        ), 64, 150, 600, 200),
        card("ONE CELL · UNDER 30, ACTION", (
            answer("Why: " + s.m(rf"\dfrac{{{M.col[0]}}}{{{M.n}}}") + " of all adults choose action, so under independence the same share of the " + str(M.row[0]) + " people under 30 should.", 17, top=0, fragment=0)
            + answer(s.m(rf"E=\dfrac{{({M.row[0]})({M.col[0]})}}{{{M.n}}}={f(first, 2)}"), 24, top=12, fragment=1)
            + answer("We see 52, we expect " + f(first, 2) + ".", 19, top=10, fragment=2)
        ), 696, 150, 520, 330),
        tbl_block(obs_table(M, MOVIE_ROWS, MOVIE_COLS, "Observed", size=19, label_size=15, hl={(0, 0)}), 64, 370, 600),
        note_line("An expected count does not have to be a whole number. Keep 2 or more decimals.", 610, size=20),
    ], "Step two: the expected counts. If the variables really were independent, what would each cell look like? Take the under-30, action cell. Overall, 115 out of 360 adults pick action. If age did not matter, the same share of the 110 adults under 30 would pick action. "
       "That is 110 times 115 over 360. In general the expected count is the row total times the column total over the grand total. Click through: it works out to 35.14. We saw 52, and we expect 35.14 if independent. "
       "An expected count does not have to be a whole number, so do not round it to an integer. Keep at least two decimals. "
       "The likely mistake is using the cell count instead of the totals. The formula uses only the edges of the table."))

    # 6. Full expected table + condition
    out.append(b.section([
        b.backdrop(),
        head("Step 2, continued", "The full expected table and the condition check", 36),
        tbl_block(obs_table(M, MOVIE_ROWS, MOVIE_COLS, "Observed O", size=19, label_size=15), 64, 140, 560),
        tbl_block(exp_table(M, MOVIE_ROWS, MOVIE_COLS, "Expected E", size=19, label_size=15), 656, 140, 560),
        card("THE CONDITION", (
            line("<b>Every expected count must be at least 5.</b> Check the E table, not the O table.", 21, top=8)
            + answer("The smallest is " + f(M.min_e, 2) + ", so the test is OK to use.", 21, top=12, fragment=0)
        ), 64, 400, 660, 180),
        card("CHECK YOUR WORK", (
            line("Each row of E adds up to the same row total. Each column of E adds up to the same column total.", 19, top=8)
            + line("The row of " + str(M.row[0]) + ": " + " + ".join(f(v, 2) for v in M.E[0]) + " = " + str(M.row[0]) + ".", 17, MUTED, top=8)
        ), 756, 400, 460, 180),
        note_line("Also needed: a random sample, and both variables categorical.", 610, size=20),
    ], "Here are both tables. Observed on the left, expected on the right. The expected table has the same row totals and column totals as the observed one. That is a good check: the first row of E, 35.14 plus 36.67 plus 38.19, adds to 110. "
       "Now the condition. The chi-square test is built on an approximation that works when no expected count is tiny. The book's rule: every expected count is at least 5. Look at the E table. The smallest is 35.14, so we are fine. "
       "The likely mistake is checking the observed counts. A cell can have a small observed count and still be fine, or the other way around. The check is on E."))

    # 7. Test statistic
    out.append(b.section([
        b.backdrop(),
        head("Step 3 · The test statistic", "Add up how far each cell is from its expected count", 36),
        card("THE FORMULA", (
            line(EQ_X, 26, top=6)
            + line("For each cell: " + s.m(r"\dfrac{(O-E)^2}{E}") + ". Add all the cells. Square so that gaps do not cancel; divide by E so a gap matters more in a small cell.", 18, MUTED, top=8)
        ), 64, 140, 540, 230),
        tbl_block(contrib_table(M, MOVIE_ROWS, MOVIE_COLS, "(O − E)² / E", size=20, label_size=15), 636, 140, 580),
        card("THE SUM", (
            answer(s.m(r"\chi^2=" + " + ".join(f(v, 3) for r in M.X for v in r)), 17, top=0, fragment=0)
            + answer(s.m(r"\chi^2=" + f(M.chi, 3)), 28, top=10, fragment=1)
        ), 64, 390, 540, 170),
        card("WHERE THE GAP IS", (
            line("The shaded cells carry most of the " + CHI + ": the four biggest pieces.", 18, top=8)
            + line("Younger adults pick action more than expected. Older adults pick drama more.", 18, TEAL, top=10, weight=650)
        ), 636, 390, 580, 170),
        calc_line("(52-35.139)^2/35.139", "8.091, one cell. The class graph adds all nine.", 610),
    ], "Step three: the test statistic. For each cell, take the observed minus expected, square it, and divide by the expected. Then add all the cells. That sum is chi-square. "
       "Squaring keeps negative and positive gaps from cancelling. Dividing by E means a gap of 5 matters more in a cell where we expected 10 than where we expected 100. "
       "Here are the nine pieces. Three of them are large, 8.09, 8.67, and 8.97, and another is 6.96. The rest are tiny. Add them: 33.06. "
       "The shaded cells tell the story behind the number. Adults under 30 chose action much more than independence predicts, and adults 50 and over chose drama more. "
       "The likely mistake is forgetting to divide by E, or forgetting to square."))

    # 8. df and p-value
    out.append(b.section([
        b.backdrop(),
        head("Step 4 · Degrees of freedom and the p-value", "Always the right tail", 38),
        card("DEGREES OF FREEDOM", (
            line(EQ_DF, 24, top=6)
            + line("r rows, c columns. Do not count the total row or total column.", 18, MUTED, top=8)
            + answer(s.m(rf"df=({M.r}-1)({M.c}-1)={M.df}"), 24, top=12, fragment=0)
        ), 64, 140, 480, 250),
        chi_curve(576, 140, 640, 380, f"CHI-SQUARE, df = {M.df} · AREA TO THE RIGHT OF {f(M.chi, 2)}", M.df, M.chi, 42, "p-value ≈ 0.0000012",
                  [(M.chi, f"χ² = {f(M.chi, 2)}")], label_size=14, label_at=(30, 70)),
        card("p-VALUE", (
            line(s.m(rf"P(\chi^2>{f(M.chi, 2)})=" + f"{M.p:.7f}".rstrip("0")), 22, top=6)
            + answer("About 0.0000012. If " + H0 + " is true, a gap this big is extremely rare.", 18, top=8, fragment=1)
        ), 64, 410, 480, 150),
        calc_line("1-chisqdist(4).cdf(33.061)", "1.2E-6. TI: χ²cdf(33.061, 1E99, 4).", 585),
        note_line("A large chi-square means the data are far from independence, so only the right tail counts as evidence against " + H0 + ".", 635, size=19),
    ], "Step four: degrees of freedom and the p-value. The degrees of freedom are the number of rows minus 1, times the number of columns minus 1. We have three rows and three columns, so 2 times 2, which is 4. Do not count the totals row or column. "
       "The p-value is the area to the right of 33.06 under the chi-square curve with 4 degrees of freedom. The picture shows the curve with a smaller chi-square marked at 9 only so the shaded region is visible. At 33, the area is too thin to see. "
       "The p-value is about 0.0000012, essentially zero. In Desmos: 1 minus chisqdist of 4, dot cdf of 33.061. On a TI-84, chi-square cdf from 33.061 to 1E99 with 4 degrees of freedom. "
       "The tail is always the right one. Chi-square can only be big when the observed counts are far from expected, and only big values are evidence against independence. "
       "The likely mistake is doubling for two tails. There is no two-tailed version here."))

    # 9. Decision and conclusion
    out.append(b.section([
        b.backdrop(),
        head("Step 5 · Decide and conclude", "In the words of the problem", 38),
        card("DECIDE · α = 0.05", (
            line("p-value " + s.m(rf"\approx 0.0000012") + " is <b>≤</b> α = 0.05.", 22, top=8)
            + answer("Reject " + H0 + ".", 26, top=12, fragment=0)
            + line("Rule: p-value ≤ α, reject " + H0 + ". p-value &gt; α, do not reject " + H0 + ".", 18, MUTED, top=12)
        ), 64, 140, 520, 300),
        card("CONCLUSION IN CONTEXT", (
            answer("At the 5% significance level, there is sufficient evidence that favorite type of movie and age group are <b>dependent</b>.", 22, top=4, fragment=1)
            + answer("In other words, preference for action, comedy, or drama is related to age.", 19, top=12, fragment=2)
        ), 616, 140, 600, 300),
        card("IF THE p-VALUE WERE LARGE", (
            line("Do not reject " + H0 + ". There is <b>not sufficient evidence</b> that the variables are dependent. We never say we proved they are independent.", 18, top=6)
        ), 64, 460, 560, 150),
        card("DEPENDENT IS NOT CAUSE", (
            line("The test shows a relationship, not that age causes a preference. Say \"related\" or \"dependent\".", 18, top=6)
        ), 656, 460, 560, 150),
    ], "Step five: decide and conclude. Compare the p-value with alpha. Alpha is 0.05 unless the problem says otherwise. The p-value is far below 0.05, so reject the null. "
       "Click through. Conclusion in context: at the 5 percent significance level, there is sufficient evidence that favorite type of movie and age group are dependent. Say it with both variables named. "
       "If the p-value had been large, we would not reject, and we would say there is not sufficient evidence that the variables are dependent. We never say we proved independence. "
       "One more caution: dependent means related. It does not tell us that age causes the preference, and it does not tell us which direction. For that, go back to the table and look at the cells that contribute most. "
       "The likely mistake is writing the conclusion with only symbols, or saying we accept the null."))

    # 10. Procedure
    out.append(b.section([
        b.backdrop(),
        head("The procedure", "Five steps for every test of independence", 38),
        card("THE STEPS", (
            line("<b>1</b> &nbsp; " + H0 + ": independent. " + HA + ": dependent. Use the variable names.", 21, top=0)
            + line("<b>2</b> &nbsp; " + EQ_E + " for every cell.", 21, top=10)
            + line("<b>3</b> &nbsp; " + EQ_X + ", all cells.", 21, top=10)
            + line("<b>4</b> &nbsp; " + EQ_DF + ", then the right-tail p-value.", 21, top=10)
            + line("<b>5</b> &nbsp; p-value ≤ α, reject " + H0 + ". Conclusion in context.", 21, top=10)
        ), 64, 140, 680, 360),
        card("CHECK FIRST", (
            line("A random sample.", 20, top=10)
            + line("Both variables categorical. Data are counts, not percents.", 20, top=10)
            + line("Every expected count at least 5.", 20, top=10, weight=650)
            + line("Total rows and columns are for E, not for the df.", 18, MUTED, top=14)
        ), 776, 140, 440, 360),
        note_line("If α is not given, use 0.05. The p-value is always the area to the right.", 540, size=21, color=INK),
    ], "The whole procedure on one slide. One: hypotheses in words. Two: expected counts for every cell. Three: add up the O minus E squared over E pieces. Four: degrees of freedom and the right-tail p-value. Five: decide and write the conclusion in context. "
       "Before step two, check the conditions: a random sample, two categorical variables with counts in the table, and every expected count at least 5. "
       "The likely mistake is skipping the check of the expected counts, which is the next slide."))

    # 11. Condition fails
    out.append(b.section([
        b.backdrop(),
        head("The condition in action", "What if an expected count is under 5?", 38),
        tbl_block(obs_table(RT, RT_ROWS, RT_COLS, "Observed", size=18, label_size=14), 64, 140, 560),
        tbl_block(exp_table(RT, RT_ROWS, RT_COLS, "Expected", size=18, label_size=14, hl={(0, 0), (1, 0)}), 656, 140, 560),
        card("THE PROBLEM", (
            line("Both \"Poor\" cells have E = " + f(RT.E[0][0], 1) + ". Two cells are under 5, so the " + CHI + " curve is not a good model.", 19, top=8)
            + answer("Fix: combine neighboring categories, or collect more data. Never edit or drop single counts.", 19, top=10, fragment=0)
        ), 64, 340, 560, 230),
        tbl_block(exp_table(RT2, RT_ROWS, ["Poor or Fair", "Good", "Great"], "After combining", size=18, label_size=14), 656, 360, 560),
        note_line("Poor and Fair are neighbors, so they can be merged. Now the smallest E is " + f(RT2.min_e, 0) + ". Run the test on the new table.", 590, size=20, color=INK),
    ], "What if the condition fails? Here two classes rate a course as poor, fair, good, or great. The expected count for the poor column is only 2.5 in each row, so the approximation is not safe. "
       "The fix is to combine neighboring categories. Poor and fair go together, and then every expected count is at least 10. Rebuild the observed table with the merged counts, and run the test again on that. "
       "You may only merge categories that make sense together. The other fix is to collect more data. "
       "The likely mistake is changing the numbers, or throwing out the small cells. Combine whole categories, in both rows."))

    # 12. TI matrix
    out.append(b.section([
        b.backdrop(),
        head("Calculator · TI-83/84+", "Part 1: enter the observed counts as a matrix", 36),
        steps_card("ENTER MATRIX [A]", [
            ("1", key("2nd") + " " + key("x⁻¹") + " opens MATRIX. Arrow right to " + key("EDIT") + "."),
            ("2", "Choose " + key("1:[A]") + " and press " + key("ENTER") + "."),
            ("3", "Type the size: <b>rows × columns</b>. For the movie table, " + key("3") + key("ENTER") + key("3") + key("ENTER") + "."),
            ("4", "Type the counts row by row, " + key("ENTER") + " after each: 52, 38, 20, 41, 45, 44, 22, 37, 61."),
            ("5", key("2nd") + " " + key("MODE") + " (QUIT) when finished."),
        ], 64, 140, 640, 440, size=19),
        card("ONLY THE COUNTS", (
            line("Do <b>not</b> type the totals. The calculator makes its own.", 20, top=10)
            + line("Rows are the row variable, columns are the column variable. The size must match the table.", 19, MUTED, top=10)
            + line("To fix a mistake: " + key("2nd") + key("x⁻¹") + ", EDIT, " + key("1:[A]") + ", and retype.", 19, MUTED, top=10)
        ), 736, 140, 480, 240),
        card("MATRIX [A] 3 × 3", (
            line("52 &nbsp; 38 &nbsp; 20", 22, top=8)
            + line("41 &nbsp; 45 &nbsp; 44", 22, top=6)
            + line("22 &nbsp; 37 &nbsp; 61", 22, top=6)
        ), 736, 395, 480, 185),
        note_line("Same steps for any table: pick the size first, then the counts, one row at a time.", 615, size=20),
    ], "Calculator part one. On a TI-83 Plus or TI-84, the chi-square test reads a matrix. Press second, x inverse for MATRIX, arrow right to EDIT, choose 1, matrix A. Type the dimensions: rows first, then columns. For the movie table, 3 by 3. "
       "Then type the counts one row at a time, pressing enter after each. Do not type the totals. When you are done, second, mode to quit. "
       "The likely mistakes are typing the totals, or getting rows and columns switched. A 2 by 3 table is two rows and three columns."))

    # 13. TI run test
    out.append(b.section([
        b.backdrop(),
        head("Calculator · TI-83/84+", "Part 2: run the χ²-Test and read the result", 36),
        steps_card("RUN THE TEST", [
            ("1", key("STAT") + ", arrow right to " + key("TESTS") + "."),
            ("2", "Scroll to " + key("C:χ²-Test…") + " and press " + key("ENTER") + "."),
            ("3", "Observed: " + key("[A]") + ". Expected: " + key("[B]") + " (the calculator fills it in)."),
            ("4", "Arrow to " + key("Calculate") + ", " + key("ENTER") + "."),
        ], 64, 140, 600, 250, size=19),
        card("THE SCREEN", (
            line(s.m(r"\chi^2=33.06095622"), 22, top=8)
            + line(s.m(r"p=1.160642141\mathrm{E}{-6}") + "&nbsp;&nbsp;&nbsp;&nbsp;df = " + str(M.df), 22, top=6)
            + line("Read: χ² is the test statistic, p is the p-value, df the degrees of freedom.", 17, MUTED, top=10)
        ), 696, 140, 520, 250),
        card("SEE THE EXPECTED COUNTS", (
            line(key("2nd") + " " + key("x⁻¹") + ", NAMES, " + key("2:[B]") + ", " + key("ENTER") + ". Check every E is at least 5.", 19, top=8)
            + line("Checking E is how you verify the condition when you use the calculator.", 17, MUTED, top=8)
        ), 64, 410, 600, 190),
        card("THEN WRITE THE CONCLUSION", (
            line("p = 1.16E-6 ≤ 0.05, reject " + H0 + ". The calculator never writes the sentence. You do.", 19, top=8)
        ), 696, 410, 520, 190),
    ], "Calculator part two. Press STAT, arrow to TESTS, then scroll to C, chi-square test. The observed matrix is A. The expected matrix is B; the calculator fills it in when you calculate. Arrow down to Calculate and press enter. "
       "You get chi-square 33.0610, the p-value 1.16 times 10 to the minus 6, and df of 4. These match what we did by hand. "
       "To check the condition, go to MATRIX, NAMES, and look at matrix B, the expected counts. They should all be at least 5. "
       "The calculator does not write the conclusion. You compare the p-value with alpha and write the sentence in context. "
       "The likely mistake is skipping the check of matrix B."))

    # 14. Class calculator and web calculators
    out.append(b.section([
        b.backdrop(),
        head("Other calculators", "Class graph, SubediCalc, and LibreText", 38),
        card("CLASS DESMOS GRAPH", (
            line("Pick the case with the slider " + s.m("k") + ", or type your own counts. It builds E, " + CHI + ", df, the p-value, a conditions check, and the shaded curve.", 18, top=8)
            + line("Uses <b>chisqdist(df).cdf</b>. Preloaded with the movie table, the book's volunteers, and the Try Its.", 17, MUTED, top=10)
        ), 64, 140, 368, 330),
        card("SUBEDICALC", (
            line("<b>Chi-Square Tests</b> at rsubedi.com. Choose the test of independence, set the table size, type the counts.", 18, top=8)
            + line("It shows the expected counts, " + CHI + ", df, and the p-value.", 17, MUTED, top=10)
            + '<p style="margin:12px 0 0;font-size:15px;"><a href="https://rsubedi.com/calculators/chi-square-tests/" target="_blank" style="color:#2a6f7a;">rsubedi.com/calculators/chi-square-tests</a></p>'
        ), 456, 140, 368, 330),
        card("LIBRETEXT", (
            line("<b>Chi-Square Test for Independence Calculator</b> in the LibreText Interactive Statistics set.", 18, top=8)
            + line("Enter the observed table. Read the expected table, " + CHI + ", and the p-value.", 17, MUTED, top=10)
            + '<p style="margin:12px 0 0;font-size:15px;"><a href="https://stats.libretexts.org/Learning_Objects/02%3A_Interactive_Statistics/37%3A__Chi-Square_Test_For_Independence_Calculator?adaptView" target="_blank" style="color:#2a6f7a;">stats.libretexts.org · Test for Independence</a></p>'
        ), 848, 140, 368, 330),
        note_line("All of them need the <b>counts</b>, not percents. All of them give a right-tail p-value. You still check E ≥ 5 and write the conclusion.", 505, size=20, color=INK),
        note_line("Blackboard calculator guide: \"11. Chi-Square Tests\" covers SubediCalc, LibreText, and the TI-83/84+.", 565, size=19),
    ], "Other calculators for this section. The class Desmos graph for 11.3 reads a table of counts: pick a case with the k slider, or choose k equals 0 and type your own table. It shows the expected counts, the test statistic, the degrees of freedom, the right-tail p-value, a check that every E is at least 5, and the shaded curve. "
       "SubediCalc has a Chi-Square Tests page, and LibreText has a Chi-Square Test for Independence calculator. All of them need the counts, not percents, and none writes the conclusion. "
       "The Blackboard calculator guide, section 11, Chi-Square Tests, has the details for each. Use whichever one you are allowed to use on the exam. "
       "The likely mistake is picking the goodness-of-fit calculator by accident. For a table with rows and columns, choose independence."))

    # 15. Book example: volunteers
    V = VOL
    out.append(b.section([
        b.backdrop(),
        head("Example · volunteers (OpenStax 11.3)", "Do the hours volunteered depend on the type of volunteer?", 34),
        tbl_block(obs_table(V, VOL_ROWS, VOL_COLS, "Type of volunteer", size=19, label_size=15), 64, 140, 700),
        card("THE PROBLEM", (
            line("Adults volunteer 1 to 9 hours a week with a disabled senior. A sample of <b>" + str(V.n) + "</b> volunteers, by type and hours:", 17, top=8)
            + line("Test at the <b>5%</b> level whether hours volunteered and type of volunteer are independent.", 17, top=10)
        ), 796, 140, 420, 280),
        card("STEP 1 · HYPOTHESES", (
            line(H0 + ": the number of hours volunteered is independent of the type of volunteer.", 19, top=8)
            + line(HA + ": the number of hours volunteered is dependent on the type of volunteer.", 19, top=10)
        ), 64, 400, 700, 190),
        card("DF", (
            answer(s.m(rf"df=({V.r}-1)({V.c}-1)={V.df}"), 22, top=8, fragment=0)
        ), 796, 440, 420, 150),
    ], "A book example from section 11.3. In a volunteer program, adults give one to nine hours a week to spend time with a disabled senior citizen. The program recruits community college students, four-year college students, and nonstudents. "
       "The table has 839 volunteers. Row totals: 255, 290, and 294. Column totals: 298, 379, and 162. Test whether hours volunteered and type of volunteer are independent, at 5 percent. "
       "Hypotheses: independent versus dependent, in words. Three rows and three columns, so 4 degrees of freedom. On the next slide we do the expected counts, the statistic, and the conclusion."))

    # 16. Volunteers continued
    out.append(b.section([
        b.backdrop(),
        head("Example continued", "Expected counts, " + CHI + ", p-value, conclusion", 36),
        tbl_block(exp_table(V, VOL_ROWS, VOL_COLS, "Expected E", size=18, label_size=14), 64, 130, 640),
        card("STEP 2 · EXPECTED", (
            line(s.m(rf"E_{{11}}=\dfrac{{({V.row[0]})({V.col[0]})}}{{{V.n}}}={f(V.E[0][0], 2)}"), 20, top=8)
            + line("All nine E are at least " + f(V.min_e, 0) + ". The condition holds.", 18, TEAL, top=10, weight=650)
        ), 736, 130, 480, 190),
        card("STEP 3 AND 4", (
            answer(s.m(rf"\chi^2=\sum\dfrac{{(O-E)^2}}{{E}}={f(V.chi, 2)}"), 24, top=0, fragment=0)
            + answer(s.m(rf"df=4,\quad p\text{{-value}}={pf(V.p)}"), 24, top=10, fragment=1)
        ), 736, 340, 480, 190),
        card("STEP 5 · DECIDE AND CONCLUDE", (
            answer("p-value " + pf(V.p) + " ≤ α = 0.05: reject " + H0 + ".", 21, top=0, fragment=2)
            + answer("At the 5% level, there is sufficient evidence that hours volunteered and type of volunteer are <b>dependent</b>.", 20, top=8, fragment=3)
        ), 64, 380, 640, 180),
        calc_line("1-chisqdist(4).cdf(12.99)", "0.0113. TI: STAT, TESTS, C:χ²-Test, [A].", 590),
    ], "Continue the volunteer example. The expected counts: for community college students working one to three hours, 255 times 298 over 839 is 90.57. The smallest expected count in the whole table is 49.24, so the condition holds. "
       "Click: chi-square is the sum of nine pieces, and it is 12.99. With 4 degrees of freedom the p-value is 0.0113. In Desmos: 1 minus chisqdist 4 cdf 12.99. On the TI-84, the chi-square test on the matrix gives the same two numbers. "
       "Compare with 0.05: 0.0113 is smaller, so reject the null. Conclusion: at the 5 percent level, there is sufficient evidence that hours volunteered and type of volunteer are dependent. "
       "The likely mistake is concluding that one type volunteers more. The test says the pattern of hours differs among types of volunteers, not which group is higher."))

    # 17. 2 by 2 example
    B = BRK
    out.append(b.section([
        b.backdrop(),
        head("Example · a 2 × 2 table", "Does eating breakfast depend on where a student lives?", 34),
        tbl_block(obs_table(B, BRK_ROWS, BRK_COLS, "Housing", size=19, label_size=15), 64, 130, 560),
        card("STEPS 1 AND 2", (
            line(H0 + ": breakfast habit and housing are independent. " + HA + ": dependent. α = 0.05.", 18, top=6)
            + line("E for commuters who eat breakfast: " + s.m(rf"\dfrac{{({B.row[0]})({B.col[0]})}}{{{B.n}}}={f(B.E[0][0], 0)}"), 19, top=10)
            + line("All four E: " + ", ".join(f(v, 0) for r in B.E for v in r) + ". Every one is at least 5.", 18, MUTED, top=8)
        ), 656, 130, 560, 230),
        card("STEPS 3 AND 4", (
            answer(s.m(r"\chi^2=\dfrac{8^2}{40}+\dfrac{8^2}{40}+\dfrac{8^2}{35}+\dfrac{8^2}{35}=" + f(B.chi, 3)), 20, top=0, fragment=0)
            + answer(s.m(rf"df=(2-1)(2-1)={B.df},\quad p\text{{-value}}={pf(B.p)}"), 22, top=10, fragment=1)
        ), 64, 300, 560, 200),
        card("STEP 5", (
            answer("p-value ≤ 0.05: reject " + H0 + ". Sufficient evidence that breakfast habit and housing are dependent.", 20, top=0, fragment=2)
            + answer("Look back at the table: commuters eat breakfast more often than expected.", 18, top=10, fragment=3)
        ), 656, 380, 560, 190),
        calc_line("1-chisqdist(1).cdf(6.857)", "0.0088. A 2 × 2 table has df = 1.", 590),
        note_line("Two by two is the smallest table. Its df is always 1.", 635, size=19),
    ], "A two by two table is the simplest case. Commuters and students who live on campus were asked whether they eat breakfast. The row totals are 80 and 70, and the column totals are 75 and 75, with a grand total of 150. "
       "The expected counts come out clean: 40, 40, 35, and 35. All at least 5. Chi-square is the sum of four pieces: 8 squared over 40 twice, plus 8 squared over 35 twice. That is 6.857. "
       "Degrees of freedom are 1 times 1, which is 1. The p-value is 0.0088. Reject at 5 percent. Conclusion: sufficient evidence that breakfast habit and housing are dependent. "
       "Looking back at the table, commuters eat breakfast more than independence predicts. A 2 by 2 table always has 1 degree of freedom."))

    # 18. Try It A
    A = TA
    out.append(b.section([
        b.activity_head("Your turn · Try It A · 5 minutes", "Online or in person, and working full time",
                        "A random sample of 240 students. Test at the 5% level whether class-format preference and full-time work status are independent."),
        tbl_block(obs_table(A, TA_ROWS, TA_COLS, "Work status", size=19, label_size=15), 64, 215, 600),
        card("THE WORK", (
            answer(H0 + ": independent. " + HA + ": dependent.", 19, top=0, fragment=0)
            + answer("E = " + ", ".join(f(v, 0) for r in A.E for v in r) + " (rows 120 and 120; columns 112 and 128). All at least 5.", 18, top=8, fragment=1)
            + answer(s.m(rf"\chi^2={f(A.chi, 3)},\quad df=1,\quad p={pf(A.p)}"), 22, top=10, fragment=2)
            + answer("Reject " + H0 + ". Sufficient evidence that class-format preference depends on full-time work status.", 19, top=10, fragment=3)
        ), 696, 215, 520, 330),
        card("HINT", (
            line("Row totals " + str(A.row[0]) + " and " + str(A.row[1]) + ". Column totals " + str(A.col[0]) + " and " + str(A.col[1]) + ". Grand total " + str(A.n) + ".", 18, MUTED, top=8)
        ), 64, 420, 600, 120),
        calc_line("1-chisqdist(1).cdf(9.643)", "0.0019. TI: 2 × 2 matrix, C:χ²-Test.", 585),
    ], "Your turn, five minutes. A random sample of 240 students was asked whether they prefer online or in-person classes, and whether they work full time. Run the whole test, by hand or with the calculator. "
       "Click through. Hypotheses: independent versus dependent. Expected counts: 56, 64, 56, 64. All at least 5. Chi-square is 9.643, df is 1, and the p-value is 0.0019. Reject at 5 percent. "
       "Conclusion: there is sufficient evidence that class-format preference and work status are dependent. Looking at the table, students who work full time prefer online more than expected. "
       "The likely mistake is entering the table with rows and columns switched on the calculator; the result does not change, but the matrix size must match what you typed."))

    # 19. Try It B
    Bt = TB
    out.append(b.section([
        b.activity_head("Your turn · Try It B · 5 minutes", "Pizza toppings by section",
                        "A random sample of 200 students from two sections picked a favorite topping. Is topping independent of section? Use α = 0.05."),
        tbl_block(obs_table(Bt, TB_ROWS, TB_COLS, "Section", size=19, label_size=15), 64, 215, 600),
        card("THE WORK", (
            answer(H0 + ": topping and section are independent. " + HA + ": dependent.", 19, top=0, fragment=0)
            + answer("E: row 1 and row 2 are both " + ", ".join(f(v, 1) for v in Bt.E[0]) + ". All at least 5.", 18, top=8, fragment=1)
            + answer(s.m(rf"\chi^2={f(Bt.chi, 3)},\quad df={Bt.df},\quad p={pf(Bt.p)}"), 22, top=10, fragment=2)
            + answer("p-value is <b>greater than</b> 0.05: do not reject " + H0 + ". Not sufficient evidence that topping depends on section.", 19, top=10, fragment=3)
        ), 696, 215, 520, 330),
        card("THIS ONE IS DIFFERENT", (
            line("The sections look alike, so the sample is close to independence and chi-square is small.", 18, MUTED, top=8)
            + line("A small " + CHI + " means a large p-value.", 18, TEAL, top=8, weight=650)
        ), 64, 400, 600, 160),
        calc_line("1-chisqdist(2).cdf(0.5665)", "0.7533. TI: 2 × 3 matrix.", 585),
    ], "Try It B. This one comes out the other way. Two sections, three toppings. The expected counts are 36, 38.5, and 25.5 in both rows, all at least 5. Chi-square is only 0.5665. With 2 degrees of freedom the p-value is 0.7533. "
       "That is much larger than 0.05, so we do not reject the null. The conclusion: there is not sufficient evidence that favorite topping depends on section. Do not say that we proved the sections are the same. "
       "Point out that a small chi-square means the data are close to what independence predicts. The likely mistake is saying we accept that the variables are independent."))

    # 20. Mistakes
    out.append(b.section([
        b.backdrop(),
        head("Watch for", "Six mistakes on tests of independence", 38),
        card("COUNTS, NOT PERCENTS", (
            line("Enter the counts. A table of percents gives a wrong " + CHI + ".", 18, top=8)
        ), 64, 140, 368, 150),
        card("CHECK E, NOT O", (
            line("The condition is on the <b>expected</b> counts. Look at the E table or matrix [B].", 18, top=8)
        ), 456, 140, 368, 150),
        card("ONE TAIL", (
            line("The p-value is the area to the <b>right</b>. Never two-tailed, never the left.", 18, top=8)
        ), 848, 140, 368, 150),
        card("df FROM THE BODY", (
            line("Use " + s.m(r"(r-1)(c-1)") + ". Do not count the totals row or column.", 18, top=8)
        ), 64, 310, 368, 150),
        card("DO NOT ACCEPT", (
            line("A large p-value means not sufficient evidence of dependence. It does not prove independence.", 18, top=8)
        ), 456, 310, 368, 150),
        card("NOT CAUSE", (
            line("Dependent means related. It does not mean one variable causes the other.", 18, top=8)
        ), 848, 310, 368, 150),
        note_line("Not sure which test? Two categorical variables in a table with rows and columns: test of independence.", 495, size=21, color=INK),
        note_line("One categorical variable against a stated distribution is goodness of fit, which is a different test.", 555, size=19),
    ], "Six common mistakes. One: percents instead of counts. Two: checking the condition on the observed counts instead of the expected. Three: using anything but the right tail. Four: getting the degrees of freedom from the total row and column. "
       "Five: accepting the null when the p-value is large. Say not sufficient evidence. Six: reading dependent as cause. "
       "For choosing a test: a table with two categorical variables, rows and columns, is a test of independence. One categorical variable compared with a stated distribution is a goodness-of-fit test, which has its own procedure."))

    # 21. Quick check
    out.append(b.quick("Test of independence, the whole test", [
        ("A table has 4 rows and 3 columns, not counting totals. The df is",
         [("A", "12"), ("B", "6"), ("C", "7")], "B",
         "(4 − 1)(3 − 1) = 6."),
        ("Row total 60, column total 50, grand total 200. The expected count is",
         [("A", "15"), ("B", "30"), ("C", "10")], "A",
         "60 × 50 / 200 = 15."),
        ("The p-value is 0.31 and α = 0.05. The conclusion is",
         [("A", "The variables are independent"), ("B", "Sufficient evidence they are dependent"), ("C", "Not sufficient evidence they are dependent")], "C",
         "Do not reject. We never prove independence."),
    ], "Answers: 1B, 2A, 3C. Four rows and three columns give 3 times 2, which is 6 degrees of freedom. 60 times 50 over 200 is 3000 over 200, which is 15. "
       "A p-value of 0.31 is larger than 0.05, so we do not reject the null, and we say there is not sufficient evidence that the variables are dependent. "
       "Homework for 11.3 is in the Unit 9 assignment."))

    # 22. Closing
    out.append(_closing(
        "Before you leave",
        "A test of independence, start to finish",
        [
            "Counts in a table. " + H0 + ": independent. " + HA + ": dependent.",
            EQ_E + ", then " + EQ_X + ", with " + EQ_DF + ".",
            "Right-tail p-value. p-value ≤ α, reject. Conclusion in context. Check E ≥ 5 first.",
        ],
        ("Final exam", "Review Unit 9 and keep the TI steps handy."),
        "Practice: Try It A and B, then the Unit 9 homework.",
        "The class graph runs the whole test in one place: pick the case, or type your own table, and it shows E, chi-square, df, the p-value, and the shaded curve. "
        "Next: the final exam. Remember the five steps and the condition on the expected counts.",
    ))
    return out


def _closing(kicker_text, heading, lines, nxt, practice, notes):
    if is_live():
        return b.closing(kicker_text, heading, lines, nxt, practice, notes, graph="11.3")
    body = "".join(
        f'<p style="margin:0 0 14px;color:#1c242c;font-size:26px;line-height:1.35;">{x}</p>' for x in lines
    )
    placeholder = b.text_block(
        '<div style="background:#ffffff;border:2px dashed #2a6f7a;border-radius:18px;padding:18px 22px;'
        'height:190px;box-sizing:border-box;">'
        f'<p style="margin:0;{LABEL}">CLASS GRAPH · PLACEHOLDER</p>'
        '<p style="margin:10px 0 0;color:#1c242c;font-size:20px;line-height:1.3;">'
        'The Desmos class graph for this section is not saved yet. No link on this slide.</p>'
        "</div>",
        792, 430, 416,
    )
    return b.section([
        b.backdrop(),
        b.text_block(b.kicker(kicker_text) + b.title(heading, 46), 72, 56, 1100),
        b.text_block(body, 72, 210, 1080),
        b.text_block(b.card_shell(
            f'<p style="margin:0;color:#2a6f7a;font-size:14px;font-weight:700;letter-spacing:0.12em;">NEXT</p>'
            f'<p style="margin:10px 0 0;color:#1c242c;font-size:28px;font-weight:650;">{nxt[0]}</p>'
            f'<p style="margin:8px 0 0;color:#5d6670;font-size:20px;">{nxt[1]}</p>',
            130,
        ), 72, 430, 690, 130),
        b.text_block(f'<p style="margin:0;color:#5d6670;font-size:18px;">{practice}</p>', 72, 590, 690),
        placeholder,
    ], notes + " PLACEHOLDER: the Desmos class graph for 11.3 is not saved yet. Build it with M117.build(\"11.3\") in "
       "slides/desmos_graphs.js, save it in the instructor account, and put the URL in build_11_3.py.")


DECKS = [
    ("11.3-test-of-independence", "math117-11-3-test-of-independence", "MATH 117 · 11.3 Test of independence",
     "Contingency tables, expected counts, the chi-square statistic, df, and the right-tail p-value.", slides),
]


def rewrite(html):
    return (
        html.replace('href="lib/', 'href="../lib/')
        .replace('src="lib/', 'src="../lib/')
        .replace("fonts_url = 'lib/fonts/'", "fonts_url = '../lib/fonts/'")
    )


def main():
    for folder, slug, title, description, builder in DECKS:
        b.write_deck(folder, slug, title, description, builder)
        source = ROOT / "slides" / folder
        target = ROOT / "docs" / folder
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)
        (target / "index.html").write_text(rewrite((source / "index.html").read_text()))
        shutil.copytree(source / slug, target / slug)
        print("docs", target)


if __name__ == "__main__":
    main()
