"""Unit 8, Hypothesis testing for means.

OpenStax Introductory Statistics 2e, section 9.5 (one mean), 10.1 (two independent means,
unknown standard deviations) and 10.4 (matched pairs). Book examples and Try Its are marked on
the slides. The test-style slides use the Unit 8 chapter test, Form 1, and every answer is
checked against its key. One-proportion examples from 9.5 and two proportions (10.3) were Unit 7.
"""

import math
from statistics import NormalDist, mean, stdev

import build_2_2_to_2_7 as b
import build_6 as s
import build_9 as u
import tdist
from build_9 import H0, HA, LABEL, answer, calc_line, head, line
from build_9 import card as _card

UNIT = "Unit 8 · Hypothesis testing for means"
b.GRAPHS["8"] = "https://www.desmos.com/calculator/tffp652tnl"
Z = NormalDist()
MUTED = "#5d6670"
TEAL = "#2a6f7a"


def card(label, inner, left, top, width, height, fragment=None):
    """build_9.card, with a little room under the label before the first line."""
    if label:
        inner = '<div style="height:6px;"></div>' + inner
    return _card(label, inner, left, top, width, height, fragment)


# ---------------------------------------------------------------- numbers

def f(v, d=4):
    """A number with the true minus sign."""
    return f"{v:.{d}f}".replace("-", "−")


def check(label, got, want, tol):
    if abs(got - want) > tol:
        raise SystemExit(f"{label}: computed {got}, key says {want}")


def tail_area(t, df, tail):
    if tail == "l":
        return tdist.cdf(t, df)
    if tail == "r":
        return tdist.upper(t, df)
    return 2 * tdist.upper(abs(t), df)


def one_mean(n, m, s_, mu0, tail):
    """A t-test for one mean from summary statistics. Matched pairs use this with mu0 = 0."""
    se = s_ / math.sqrt(n)
    t = (m - mu0) / se
    df = n - 1
    return {"n": n, "m": m, "s": s_, "mu0": mu0, "se": se, "t": t, "df": df,
            "p": tail_area(t, df, tail), "tail": tail}


def from_data(xs, mu0, tail):
    res = one_mean(len(xs), mean(xs), stdev(xs), mu0, tail)
    res["xs"] = list(xs)
    return res


def paired(first, second, tail, mu0=0.0):
    """Differences are first minus second."""
    res = from_data([x - y for x, y in zip(first, second)], mu0, tail)
    res["diffs"] = [round(x - y, 6) for x, y in zip(first, second)]
    return res


def welch(n1, m1, s1, n2, m2, s2, tail):
    v1, v2 = s1 * s1 / n1, s2 * s2 / n2
    se = math.sqrt(v1 + v2)
    t = (m1 - m2) / se
    df = (v1 + v2) ** 2 / (v1 * v1 / (n1 - 1) + v2 * v2 / (n2 - 1))
    return {"n1": n1, "m1": m1, "s1": s1, "n2": n2, "m2": m2, "s2": s2, "diff": m1 - m2,
            "se": se, "t": t, "df": df, "p": tail_area(t, df, tail), "tail": tail}


def welch_data(xs, ys, tail):
    return welch(len(xs), mean(xs), stdev(xs), len(ys), mean(ys), stdev(ys), tail)


def pooled(n1, m1, s1, n2, m2, s2, tail):
    df = n1 + n2 - 2
    sp2 = ((n1 - 1) * s1 * s1 + (n2 - 1) * s2 * s2) / df
    se = math.sqrt(sp2 * (1 / n1 + 1 / n2))
    t = (m1 - m2) / se
    return {"se": se, "t": t, "df": df, "p": tail_area(t, df, tail)}


# The Unit 8 chapter test, Form 1 key.
#
# Rounding path that reproduces every Form 1 key value (see unit-8-key-rounding.md):
#   1. keep the sample statistics, the standard error and df unrounded, round only the final t to 3 decimals;
#   2. the p-value comes from the unrounded t and is shown to 4 decimals;
#   3. for a two-tailed test the key doubles the tail area after rounding it to 4 decimals.
# Rule 3 matters only for question 6, where the exact p-value is 0.00286 (0.0029 to four places)
# and the key says 0.0028. The book's own examples use the exact value, so they do not use rule 3.
def key_p(t, df, tail):
    if tail == "t":
        return round(2 * round(tdist.upper(abs(t), df), 4), 4)
    return round(tail_area(t, df, tail), 4)


def with_key(res, tail=None):
    tail = tail or res["tail"]
    res["tail"] = tail
    res["tk"] = round(res["t"], 3)
    res["pk"] = key_p(res["t"], res["df"], tail)
    res["p4"] = round(res["p"], 4)
    return res


def shown_digits(num, se, tk):
    """The fewest decimals of the difference and SE whose quotient gives the key's t."""
    for d in (3, 4, 5, 6):
        if round(round(num, d) / round(se, d), 3) == tk:
            return d
    raise SystemExit(f"no display precision reproduces t = {tk}")


def same_decision(label, res, alpha, reject):
    """The decision must not depend on the rounding path."""
    t, df, tail = res["t"], res["df"], res["tail"]
    paths = [
        res["p"], res["pk"],
        tail_area(round(t, 3), df, tail),
        tail_area(round(t, 2), df, tail),
        round(tail_area(round(t, 2), df, tail), 4),
        tail_area(t, round(df), tail),
        tail_area(t, math.floor(df), tail),
    ]
    for p in paths:
        if (p <= alpha) != reject:
            raise SystemExit(f"{label}: decision changes with the rounding path at p = {p}")


SHOWER_POOR = [22, 38, 25, 30, 35, 15, 36, 21, 24, 36, 20]
SHOWER_RICH = [25, 40, 32, 53, 45, 47, 51, 55, 54, 28, 35, 28]
MEMORY_BEFORE = [81, 45, 80, 57, 61, 82, 92, 70, 67, 76]
MEMORY_AFTER = [77, 43, 78, 67, 70, 82, 94, 65, 73, 84]
Q5_DATA = [53.2, 39.5, 42, 42.5, 47.5, 42.5]

Q4 = with_key(one_mean(618, 80.6, 11.9, 79.9, "r"))
Q5 = with_key(from_data(Q5_DATA, 57.2, "l"))
Q6 = with_key(welch_data(SHOWER_POOR, SHOWER_RICH, "t"))
Q7 = with_key(one_mean(18, -13.7, 18.1, 0.0, "l"))
Q8 = with_key(paired(MEMORY_BEFORE, MEMORY_AFTER, "l"))
check("Q4 t", Q4["tk"], 1.462, 0)
check("Q4 p", Q4["pk"], 0.0721, 0)
check("Q5 t", Q5["tk"], -6.232, 0)
check("Q5 p", Q5["pk"], 0.0008, 0)
check("Q6 t", Q6["tk"], -3.403, 0)
check("Q6 p", Q6["pk"], 0.0028, 0)
check("Q7 t", Q7["tk"], -3.211, 0)
check("Q7 p", Q7["pk"], 0.0026, 0)
check("Q8 t", Q8["tk"], -1.235, 0)
check("Q8 p", Q8["pk"], 0.1241, 0)
check("Q6 exact p, four places", Q6["p4"], 0.0029, 0)
same_decision("Q4", Q4, 0.10, True)
same_decision("Q5", Q5, 0.10, True)
same_decision("Q6", Q6, 0.10, True)
same_decision("Q7", Q7, 0.002, False)
same_decision("Q8", Q8, 0.10, False)
D4 = shown_digits(Q4["m"] - Q4["mu0"], Q4["se"], Q4["tk"])
D5 = shown_digits(Q5["m"] - Q5["mu0"], Q5["se"], Q5["tk"])
D6 = shown_digits(Q6["diff"], Q6["se"], Q6["tk"])
D7 = shown_digits(Q7["m"], Q7["se"], Q7["tk"])
D8 = shown_digits(Q8["m"], Q8["se"], Q8["tk"])
Q6_POOLED = pooled(Q6["n1"], Q6["m1"], Q6["s1"], Q6["n2"], Q6["m2"], Q6["s2"], "t")
Q8_INDEP = welch_data(MEMORY_BEFORE, MEMORY_AFTER, "l")
check("Q8 differences", sum(Q8["diffs"]), -22, 0)
check("Q6 pooled t", round(Q6_POOLED["t"], 3), -3.351, 0)

# Book examples.
E914_Z = (16 - 16.43) / (0.8 / math.sqrt(15))
E914_P = Z.cdf(E914_Z)
T914_Z = (45 - 40) / (2 / math.sqrt(20))
E915_DATA = [v for v, k in [(205, 3), (215, 3), (225, 1), (241, 2), (252, 2), (265, 2), (275, 2),
                            (313, 2), (316, 5), (338, 2), (341, 1), (345, 2), (368, 2), (385, 1)] for _ in range(k)]
E915_XBAR = mean(E915_DATA)
E915_Z = (E915_XBAR - 275) / (55 / math.sqrt(30))
E915_P = 1 - Z.cdf(E915_Z)
E916 = from_data([65, 65, 70, 67, 66, 63, 63, 68, 72, 71], 65, "r")
E920 = from_data([1.11, 1.07, 1.11, 1.07, 1.12, 1.08, .98, .98, 1.02, .95, .95], 1, "r")
T920 = from_data([205, 206, 206, 202, 199, 194, 197, 198, 198, 201, 201, 202, 207, 211, 205], 200, "r")
check("9.14 z", round(E914_Z, 2), -2.08, 0)
check("9.14 p", round(E914_P, 4), 0.0187, 0)
check("9.15 z", round(E915_Z, 3), 1.112, 0)
check("9.15 p", round(E915_P, 4), 0.1331, 0)
check("9.16 t", round(E916["t"], 4), 1.9781, 0)
check("9.16 s", round(E916["s"], 4), 3.1972, 0)
check("9.16 p", round(E916["p"], 4), 0.0396, 0)
check("9.20 t", round(E920["t"], 3), 2.014, 0)
check("9.20 p", round(E920["p"], 3), 0.036, 0)

E101 = welch(9, 2, math.sqrt(0.75), 16, 3.2, 1.0, "t")
E102 = welch(11, 4, 1.5, 9, 3.5, 1, "r")
T102 = welch(15, 5, 1.2, 20, 4.5, 0.8, "r")
ONLINE = [67.6, 41.2, 85.3, 55.9, 82.4, 91.2, 73.5, 94.1, 64.7, 64.7, 70.6, 38.2, 61.8, 88.2, 70.6,
          58.8, 91.2, 73.5, 82.4, 35.5, 94.1, 88.2, 64.7, 55.9, 88.2, 97.1, 85.3, 61.8, 79.4, 79.4]
FACE = [77.9, 95.3, 81.2, 74.1, 98.8, 88.2, 85.9, 92.9, 87.1, 88.2, 69.4, 57.6, 69.4, 67.1, 97.6,
        85.9, 88.2, 91.8, 78.8, 71.8, 98.8, 61.2, 92.9, 90.6, 97.6, 100, 95.3, 83.5, 92.9, 89.4]
E103 = welch_data(ONLINE, FACE, "l")
check("10.1 t", round(E101["t"], 2), -3.14, 0)
check("10.1 df", round(E101["df"], 4), 18.8462, 0)
check("10.1 p", round(E101["p"], 4), 0.0054, 0)
check("10.2 p", round(E102["p"], 4), 0.1928, 0)
check("10.3 p", round(E103["p"], 4), 0.0011, 0)

E1011 = paired([6.8, 2.4, 7.4, 8.5, 8.1, 6.1, 3.4, 2.0], [6.6, 6.5, 9.0, 10.3, 11.3, 8.1, 6.3, 11.6], "l")
T1011 = paired([199, 207, 189, 209, 217, 202, 211, 223, 201], [209, 210, 205, 198, 216, 217, 238, 240, 222], "l")
E1012 = from_data([90, 11, -8, -8], 0, "r")
T1012 = paired([1920, 2160, 2200, 2100], [1840, 1960, 1920, 2150], "r")
E1013 = from_data([2, 12, 7, -1, 2, 0, 4], 0, "t")
T1013 = paired([120, 111, 135, 140, 125], [105, 109, 98, 111, 99], "t")
check("10.11 t", round(E1011["t"], 3), -3.036, 0)
check("10.11 p", round(E1011["p"], 4), 0.0095, 0)
check("10.12 p", round(E1012["p"], 4), 0.2150, 0.0002)
check("10.13 p", round(E1013["p"], 4), 0.0716, 0)
check("10.13 t", round(E1013["t"], 2), 2.18, 0)

# Normal versus t for the same z or t: the tails are heavier for small df.
T5_BEYOND_2 = tdist.upper(2, 5)
Z_BEYOND_2 = 1 - Z.cdf(2)
Q4_Z_P = 1 - Z.cdf(Q4["t"])
Q5_Z_P = Z.cdf(Q5["t"])


# ---------------------------------------------------------------- helpers

def hyp(mu0, ha, book=None, size=26, top=12, sym=r"\mu"):
    """H0 with =, Ha with the symbol. book is the textbook H0 symbol, shown in gray."""
    out = line(H0 + ": " + s.m(rf"{sym} = {mu0}"), size, top=top)
    out += line(HA + ": " + s.m(rf"{sym} {ha} {mu0}"), size, top=6)
    if book:
        out += line(
            "The book writes " + H0 + " as " + s.m(rf"{sym} {book} {mu0}") + ". WAMAP uses =.",
            17, MUTED, top=8,
        )
    return out


def hyp2(ha, book=None, size=26, top=12):
    out = line(H0 + ": " + s.m(r"\mu_1 = \mu_2"), size, top=top)
    out += line(HA + ": " + s.m(rf"\mu_1 {ha} \mu_2"), size, top=6)
    if book:
        out += line(
            "The book writes " + H0 + " as " + s.m(r"\mu_1 - \mu_2 = 0") + ". Same statement.",
            17, MUTED, top=8,
        )
    return out


def hypd(ha, size=26, top=12):
    out = line(H0 + ": " + s.m(r"\mu_d = 0"), size, top=top)
    out += line(HA + ": " + s.m(rf"\mu_d {ha} 0"), size, top=6)
    return out


def small(text, top=8, color=MUTED, size=18):
    return line(text, size, color, top=top)


def note_line(text, top, left=64, width=1150, size=20, color=MUTED, weight=None):
    return b.text_block(line(text, size, color, top=0, weight=weight), left, top, width)


def t_bell(left, top, width, height, heading, df, tail, cut, marks, label="p-value", z0=-3.6, z1=3.6, **kw):
    """A Student's t curve shaded for the tail. cut is the t value for a left or right tail,
    or the positive distance from 0 for a two-tailed test. df may be a decimal."""
    if tail == "l":
        shade = (None, cut)
    elif tail == "r":
        shade = (cut, None)
    else:
        shade = [(None, -cut), (cut, None)]
    return s.bell_at(
        left, top, width, height, heading, mean=0.0, sd=1.0, shade=shade,
        shade_label=label, marks=marks, z0=z0, z1=z1, df=df, **kw,
    )


def z_bell(left, top, width, height, heading, tail, cut, marks, label="p-value", **kw):
    if tail == "l":
        shade = (None, cut)
    elif tail == "r":
        shade = (cut, None)
    else:
        shade = [(None, -cut), (cut, None)]
    return s.bell_at(
        left, top, width, height, heading, mean=0.0, sd=1.0, shade=shade,
        shade_label=label, marks=marks, z0=-3.6, z1=3.6, **kw,
    )


def choices(options, top, correct=None, left=72, width=1136, step=88, size=None):
    """A stack of A, B, C, D choices. The correct one is marked on a click."""
    blocks = []
    for i, (letter, text) in enumerate(options):
        y = top + i * step
        if letter == correct:
            html = (
                '<div style="position:relative;">'
                + b.choice(letter, text, False)
                + '<div class="fragment" data-fragment-index="0" style="position:absolute;left:0;top:0;width:100%;">'
                + b.choice(letter, text, True) + "</div></div>"
            )
        else:
            html = b.choice(letter, text, False)
        blocks.append(b.text_block(html, left, y, width))
    return blocks


def why_card(title_text, lines, left, top, width, height, fragment=0):
    body = "".join(
        f'<p style="margin:{0 if i == 0 else 8}px 0 0;color:#1c242c;font-size:19px;line-height:1.3;">{t}</p>'
        for i, t in enumerate(lines)
    )
    return card(title_text, body, left, top, width, height, fragment=fragment)


def data_list(xs, d=None):
    return ", ".join(f(v, d).replace("−", "-") if d is not None else (f"{v:g}") for v in xs)


# ---------------------------------------------------------------- 9.5

def slides_95():
    out = []

    out.append(s.opening(
        "A full test<br>for one mean",
        "Choose z or t, set up, compute, find the p-value, decide.<br>Same five steps as a proportion, with a new test statistic.",
        "SECTION 9.5",
        t_bell(740, 140, 480, 400, "STUDENT'S t, df = 9 · RIGHT TAIL", 9, "r", 1.978,
               [(0, "μ0"), (1.978, "t")], label="p-value", label_size=16, label_gap=60),
        "Say: last unit we ran full tests for proportions. Today the same five steps work for a population mean. The new idea is the test statistic: when we do not know the population standard deviation we use Student's t, not z. "
        "The picture is a t curve with 9 degrees of freedom. The shaded area is the p-value for a right-tailed test. "
        "Section 9.5 also has the proportion examples, and those were Unit 7. Today every example is a mean. "
        "The likely mistake is reaching for z because it is familiar. If the problem says you do not know the standard deviation, it is t.",
        unit_line=UNIT,
    ))

    # z or t
    out.append(b.section([
        b.backdrop(),
        head("Which distribution?", "Known σ gives z. Unknown σ gives t.", 38),
        z_bell(64, 130, 380, 250, "NORMAL · AREA BEYOND 2", "r", 2.0, [(2.0, "2")], label=f(Z_BEYOND_2, 4), label_size=15),
        t_bell(460, 130, 380, 250, "t, df = 5 · AREA BEYOND 2", 5, "r", 2.0, [(2.0, "2")], label=f(T5_BEYOND_2, 4), label_size=15),
        card("HEAVIER TAILS", (
            line("A t curve is a little wider than the normal curve. We pay for estimating σ with s.", 18, top=10)
            + line("Beyond 2, the normal has " + f(Z_BEYOND_2, 4) + " and t with 5 df has " + f(T5_BEYOND_2, 4) + ".", 18, TEAL, top=10, weight=650)
            + line("More df, closer to normal.", 18, MUTED, top=8)
        ), 876, 130, 340, 250),
        card("σ IS KNOWN · z-TEST", (
            line(s.m(r"z=\dfrac{\bar{x}-\mu_0}{\sigma/\sqrt{n}}"), 24, top=6)
            + line("The problem <b>gives</b> the population standard deviation σ.", 19, MUTED, top=8)
        ), 64, 400, 560, 150),
        card("σ IS UNKNOWN · t-TEST", (
            line(s.m(r"t=\dfrac{\bar{x}-\mu_0}{s/\sqrt{n}}") + " &nbsp; " + s.m(r"df=n-1"), 24, top=6)
            + line("The problem gives only the sample standard deviation s, or raw data.", 19, MUTED, top=8)
        ), 656, 400, 560, 150),
        note_line("Chapter test question 4: \"you believe the population is normally distributed, but you do not know the standard deviation.\" Choose <b>t-test</b>.", 575, size=20, color="#1c242c"),
    ], "Two distributions, one rule. If the problem gives you the population standard deviation, sigma, the test statistic is z and the p-value comes from the normal curve. That is rare in real life, and it is the Jeffrey swimming example in a moment. "
       "If the problem gives only the sample standard deviation s, or raw data, use t with n minus 1 degrees of freedom. "
       "The pictures show why. A t curve with 5 degrees of freedom has more area in the tails than the normal curve. Beyond 2, the normal curve has 0.0228 and t with 5 degrees of freedom has 0.0510. "
       "With a large sample the t curve is almost the normal curve, but the test question will still say t-test, and that is what you select. "
       "The test, question 4, says you do not know the standard deviation. That is the sentence that tells you t. "
       "The likely mistake is choosing z for a large sample. Large n does not change the choice. Unknown sigma means t."))

    # Q3 test type
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · Joe's Pretty-Good Burgers", "What kind of hypothesis test is this?", 38),
        card("CHAPTER TEST, QUESTION 3", (
            line("A claim is made that employees work <b>less than 15 hours per week</b>, on average, at \"Joe's Pretty-Good Burgers\".", 20, top=10)
        ), 64, 130, 1152, 90),
        *choices([
            ("A", "2 independent means t-test"),
            ("B", "1 mean t-test"),
            ("C", "2 proportions z-test"),
            ("D", "2 means matched pairs t-test"),
            ("E", "1 proportion z-test"),
        ], 240, correct="B", step=64),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:20px;font-weight:650;line-height:1.35;">'
            'One group of employees. The data would be hours, a number for each person, so the parameter is a mean. '
            'The claim compares that mean with the number 15. One mean, σ not given: a 1 mean t-test.</p>',
            72, 570, 1136,
        ),
    ], "Chapter test question 3, the first of two parts. Read the claim: employees work less than 15 hours per week, on average, at Joe's Pretty-Good Burgers. "
       "Ask three questions. How many groups? One group of employees. Mean or proportion? Hours per week is a number for each employee, so it is a mean. The word average gives it away. Is sigma given? No. "
       "So it is a one mean t-test. Click to show B. The key says B. "
       "A is two independent means, which needs two groups. D is matched pairs, which needs two measurements on the same people. C and E are for proportions, which come from counts, such as the percent who do something. "
       "The likely mistake is choosing a proportion because of the word less. Less than is about the direction, not about the type of data."))

    # Q3 hypotheses
    out.append(b.section([
        b.backdrop(),
        head("Joe's Pretty-Good Burgers, continued", "Which hypotheses do we want to test?", 38),
        *choices([
            ("A", "H0: μ1 = 15 &nbsp; HA: μ1 &lt; 15"),
            ("B", "H0: μ1 ≠ 15 &nbsp; HA: μ1 = 15"),
            ("C", "H0: μ1 = 15 &nbsp; HA: μ1 ≠ 15"),
            ("D", "H0: μ1 = 15 &nbsp; HA: μ1 &gt; 15"),
        ], 140, correct="A", left=64, width=700, step=96),
        t_bell(800, 140, 416, 300, "LEFT-TAILED · HA: μ1 < 15", 24, "l", -1.5, [(0, "15"), (-1.5, "x̄")], label="p-value", label_size=15),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:20px;font-weight:650;line-height:1.35;">'
            'A. \"Less than 15\" is the alternative, so the area is in the left tail. The null always has the equal sign, with the same number, 15. '
            'B has the equal sign in the wrong place. C is two-tailed. D is right-tailed.</p>',
            64, 540, 1150,
        ),
    ], "Second part of question 3. Which hypotheses do we want to test? The claim is less than 15 hours. Start with the alternative, because it holds the claim words: less than 15. So the alternative is mu one less than 15. "
       "The null always repeats the number with an equal sign: mu one equals 15. Click to show A. The key says A. "
       "B swaps the roles, with the equal sign in the alternative. That cannot be right, because the alternative never has an equal sign. C says not equal, which is two-tailed, and that would be the claim that the average is different from 15. D says greater than, the opposite direction. "
       "In WAMAP the symbol for a single mean appears as mu one in the menu, and the null uses an equal sign. The book writes the null as at least 15 for a one-tailed test, and WAMAP wants the equal sign. "
       "The likely mistake is picking the null from the claim. Pick the alternative from the claim words, then copy the number into the null."))

    # procedure
    out.append(b.section([
        b.backdrop(),
        head("The procedure", "Five steps for every one-mean test", 38),
        card("THE STEPS", (
            line("<b>1</b> &nbsp; " + H0 + " and " + HA + " about " + s.m(r"\mu") + ". Name the tail.", 22, top=0)
            + line("<b>2</b> &nbsp; Choose the distribution: z if σ is given, t if not.", 22, top=10)
            + line("<b>3</b> &nbsp; " + s.m(r"t=\dfrac{\bar{x}-\mu_0}{s/\sqrt{n}}") + ", with " + s.m(r"df=n-1") + ".", 22, top=12)
            + line("<b>4</b> &nbsp; p-value: the shaded area for the tail.", 22, top=12)
            + line("<b>5</b> &nbsp; Compare, decide, write the conclusion in words.", 22, top=10)
        ), 64, 140, 640, 400),
        card("CHECK FIRST", (
            line("A simple random sample.", 21, top=10)
            + line("The population is roughly normal, or n is large.", 21, top=10)
            + line("Use the null value " + s.m(r"\mu_0") + " in the formula, not " + s.m(r"\bar{x}") + ". The test assumes " + H0 + " is true.", 19, MUTED, top=14)
            + line("With raw data, get " + s.m(r"\bar{x}") + " and s from the list first.", 19, MUTED, top=14)
        ), 736, 140, 480, 400),
        note_line("The decision: <b>p-value ≤ α, reject " + H0 + ".</b> &nbsp; <b>p-value &gt; α, fail to reject " + H0 + ".</b> If α is not given, use 0.05.", 565, size=21, color="#1c242c"),
    ], "The five steps from section 9.5 for a mean. Hypotheses about mu. Choose the distribution. Compute the test statistic, with the null mean in the formula. Find the p-value from the tail. Compare with alpha, decide, and write the conclusion in words. "
       "For t the formula is x-bar minus mu-naught over s over the square root of n. The degrees of freedom are n minus 1. "
       "Conditions: a simple random sample, and a roughly normal population, or a large sample. The test questions say you may assume normal. "
       "The decision rule from Unit 6 in the WAMAP form: p-value less than or equal to alpha, reject. Greater than alpha, fail to reject. "
       "The likely mistake is putting x-bar in the place of mu-naught. The standard error and the center of the curve both come from the null."))

    # Example 9.14
    out.append(b.section([
        b.backdrop(),
        head("Example 9.14 · Jeffrey's goggles", "A z-test, because σ is known", 38),
        card("THE PROBLEM", (
            line("Jeffrey's 25-yard freestyle mean was 16.43 seconds, with σ = 0.8. With goggles, 15 swims have mean 16 seconds. Did goggles make him faster? α = 0.05. Times are normal.", 18, MUTED, top=10)
            + answer("This is a test of one mean. σ is given: <b>z-test</b>.", 20, top=14, fragment=0)
        ), 64, 140, 520, 400),
        card("SET UP AND COMPUTE", (
            answer(hyp(16.43, "<", None, 22, top=0, sym=r"\mu"), 22, top=0, fragment=1)
            + answer("\"Faster\" means a smaller time: left-tailed.", 18, top=8, fragment=1)
            + answer(s.m(r"z=\dfrac{16-16.43}{0.8/\sqrt{15}}=" + f(E914_Z, 2)), 24, top=12, fragment=2)
            + line("The standard error is " + s.m(r"0.8/\sqrt{15}=" + f(0.8 / math.sqrt(15), 4)) + ".", 18, MUTED, top=12)
        ), 616, 140, 600, 400),
        calc_line("normaldist(0,1).cdf(-2.0817)", "0.0187, the p-value", 560, graph="8"),
    ], "Example 9.14 from the book. Jeffrey swam the 25-yard freestyle in a mean of 16.43 seconds, with a standard deviation of 0.8, before the goggles. With goggles, 15 swims have a mean of 16 seconds. His dad thinks the goggles help. "
       "First click: the type of test. It is one mean, and the problem gives the population standard deviation, 0.8. That is the one time we use z for a mean. "
       "Second click: the hypotheses. Faster means less time, so the alternative is mu less than 16.43, left-tailed. The null uses the equal sign in WAMAP, mu equals 16.43. The book writes it at least 16.43. "
       "Third click: z is 16 minus 16.43, over 0.8 over the square root of 15. The standard error is 0.2066. z is minus 2.08. "
       "The test question will never give you sigma for a mean, but the book does, so this is the one example for z. "
       "The likely mistake is using the sample standard deviation when sigma is given. Always use sigma when you know it."))

    out.append(b.section([
        b.backdrop(),
        head("Example 9.14, continued", "p-value, decision, conclusion, errors", 38),
        z_bell(64, 130, 520, 270, "STANDARD NORMAL · LEFT TAIL", "l", E914_Z, [(0, "μ0 = 16.43"), (E914_Z, "z = " + f(E914_Z, 2))], label=f(E914_P, 4), label_size=15),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(Z<" + f(E914_Z, 2) + ")=" + f(E914_P, 4)), 22, top=10)
            + line("If " + H0 + " is true, there is a " + f(E914_P, 4) + " chance of a mean of 16 seconds or less.", 18, MUTED, top=8)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.05") + ".", 22, top=10)
            + answer("Reject " + H0 + ". Sufficient evidence that Jeffrey's mean time is less than 16.43 seconds.", 20, top=12, fragment=0)
        ), 616, 130, 600, 270),
        card("TYPE I ERROR", (
            line("Conclude that Jeffrey swims in <b>less than</b> 16.43 seconds, on average, when he really swims in at least 16.43 seconds.", 18, top=8)
            + line("Reject a true " + H0 + ". Probability α = 0.05.", 18, TEAL, top=10, weight=650)
        ), 64, 420, 560, 190),
        card("TYPE II ERROR", (
            line("Find no evidence that Jeffrey swims faster when he really <b>does</b> swim in less than 16.43 seconds.", 18, top=8)
            + line("Fail to reject a false " + H0 + ". Our decision was reject, so only a Type I error was possible.", 18, TEAL, top=10, weight=650)
        ), 656, 420, 560, 190),
    ], "The area to the left of z equals minus 2.08 is 0.0187. This is the p-value. Read it with the null in mind: if the true mean is 16.43, there is a 1.87 percent chance of a sample mean of 16 seconds or less. "
       "The p-value 0.0187 is less than alpha 0.05, so reject the null. Conclusion in words: at the 5 percent level, there is sufficient evidence that Jeffrey's mean time is less than 16.43 seconds, so the goggles seem to help. "
       "Click through. Type I error: conclude that Jeffrey is faster when in fact he is not. Probability alpha. Type II error: find no evidence of improvement when he really is faster. Since we rejected, only a Type I error could have happened. "
       "The likely mistake is saying the probability that the goggles do not work is 0.0187. The p-value is computed assuming the null is true."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 9.14 · 4 minutes", "Marco's grip",
                        "Marco's mean throwing distance is 40 yards, σ = 2. The coach thinks a new grip gives more distance. Over 20 throws his mean is 45 yards. α = 0.05. Distances are normal."),
        card("THE SETUP", (
            line(H0 + ": " + s.m(r"\mu = 40") + " &nbsp; " + HA + ": " + s.m(r"\mu > 40"), 24, top=10)
            + line("Test of one mean, σ = 2 is given: <b>z-test</b>. \"More distance\" is a right tail.", 19, MUTED, top=12)
        ), 64, 210, 520, 330),
        card("THE WORK", (
            answer(s.m(r"\dfrac{2}{\sqrt{20}}=" + f(2 / math.sqrt(20), 4)), 22, top=0, fragment=0)
            + answer(s.m(r"z=\dfrac{45-40}{" + f(2 / math.sqrt(20), 4) + r"}=" + f(T914_Z, 3)), 26, top=10, fragment=1)
            + answer("The p-value is about 0.0000. It is far below α = 0.05: reject " + H0 + ".", 20, top=12, fragment=2)
            + answer("At the 5% level there is sufficient evidence that the new grip gives Marco more distance.", 20, top=12, fragment=3)
        ), 620, 210, 596, 330),
        calc_line("1-normaldist(0,1).cdf(11.18)", "0, a z this large is far off the chart", 580, graph="8"),
    ], "Your turn. Four minutes. Try It 9.14 from the book. Marco's mean throwing distance is 40 yards with a standard deviation of 2. He changes his grip, and 20 throws have a mean of 45. "
       "Click through. It is a z-test because sigma is given. More distance is a right tail. The standard error is 2 over the square root of 20, which is 0.4472. z is 5 over 0.4472, 11.18. "
       "The p-value is essentially zero. Reject. Conclusion: at the 5 percent level, sufficient evidence that the new grip gives Marco more distance. "
       "Point out how large z is. A sample mean five yards over, with a standard error under half a yard, is more than 11 standard errors from the null. "
       "The likely mistake is using the left tail. The alternative says more, so the area is on the right."))

    # Example 9.16
    out.append(b.section([
        b.backdrop(),
        head("Example 9.16 · test scores", "A t-test from raw data", 38),
        card("THE PROBLEM", (
            line("Students believe the mean score on the first statistics test is 65. The instructor thinks it is higher. Ten students scored:", 18, MUTED, top=10)
            + line("65, 65, 70, 67, 66, 63, 63, 68, 72, 71", 22, top=10, weight=650)
            + line("α = 0.05. The scores are assumed normal.", 18, MUTED, top=10)
            + answer("One mean, no σ given: <b>t-test</b> with " + s.m(r"df=10-1=9") + ".", 20, top=14, fragment=0)
        ), 64, 140, 520, 400),
        card("SET UP AND COMPUTE", (
            answer(hyp(65, ">", None, 22, top=0), 22, top=0, fragment=1)
            + answer("\"Higher\": right-tailed.", 18, top=8, fragment=1)
            + answer(s.m(r"\bar{x}=" + f(E916["m"], 0) + r",\quad s=" + f(E916["s"], 4)), 22, top=12, fragment=2)
            + answer(s.m(r"t=\dfrac{67-65}{3.1972/\sqrt{10}}=" + f(E916["t"], 4)), 24, top=10, fragment=3)
        ), 616, 140, 600, 400),
        calc_line("stdev([65,65,70,67,66,63,63,68,72,71])", "3.1972. Use mean( ) for 67.", 560, graph="8"),
    ], "Example 9.16. A statistics instructor thinks the mean score on the first test is greater than 65. Ten students scored 65, 65, 70, 67, 66, 63, 63, 68, 72, 71. Alpha is 5 percent. Assume normal. "
       "First click: no standard deviation is given for the population, only data. So we use t, with 10 minus 1, 9 degrees of freedom. "
       "Second click: right-tailed, mu greater than 65, null mu equals 65. "
       "Third click: the mean is 67 and the sample standard deviation is 3.1972. In Desmos or on the calculator, put the data in a list and use mean and stdev. "
       "Fourth click: t equals 67 minus 65, over 3.1972 over the square root of 10. That is 2 over 1.0110, which is 1.9781. The book says 1.9781. "
       "The likely mistake is computing the standard deviation of the population. The calculator's sample standard deviation is Sx, the one with n minus 1."))

    out.append(b.section([
        b.backdrop(),
        head("Example 9.16, continued", "p-value, decision, conclusion", 38),
        t_bell(64, 130, 560, 330, "t, df = 9 · RIGHT TAIL", 9, "r", E916["t"], [(0, "μ0 = 65"), (E916["t"], "t = " + f(E916["t"], 4))], label=f(E916["p"], 4), label_size=16, label_gap=70),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t_9>" + f(E916["t"], 4) + ")=" + f(E916["p"], 4)), 22, top=10)
            + line("If the true mean is 65, there is a " + f(E916["p"], 4) + " chance of a sample mean of 67 or more.", 18, MUTED, top=8)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.05") + ".", 22, top=10)
            + answer("Reject " + H0 + ".", 24, top=12, fragment=0)
            + answer("At the 5% level there is sufficient evidence that the mean first-test score is greater than 65.", 19, top=10, fragment=1)
        ), 656, 130, 560, 330),
        calc_line("1-tdist(9).cdf(1.9781)", "0.0396. TI: STAT, TESTS, 2:T-Test, Data.", 490, graph="8"),
        note_line("The book also says: this means you believe the average test score is greater than 65. The conclusion is about the <b>population</b> of students, not only these ten.", 560, size=20, color="#1c242c"),
    ], "The p-value is the area to the right of t equals 1.9781 under the t curve with 9 degrees of freedom. In Desmos: one minus tdist of 9 dot cdf of 1.9781. That gives 0.0396. On a TI-84: STAT, TESTS, 2, T-Test, choose Data, enter 65 for mu-naught, the list, and select greater than. The calculator gives t and p. "
       "Compare with alpha 0.05. 0.0396 is less than 0.05, so reject. Click to show the conclusion in words. "
       "The book's interpretation of the p-value: if the mean is 65, there is a 3.96 percent chance of a sample mean of 67 or more. "
       "The likely mistake is the wrong curve. Use the t curve with n minus 1 degrees of freedom, not the normal curve."))

    # Example 9.20 and Try It 9.20
    out.append(b.section([
        b.backdrop(),
        head("Example 9.20 · glass conductivity", "The four-step version", 38),
        card("THE PROBLEM", (
            line("Conductivity of 11 randomly selected pieces of glass:", 18, MUTED, top=10)
            + line("1.11, 1.07, 1.11, 1.07, 1.12, 1.08, 0.98, 0.98, 1.02, 0.95, 0.95", 20, top=8, weight=650)
            + line("Is there convincing evidence that the average conductivity is greater than 1? α = 0.05. Assume normal.", 18, MUTED, top=10)
        ), 64, 140, 520, 330),
        card("THE FOUR STEPS", (
            line("<b>State.</b> " + H0 + ": " + s.m(r"\mu=1") + " &nbsp; " + HA + ": " + s.m(r"\mu>1"), 20, top=0)
            + line("<b>Plan.</b> One mean, σ unknown: t with " + s.m(r"df=10") + ".", 20, top=8)
            + line("<b>Solve.</b> " + s.m(r"\bar{x}=" + f(E920["m"], 2) + r",\ s=" + f(E920["s"], 4) + r",\ t=" + f(E920["t"], 3)) + ".", 20, top=8)
            + line("p-value = " + s.m(r"P(t_{10}>" + f(E920["t"], 3) + ")=" + f(E920["p"], 3)) + ".", 20, top=8)
            + answer("<b>Conclude.</b> " + f(E920["p"], 3) + " ≤ 0.05: reject " + H0 + ". The data support the claim that the mean conductivity is greater than 1.", 19, top=10, fragment=0)
        ), 616, 140, 600, 330),
        calc_line("1-tdist(10).cdf(2.0138)", "0.0359. The book rounds to 0.036.", 495, graph="8"),
        note_line("The same four steps work for every test in this unit: State, Plan, Solve, Conclude.", 565, size=21, color="#1c242c"),
    ], "Example 9.20 packages the test as four steps: state the question and the hypotheses, plan the test and say which distribution, solve for the statistic and p-value, then conclude. "
       "Eleven pieces of glass, mean 1.04, standard deviation 0.0659, so t is 2.014 with 10 degrees of freedom. The p-value is 0.036. That is less than 0.05, so reject. The data support the claim that the average conductivity is greater than 1. "
       "The four steps are a good way to organize your work on the test, where you can type your work for partial credit. "
       "The likely mistake is stopping at the p-value. Always finish with a sentence about the population mean, with the units and the direction of the alternative."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 9.20 · 5 minutes", "Boiling points",
                        "The boiling point of a liquid is measured for 15 samples: 205, 206, 206, 202, 199, 194, 197, 198, 198, 201, 201, 202, 207, 211, 205. Is the mean greater than 200? α = 0.10. Assume normal."),
        card("THE SETUP", (
            line(H0 + ": " + s.m(r"\mu = 200") + " &nbsp; " + HA + ": " + s.m(r"\mu > 200"), 24, top=10)
            + line("One mean, σ unknown: <b>t-test</b>, " + s.m(r"df=14") + ". Right-tailed.", 19, MUTED, top=12)
            + line("Get " + s.m(r"\bar{x}") + " and s from the list first.", 19, MUTED, top=10)
        ), 64, 240, 520, 300),
        card("THE WORK", (
            answer(s.m(r"\bar{x}=" + f(T920["m"], 4) + r",\quad s=" + f(T920["s"], 4)), 22, top=0, fragment=0)
            + answer(s.m(r"t=\dfrac{" + f(T920["m"] - 200, 4) + "}{" + f(T920["se"], 4) + r"}=" + f(T920["t"], 3)), 24, top=10, fragment=1)
            + answer("p-value " + s.m(r"=" + f(T920["p"], 4)) + " ≤ α = 0.10: reject " + H0 + ".", 22, top=10, fragment=2)
            + answer("There is sufficient evidence that the mean boiling point is greater than 200.", 19, top=10, fragment=3)
        ), 620, 240, 596, 300),
        calc_line("1-tdist(14).cdf(1.8225)", "0.0449", 580, graph="8"),
    ], "Your turn. Five minutes. Try It 9.20. Fifteen boiling points, is the mean greater than 200, alpha 0.10. "
       "Click through. Mean 202.1333, sample standard deviation 4.5335, standard error 1.1705, t is 1.8225 with 14 degrees of freedom. The p-value is 0.0449, which is less than 0.10. Reject. There is sufficient evidence that the mean boiling point is greater than 200. "
       "Note that if alpha were 0.01 the answer would be different. The decision depends on alpha, which the problem gives. Here it is 0.10. "
       "The likely mistake is typing 0.05 for alpha because it is the usual value. Use the alpha in the problem."))

    # Q4
    q = Q4
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · question 4", "A right-tailed t-test from summary statistics", 38),
        card("THE PROBLEM", (
            line("Test " + H0 + ": " + s.m(r"\mu=79.9") + " against " + HA + ": " + s.m(r"\mu>79.9") + " at α = 0.10.", 20, top=10)
            + line("You believe the population is normal, but you do not know σ. A sample of n = 618 has mean " + s.m(r"\bar{x}=80.6") + " and s = 11.9.", 19, MUTED, top=10)
            + answer("σ unknown: <b>t-test</b>, " + s.m(r"df=617") + ".", 20, top=14, fragment=0)
            + answer("Right-tailed. The null keeps the equal sign.", 19, top=10, fragment=1)
        ), 64, 140, 560, 500),
        card("COMPUTE", (
            answer(s.m(r"\dfrac{11.9}{\sqrt{618}}=" + f(q["se"], D4)), 22, top=0, fragment=2)
            + answer(s.m(r"t=\dfrac{80.6-79.9}{" + f(q["se"], D4) + r"}=" + f(q["tk"], 3)), 26, top=10, fragment=3)
            + line("The WAMAP test statistic is t, and the answer is rounded to 3 decimals.", 18, MUTED, top=16)
            + line("The standard error uses s and n. The center is " + s.m(r"\mu_0=79.9") + ".", 18, MUTED, top=10)
        ), 656, 140, 560, 500),
    ], "Chapter test question 4. Read the problem. The claim is mu greater than 79.9. Alpha is 0.10. The population is normal and you do not know the standard deviation. "
       "First click: which test? Not known, so t-test. The key says t-test. The degrees of freedom are 617. "
       "Second click: right tail, because the alternative is greater than. "
       "Click through the computation. The standard error is 11.9 over the square root of 618, which is 0.4787. The difference is 80.6 minus 79.9, 0.7. 0.7 divided by 0.4787 is 1.462. The key says 1.462. "
       "Large samples tempt students to pick z. With 617 degrees of freedom the t curve is almost normal, but the correct selection is still the t-test. "
       "The likely mistake is rounding the standard error too early. Keep four decimals or the full value."))

    out.append(b.section([
        b.backdrop(),
        head("Question 4, continued", "p-value, then the decision", 40),
        t_bell(64, 130, 560, 330, "t, df = 617 · RIGHT TAIL", 617, "r", q["t"], [(0, "79.9"), (q["t"], "t = " + f(q["tk"], 3))], label=f(q["pk"], 4), label_size=16, label_gap=70),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t_{617}>" + f(q["tk"], 3) + ")=" + f(q["pk"], 4)), 22, top=10)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.10") + ".", 22, top=10)
            + answer("Reject " + H0 + ". (Not \"accept\".)", 24, top=14, fragment=0)
            + line("The normal curve would give " + f(Q4_Z_P, 4) + ". Same decision, but pick t.", 17, MUTED, top=16)
        ), 656, 130, 560, 330),
        calc_line("1-tdist(617).cdf(1.4623)", "0.0721, the key", 490, graph="8"),
        note_line("The p-value is not the probability that " + H0 + " is true. It is the chance of a sample mean of 80.6 or more, if the population mean is 79.9.", 560, size=20, color="#1c242c"),
    ], "The p-value is the area to the right of t equals 1.462 under the t curve with 617 degrees of freedom. In Desmos: one minus tdist of 617 dot cdf of 1.4623. The key says 0.0721. "
       "0.0721 is less than or equal to alpha 0.10, so the p-value is less than or equal to alpha, and the decision is reject. Click to show. Not accept. Reject. "
       "Notice that the p-value is above 0.05 but below 0.10. If alpha were 0.05 the decision would flip to fail to reject. The test gives alpha 0.10, so reject. "
       "The normal curve would give 0.0718, almost the same, since the sample is large. "
       "The likely mistake is choosing the wrong comparison, saying p-value greater than alpha. 0.0721 is less than 0.10."))

    out.append(b.section([
        b.backdrop(),
        head("Question 4, the conclusion", "Choose the sentence that fits the decision", 36),
        *choices([
            ("A", "There is sufficient evidence to warrant rejection of the claim that the population mean is greater than 79.9."),
            ("B", "There is not sufficient evidence to warrant rejection of the claim that the population mean is greater than 79.9."),
            ("C", "The sample data support the claim that the population mean is greater than 79.9."),
            ("D", "There is not sufficient sample evidence to support the claim that the population mean is greater than 79.9."),
        ], 140, correct="C", step=100),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:20px;font-weight:650;line-height:1.35;">'
            'The claim is the alternative, μ &gt; 79.9. We rejected H0, so the data <b>support</b> the claim. '
            'A and B talk about rejecting the claim, which would be about H0. D is the fail to reject sentence.</p>',
            72, 560, 1136,
        ),
    ], "Question 4, the conclusion. Four sentences. The claim here is the alternative: the population mean is greater than 79.9. "
       "We rejected the null, so we support the alternative. The sentence that says that is C: the sample data support the claim that the population mean is greater than 79.9. Click to show. The key says C. "
       "A and B talk about rejecting the claim. The claim is not the null here, so we do not reject it or fail to reject it. Those two are the sentences for when the claim is the null. "
       "D is the sentence for fail to reject: there is not sufficient sample evidence to support the claim. "
       "A habit: match the decision to the pair. Reject H0 means support the alternative claim. Fail to reject means not sufficient sample evidence to support it. "
       "The likely mistake is choosing A because it contains the word rejection, which matches the word reject."))

    # Q5
    q = Q5
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · question 5", "A left-tailed t-test from raw data", 38),
        card("THE PROBLEM", (
            line("Test " + H0 + ": " + s.m(r"\mu=57.2") + " against " + HA + ": " + s.m(r"\mu<57.2") + " at α = 0.10. The population is normal and σ is unknown.", 19, top=10)
            + line("Sample: " + data_list(Q5_DATA), 22, top=10, weight=650)
            + answer("σ unknown: <b>t-test</b>, " + s.m(r"df=5") + ". Left-tailed.", 20, top=14, fragment=0)
            + answer("n = 6. First find the mean and s from the list.", 19, top=10, fragment=0)
        ), 64, 140, 560, 500),
        card("COMPUTE", (
            answer(s.m(r"\bar{x}=" + f(q["m"], 4) + r",\quad s=" + f(q["s"], 4)), 22, top=0, fragment=1)
            + answer(s.m(r"\dfrac{" + f(q["s"], D5) + r"}{\sqrt{6}}=" + f(q["se"], D5)), 22, top=8, fragment=2)
            + answer(s.m(r"t=\dfrac{" + f(q["m"], D5) + "-57.2}{" + f(q["se"], D5) + r"}=" + f(q["tk"], 3)), 26, top=10, fragment=3)
            + line("t is negative: the sample mean is below 57.2, the direction of " + HA + ".", 18, MUTED, top=16)
        ), 656, 140, 560, 500),
        calc_line("mean([53.2,39.5,42,42.5,47.5,42.5])", "44.5333. Use stdev( ) for 4.9786.", 660, graph="8"),
    ], "Chapter test question 5. The data are in the problem: 53.2, 39.5, 42, 42.5, 47.5, 42.5. Six values. The null is mu equals 57.2 and the alternative is mu less than 57.2, alpha 0.10. "
       "First click: we do not know sigma, so a t-test, 5 degrees of freedom. Left-tailed. "
       "Second click: from the data, the mean is 44.5333 and the sample standard deviation is 4.9786. In WAMAP you can copy the data in comma-separated format into a calculator. In Desmos, use mean and stdev. "
       "Third click: the standard error is 4.9786 over the square root of 6, 2.0325. "
       "Fourth click: t is 44.5333 minus 57.2, which is minus 12.6667, over 2.0325, equals minus 6.232. The key says minus 6.232. "
       "Say out loud: the sample mean is far below 57.2, so t is negative and large. "
       "The likely mistake is dropping the minus sign, which would put the area in the wrong tail."))

    out.append(b.section([
        b.backdrop(),
        head("Question 5, continued", "p-value, decision, conclusion", 40),
        t_bell(64, 130, 560, 330, "t, df = 5 · LEFT TAIL", 5, "l", q["t"], [(0, "57.2"), (q["t"], "t = " + f(q["tk"], 3))], label=f(q["pk"], 4), z0=-7, z1=7, label_size=16, label_gap=70),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t_5<" + f(q["tk"], 3) + ")=" + f(q["p"], 5)) + ", shown as <b>" + f(q["pk"], 4) + "</b>", 22, top=10)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.10") + ".", 22, top=10)
            + answer("Reject " + H0 + ".", 24, top=12, fragment=0)
            + answer("The sample data support the claim that the population mean is less than 57.2.", 20, top=10, fragment=1)
            + line("A z-test would give " + f(Q5_Z_P, 4) + ", too small. With 6 data values t has fatter tails.", 17, MUTED, top=14)
        ), 656, 130, 560, 330),
        calc_line("tdist(5).cdf(-6.232)", "0.0008, the key. Exact 0.000778.", 490, graph="8"),
        note_line("Reject, so match it with the support sentence from question 4: \"The sample data support the claim that the population mean is <b>less than</b> 57.2.\"", 560, size=20, color="#1c242c"),
    ], "The p-value is the area to the left of minus 6.232 under the t curve with 5 degrees of freedom. The curve here goes out to plus and minus 7 so you can see how far into the tail minus 6.232 sits. "
       "The area is 0.000778, which the key shows as 0.0008. In Desmos: tdist of 5 dot cdf of minus 6.232. "
       "Compare with alpha 0.10. The p-value is less than or equal to alpha, so reject. Then the conclusion: the sample data support the claim that the population mean is less than 57.2. That is C again, the same pattern as question 4. "
       "The test statistic is so far out that the decision would be reject for any usual alpha. "
       "The likely mistake is the right tail. The alternative is less than, so the area is on the left."))

    # t vs z
    out.append(b.section([
        b.backdrop(),
        head("Why we pick t", "The same statistic gives a different p-value", 38),
        card("QUESTION 4 · n = 618", (
            line("t = 1.462, " + s.m(r"df=617") + ".", 20, top=8)
            + line("t curve: <b>" + f(Q4["pk"], 4) + "</b>", 24, TEAL, top=10, weight=650)
            + line("Normal curve: " + f(Q4_Z_P, 4), 22, top=8)
            + line("Large n: nearly the same.", 19, MUTED, top=10)
        ), 64, 140, 360, 260),
        card("QUESTION 5 · n = 6", (
            line("t = −6.232, " + s.m(r"df=5") + ".", 20, top=8)
            + line("t curve: <b>" + f(Q5["pk"], 4) + "</b>", 24, TEAL, top=10, weight=650)
            + line("Normal curve: " + f(Q5_Z_P, 4), 22, top=8)
            + line("Small n: the normal is far too small.", 19, MUTED, top=10)
        ), 460, 140, 360, 260),
        card("THE RULE", (
            line("Unknown σ: <b>always t</b>.", 22, top=8)
            + line("The answer depends on n only through " + s.m(r"df=n-1") + ".", 19, MUTED, top=10)
            + line("In WAMAP, choose \"t-test\" and enter t.", 19, MUTED, top=10)
        ), 856, 140, 360, 260),
        note_line("Using z when σ is unknown makes the p-value too small. That can turn a fail to reject into a reject.", 440, size=22, color="#1c242c", weight=650),
        note_line("The Desmos graph for Unit 8 changes between the two: switch the mode between one-mean t and one-mean z, and the curve and p-value change.", 500, size=19),
    ], "Compare the two curves on the same two questions. Question 4, n equals 618: the t curve gives 0.0721 and the normal curve gives 0.0718. Almost the same, since 617 degrees of freedom is nearly normal. "
       "Question 5, n equals 6: the t curve gives 0.0008, and the normal curve gives a number so small it prints 0.0000. The t curve has fatter tails, and with only six values we have little information about sigma. "
       "That is why the rule is simple: if sigma is unknown, always use t. The decision in these two questions is the same, but the number is not, and the test asks for the number. "
       "The likely mistake is picking z for the big sample and being marked wrong on the menu."))

    # errors
    out.append(b.section([
        b.backdrop(),
        head("Example 9.16, the errors", "α, Type I, and Type II in context", 38),
        card("WHAT α = 0.05 MEANS", (
            line("If the population mean score <b>is 65</b> and another 10 students are tested, there is a <b>5% chance</b> of falsely concluding that the mean is <b>greater than 65</b>.", 19, top=10)
            + line("That is the Type I error rate. It is chosen before the data.", 18, MUTED, top=12)
        ), 64, 140, 370, 400),
        card("TYPE I ERROR", (
            line("Reject " + H0 + " when " + H0 + " is true.", 19, MUTED, top=10)
            + line("Conclude that the mean first-test score is greater than 65 when it really is 65.", 20, top=12)
            + line("Probability " + s.m(r"\alpha=0.05") + ". Our decision was reject, so this is the error we could have made.", 19, TEAL, top=14, weight=650)
        ), 454, 140, 370, 400),
        card("TYPE II ERROR", (
            line("Fail to reject " + H0 + " when " + H0 + " is false.", 19, MUTED, top=10)
            + line("Find no evidence that the mean is greater than 65 when it really is greater than 65.", 20, top=12)
            + line("Probability " + s.m(r"\beta") + ". It is the other possible mistake.", 19, TEAL, top=14, weight=650)
        ), 844, 140, 372, 400),
        note_line("A \"5% chance that the mean is greater than 65\" is wrong. The population mean is a fixed number, not something with a 5% chance.", 565, size=20, color="#1c242c"),
    ], "The errors in the test-score example. Alpha of 0.05 means: if the true mean score is 65 and we repeat the study with 10 new students, there is a 5 percent chance we would falsely conclude the mean is greater than 65. "
       "Type I: conclude the mean score is above 65 when it is exactly 65. Probability alpha. Type II: find no evidence that the mean is above 65 when it really is above 65. We rejected, so only a Type I error is possible this time. "
       "Chapter test question 8, at the end of the unit, asks the same kind of interpretation for a matched pairs study. The pattern is the same: assume the population means are equal, imagine new samples, say what you would falsely conclude. "
       "The likely mistake is saying there is a 5 percent chance the mean is above 65. The population mean is a fixed number."))

    out.append(b.quick("One mean, the whole test", [
        ("The problem gives only s and n. The test statistic is",
         [("A", "z"), ("B", "t with df = n − 1"), ("C", "t with df = n")], "B",
         "Unknown σ means t. The df is one less than n."),
        ("The alternative is " + s.m(r"\mu<15") + ". The p-value is",
         [("A", "The right tail"), ("B", "Both tails"), ("C", "The left tail")], "C",
         "Less than puts the area on the left."),
        ("The p-value is 0.0721. α = 0.05. The decision is",
         [("A", "Reject " + H0), ("B", "Fail to reject " + H0), ("C", "Accept " + H0)], "B",
         "0.0721 is greater than 0.05."),
    ], "Answers: 1B, 2C, 3B. Unknown sigma is t with n minus 1 degrees of freedom. A less-than alternative is a left tail. A p-value of 0.0721 is greater than alpha 0.05, so fail to reject. "
       "Notice the third one: the same p-value of 0.0721 led to reject in question 4 with alpha 0.10. The decision depends on alpha."))

    out.append(u.closing(
        "Before you leave",
        "One mean, five steps",
        [
            "σ known: z. σ unknown: t with df = n − 1. The alternative picks the tail.",
            "The null keeps the equal sign (WAMAP uses =). The formula uses " + s.m(r"\mu_0") + " from the null.",
            "p-value ≤ α: reject " + H0 + ". p-value &gt; α: fail to reject " + H0 + ". Say the conclusion about the population mean.",
        ],
        ("10.1 Two means", "Compare two independent groups with the Welch t-test."),
        "Homework for 9.5, 10.1, and 10.4 is in the Unit 8 WAMAP assignment. The 9.5 items about a proportion were Unit 7.",
        "The Desmos lines on the slides give each p-value in one command. The class graph is the same test in one place: pick one mean with t, one mean with z, two means, or matched pairs, and the curve shades the p-value. It is preloaded with the test and book numbers. "
        "The book's one-proportion examples 9.17 to 9.22 were in Unit 7.",
        graph="8",
    ))
    return out


# ---------------------------------------------------------------- 10.1

def slides_101():
    out = []
    d101 = f(E101["df"], 4)

    out.append(s.opening(
        "Two means,<br>two independent groups",
        "Welch's t-test: subtract the sample means, divide by the standard error.<br>Do not pool, and df is not a whole number.",
        "SECTION 10.1",
        t_bell(740, 140, 480, 400, "t, df ≈ 18.85 · TWO-TAILED", E101["df"], "t", abs(E101["t"]),
               [(0, "0"), (E101["t"], "t = −3.14")], label="p/2", label_size=16, label_gap=60),
        "Say: so far we tested one mean against a number. Today we compare the means of two separate groups, for example the shower times of the poor and the rich. "
        "The test statistic is the difference of the two sample means divided by its standard error. The p-value comes from a t curve whose degrees of freedom come from a formula, so they are usually not a whole number. The picture shows 18.85. "
        "We never pool the variances in this book. The calculator and Desmos do the df for you. "
        "The likely mistake is treating two groups like one big sample. We keep the groups apart.",
        unit_line=UNIT,
    ))

    # Q2
    out.append(b.section([
        b.activity_head("Test-style practice · chapter test question 2 · 3 minutes", "Independent or matched?",
                        "Matched pairs: the same people measured twice, or each person in one group linked to one person in the other. Independent: two separate groups with no link."),
        card("SCENARIO 1", (
            line("Comparing pre-test scores before training to post-test scores.", 20, top=8)
            + answer("<b>Matched pairs.</b> The same people, twice.", 20, top=10, fragment=0)
        ), 64, 200, 560, 175),
        card("SCENARIO 2", (
            line("Comparing the number of speeding tickets received by men to the number received by women.", 20, top=8)
            + answer("<b>Independent.</b> Two groups of people.", 20, top=10, fragment=1)
        ), 656, 200, 560, 175),
        card("SCENARIO 3", (
            line("Comparing pain levels of a group receiving a placebo to a group receiving a medicine.", 20, top=8)
            + answer("<b>Independent.</b> Different people per treatment.", 20, top=10, fragment=2)
        ), 64, 390, 560, 175),
        card("SCENARIO 4", (
            line("Comparing pain levels before and after treatment with magnetic therapy.", 20, top=8)
            + answer("<b>Matched pairs.</b> Same people, before and after.", 20, top=10, fragment=3)
        ), 656, 390, 560, 175),
        note_line("Ask: could I draw a line between each value in one list and one value in the other? If yes, matched pairs (section 10.4). If no, independent samples (this section).", 595, size=20, color="#1c242c"),
    ], "Chapter test question 2. Four scenarios, and for each one you decide independent samples or dependent samples, also called matched pairs. Three minutes. "
       "Scenario 1, pre-test to post-test: the same people measured twice. Matched pairs. Scenario 2, tickets for men versus women: two different groups of people, no link between a man and a woman in the data. Independent. "
       "Scenario 3, placebo group versus medicine group: different people got each one. Independent. Scenario 4, pain before and after magnetic therapy: the same people before and after. Matched pairs. "
       "In WAMAP the options may appear in a different order for each scenario, so read the letters. The key for Form 1 is B, B, A, A in that order, and it matches this. "
       "The test to ask: can you pair each value in one list with exactly one value in the other? If so, matched pairs, and we do that in section 10.4. If not, independent samples, and that is today. "
       "The likely mistake is calling two groups of the same size matched. Equal sizes do not make pairs."))

    # which test Q6
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · the shower question", "For this study, we should use...", 38),
        card("CHAPTER TEST, QUESTION 6", (
            line("Do the poor spend the same amount of time in the shower as the rich? Minutes in the shower:", 19, top=8)
            + line("Poor: " + data_list(SHOWER_POOR), 19, top=8, weight=650)
            + line("Rich: " + data_list(SHOWER_RICH), 19, top=6, weight=650)
            + line("Assume both follow a normal distribution. α = 0.10.", 18, MUTED, top=6)
        ), 64, 130, 1152, 170),
        *choices([
            ("A", "z-test for a population proportion"),
            ("B", "t-test for the difference between two dependent population means"),
            ("C", "z-test for the difference between two population proportions"),
            ("D", "t-test for the difference between two independent population means"),
            ("E", "t-test for a population mean"),
        ], 315, correct="D", step=60),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:19px;font-weight:650;line-height:1.35;">'
            'Two separate groups of people, and the data are minutes, so means. No σ is given, so t. 11 poor and 12 rich: the groups differ in size, so there are no pairs.</p>',
            72, 640, 1136,
        ),
    ], "Chapter test question 6. Do the poor spend the same amount of time in the shower as the rich? Eleven poor and twelve rich people, minutes in the shower. Alpha 0.10. "
       "Three questions again. How many groups? Two. Mean or proportion? Minutes are numbers, so means. Independent or matched? The poor and the rich are different people, and there are 11 and 12 of them, so there is no pairing. Independent. "
       "So the choice is t-test for the difference between two independent population means. Click to show D. The key says D. "
       "B is the matched pairs test, and it needs the same number of values with a link between them. C is for proportions. E is for one mean. "
       "The likely mistake is choosing E, one mean, because the shower times are one kind of number. There are two groups, so two means."))

    # hypotheses
    out.append(b.section([
        b.backdrop(),
        head("The hypotheses", "Two means, three possible tails", 40),
        t_bell(64, 130, 360, 250, "LEFT-TAILED", 20, "l", -1.5, [(0, "0"), (-1.5, "x̄1 − x̄2")], label_size=15),
        t_bell(460, 130, 360, 250, "RIGHT-TAILED", 20, "r", 1.5, [(0, "0"), (1.5, "x̄1 − x̄2")], label_size=15),
        t_bell(856, 130, 360, 250, "TWO-TAILED", 20, "t", 1.5, [(0, "0"), (1.5, "x̄1 − x̄2")], label="p/2", label_size=15),
        card("", (
            line(HA + ": " + s.m(r"\mu_1 < \mu_2"), 24, top=0, weight=650)
            + line("group 1 lower, less than, smaller", 19, MUTED, top=8)
        ), 64, 400, 360, 120),
        card("", (
            line(HA + ": " + s.m(r"\mu_1 > \mu_2"), 24, top=0, weight=650)
            + line("group 1 higher, more than, larger", 19, MUTED, top=8)
        ), 460, 400, 360, 120),
        card("", (
            line(HA + ": " + s.m(r"\mu_1 \ne \mu_2"), 24, top=0, weight=650)
            + line("the same? different, not equal", 19, MUTED, top=8)
        ), 856, 400, 360, 120),
        note_line("Always " + H0 + ": " + s.m(r"\mu_1 = \mu_2") + ". The book also writes it as " + s.m(r"\mu_1 - \mu_2 = 0") + ". Group 1 is the first group named, and the order matters for the tail.", 545, size=21, color="#1c242c"),
        note_line("Question 6: \"the same amount\" makes " + H0 + ": " + s.m(r"\mu_1 = \mu_2") + " and " + HA + ": " + s.m(r"\mu_1 \ne \mu_2") + ". Poor is group 1, rich is group 2.", 605, size=20),
    ], "For two means the null is always that the two population means are equal. In WAMAP you choose mu one, then the equal sign, then mu two. "
       "The alternative picks the tail. If group 1 is less, it is a left tail. If group 1 is more, a right tail. If the claim is different, or the problem asks whether the amounts are the same, a two-tailed test. "
       "Which group is group 1? The first one named. Flip the groups and you flip the direction, so a less-than becomes a greater-than. Stick with the order in the problem. "
       "Question 6 asks whether the poor spend the same amount of time in the shower as the rich. The same amount is the null. Not the same is the alternative, so not equal, two-tailed. In the key the first drop-down is mu one equals mu two, and the second is mu one not equal mu two. Poor is group 1. "
       "The likely mistake is reading the tail from the sample means. The alternative comes from the question, written before the data."))

    # procedure
    out.append(b.section([
        b.backdrop(),
        head("The Welch t-test", "Subtract, divide by the standard error, do not pool", 38),
        card("THE FORMULAS", (
            line(s.m(r"t=\dfrac{\bar{x}_1-\bar{x}_2}{\sqrt{\dfrac{s_1^{2}}{n_1}+\dfrac{s_2^{2}}{n_2}}}"), 24, top=6)
            + line("The df come from a formula. They are not " + s.m(r"n_1+n_2-2") + " and not a whole number.", 19, MUTED, top=12)
            + line(s.m(r"df=\dfrac{\left(\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}\right)^{2}}{\frac{1}{n_1-1}\left(\frac{s_1^2}{n_1}\right)^{2}+\frac{1}{n_2-1}\left(\frac{s_2^2}{n_2}\right)^{2}}"), 20, top=8)
            + line("Let the calculator or Desmos find df. Do not round it.", 19, TEAL, top=10, weight=650)
        ), 64, 140, 700, 400),
        card("CHECK FIRST", (
            line("Two <b>independent</b> simple random samples.", 20, top=10)
            + line("Each population normal, or each n large.", 20, top=10)
            + line("σ1 and σ2 unknown. Use " + s.m(r"s_1") + " and " + s.m(r"s_2") + ".", 20, top=10)
            + line("Do not pool the variances. TI: Pooled = No.", 20, TEAL, top=10, weight=650)
        ), 796, 140, 420, 400),
        note_line("TI-84: STAT, TESTS, 4:2-SampTTest. Choose Stats or Data, pick the tail, set Pooled: No. In Desmos, the Unit 8 class graph does this in one place.", 565, size=20),
    ], "The statistic is the difference of the sample means over the standard error of that difference. The standard error is the square root of s one squared over n one plus s two squared over n two. "
       "The degrees of freedom come from the Aspin-Welch formula. It looks scary, so do not do it by hand. It is almost never a whole number. Leave it unrounded in Desmos and let the calculator do it. "
       "Conditions: two independent random samples, each from a roughly normal population, or each with a large n. The standard deviations are unknown, so we use s one and s two. "
       "The book says that if the question comes up, do not pool the variances. On the TI-84 set Pooled to No. The chapter test uses the unpooled version. "
       "The likely mistake is using n one plus n two minus 2 degrees of freedom. That is the pooled test."))

    # Example 10.1
    out.append(b.section([
        b.backdrop(),
        head("Example 10.1 · sports each day", "Two independent groups, two-tailed", 38),
        card("THE PROBLEM", (
            line("Boys and girls aged 7 to 11 are believed to play sports the same number of hours per day. Test at the 5% level. Each population is normal.", 18, MUTED, top=10)
            + line("Girls: n = 9, " + s.m(r"\bar{x}=2") + ", s = 0.866", 21, top=10, weight=650)
            + line("Boys: n = 16, " + s.m(r"\bar{x}=3.2") + ", s = 1.00", 21, top=6, weight=650)
            + answer("Two independent groups, σ unknown: two-sample t-test. \"The same\" is the null.", 19, top=12, fragment=0)
        ), 64, 140, 520, 400),
        card("SET UP AND COMPUTE", (
            answer(hyp2(r"\ne", None, 22, top=0), 22, top=0, fragment=1)
            + answer(s.m(r"SE=\sqrt{\dfrac{0.866^2}{9}+\dfrac{1^2}{16}}=" + f(E101["se"], 4)), 22, top=12, fragment=2)
            + answer(s.m(r"t=\dfrac{2-3.2}{" + f(E101["se"], 4) + r"}=" + f(E101["t"], 2)), 24, top=10, fragment=3)
            + answer(s.m(r"df\approx" + d101), 22, top=10, fragment=3)
        ), 616, 140, 600, 400),
        calc_line("-1.2/sqrt(0.866^2/9+1/16)", "−3.14. Then tdist(18.8462).cdf(-3.1423) is one tail.", 560, graph="8"),
    ], "Example 10.1 from the book. Girls and boys aged 7 to 11 are believed to spend the same time playing sports. Girls: 9 children, mean 2 hours, standard deviation 0.866. Boys: 16 children, mean 3.2 hours, standard deviation 1.00. Test at 5 percent. "
       "First click: two independent groups. The words the same make the null an equal sign. "
       "Second click: the hypotheses. Mu girls equals mu boys, and the alternative says not equal, two-tailed. In the notation of this deck, mu one equals mu two. "
       "Third click: the standard error. Square root of 0.866 squared over 9, plus 1 squared over 16. That is 0.3819. "
       "Fourth click: t is 2 minus 3.2, which is minus 1.2, over 0.3819, equals minus 3.14. The degrees of freedom are about 18.8462. The book says 18.8462, and so do TI-84 and Desmos. "
       "The likely mistake is rounding the degrees of freedom to 18 or 19 before finding the p-value. Keep the decimals."))

    out.append(b.section([
        b.backdrop(),
        head("Example 10.1, continued", "p-value, decision, conclusion", 38),
        t_bell(64, 130, 560, 330, "t, df ≈ 18.85 · TWO-TAILED", E101["df"], "t", abs(E101["t"]),
               [(0, "0"), (E101["t"], "−3.14"), (-E101["t"], "3.14")], label=f(E101["p"] / 2, 4), label_size=16, label_gap=60),
        card("p-VALUE AND DECISION", (
            line("Half the p-value is below " + s.m(r"-1.2") + " and half is above " + s.m(r"1.2") + ".", 18, MUTED, top=8)
            + line(s.m(r"\text{p-value}=2P(t>3.14)=" + f(E101["p"], 4)), 22, top=10)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.05") + ".", 22, top=10)
            + answer("Reject " + H0 + ". The means are different.", 22, top=12, fragment=0)
            + answer("At the 5% level there is sufficient evidence that the mean time boys and girls aged 7 to 11 play sports per day is different. Here, boys play more.", 18, top=10, fragment=1)
        ), 656, 130, 560, 330),
        calc_line("2*(1-tdist(18.8462).cdf(3.1423))", "0.0054, the book", 490, graph="8"),
        note_line("A two-tailed conclusion says different, not which is larger. The sample means then show the direction: " + s.m(r"\bar{x}_b>\bar{x}_g") + ".", 560, size=20, color="#1c242c"),
    ], "The p-value is twice the area beyond 3.14 under the t curve with 18.85 degrees of freedom. Each tail has 0.0027, so the p-value is 0.0054. The book says 0.0054. "
       "Compare with 0.05. The p-value is less than or equal to alpha, so reject the null. The means are different. Click for the conclusion in words. "
       "A two-tailed test only says different. If you want to say who is larger, use the sample means as a hint: the boys' mean is higher. The conclusion in the book mentions both options. "
       "The likely mistake is forgetting to double the tail in a two-tailed test."))

    # Example 10.2
    out.append(b.section([
        b.backdrop(),
        head("Example 10.2 · math classes", "Right-tailed, and the book's nine questions", 38),
        card("THE PROBLEM", (
            line("College A: 11 graduates, mean 4 math classes, s = 1.5. College B: 9 graduates, mean 3.5, s = 1. The group thinks College A students take <b>more</b> math classes. α = 0.01. Both populations are normal.", 18, MUTED, top=10)
        ), 64, 140, 560, 200),
        card("THE BOOK'S ANSWERS", (
            line("a. Two means. &nbsp; b. σ unknown. &nbsp; c. Student's t.", 19, top=0)
            + line("e. " + H0 + ": " + s.m(r"\mu_A=\mu_B") + " &nbsp; " + HA + ": " + s.m(r"\mu_A>\mu_B"), 19, top=8)
            + line("f. Right-tailed. &nbsp; g. p-value " + s.m(r"=" + f(E102["p"], 4)) + ". &nbsp; h. Do not reject.", 19, top=8)
            + answer("i. At the 1% level there is not sufficient evidence that a student from College A has taken more math classes, on average, than a student from College B.", 18, top=10, fragment=0)
        ), 656, 140, 560, 400),
        card("THE NUMBERS", (
            line(s.m(r"t=\dfrac{4-3.5}{" + f(E102["se"], 4) + r"}=" + f(E102["t"], 4)) + ", " + s.m(r"df\approx" + f(E102["df"], 2)), 20, top=8)
            + line(f(E102["p"], 4) + " is greater than 0.01.", 19, MUTED, top=10)
        ), 64, 360, 560, 180),
        calc_line("1-tdist(17.3978).cdf(0.8899)", "0.1928", 560, graph="8"),
    ], "Example 10.2 asks the questions in order: two means or two proportions, are the standard deviations known, which distribution, what is the random variable, what are the hypotheses, which tail, the p-value, the decision, and the conclusion. These are the nine questions in the book, and they are a good way to organize any two-sample test. "
       "College A has mean 4 math classes, standard deviation 1.5, 11 graduates. College B has mean 3.5, standard deviation 1, 9 graduates. The group thinks A takes more, so the alternative is mu A greater than mu B, a right tail. "
       "t is 0.5 over 0.5618, which is 0.8899, with about 17.4 degrees of freedom. The p-value is 0.1928. At 1 percent, 0.1928 is greater than alpha, so do not reject. In WAMAP language, fail to reject. "
       "The conclusion: not sufficient evidence that a student from college A has taken more math classes, on average. "
       "The book says do not reject. We say fail to reject, which is the same decision. "
       "The likely mistake is concluding that the colleges are the same. A large p-value does not prove that."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 10.2 · 5 minutes", "Do workers stay longer at Company A?",
                        "Company A samples 15 workers: mean 5 years, s = 1.2. Company B samples 20 workers: mean 4.5 years, s = 0.8. Both populations are normal. Test at the 5% level that A retains workers longer."),
        card("THE SETUP", (
            line(H0 + ": " + s.m(r"\mu_A=\mu_B") + " &nbsp; " + HA + ": " + s.m(r"\mu_A>\mu_B"), 24, top=10)
            + line("Two independent groups, σ unknown: Welch t-test. \"Longer\" is a right tail.", 19, MUTED, top=12)
            + answer("σ is not given, so the answer to the book's part a is no.", 19, top=12, fragment=0)
        ), 64, 240, 520, 300),
        card("THE WORK", (
            answer(s.m(r"SE=\sqrt{\dfrac{1.2^2}{15}+\dfrac{0.8^2}{20}}=" + f(T102["se"], 4)), 22, top=0, fragment=1)
            + answer(s.m(r"t=\dfrac{5-4.5}{" + f(T102["se"], 4) + r"}=" + f(T102["t"], 3)) + ", " + s.m(r"df\approx" + f(T102["df"], 2)), 22, top=10, fragment=2)
            + answer("p-value " + s.m(r"=" + f(T102["p"], 4)) + " &gt; 0.05: fail to reject " + H0 + ".", 22, top=10, fragment=3)
            + answer("Not sufficient evidence that Company A retains workers longer than Company B.", 19, top=10, fragment=3)
        ), 620, 240, 596, 300),
        calc_line("1-tdist(23.0054).cdf(1.3975)", "0.0878", 580, graph="8"),
    ], "Your turn. Five minutes. Try It 10.2. Company A: 15 workers, mean 5 years, standard deviation 1.2. Company B: 20 workers, mean 4.5, standard deviation 0.8. The question: does Company A retain workers longer? Alpha 0.05. "
       "Click through. The standard error is the square root of 1.2 squared over 15 plus 0.8 squared over 20, 0.3578. t is 0.5 over 0.3578, 1.398. The degrees of freedom are about 23.0. The p-value is 0.0878. That is greater than 0.05, so fail to reject. "
       "Conclusion: there is not sufficient evidence that Company A retains workers longer than Company B. "
       "Note the difference of half a year is not trivial, but with these sample sizes and spreads, it is not enough evidence. "
       "The likely mistake is the left tail. The alternative says longer for A, so the area is on the right."))

    # Example 10.3 with raw data
    out.append(b.section([
        b.backdrop(),
        head("Example 10.3 · online versus face-to-face", "Raw data in two lists", 38),
        card("THE DATA · 30 FINAL EXAM SCORES EACH", (
            line("<b>Online:</b> " + data_list(ONLINE), 15, top=6)
            + line("<b>Face-to-face:</b> " + data_list(FACE), 15, top=8)
            + line("The professor thinks the online mean is <b>lower</b>. Test at 5%.", 18, MUTED, top=10)
        ), 64, 130, 1152, 230),
        card("SET UP AND COMPUTE", (
            line(H0 + ": " + s.m(r"\mu_1=\mu_2") + " &nbsp; " + HA + ": " + s.m(r"\mu_1<\mu_2"), 22, top=6)
            + answer("Online: " + s.m(r"\bar{x}_1=" + f(E103["m1"], 2) + r",\ s_1=" + f(E103["s1"], 4)) + ".", 19, top=10, fragment=0)
            + answer("Face-to-face: " + s.m(r"\bar{x}_2=" + f(E103["m2"], 2) + r",\ s_2=" + f(E103["s2"], 4)) + ".", 19, top=6, fragment=0)
            + answer(s.m(r"t=" + f(E103["t"], 3) + r",\ df\approx" + f(E103["df"], 2)), 22, top=10, fragment=1)
        ), 64, 380, 640, 250),
        card("p-VALUE AND CONCLUSION", (
            answer("p-value " + s.m(r"=" + f(E103["p"], 4)) + " ≤ 0.05: reject " + H0 + ".", 22, top=0, fragment=2)
            + answer("At the 5% level there is sufficient evidence that the mean final exam score for the online class is lower than for the face-to-face class.", 18, top=10, fragment=3)
        ), 736, 380, 480, 250),
        calc_line("tdist(51.6087).cdf(-3.2286)", "0.0011. TI: 4:2-SampTTest, Data, L1 and L2, " + "&lt;", 650, graph="8"),
    ], "Example 10.3. When the data are in two lists, the calculator finds the mean and standard deviation for you. Online class: 30 scores. Face-to-face class: 30 scores. The professor thinks the online mean is lower. "
       "The alternative is mu one less than mu two with the online class as group 1. "
       "Click: online mean 72.85, standard deviation 16.92. Face-to-face mean 84.98, standard deviation 11.71. t is minus 3.229, with about 51.6 degrees of freedom. The p-value is 0.0011, which matches the book. "
       "Reject. At 5 percent, there is sufficient evidence that the mean online score is lower. "
       "On a TI-84: put the data in L1 and L2, STAT, TESTS, 4, choose Data, enter L1 and L2, choose less than, Pooled No. In WAMAP on the test, the data are in the problem, with a comma-separated format you can copy into a calculator. "
       "Note that n one plus n two is 60, bigger than 30, so the book allows the normal approximation, but use t anyway. "
       "The likely mistake is the order. If you put the face-to-face list first, you must use the greater-than alternative."))

    # Q6
    q = Q6
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · question 6, continued", "Hypotheses and the sample statistics", 38),
        card("THE HYPOTHESES", (
            line("Group 1 is the poor, group 2 is the rich.", 19, MUTED, top=10)
            + line(H0 + ": " + s.m(r"\mu_1=\mu_2"), 26, top=10)
            + line(HA + ": " + s.m(r"\mu_1\ne\mu_2"), 26, top=6)
            + line("Two-tailed, since the question asks if the times are the <b>same</b>.", 19, TEAL, top=12, weight=650)
            + line("Test statistic: <b>t</b>, because σ is unknown.", 19, MUTED, top=10)
        ), 64, 140, 560, 380),
        card("FROM THE LISTS", (
            answer("Poor: " + s.m(r"n_1=11,\ \bar{x}_1=" + f(q["m1"], 4) + r",\ s_1=" + f(q["s1"], 4)), 20, top=0, fragment=0)
            + answer("Rich: " + s.m(r"n_2=12,\ \bar{x}_2=" + f(q["m2"], 4) + r",\ s_2=" + f(q["s2"], 4)), 20, top=10, fragment=1)
            + line("In Desmos: mean( ) and stdev( ) of each list.", 18, MUTED, top=14)
            + line("The poor average about 14 minutes less. Is that more than chance?", 19, top=12)
        ), 656, 140, 560, 380),
        calc_line("stdev([22,38,25,30,35,15,36,21,24,36,20])", "7.8786. Use mean( ) for 27.4545.", 560, graph="8"),
    ], "Back to question 6. The hypotheses: mu one equals mu two, mu one not equal to mu two, with the poor as group 1. Click to show them. In the key the drop-downs are mu one, equals, mu two; then mu one, not equal, mu two. The test statistic option is t. "
       "From the lists: poor has 11 values, mean 27.4545, standard deviation 7.8786. Rich has 12 values, mean 41.0833, standard deviation 11.1719. "
       "The poor average about 13.6 minutes less. The test asks whether a gap that large could be due to chance. "
       "The likely mistake is entering the data in WAMAP's calculator without checking which list is which. Poor first."))

    out.append(b.section([
        b.backdrop(),
        head("Question 6, continued", "The test statistic", 40),
        card("COMPUTE", (
            answer(s.m(r"\bar{x}_1-\bar{x}_2=" + f(q["m1"], D6 + 1) + "-" + f(q["m2"], D6 + 1) + "=" + f(q["diff"], D6)), 22, top=0, fragment=0)
            + answer(s.m(r"SE=\sqrt{\dfrac{" + f(q["s1"], D6) + r"^2}{11}+\dfrac{" + f(q["s2"], D6) + r"^2}{12}}=" + f(q["se"], D6)), 22, top=10, fragment=1)
            + answer(s.m(r"t=\dfrac{" + f(q["diff"], D6) + "}{" + f(q["se"], D6) + r"}=" + f(q["tk"], 3)), 28, top=12, fragment=2)
            + answer(s.m(r"df\approx" + f(q["df"], 2)), 22, top=10, fragment=3)
            + line("t is negative: the poor sample mean is lower.", 19, MUTED, top=14)
        ), 64, 140, 620, 400),
        t_bell(716, 140, 500, 330, "t, df ≈ 19.77", q["df"], "t", abs(q["t"]), [(0, "0"), (q["t"], "−3.403"), (-q["t"], "3.403")], label="p/2", label_size=15, label_gap=60),
        note_line("The key shows " + s.m(r"t=" + f(q["tk"], 3)) + " for the test statistic. Round only the last step.", 560, size=21, color="#1c242c"),
    ], "Compute the test statistic. The difference of means, 27.4545 minus 41.0833, is minus 13.6288. The standard error is the square root of 7.8786 squared over 11 plus 11.1719 squared over 12, which is 4.0055. "
       "t is minus 13.6288 over 4.0055 equals minus 3.403. The key says minus 3.403. The degrees of freedom are 19.77. "
       "Keep the extra decimals through the calculation, and round only the final t to three decimals. If you round the standard error to 4.01 you get minus 3.399, which is wrong by the digits. "
       "The picture shows the two tails of the t curve with 19.77 degrees of freedom. "
       "The likely mistake is rounding the standard error or the means early."))

    out.append(b.section([
        b.backdrop(),
        head("Question 6, continued", "p-value, then the decision", 40),
        t_bell(64, 130, 560, 330, "t, df ≈ 19.77 · TWO-TAILED", q["df"], "t", abs(q["t"]), [(0, "0"), (q["t"], "−3.403"), (-q["t"], "3.403")], label=f(q["pk"] / 2, 4), label_size=15, label_gap=60),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t>3.403)=" + f(q["pk"] / 2, 4)), 22, top=10)
            + line(s.m(r"\text{p-value}=2(" + f(q["pk"] / 2, 4) + ")=" + f(q["pk"], 4)), 22, top=6)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.10") + ".", 22, top=10)
            + answer("Reject " + H0 + ".", 24, top=14, fragment=0)
            + line("The key doubles the tail after rounding it to 0.0014. The exact p-value is " + f(q["p"], 5) + ", which is " + f(q["p4"], 4) + " to four places. Same decision.", 16, MUTED, top=16)
        ), 656, 130, 560, 330),
        calc_line("2*round(1-tdist(19.77195).cdf(3.4025),4)", "0.0028, the key. Without round( ) it is 0.0029.", 490, graph="8"),
        note_line("Not the probability that " + H0 + " is true: it is the chance of two sample means this far apart, in either direction, if the population means are equal.", 560, size=20, color="#1c242c"),
    ], "The p-value is two-tailed. The area to the right of 3.403 is 0.0014, so double it. The key prints 0.0028. "
       "The honest note: the exact p-value is 0.00286, which rounds to 0.0029 to four places. The key doubles the tail after rounding it to 0.0014, which gives 0.0028. This is the same path as the voter question in Unit 7. If a student types 0.0029 and WAMAP marks it wrong, 0.0028 is what the key holds. Type what the key holds. The decision is the same either way. "
       "Compare with alpha 0.10. The p-value is less than or equal to alpha, so reject. Click to show. "
       "The likely mistake is to compare the one-tail area 0.0014 with alpha in a two-tailed test. It is the same decision here, but the habit is wrong when the numbers are close."))

    out.append(b.section([
        b.backdrop(),
        head("Question 6, the conclusion", "Choose the sentence that fits the decision", 36),
        *choices([
            ("A", "The results are statistically insignificant at α = 0.10, so there is insufficient evidence to conclude that the population mean time in the shower for the poor is not the same as the population mean time in the shower for the rich."),
            ("B", "The results are statistically significant at α = 0.10, so there is sufficient evidence to conclude that the mean time in the shower for the eleven poor people that were surveyed is not the same as the mean time in the shower for the twelve rich people that were surveyed."),
            ("C", "The results are statistically significant at α = 0.10, so there is sufficient evidence to conclude that the population mean time in the shower for the poor is not the same as the population mean time in the shower for the rich."),
            ("D", "The results are statistically insignificant at α = 0.10, so there is statistically significant evidence to conclude that the population mean time in the shower for the poor is equal to the population mean time in the shower for the rich."),
        ], 130, correct="C", step=118),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:19px;font-weight:650;line-height:1.35;">'
            'C: we rejected, so significant, and the claim is about the <b>population</b> means. A and D follow fail to reject. '
            'B is about the 11 and 12 people in the samples.</p>',
            72, 618, 1136,
        ),
    ], "Question 6, the conclusion. Read the four. A and D say insignificant. That is the language for fail to reject. We rejected, so those are out. D also says there is significant evidence the means are equal, which is never right. "
       "B says significant, but the conclusion is about the eleven poor people and the twelve rich people who were surveyed. A test is about populations, not about the people in the sample. "
       "C says significant at alpha 0.10, sufficient evidence that the population mean time for the poor is not the same as the population mean time for the rich. Click to show. The key says C. "
       "Three checks for any conclusion: does the word significant match the decision, does it say sufficient or insufficient evidence in the same direction, and is it about the population. "
       "The likely mistake is choosing B because it uses the real numbers of the samples."))

    # Your turn: one-tailed
    one = welch_data(SHOWER_POOR, SHOWER_RICH, "l")
    out.append(b.section([
        b.activity_head("Your turn · same data, a different question · 3 minutes", "Do the poor spend less time in the shower?",
                        "Same two lists, same t = −3.403 and df ≈ 19.77. Now " + HA + ": " + s.m(r"\mu_1<\mu_2") + ". Use α = 0.05."),
        card("THE TAIL", (
            line("\"Less\" puts all the area on the <b>left</b>.", 20, top=10)
            + line("No doubling.", 20, top=10)
            + answer("p-value " + s.m(r"=P(t<-3.403)=" + f(one["p"], 4)), 24, top=12, fragment=0)
        ), 64, 220, 520, 300),
        card("THE DECISION", (
            answer(f(one["p"], 4) + " ≤ 0.05: reject " + H0 + ".", 24, top=0, fragment=1)
            + answer("At the 5% level there is sufficient evidence that the mean shower time for the poor is less than for the rich.", 20, top=12, fragment=2)
            + line("The two-tailed p-value " + f(q["p"], 4) + " is twice this. A one-tailed test is easier to reject only when the direction was chosen before the data.", 17, MUTED, top=14)
        ), 620, 220, 596, 300),
        calc_line("tdist(19.77195).cdf(-3.4025)", "0.0014", 560, graph="8"),
    ], "Your turn. Three minutes. The same data, but now the question is whether the poor spend less time, so the alternative is mu one less than mu two. All the area is on the left. The p-value is the single tail, 0.0014. No doubling. "
       "0.0014 is less than 0.05. Reject. Sufficient evidence that the poor spend less time. "
       "Point out that the two-tailed p-value was 0.0029, exactly twice this. The question wording sets the tail. A one-tailed test is not a way to make the p-value smaller after you see the data. Decide the direction first, from the question. "
       "The likely mistake is still doubling. Only a not-equal alternative doubles."))

    # pooled
    out.append(b.section([
        b.backdrop(),
        head("Why we do not pool", "Same data, a different test", 38),
        card("WELCH · USE THIS", (
            line("Question 6 data, unpooled.", 18, MUTED, top=8)
            + line(s.m(r"t=" + f(Q6["tk"], 3)) + ", " + s.m(r"df\approx" + f(Q6["df"], 2)), 24, top=10, weight=650)
            + line("p-value " + f(Q6["p"], 5), 22, TEAL, top=10, weight=650)
        ), 64, 140, 360, 270),
        card("POOLED · NOT THIS ONE", (
            line("Assumes " + s.m(r"\sigma_1=\sigma_2") + ".", 18, MUTED, top=8)
            + line(s.m(r"t=" + f(Q6_POOLED["t"], 3)) + ", " + s.m(r"df=21"), 24, top=10, weight=650)
            + line("p-value " + f(Q6_POOLED["p"], 5), 22, top=10, weight=650)
        ), 460, 140, 360, 270),
        card("WHAT TO DO", (
            line("The key for question 6 is the Welch value, <b>" + f(Q6["tk"], 3) + "</b>.", 19, TEAL, top=8, weight=650)
            + line("TI-84: set Pooled to No.", 19, top=10)
            + line("Same decision here, but the digits differ.", 19, MUTED, top=8)
        ), 856, 140, 360, 270),
        note_line("The book: \"Notice that the sample variances are not pooled. If the question comes up, do not pool the variances.\" When " + s.m(r"n_1+n_2>30") + " the normal curve is close to t, but use t whenever possible.", 440, size=21, color="#1c242c"),
        note_line("The standard deviations here are 7.88 and 11.17. They are not equal, which is typical. Welch works whether or not they are.", 520, size=19),
    ], "Why unpooled. If you wrongly pool, question 6 gives t equals minus 3.351 with 21 degrees of freedom and a p-value of 0.0030. The key says minus 3.403, which is the unpooled value with 19.77 degrees of freedom. The decision is the same, but the typed answers do not match. "
       "Pooled assumes the two population standard deviations are equal. Welch does not. The book tells us not to pool. On the TI-84 choose Pooled No. In Desmos the class graph is unpooled. "
       "The likely mistake is using a tool that assumes equal variances by default. On the TI-84 choose Pooled: No."))

    # errors
    out.append(b.section([
        b.backdrop(),
        head("The shower study, the errors", "α, Type I, and Type II in context", 38),
        card("WHAT α = 0.10 MEANS", (
            line("If the population mean shower time for the poor <b>equals</b> that for the rich and the two groups are surveyed again, there is a <b>10% chance</b> of falsely concluding that the population means <b>differ</b>.", 19, top=10)
            + line("That is the Type I error rate. It is chosen before the data.", 18, MUTED, top=12)
        ), 64, 140, 370, 400),
        card("TYPE I ERROR", (
            line("Reject " + H0 + " when " + H0 + " is true.", 19, MUTED, top=10)
            + line("Conclude that the poor and the rich have different mean shower times when in fact they are the same.", 20, top=12)
            + line("Probability " + s.m(r"\alpha=0.10") + ". We rejected, so this is the error we could have made.", 19, TEAL, top=14, weight=650)
        ), 454, 140, 370, 400),
        card("TYPE II ERROR", (
            line("Fail to reject " + H0 + " when " + H0 + " is false.", 19, MUTED, top=10)
            + line("Find no evidence of a difference in mean shower time when the poor and rich really do differ.", 20, top=12)
            + line("Probability " + s.m(r"\beta") + ". It is the other possible mistake.", 19, TEAL, top=14, weight=650)
        ), 844, 140, 372, 400),
        note_line("A \"10% chance that the population means are the same\" is wrong. The population means are fixed numbers, not something with a 10% chance.", 565, size=20, color="#1c242c"),
    ], "The errors in the shower study. Alpha is 0.10. If the poor and the rich really have the same mean shower time, and we repeat the survey, there is a 10 percent chance that we falsely conclude the means differ. That is the Type I error rate. "
       "Type I: reject a true null, conclude the means differ when they are equal. We rejected, so Type I is the error we could have made. Type II: fail to reject a false null, find no evidence of a difference when there is one. "
       "The p-value of 0.0028 is the chance of a gap this big or bigger if the means are equal. Alpha is the cutoff chosen before. Beta is the Type II probability. "
       "The likely mistake is saying there is a 10 percent chance the population means are the same. They are fixed numbers."))

    out.append(b.quick("Two independent means, the whole test", [
        ("The same 25 people take a test before and after a class. The test is",
         [("A", "Two independent means"), ("B", "Matched pairs"), ("C", "One proportion")], "B",
         "The same people, measured twice."),
        ("We do <b>not</b> pool the variances because",
         [("A", s.m(r"\sigma_1") + " and " + s.m(r"\sigma_2") + " are unknown and may differ"), ("B", "The samples are small"), ("C", "The means are equal")], "A",
         "Welch makes no assumption of equal σ."),
        ("The two-tailed t statistic is −3.403, df ≈ 19.77. The p-value is",
         [("A", "One tail, 0.0014"), ("B", "Two tails, 0.0028 or 0.0029"), ("C", "0.9986")], "B",
         "Not equal means both tails."),
    ], "Answers: 1B, 2A, 3B. The same people measured twice are matched pairs. We do not pool because the two standard deviations are unknown and may differ. A two-tailed p-value doubles the tail, 0.0028 or 0.0029 depending on the rounding path. "
       "Homework for 10.1 is in the Unit 8 WAMAP assignment."))

    out.append(u.closing(
        "Before you leave",
        "Two independent means, one Welch test",
        [
            H0 + ": " + s.m(r"\mu_1=\mu_2") + ". The alternative picks the tail, and the group order matters.",
            s.m(r"t=\frac{\bar{x}_1-\bar{x}_2}{\text{SE}}") + ", with df from the formula. Do not pool, do not round df.",
            "Decide with p-value ≤ α. Say the conclusion about the two populations.",
        ],
        ("10.4 Matched pairs", "The same people twice: take the differences and run a one-mean t-test."),
        "Homework for 9.5, 10.1, and 10.4 is in the Unit 8 WAMAP assignment.",
        "The Desmos lines on the slides give each p-value in one command. The class graph is the same test in one place: pick two means, enter the summary statistics, pick the tail, and the curve shades the p-value. The graph uses the non-whole-number degrees of freedom. "
        "Question 6 prints 0.0028 for the p-value. The exact value is 0.0029 to four places. Decision is the same.",
        graph="8",
    ))
    return out


# ---------------------------------------------------------------- 10.4

def pairs_table(label_a, a, label_b, b_, names, top, left=64, width=1152, d=None):
    """Two rows of values for matched subjects, with names across the top."""
    def cells(values, bold=False):
        w = "font-weight:650;" if bold else ""
        return "".join(f'<td style="padding:4px 10px;text-align:center;{w}">{v}</td>' for v in values)
    fmt = (lambda v: f"{v:g}")
    rows = (
        '<tr><td style="padding:4px 10px;color:#5d6670;"></td>' + cells(names, True) + "</tr>"
        f'<tr><td style="padding:4px 10px;color:#5d6670;font-weight:650;">{label_a}</td>' + cells([fmt(v) for v in a]) + "</tr>"
        f'<tr><td style="padding:4px 10px;color:#5d6670;font-weight:650;">{label_b}</td>' + cells([fmt(v) for v in b_]) + "</tr>"
    )
    return b.text_block(
        '<div style="background:#ffffff;border:1.5px solid #e4e1da;border-radius:16px;padding:8px 14px;box-sizing:border-box;">'
        f'<table style="border-collapse:collapse;font-size:20px;color:#1c242c;width:100%;">{rows}</table></div>',
        left, top, width,
    )


def slides_104():
    out = []

    out.append(s.opening(
        "Matched pairs",
        "Subtract within each pair. The differences are the data.<br>Then it is a one-mean t-test with df = n − 1.",
        "SECTION 10.4",
        t_bell(740, 140, 480, 400, "t, df = 7 · LEFT TAIL", 7, "l", E1011["t"],
               [(0, "μd = 0"), (E1011["t"], "t = −3.036")], label="p-value", label_size=16, label_gap=60),
        "Say: last time we compared two separate groups. Today the two measurements come from the same people, or from linked pairs: before and after, left hand and right hand, twin one and twin two. "
        "The trick is to subtract inside each pair. The differences become one list of numbers, and we test their mean against zero with a one-mean t-test. Everything from section 9.5 comes back. "
        "The picture is a left-tailed t curve with 7 degrees of freedom. "
        "The likely mistake is treating before and after as two independent groups. That throws away the pairing, and we will see what it costs.",
        unit_line=UNIT,
    ))

    out.append(b.section([
        b.backdrop(),
        head("Matched or independent?", "Three more from the book's review", 38),
        card("REVIEW 52", (
            line("Interview both members of 50 married couples about political opinions.", 20, top=8)
            + answer("<b>Matched.</b> Each husband is linked to his wife.", 20, top=10, fragment=0)
        ), 64, 140, 360, 270),
        card("REVIEW 53", (
            line("Randomly assign 80 volunteers to the new insomnia drug or the standard treatment.", 20, top=8)
            + answer("<b>Independent.</b> Two separate groups, no linking.", 20, top=10, fragment=1)
        ), 460, 140, 360, 270),
        card("REVIEW 54", (
            line("Give a pretest at the start of the year and a posttest at the end, and compare.", 20, top=8)
            + answer("<b>Matched.</b> The same students, twice.", 20, top=10, fragment=2)
        ), 856, 140, 360, 270),
        card("THE TEST", (
            line("Matched pairs: two measurements on the <b>same</b> subject, or a natural pair. One value in a list has exactly one partner in the other.", 20, top=8)
            + line("Independent: two separate groups. Different people. This was section 10.1.", 20, top=8)
        ), 64, 430, 1152, 150),
        note_line("Chapter test question 2 was the same decision. Question 7 and question 8 on this test are matched pairs.", 600, size=20, color="#1c242c"),
    ], "A quick reset before the new test. Three scenarios from the book's chapter 10 review. Interviewing both members of 50 married couples: each husband is paired with a wife, so matched. Randomly assigning 80 volunteers to a drug or a standard treatment: separate groups, independent. Pretest and posttest in the same students: matched. "
       "The test for matched pairs: each value in one list has exactly one partner in the other. "
       "Question 2 on the chapter test used four scenarios of this kind, and you did those at the start of 10.1. The matched pairs questions are 7 and 8. "
       "The likely mistake is thinking pairs need to be the same person. Twins, couples, left hand and right hand are pairs too."))

    out.append(b.section([
        b.backdrop(),
        head("The method", "Differences are the data", 40),
        card("THE STEPS", (
            line("<b>1</b> &nbsp; Subtract within each pair: " + s.m(r"d=\text{second}-\text{first}") + " (or the reverse).", 21, top=0)
            + line("<b>2</b> &nbsp; " + H0 + ": " + s.m(r"\mu_d=0") + ". " + HA + " picks the tail from the sign of the differences.", 21, top=10)
            + line("<b>3</b> &nbsp; " + s.m(r"t=\dfrac{\bar{d}-0}{s_d/\sqrt{n}}") + ", " + s.m(r"df=n-1") + ", n = number of pairs.", 21, top=12)
            + line("<b>4</b> &nbsp; p-value, compare with α, decide, conclude about the population mean difference.", 21, top=12)
        ), 64, 140, 700, 340),
        card("CHECK FIRST", (
            line("Simple random sample of pairs.", 20, top=8)
            + line("The differences are roughly normal, or there are many pairs.", 20, top=8)
            + line("It is a <b>one-mean</b> t-test on the d column.", 20, TEAL, top=10, weight=650)
        ), 796, 140, 420, 340),
        note_line("The direction of the subtraction decides the sign. Always write what " + s.m(r"d") + " means: after − before, post − pre, or before − after.", 520, size=22, color="#1c242c", weight=650),
        note_line("Question 7 says " + s.m(r"\mu_d=\mu_2-\mu_1") + " with 1 = pre-test, 2 = post-test. Question 8 is worked as before − after. A negative " + s.m(r"\bar{d}") + " means the first value is smaller.", 580, size=19),
    ], "The method for matched pairs. Step one: subtract inside each pair. The differences are the data. Step two: the null is that the population mean difference, mu d, is zero. Step three: it is a one-mean t-test on the d column, with n minus 1 degrees of freedom where n is the number of pairs, not the number of measurements. Step four, same as always. "
       "The sign matters. Question 7 defines mu d as post minus pre. A negative mean difference means the post-test is lower. Question 8 is worked as before minus after, where a negative mean means before is lower than after. The alternative has to match. "
       "Write down what d means before you do anything else. "
       "The likely mistake is subtracting one way and picking the tail for the other way."))

    out.append(b.section([
        b.backdrop(),
        head("The hypotheses", "μd, the mean of the differences", 40),
        t_bell(64, 130, 360, 250, "LEFT-TAILED", 7, "l", -1.5, [(0, "0"), (-1.5, "d̄")], label_size=15),
        t_bell(460, 130, 360, 250, "RIGHT-TAILED", 7, "r", 1.5, [(0, "0"), (1.5, "d̄")], label_size=15),
        t_bell(856, 130, 360, 250, "TWO-TAILED", 7, "t", 1.5, [(0, "0"), (1.5, "d̄")], label="p/2", label_size=15),
        card("", (
            line(HA + ": " + s.m(r"\mu_d < 0"), 24, top=0, weight=650)
            + line("d tends to be negative", 19, MUTED, top=8)
        ), 64, 400, 360, 120),
        card("", (
            line(HA + ": " + s.m(r"\mu_d > 0"), 24, top=0, weight=650)
            + line("d tends to be positive", 19, MUTED, top=8)
        ), 460, 400, 360, 120),
        card("", (
            line(HA + ": " + s.m(r"\mu_d \ne 0"), 24, top=0, weight=650)
            + line("a change in either direction", 19, MUTED, top=8)
        ), 856, 400, 360, 120),
        note_line("Always " + H0 + ": " + s.m(r"\mu_d = 0") + ". The book writes it as ≥ or ≤ for a one-tailed test. WAMAP uses =.", 545, size=21, color="#1c242c"),
        note_line("Example 10.11 is " + s.m(r"\mu_d<0") + " with d = after − before. Example 10.12 is " + s.m(r"\mu_d>0") + ". Example 10.13 is " + s.m(r"\mu_d \ne 0") + ".", 600, size=19),
    ], "The hypotheses are about one number, mu d, the population mean of the differences. The null is mu d equals zero, no change. The alternative picks the tail. "
       "If the differences tend to be negative, a left tail. If they tend to be positive, a right tail. A change in either direction, not equal, two tails. "
       "Example 10.11, the hypnotism study, uses after minus before, so improvement in pain, which means lower scores, makes d negative: left tail. Example 10.12, the softball players, wants to know if the lift is greater after the class: d is after minus before, right tail. Example 10.13, the shot put, asks whether the hands differ: two tails. "
       "The book writes the null with at most or at least for the one-tailed tests, and WAMAP wants an equal sign. "
       "The likely mistake is the wrong direction of subtraction. If d is before minus after, flip the tail."))

    # Example 10.11
    e = E1011
    names = list("ABCDEFGH")
    out.append(b.section([
        b.backdrop(),
        head("Example 10.11 · hypnotism and pain", "Subtract, then summarize the differences", 38),
        pairs_table("Before", [6.6, 6.5, 9.0, 10.3, 11.3, 8.1, 6.3, 11.6], "After", [6.8, 2.4, 7.4, 8.5, 8.1, 6.1, 3.4, 2.0], names, 130),
        card("THE PROBLEM", (
            line("Does hypnotism reduce pain? A lower score means less pain. The differences are normal. Test at 5%.", 18, MUTED, top=8)
            + answer("Differences (after − before): " + data_list(e["diffs"]) + ".", 19, top=10, fragment=0)
            + answer("Same people, twice: <b>matched pairs</b>.", 19, top=8, fragment=0)
        ), 64, 270, 560, 330),
        card("THE DIFFERENCES", (
            answer(s.m(r"n=8,\quad \bar{d}=" + f(e["m"], 3) + r",\quad s_d=" + f(e["s"], 4)), 22, top=0, fragment=1)
            + answer(hypd("<", 22, top=10), 22, top=0, fragment=2)
            + answer("Better means lower pain, so " + s.m(r"d") + " should be negative: left tail.", 18, top=8, fragment=2)
            + answer(s.m(r"t=\dfrac{" + f(e["m"], 3) + r"}{2.9114/\sqrt{8}}=" + f(e["t"], 3)) + ", " + s.m(r"df=7"), 22, top=10, fragment=3)
        ), 656, 270, 560, 330),
        calc_line("stdev([0.2,-4.1,-1.6,-1.8,-3.2,-2,-2.9,-9.6])", "2.9114. The book rounds " + s.m(r"\bar{d}") + " to −3.13 and s to 2.91.", 628, graph="8"),
    ], "Example 10.11 from the book. A study on whether hypnotism reduces pain. Eight subjects, a before score and an after score. A lower score means less pain. "
       "The data are the differences, after minus before: 0.2, minus 4.1, minus 1.6, minus 1.8, minus 3.2, minus 2, minus 2.9, minus 9.6. Click. The mean difference is minus 3.125, the sample standard deviation is 2.9114. The book rounds these to minus 3.13 and 2.91. "
       "Click: the hypotheses. Hypnotism helps if scores go down, so d is negative. Alternative mu d less than zero, left tail. "
       "Click: t is minus 3.125 over 2.9114 over the square root of 8, which is minus 3.036, with 7 degrees of freedom. The book says minus 3.036. "
       "The likely mistake is taking differences and then treating them as two lists. The d column is one list."))

    out.append(b.section([
        b.backdrop(),
        head("Example 10.11, continued", "p-value, decision, conclusion", 38),
        t_bell(64, 130, 560, 330, "t, df = 7 · LEFT TAIL", 7, "l", e["t"], [(0, "0"), (e["t"], "t = −3.036")], label=f(e["p"], 4), label_size=16, label_gap=70),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t_7<-3.036)=" + f(e["p"], 4)), 22, top=10)
            + line("If " + s.m(r"\mu_d=0") + ", there is a " + f(e["p"], 4) + " chance of a mean difference of −3.125 or lower.", 18, MUTED, top=8)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.05") + ".", 22, top=10)
            + answer("Reject " + H0 + ". " + s.m(r"\mu_d<0") + ": there is improvement.", 22, top=12, fragment=0)
            + answer("At the 5% level there is sufficient evidence that sensory measurements are, on average, lower after hypnotism.", 18, top=10, fragment=1)
        ), 656, 130, 560, 330),
        calc_line("tdist(7).cdf(-3.036)", "0.0095, the book value", 490, graph="8"),
        note_line("TI-84: put the differences in a list, STAT, TESTS, 2:T-Test, Data, " + s.m(r"\mu_0=0") + ", &lt;. Or put after in L1, before in L2, and set L3 = L1 − L2.", 560, size=19),
    ], "The p-value is the area to the left of minus 3.036 under the t curve with 7 degrees of freedom. 0.0095, the same as the book. "
       "Compare with alpha 0.05. The p-value is less than alpha. Reject. There is improvement. "
       "Conclusion in words: at the 5 percent level, there is sufficient evidence that the sensory measurements, on average, are lower after hypnotism. Hypnotism appears to be effective in reducing pain. "
       "On the TI-84, you can do the subtraction in the list editor. Put after in L1 and before in L2, then set L3 equal to L1 minus L2, and run the T-Test on L3 with Data. "
       "The likely mistake is the wrong tail. If d is after minus before, improvement is negative."))

    t11 = T1011
    out.append(b.section([
        b.activity_head("Your turn · Try It 10.11 · 5 minutes", "Does the new diet lower cholesterol?",
                        "Nine subjects, before and after. Test at the 5% level that cholesterol is lower after the diet. The differences are normal."),
        pairs_table("Before", [209, 210, 205, 198, 216, 217, 238, 240, 222], "After", [199, 207, 189, 209, 217, 202, 211, 223, 201], list("ABCDEFGHI"), 150),
        card("THE SETUP", (
            line("Differences = after − before:", 19, MUTED, top=8)
            + line(data_list(t11["diffs"]), 21, top=6, weight=650)
            + line(H0 + ": " + s.m(r"\mu_d=0") + " &nbsp; " + HA + ": " + s.m(r"\mu_d<0"), 22, top=12)
            + line("Matched pairs, so a one-mean t-test, " + s.m(r"df=8") + ".", 19, MUTED, top=10)
        ), 64, 290, 560, 300),
        card("THE WORK", (
            answer(s.m(r"\bar{d}=" + f(t11["m"], 4) + r",\quad s_d=" + f(t11["s"], 4)), 22, top=0, fragment=0)
            + answer(s.m(r"t=\dfrac{" + f(t11["m"], 4) + "}{" + f(t11["se"], 4) + r"}=" + f(t11["t"], 3)), 24, top=10, fragment=1)
            + answer("p-value " + s.m(r"=" + f(t11["p"], 4)) + " ≤ 0.05: reject " + H0 + ".", 22, top=10, fragment=2)
            + answer("Sufficient evidence that cholesterol is lower after the diet, on average.", 19, top=10, fragment=3)
        ), 656, 290, 560, 300),
        calc_line("tdist(8).cdf(-2.7259)", "0.0130", 628, graph="8"),
    ], "Your turn. Five minutes. Try It 10.11. Nine subjects with cholesterol before and after the diet. Test whether it is lower after, at 5 percent. "
       "First take the differences, after minus before: minus 10, minus 3, minus 16, 11, 1, minus 15, minus 27, minus 17, minus 21. Mean minus 10.7778, standard deviation 11.8615, standard error 3.9538. t is minus 2.726 with 8 degrees of freedom. The p-value is 0.0130. Less than 0.05, reject. "
       "Conclusion: there is sufficient evidence that cholesterol is lower after the diet. "
       "Notice that two subjects, D and E, went up. The test is about the mean difference, not about each person. "
       "The likely mistake is using n equals 18 for the degrees of freedom. There are 9 pairs, so 8 degrees of freedom."))

    e12, e13 = E1012, E1013
    out.append(b.section([
        b.backdrop(),
        head("Examples 10.12 and 10.13", "A right tail, then two tails", 38),
        card("EXAMPLE 10.12 · SOFTBALL LIFTS", (
            line("4 players lifted before and after a strength class: differences (after − before) 90, 11, −8, −8.", 18, MUTED, top=8)
            + line(HA + ": " + s.m(r"\mu_d>0") + ", " + s.m(r"df=3") + ", " + s.m(r"\bar{d}=" + f(e12["m"], 2) + r",\ s_d=" + f(e12["s"], 2)), 20, top=8)
            + line(s.m(r"t=" + f(e12["t"], 3)) + ", p-value " + s.m(r"=" + f(e12["p"], 4)), 22, top=8, weight=650)
            + answer("The book prints 0.2150. At 5%, fail to reject. Not sufficient evidence that the class makes players stronger.", 18, top=10, fragment=0)
            + line("The 90 is an outlier that pulls the mean up. With 4 pairs, be careful.", 17, MUTED, top=8)
        ), 64, 130, 560, 420),
        card("EXAMPLE 10.13 · SHOT PUT", (
            line("7 students pushed with the dominant and the weaker hand. Differences (dominant − weaker): 2, 12, 7, −1, 2, 0, 4.", 18, MUTED, top=8)
            + line(H0 + ": " + s.m(r"\mu_d=0") + " &nbsp; " + HA + ": " + s.m(r"\mu_d\ne0") + ", " + s.m(r"df=6"), 20, top=8)
            + line(s.m(r"\bar{d}=" + f(e13["m"], 2) + r",\ s_d=" + f(e13["s"], 1)) + ", " + s.m(r"t=" + f(e13["t"], 2)), 20, top=8)
            + line("p-value " + s.m(r"=2P(t_6>2.18)=" + f(e13["p"], 4)), 22, top=8, weight=650)
            + answer("0.0716 &gt; 0.05: fail to reject. Not sufficient evidence of a difference between the hands.", 18, top=10, fragment=1)
            + line("The book also shows 0.0719, from the rounded t = 2.18.", 17, MUTED, top=8)
        ), 656, 130, 560, 420),
        calc_line("2*(1-tdist(6).cdf(2.1844))", "0.0716", 575, graph="8"),
    ], "Two more from the book. Example 10.12, the softball coach. Four players lifted before and after a strength class. The differences, after minus before: 90, 11, minus 8, minus 8. The coach wants to know if the class makes them stronger, so mu d greater than zero. "
       "The mean is 21.25, the standard deviation 46.70, t is 0.910, 3 degrees of freedom. The p-value is 0.2149. The book prints 0.2150, a rounding difference in the last digit. At 5 percent, fail to reject. The 90 is an outlier, and with four players the evidence is thin. "
       "Example 10.13, the shot put. Seven students, dominant hand minus weaker hand. 2, 12, 7, minus 1, 2, 0, 4. They thought the hands were equal, so two-tailed. Mean 3.71, standard deviation 4.50, t is 2.18, 6 degrees of freedom. The p-value is 0.0716, using the data directly. Fail to reject. "
       "The book also gives 0.0719, from t rounded to 2.18, which shows why we keep digits. "
       "The likely mistake is forgetting to double in the two-tailed example."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 10.12 and Try It 10.13 · 5 minutes", "Two more matched-pairs tests",
                        "Both at the 5% level. Take the differences first, then run a one-mean t-test."),
        card("TRY IT 10.12 · SAT PREP CLASS", (
            line("Before: 1840, 1960, 1920, 2150. After: 1920, 2160, 2200, 2100. Are the scores higher after the class?", 18, MUTED, top=8)
            + line(HA + ": " + s.m(r"\mu_d>0") + " (after − before), " + s.m(r"df=3"), 20, top=8)
            + answer(s.m(r"\bar{d}=" + f(T1012["m"], 1) + r",\ s_d=" + f(T1012["s"], 2)) + ", " + s.m(r"t=" + f(T1012["t"], 3)), 20, top=10, fragment=0)
            + answer("p-value " + s.m(r"=" + f(T1012["p"], 4)) + " &gt; 0.05: fail to reject. Not sufficient evidence that scores are higher after the class.", 19, top=8, fragment=1)
        ), 64, 210, 560, 330),
        card("TRY IT 10.13 · THROWING HANDS", (
            line("Dominant: 120, 111, 135, 140, 125. Off-hand: 105, 109, 98, 111, 99. Same distance with either hand?", 18, MUTED, top=8)
            + line(HA + ": " + s.m(r"\mu_d\ne0") + " (dominant − off), " + s.m(r"df=4"), 20, top=8)
            + answer(s.m(r"\bar{d}=" + f(T1013["m"], 1) + r",\ s_d=" + f(T1013["s"], 2)) + ", " + s.m(r"t=" + f(T1013["t"], 3)), 20, top=10, fragment=2)
            + answer("p-value " + s.m(r"=" + f(T1013["p"], 4)) + " ≤ 0.05: reject. Sufficient evidence that the mean distances differ.", 19, top=8, fragment=3)
        ), 656, 210, 560, 330),
        calc_line("2*(1-tdist(4).cdf(3.5868))", "0.0230", 580, graph="8"),
    ], "Your turn. Five minutes. Two quick ones. Try It 10.12, SAT prep. Differences after minus before: 80, 200, 280, minus 50. Mean 127.5, standard deviation 144.08, t is 1.770 with 3 degrees of freedom, p-value 0.0874, greater than 0.05, fail to reject. The class might help, but four students are not enough evidence. "
       "Try It 10.13, ball players. Differences, dominant minus off-hand: 15, 2, 37, 29, 26. Mean 21.8, standard deviation 13.59, t is 3.587 with 4 degrees of freedom. Two-tailed p-value 0.0230. Less than 0.05, reject. Sufficient evidence that the mean distances differ. "
       "Note one is a right tail and one is two-tailed. Read the question. "
       "The likely mistake is forgetting to double in 10.13."))

    # Q7
    q = Q7
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · question 7", "Pre-test and post-test, summary statistics", 38),
        card("THE PROBLEM", (
            line("Test " + H0 + ": " + s.m(r"\mu_d=0") + " against " + HA + ": " + s.m(r"\mu_d<0") + " at α = 0.002. Here " + s.m(r"\mu_d=\mu_2-\mu_1") + ", with 1 = pre-test and 2 = post-test.", 19, top=10)
            + line("The differences are normal, σ unknown. n = 18 subjects. Average difference (post − pre) " + s.m(r"\bar{d}=-13.7") + ", " + s.m(r"s_d=18.1") + ".", 19, MUTED, top=10)
            + answer("Matched pairs summarized by their differences: <b>t-test</b>, " + s.m(r"df=17") + ".", 20, top=14, fragment=0)
            + answer("Left-tailed: the post-test is expected to be lower.", 19, top=10, fragment=0)
        ), 64, 140, 560, 500),
        card("COMPUTE", (
            answer(s.m(r"\dfrac{18.1}{\sqrt{18}}=" + f(q["se"], D7)), 22, top=0, fragment=1)
            + answer(s.m(r"t=\dfrac{-13.7-0}{" + f(q["se"], D7) + r"}=" + f(q["tk"], 3)), 26, top=10, fragment=2)
            + line("The WAMAP test statistic is t. The data are already differences, so the work is a one-mean test with " + s.m(r"\mu_0=0") + ".", 18, MUTED, top=16)
        ), 656, 140, 560, 500),
    ], "Chapter test question 7. Matched pairs, but the problem gives the summary of the differences already: 18 subjects, average difference post minus pre minus 13.7, standard deviation of the differences 18.1. Alpha is 0.002. "
       "First click: which test? The standard deviation of the population of differences is unknown, so a t-test. The key says t-test. The degrees of freedom are 17. "
       "Second click: the standard error. 18.1 over the square root of 18, 4.2662. "
       "Third click: t is minus 13.7 over 4.2662, minus 3.211. The key says minus 3.211. "
       "Note that mu d is post minus pre and the mean difference is negative: the post-test scores are lower. "
       "The likely mistake is entering 36 or 18 as the degrees of freedom. The number of pairs is 18, so 17."))

    out.append(b.section([
        b.backdrop(),
        head("Question 7, continued", "p-value, and a close call with α", 40),
        t_bell(64, 130, 560, 330, "t, df = 17 · LEFT TAIL", 17, "l", q["t"], [(0, "0"), (q["t"], "t = −3.211")], label=f(q["pk"], 4), label_size=16, label_gap=70),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t_{17}<-3.211)=" + f(q["pk"], 4)), 22, top=10)
            + line("Compare with " + s.m(r"\alpha=0.002") + ":", 20, top=10)
            + line(s.m(r"0.0026>0.002"), 26, top=6, weight=650)
            + line("The p-value is <b>&gt;</b> α.", 22, top=8)
            + answer("Fail to reject " + H0 + ". (Not \"accept\".)", 24, top=12, fragment=0)
            + line("Exact p-value " + f(q["p"], 5) + ". At α = 0.01 the decision would be reject. The decision depends on α.", 16, MUTED, top=14)
        ), 656, 130, 560, 330),
        calc_line("tdist(17).cdf(-3.211)", "0.0026, the key", 490, graph="8"),
        note_line("Statistically small is not the same as below α. Here α was set very low (0.002), perhaps to avoid a false alarm.", 560, size=20, color="#1c242c"),
    ], "The p-value is the area to the left of minus 3.211 under the t curve with 17 degrees of freedom. The key says 0.0026. "
       "Alpha is 0.002. The p-value, 0.0026, is greater than alpha, so fail to reject. Click to show. The key says: the p-value is greater than alpha, and the decision is fail to reject the null. "
       "This is a close call, and it shows how the decision depends on alpha. At the usual 0.05 or even 0.01 the p-value would be less than alpha, and we would reject. With alpha 0.002, which a very cautious researcher might choose, it is not enough. "
       "The decision is the same for every rounding path: the exact p-value is 0.00256, the key shows 0.0026, and rounding t to 3.21 gives 0.0026. All are above 0.002. "
       "The likely mistake is picking reject because 0.0026 looks small. Compare it with alpha, which is 0.002."))

    out.append(b.section([
        b.backdrop(),
        head("Question 7, the conclusion", "Choose the sentence that fits the decision", 36),
        *choices([
            ("A", "There is sufficient evidence to warrant rejection of the claim that the mean difference of post-test from pre-test is less than 0."),
            ("B", "There is not sufficient evidence to warrant rejection of the claim that the mean difference of post-test from pre-test is less than 0."),
            ("C", "The sample data support the claim that the mean difference of post-test from pre-test is less than 0."),
            ("D", "There is not sufficient sample evidence to support the claim that the mean difference of post-test from pre-test is less than 0."),
        ], 140, correct="D", step=100),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:20px;font-weight:650;line-height:1.35;">'
            'The claim is the alternative, μd &lt; 0. We failed to reject the null, so there is <b>not sufficient sample evidence to support</b> the claim. '
            'C is the sentence for reject. A and B are about rejecting the claim.</p>',
            72, 560, 1136,
        ),
    ], "Question 7, the conclusion. The claim is the alternative: the mean difference of post-test from pre-test is less than 0. We failed to reject the null. "
       "So the data do not support the claim. D says that: there is not sufficient sample evidence to support the claim. Click to show. The key says D. "
       "C is the opposite, the support sentence from questions 4 and 5. A and B talk about rejecting the claim, which is not what a test does when the claim is the alternative. "
       "Match the pair: reject H0 goes with support the claim. Fail to reject goes with not sufficient sample evidence to support the claim. "
       "The likely mistake is C, because the sample mean difference is negative. A negative sample mean is not enough on its own. The p-value decides."))

    # Q8
    q8 = Q8
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · question 8", "Memory before and after a meal", 38),
        card("THE PROBLEM", (
            line("Is memory ability before a meal worse than after a meal? Ten people took a memory test before and after their meal. A higher score is better memory. α = 0.10. Assume a normal distribution.", 18, MUTED, top=8)
        ), 64, 120, 1152, 120),
        pairs_table("Before", MEMORY_BEFORE, "After", MEMORY_AFTER, [str(i) for i in range(1, 11)], 255),
        b.text_block(line("For this study, we should use...", 22, "#1c242c", top=0, weight=650), 64, 385, 1152),
        *choices([
            ("A", "t-test for the difference between two independent population means"),
            ("B", "z-test for a population proportion"),
            ("C", "z-test for the difference between two population proportions"),
            ("D", "t-test for the difference between two dependent population means"),
            ("E", "t-test for a population mean"),
        ], 425, correct="D", step=52),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:18px;font-weight:650;line-height:1.35;">'
            'Same 10 people, tested twice: dependent means, matched pairs.</p>',
            72, 690, 1136,
        ),
    ], "Chapter test question 8. Is memory ability before a meal worse than after a meal? Ten people were tested before and after their meal. The scores are listed in two rows, with a person in each column. "
       "Which test? Same ten people, measured twice: dependent means, or matched pairs. Click to show D. The key says D, t-test for the difference between two dependent population means. "
       "A is the independent test from 10.1, which would be right for two separate groups of ten. E is for one mean, B and C are for proportions. "
       "The likely mistake is choosing A because the data look like two lists. The same ten people appear in both lists, so the lists are linked."))

    d8 = Q8["diffs"]
    out.append(b.section([
        b.backdrop(),
        head("Question 8, continued", "Hypotheses and the test statistic", 38),
        card("THE HYPOTHESES", (
            line("Differences, before − after:", 18, MUTED, top=6)
            + line(data_list(d8), 21, top=6, weight=650)
            + line(H0 + ": " + s.m(r"\mu_d=0"), 26, top=12)
            + line(HA + ": " + s.m(r"\mu_d<0"), 26, top=6)
            + line("\"Worse before\" means before is lower, so <b>d is negative</b>: left-tailed.", 19, TEAL, top=10, weight=650)
            + line("In WAMAP: " + s.m(r"\mu_d") + ", then =, then 0. Then " + s.m(r"\mu_d") + ", then &lt;, then 0.", 17, MUTED, top=10)
        ), 64, 140, 560, 440),
        card("COMPUTE", (
            answer(s.m(r"\bar{d}=" + f(q8["m"], 1) + r",\quad s_d=" + f(q8["s"], 4)), 22, top=0, fragment=0)
            + answer(s.m(r"\dfrac{" + f(q8["s"], D8) + r"}{\sqrt{10}}=" + f(q8["se"], D8)), 22, top=8, fragment=1)
            + answer(s.m(r"t=\dfrac{-2.2}{" + f(q8["se"], D8) + r"}=" + f(q8["tk"], 3)), 26, top=10, fragment=2)
            + answer(s.m(r"df=9"), 22, top=8, fragment=2)
            + line("The WAMAP test statistic is t.", 18, MUTED, top=14)
        ), 656, 140, 560, 440),
        calc_line("stdev([4,2,2,-10,-9,0,-2,5,-6,-8])", "5.6332. Or mean( ) of the differences: −2.2.", 600, graph="8"),
    ], "Take the differences, before minus after. 81 minus 77 is 4, 45 minus 43 is 2, 80 minus 78 is 2, 57 minus 67 is minus 10, 61 minus 70 minus 9, 82 minus 82 zero, 92 minus 94 minus 2, 70 minus 65 is 5, 67 minus 73 minus 6, 76 minus 84 minus 8. The sum is minus 22. "
       "The question: before a meal worse than after. Worse means lower, so before minus after tends to be negative. Alternative: mu d less than zero. Null: mu d equals zero. In the key: mu d, equals, zero; mu d, less than, zero. Click. "
       "From the differences: mean minus 2.2, standard deviation 5.6332. Standard error 1.7814. t is minus 2.2 over 1.7814, minus 1.235. The key says minus 1.235. Nine degrees of freedom, since there are 10 pairs. "
       "The likely mistake is subtracting after minus before, which flips the sign of t to positive 1.235 and then picking the wrong tail."))

    out.append(b.section([
        b.backdrop(),
        head("Question 8, continued", "p-value, then the decision", 40),
        t_bell(64, 130, 560, 330, "t, df = 9 · LEFT TAIL", 9, "l", q8["t"], [(0, "0"), (q8["t"], "t = −1.235")], label=f(q8["pk"], 4), label_size=16, label_gap=70),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(t_9<-1.235)=" + f(q8["pk"], 4)), 22, top=10)
            + line("The p-value is <b>&gt;</b> " + s.m(r"\alpha=0.10") + ".", 22, top=10)
            + answer("Fail to reject " + H0 + ". (Not \"accept\".)", 24, top=14, fragment=0)
            + line("0.1241 is above 0.10 by a little. The same decision holds for every rounding path.", 16, MUTED, top=16)
        ), 656, 130, 560, 330),
        calc_line("tdist(9).cdf(-1.235)", "0.1241, the key", 490, graph="8"),
        note_line("A p-value above α is not proof that memory is the same before and after. It is not enough evidence that memory is worse before a meal.", 560, size=20, color="#1c242c"),
    ], "The p-value is the area to the left of minus 1.235 under the t curve with 9 degrees of freedom. 0.1241. In Desmos: tdist of 9 dot cdf of minus 1.235. "
       "Compare with 0.10. 0.1241 is greater than 0.10, so fail to reject. The key says greater than alpha and fail to reject. "
       "This does not prove that memory is the same before and after a meal. It only says we do not have enough evidence that it is worse before. "
       "The likely mistake is picking accept. Never accept the null."))

    out.append(b.section([
        b.backdrop(),
        head("Question 8, the conclusion", "Choose the sentence that fits the decision", 34),
        *choices([
            ("A", "The results are statistically insignificant at α = 0.10, so there is insufficient evidence to conclude that the population mean memory score before a meal is lower than the population mean memory score after a meal."),
            ("B", "The results are statistically insignificant at α = 0.10, so there is statistically significant evidence to conclude that the population mean memory score before a meal is equal to the population mean memory score after a meal."),
            ("C", "The results are statistically significant at α = 0.10, so there is sufficient evidence to conclude that the ten memory scores from the tests taken before a meal are lower on average than the ten memory scores from the tests taken after a meal."),
            ("D", "The results are statistically significant at α = 0.10, so there is sufficient evidence to conclude that the population mean memory score before a meal is lower than the population mean memory score after a meal."),
        ], 125, correct="A", step=118),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:19px;font-weight:650;line-height:1.35;">'
            'A: fail to reject, so insignificant, insufficient evidence, about the <b>population</b> means. B says evidence for equal: never. C and D say significant.</p>',
            72, 612, 1136,
        ),
    ], "Question 8, the conclusion. We failed to reject. So the results are statistically insignificant at alpha 0.10, and there is insufficient evidence that the population mean memory score before a meal is lower than after. That is A. Click to show. The key says A. "
       "B says insignificant, but then claims significant evidence that the means are equal. A test never shows that. C and D say significant, which goes with reject. C is also about the ten scores instead of the population. "
       "Three checks: significant or insignificant matches the decision, sufficient or insufficient matches, and it is about the population mean. "
       "The likely mistake is B, because it feels like the null was confirmed."))

    p_opts = [
        ("A", "If the population mean memory score before a meal is the same as the population mean memory score after a meal and if another 10 people are given a memory test before and after a meal, there would be a 12.41% chance that the mean memory score for the 10 people before a meal would be at least 2.2 points lower than the mean memory score for the 10 people after a meal."),
        ("B", "If the <u>sample</u> mean memory score for the 10 people before a meal is the same as the <u>sample</u> mean after a meal and if another 10 people are given a test, there would be a 12.41% chance of concluding that the mean before a meal is at least 2.2 points lower than the mean after a meal."),
        ("C", "There is a 12.41% chance that the mean memory score for the 10 people before a meal is at least 2.2 points lower than the mean memory score for the 10 people after a meal."),
        ("D", "There is a 12.41% chance of a Type I error."),
    ]
    out.append(b.section([
        b.backdrop(),
        head("Question 8, interpret the p-value", "What does 0.1241 mean in the study?", 34),
        *choices(p_opts, 120, correct="A", step=126),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:19px;font-weight:650;line-height:1.35;">'
            'A starts with \"if the population means are the same\" (the null), uses new samples, and says \"at least 2.2 points lower\" (as extreme or more). '
            'B assumes the sample means are equal. C drops the \"if H0\". D confuses the p-value with the Type I error rate.</p>',
            72, 632, 1136,
        ),
    ], "Interpret the p-value in the context of the study. The p-value is a conditional probability: assume the null is true, the population means are the same. Then it is the chance, with another random sample of ten people, of seeing a mean difference at least as extreme as the one we saw, here at least 2.2 points lower. "
       "A says exactly that. Click to show. The key says A. "
       "B says the sample means are the same. The null is about the population means. C drops the if the population means are the same. Without that, the 12.41 percent is a claim about this sample, which makes no sense. D mixes up the p-value and the Type I error. The Type I error probability is alpha, not the p-value. "
       "The likely mistake is C. It sounds like the p-value is the chance that the observed result happened, and it is not."))

    a_opts = [
        ("A", "There is a 10% chance that the population mean memory score is the same before and after a meal."),
        ("B", "There is a 10% chance that your memory is so bad that you have already forgotten what this chapter is about."),
        ("C", "If the population mean memory score before a meal is the same as after a meal and if another 10 people are given a memory test before and after a meal, there would be a 10% chance that we would end up falsely concluding that the <u>sample</u> mean memory scores before and after a meal for these 10 people differ from each other."),
        ("D", "If the population mean memory score before a meal is the same as after a meal and if another 10 people are given a memory test before and after a meal, there would be a 10% chance that we would end up falsely concluding that the population mean memory score before a meal is lower than the population mean memory score after a meal."),
    ]
    out.append(b.section([
        b.backdrop(),
        head("Question 8, interpret α", "What does α = 0.10 mean in the study?", 34),
        *choices(a_opts, 118, correct="D", step=122),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:19px;font-weight:650;line-height:1.35;">'
            'D is the Type I error in context: reject a true H0, concluding the <b>population</b> mean before is lower when the means are the same. '
            'A treats the population mean as random. C is about the sample means, which we can see.</p>',
            72, 648, 1136,
        ),
    ], "Interpret the level of significance. Alpha is the Type I error rate. If the population means are really the same and we repeat the study with 10 new people, there is a 10 percent chance that we would falsely conclude the population mean before a meal is lower than after. "
       "That is D. Click to show. The key says D. "
       "A says there is a 10 percent chance that the population mean is the same. The population mean is a fixed number, not a random event. B is a joke option. C is about the sample means. We know the sample means, and they do differ, so a false conclusion about them makes no sense. "
       "The likely mistake is A."))

    out.append(b.section([
        b.backdrop(),
        head("Question 8, the errors", "Type I and Type II in context", 38),
        card("TYPE I ERROR", (
            line("Reject " + H0 + " when " + H0 + " is true.", 19, MUTED, top=10)
            + line("Conclude that mean memory is <b>lower before a meal</b> when it is really the same before and after.", 20, top=12)
            + line("Probability " + s.m(r"\alpha=0.10") + ".", 19, TEAL, top=14, weight=650)
        ), 64, 140, 560, 330),
        card("TYPE II ERROR", (
            line("Fail to reject " + H0 + " when " + H0 + " is false.", 19, MUTED, top=10)
            + line("Find no evidence that memory is lower before a meal when it really <b>is</b> lower before a meal.", 20, top=12)
            + line("Probability " + s.m(r"\beta") + ". Our decision was fail to reject, so this is the error we could have made.", 19, TEAL, top=14, weight=650)
        ), 656, 140, 560, 330),
        note_line("The p-value 0.1241 comes from the data. α = 0.10 is chosen before. β depends on the true difference and the sample size. They are three different numbers.", 495, size=20, color="#1c242c"),
        note_line("With 10 people and a standard deviation of differences near 5.6, a small real drop of 2 points can easily go undetected: a Type II error.", 560, size=19),
    ], "The errors for the memory study. Type I: we conclude that memory is lower before a meal when it really is the same. The probability is alpha, 0.10. Type II: we find no evidence that memory is lower before a meal, when it really is lower. "
       "Which error could we have made? Our decision was fail to reject, so the Type II error is the one we could have committed. "
       "Three numbers: the p-value from the data, alpha chosen in advance, and beta, the Type II probability, which depends on the true difference and on the sample size. Ten people and a spread of 5.6 in the differences give a test with little power for a drop of 2 points. "
       "The likely mistake is mixing up the p-value and alpha."))

    out.append(b.section([
        b.backdrop(),
        head("Why pair?", "Question 8 data, analyzed two ways", 40),
        card("MATCHED PAIRS · DIFFERENCES", (
            line("Right test: the same people, twice.", 18, MUTED, top=8)
            + line(s.m(r"t=" + f(Q8["tk"], 3)) + ", " + s.m(r"df=9"), 24, top=10, weight=650)
            + line("p-value " + f(Q8["pk"], 4), 24, TEAL, top=10, weight=650)
            + line("SE = " + f(Q8["se"], 4), 19, MUTED, top=10)
        ), 64, 140, 560, 280),
        card("INDEPENDENT · WRONG TEST", (
            line("Treats 20 scores as 2 separate groups.", 18, MUTED, top=8)
            + line(s.m(r"t=" + f(Q8_INDEP["t"], 3)) + ", " + s.m(r"df\approx" + f(Q8_INDEP["df"], 2)), 24, top=10, weight=650)
            + line("p-value " + f(Q8_INDEP["p"], 4), 24, top=10, weight=650)
            + line("SE = " + f(Q8_INDEP["se"], 4), 19, MUTED, top=10)
        ), 656, 140, 560, 280),
        note_line("People differ a lot in baseline memory (the scores run from 43 to 94). Pairing removes that person-to-person spread. The independent test leaves it in the standard error.", 450, size=21, color="#1c242c"),
        note_line("Neither test rejects here. Pairing helps most when the differences are steady and the people vary a lot.", 530, size=20),
    ], "Why pairing matters. Treat the memory data as two independent groups and the standard error is 6.19. Treat it as matched pairs and it is 1.78. The scores run from 43 to 94 across people, and that spread is mostly person-to-person. The pairing removes it, because each person is compared with themselves. "
       "Here neither test rejects, but the paired test comes much closer, a p-value of 0.124 against 0.363. With a steadier effect, the paired test finds what the independent test misses. "
       "The conclusion: use the test that matches how the data were collected. "
       "The likely mistake is picking the independent test because the data are in two columns."))

    out.append(b.section([
        b.backdrop(),
        head("Unit 8 in one slide", "Three tests for means", 40),
        card("ONE MEAN · 9.5", (
            line("One group, compared with a number " + s.m(r"\mu_0") + ".", 18, MUTED, top=8)
            + line(s.m(r"t=\dfrac{\bar{x}-\mu_0}{s/\sqrt{n}}"), 22, top=8)
            + line(s.m(r"df=n-1"), 20, top=6)
            + line("TI: 2:T-Test", 18, TEAL, top=8, weight=650)
            + line("Test Q3, Q4, Q5", 17, MUTED, top=8)
        ), 64, 140, 360, 360),
        card("TWO INDEPENDENT MEANS · 10.1", (
            line("Two separate groups.", 18, MUTED, top=8)
            + line(s.m(r"t=\dfrac{\bar{x}_1-\bar{x}_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}"), 20, top=8)
            + line(s.m(r"df") + " from the Welch formula", 20, top=6)
            + line("TI: 4:2-SampTTest, Pooled No", 18, TEAL, top=8, weight=650)
            + line("Test Q6", 17, MUTED, top=8)
        ), 460, 140, 360, 360),
        card("MATCHED PAIRS · 10.4", (
            line("The same people, or linked pairs.", 18, MUTED, top=8)
            + line(s.m(r"t=\dfrac{\bar{d}}{s_d/\sqrt{n}}"), 22, top=8)
            + line(s.m(r"df=n-1") + ", n = pairs", 20, top=6)
            + line("TI: 2:T-Test on the differences", 18, TEAL, top=8, weight=650)
            + line("Test Q7, Q8", 17, MUTED, top=8)
        ), 856, 140, 360, 360),
        note_line("Same ending for all three: p-value ≤ α, reject " + H0 + ". p-value &gt; α, fail to reject " + H0 + ". Say the conclusion about the population mean (or means).", 530, size=21, color="#1c242c"),
        note_line("Start with: how many groups, and are the values linked? Then " + HA + " picks the tail.", 600, size=20),
    ], "A one-slide summary. One mean against a number: t with n minus 1 degrees of freedom. Two independent means: Welch t, with the formula degrees of freedom, and Pooled set to No. Matched pairs: take differences, and it is the one-mean test again, with n pairs minus 1 degrees of freedom. "
       "The ending is the same each time: compare the p-value with alpha, and say the conclusion about the population. "
       "To choose: count the groups, and ask if the values are linked. "
       "The likely mistake is to jump to a formula before answering those two questions."))

    out.append(b.quick("Matched pairs, the whole test", [
        ("Twelve people are weighed before and after a diet. The df is",
         [("A", "22"), ("B", "12"), ("C", "11")], "C",
         "Twelve pairs, df = n − 1."),
        ("d = after − before. The diet lowers weight. The alternative is",
         [("A", s.m(r"\mu_d>0")), ("B", s.m(r"\mu_d<0")), ("C", s.m(r"\mu_d\ne0"))], "B",
         "Lower weight after makes d negative."),
        ("The p-value is 0.1241. α = 0.10. The conclusion is",
         [("A", "Sufficient evidence of a difference"), ("B", "Insufficient evidence of a difference"), ("C", "The means are equal")], "B",
         "Fail to reject. A test never shows equal."),
    ], "Answers: 1C, 2B, 3B. Twelve pairs mean 11 degrees of freedom. If d is after minus before and the diet lowers weight, d is negative, so mu d less than zero. A p-value of 0.1241 against alpha 0.10 means fail to reject, so there is insufficient evidence. "
       "Homework for 10.4 is in the Unit 8 WAMAP assignment."))

    out.append(u.closing(
        "Before you leave",
        "Matched pairs, one list of differences",
        [
            "Subtract inside each pair, and say which way. " + H0 + ": " + s.m(r"\mu_d=0") + ".",
            s.m(r"t=\frac{\bar{d}}{s_d/\sqrt{n}}") + ", " + s.m(r"df=n-1") + ", with n the number of pairs.",
            "Decide with p-value ≤ α. Say the conclusion about the population mean difference.",
        ],
        ("Unit 8 test", "One mean, two independent means, and matched pairs. Questions 2 to 8."),
        "Homework for 9.5, 10.1, and 10.4 is in the Unit 8 WAMAP assignment.",
        "The Desmos lines on the slides give each p-value in one command. The class graph is the same test in one place: pick one mean, two means, or matched pairs, and the curve shades the p-value. It is preloaded with the test and book numbers. "
        "Question 7 is a close call with alpha 0.002: the p-value 0.0026 is just above it, so fail to reject. Question 6 prints 0.0028 for the p-value; the exact value is 0.0029 to four places. Decision is the same.",
        graph="8",
    ))
    return out


DECKS = [
    ("9.5-one-mean", "math117-9-5-one-mean", "MATH 117 · 9.5 One population mean",
     "A full test for one mean, with z or t, the tails, and the conclusion.", slides_95),
    ("10.1-two-means", "math117-10-1-two-means", "MATH 117 · 10.1 Two independent population means",
     "The Welch t-test for the difference between two independent means.", slides_101),
    ("10.4-matched-pairs", "math117-10-4-matched-pairs", "MATH 117 · 10.4 Matched or paired samples",
     "Differences within pairs, a one-mean t-test, and the interpretation of p and alpha.", slides_104),
]


def main():
    for folder, slug, title, description, builder in DECKS:
        b.write_deck(folder, slug, title, description, builder)


if __name__ == "__main__":
    main()
