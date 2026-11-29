"""Unit 7, Hypothesis testing for proportions.

OpenStax Introductory Statistics 2e, section 9.5 (one proportion) and section 10.3
(two proportions). Book examples and Try Its are marked on the slides. The test-style
slides use the Unit 7 chapter test, Form 1, and every answer is checked against its key.
Means (9.5 examples with a mean, 10.1, 10.4) belong to Unit 8.
"""

import math
from statistics import NormalDist

import build_2_2_to_2_7 as b
import build_6 as s
import build_9 as u
from build_9 import H0, HA, LABEL, answer, calc_line, head, line
from build_9 import card as _card

UNIT = "Unit 7 · Hypothesis testing for proportions"
b.GRAPHS["7"] = "https://www.desmos.com/calculator/rtnongoaz7"
Z = NormalDist()
MUTED = "#5d6670"
TEAL = "#2a6f7a"


def card(label, inner, left, top, width, height, fragment=None):
    """build_9.card, with a little room under the label before the first line."""
    if label:
        inner = '<div style="height:6px;"></div>' + inner
    return _card(label, inner, left, top, width, height, fragment)


# ---------------------------------------------------------------- numbers

def one_prop(x, n, p0, tail):
    phat = x / n
    se = math.sqrt(p0 * (1 - p0) / n)
    z = (phat - p0) / se
    p = {"l": Z.cdf(z), "r": 1 - Z.cdf(z), "t": 2 * (1 - Z.cdf(abs(z)))}[tail]
    return {"phat": phat, "se": se, "z": z, "p": p, "np0": n * p0, "nq0": n * (1 - p0)}


def two_prop(x1, n1, x2, n2, tail):
    p1, p2 = x1 / n1, x2 / n2
    pc = (x1 + x2) / (n1 + n2)
    se = math.sqrt(pc * (1 - pc) * (1 / n1 + 1 / n2))
    z = (p1 - p2) / se
    p = {"l": Z.cdf(z), "r": 1 - Z.cdf(z), "t": 2 * (1 - Z.cdf(abs(z)))}[tail]
    return {"p1": p1, "p2": p2, "pc": pc, "se": se, "z": z, "p": p, "diff": p1 - p2}


def f(v, d=4):
    """A number with the true minus sign."""
    return f"{v:.{d}f}".replace("-", "−")


def check(label, got, want, tol):
    if abs(got - want) > tol:
        raise SystemExit(f"{label}: computed {got}, key says {want}")


# The Unit 7 chapter test, Form 1 key.
#
# Rounding path that reproduces every Form 1 key value (see unit-7-key-rounding.md):
#   1. keep p-hat, pc and the standard error unrounded, round only the final z to 3 decimals;
#   2. the p-value comes from the unrounded z and is shown to 4 decimals;
#   3. for a two-tailed test the key doubles the tail area after rounding it to 4 decimals.
# Rule 3 matters only for question 4, where the exact p-value is 0.1053 and the key says 0.1054.
# The book's own examples use the exact value, so they do not use rule 3.
def tail_p(z, tail):
    return {"l": Z.cdf(z), "r": 1 - Z.cdf(z), "t": 2 * (1 - Z.cdf(abs(z)))}[tail]


def key_p(z, tail):
    if tail == "t":
        return round(2 * round(1 - Z.cdf(abs(z)), 4), 4)
    return round(tail_p(z, tail), 4)


def with_key(res, tail):
    res["tail"] = tail
    res["zk"] = round(res["z"], 3)
    res["pk"] = key_p(res["z"], tail)
    res["p4"] = round(res["p"], 4)
    return res


def shown_digits(res, p0=None):
    """The fewest decimals of p-hat (or the difference) and SE whose quotient gives the key's z."""
    for d in (4, 5, 6):
        num = round(res["diff"], d) if p0 is None else round(res["phat"], d) - p0
        if round(num / round(res["se"], d), 3) == res["zk"]:
            return d
    raise SystemExit(f"no display precision reproduces z = {res['zk']}")


def same_decision(label, res, alpha, reject):
    """The decision must not depend on the rounding path."""
    z = res["z"]
    paths = [
        res["p"], res["pk"],
        tail_p(round(z, 3), res["tail"]),
        tail_p(round(z, 2), res["tail"]),
        round(tail_p(round(z, 2), res["tail"]), 4),
    ]
    for p in paths:
        if (p <= alpha) != reject:
            raise SystemExit(f"{label}: decision changes with the rounding path at p = {p}")


Q3 = with_key(one_prop(44, 103, 0.45, "r"), "r")
Q4 = with_key(one_prop(64, 379, 0.14, "t"), "t")
Q5 = with_key(one_prop(145, 215, 0.71, "l"), "l")
Q6 = with_key(one_prop(32, 315, 0.14, "l"), "l")
Q7 = with_key(two_prop(229, 689, 178, 426, "l"), "l")
check("Q3 z", Q3["zk"], -0.465, 0)
check("Q4 z", Q4["zk"], 1.620, 0)
check("Q4 p", Q4["pk"], 0.1054, 0)
check("Q5 z", Q5["zk"], -1.150, 0)
check("Q5 p", Q5["pk"], 0.1251, 0)
check("Q6 z", Q6["zk"], -1.965, 0)
check("Q6 p", Q6["pk"], 0.0247, 0)
check("Q7 z", Q7["zk"], -2.881, 0)
check("Q7 p", Q7["pk"], 0.0020, 0)
same_decision("Q4", Q4, 0.01, False)
same_decision("Q5", Q5, 0.10, False)
same_decision("Q6", Q6, 0.01, False)
same_decision("Q7", Q7, 0.05, True)
D3, D4, D5, D6 = shown_digits(Q3, 0.45), shown_digits(Q4, 0.14), shown_digits(Q5, 0.71), shown_digits(Q6, 0.14)
D7 = shown_digits(Q7)

# Book examples.
E917 = one_prop(53, 100, 0.50, "t")
E918 = one_prop(43, 150, 0.30, "t")
E919 = one_prop(17, 42, 0.25, "r")
check("9.17 p", round(E917["p"], 4), 0.5485, 0)
check("9.18 p", round(E918["p"], 4), 0.7216, 0)
check("9.19 z", round(E919["z"], 4), 2.3163, 0)
check("9.19 p", round(E919["p"], 4), 0.0103, 0)
T917 = one_prop(39, 50, 0.85, "t")
T918 = one_prop(174, 200, 0.92, "l")
T919 = one_prop(20, 50, 0.30, "r")
E108 = two_prop(20, 200, 12, 200, "t")
E109 = two_prop(156, 2169, 183, 2231, "l")
E1010 = two_prop(0.10 * 1343, 1343, 0.05 * 232, 232, "r")
T108 = two_prop(15, 100, 6, 100, "t")
T109 = two_prop(16, 230, 18, 218, "r")
T1010 = two_prop(7622, 113231, 7439, 104873, "t")
H99 = two_prop(65, 100, 60, 100, "r")
H112 = two_prop(20, 107, 47, 92, "l")
check("10.8 p", round(E108["p"], 4), 0.1404, 0)
check("10.9 z", round(E109["z"], 3), -1.256, 0)
check("10.9 p", round(E109["p"], 4), 0.1045, 0)
check("10.10 p", E1010["p"], 0.0077, 0.0002)
E1010T = two_prop(135, 1343, 12, 232, "r")
check("10.10 TI p", E1010T["p"], 0.0092, 0.0001)


# ---------------------------------------------------------------- helpers

def hyp(p0, ha, book=None, size=26, top=12, sub=""):
    """H0 with =, Ha with the symbol. book is the textbook H0 symbol, shown in gray."""
    out = line(H0 + ": " + s.m(rf"p = {p0}"), size, top=top)
    out += line(HA + ": " + s.m(rf"p {ha} {p0}"), size, top=6)
    if book:
        out += line(
            "The book writes " + H0 + " as " + s.m(rf"p {book} {p0}") + ". WAMAP uses =.",
            17, MUTED, top=8,
        )
    return out


def hyp2(ha, book=None, size=26, top=12):
    out = line(H0 + ": " + s.m(r"p_1 = p_2"), size, top=top)
    out += line(HA + ": " + s.m(rf"p_1 {ha} p_2"), size, top=6)
    if book:
        out += line(
            "The book writes " + H0 + " as " + s.m(r"p_1 - p_2 = 0") + ". Same statement.",
            17, MUTED, top=8,
        )
    return out


def small(text, top=8, color=MUTED, size=18):
    return line(text, size, color, top=top)


def note_line(text, top, left=64, width=1150, size=20, color=MUTED, weight=None):
    return b.text_block(line(text, size, color, top=0, weight=weight), left, top, width)


def tail_bell(left, top, width, height, heading, mean, sd, tail, cut, marks, label="p-value", **kw):
    """A bell shaded for the tail. cut is the sample value for a left or right tail,
    or the positive distance from the center for a two-tailed test."""
    if tail == "l":
        shade = (None, cut)
    elif tail == "r":
        shade = (cut, None)
    else:
        shade = [(None, mean - cut), (mean + cut, None)]
    return s.bell_at(
        left, top, width, height, heading, mean=mean, sd=sd, shade=shade,
        shade_label=label, marks=marks, z0=-3.4, z1=3.4, **kw,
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


# ---------------------------------------------------------------- 9.5

def slides_95():
    out = []

    out.append(s.opening(
        "A full test<br>for one proportion",
        "Set up, check, compute z, find the p-value, decide.<br>Five steps, and the alternative picks the tail.",
        "SECTION 9.5",
        tail_bell(
            740, 140, 480, 400, "TWO-TAILED P-VALUE · BOTH TAILS", 0, 1, "t", 1.6,
            [(0, "null value"), (1.6, "sample")], label="p/2", label_size=16, label_gap=60,
        ),
        "Say: last unit we met the p-value and the decision rule. Today we run the complete test for one population proportion, from the first sentence to the conclusion in words. "
        "The picture is two-tailed: the p-value is split between two tails. The alternative hypothesis decides whether the area is on the left, the right, or both. "
        "Section 9.5 also has tests for a mean, and those are Unit 8. Today every example is a proportion and every test is a z-test. "
        "The likely mistake is picking the tail from the sample. The tail comes from the alternative, written before the data.",
        unit_line=UNIT,
    ))

    out.append(b.section([
        b.backdrop(),
        head("Examples 9.11 to 9.13", "The alternative picks the tail", 40),
        tail_bell(64, 130, 360, 250, "LEFT-TAILED", 0, 1, "l", -1.5, [(-1.5, "sample")], label_size=15),
        tail_bell(460, 130, 360, 250, "RIGHT-TAILED", 0, 1, "r", 1.5, [(1.5, "sample")], label_size=15),
        tail_bell(856, 130, 360, 250, "TWO-TAILED", 0, 1, "t", 1.5, [(1.5, "sample")], label="p/2", label_size=15),
        card("", (
            line(HA + ": " + s.m(r"p < p_0"), 24, top=0, weight=650)
            + line("less than, fewer, lower, under", 19, MUTED, top=8)
        ), 64, 400, 360, 120),
        card("", (
            line(HA + ": " + s.m(r"p > p_0"), 24, top=0, weight=650)
            + line("more than, greater, higher, over", 19, MUTED, top=8)
        ), 460, 400, 360, 120),
        card("", (
            line(HA + ": " + s.m(r"p \ne p_0"), 24, top=0, weight=650)
            + line("different from, changed, not the same", 19, MUTED, top=8)
        ), 856, 400, 360, 120),
        note_line(
            "The null keeps the equal sign. The book writes " + H0 + " as ≤ or ≥ for a one-tailed test. WAMAP uses = for all three.",
            548, size=21,
        ),
        note_line("Example 9.12 is " + s.m(r"H_0: p \le 0.2") + ", " + s.m(r"H_a: p > 0.2") + ": right-tailed. Try It 9.13 is " + s.m(r"H_a: p \ne 0.5") + ": two-tailed. Example 9.11 is the same left picture for a mean (Unit 8).", 610, size=19),
    ], "Three shapes. The p-value is the shaded area. Left-tailed: the alternative says less than, and the area is in the left tail. Right-tailed: greater than, area on the right. Two-tailed: not equal, the area is split between the two tails. "
       "The key words in the story give the symbol: less than, fewer, lower for a left tail. More than, greater, higher for a right tail. Different, changed, not the same for two tails. "
       "Example 9.12 from the book: null p at most 0.2, alternative p greater than 0.2 is right-tailed. Example 9.11 has the left-tailed picture for a mean, which is Unit 8, and Try It 9.13 has the two-tailed picture for a proportion. "
       "The book writes the null with at most or at least for the one-tailed tests. WAMAP wants an equal sign in the null for all three, and the test is the same either way. "
       "The likely mistake is reading the tail from the null. Read the alternative."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 9.13 and two more · 3 minutes", "Name the tail"),
        card("CHAPTER TEST, QUESTION 2", (
            line("You test whether the probability of catching the flu this year is significantly <b>different from</b> 0.74.", 19, MUTED, top=10)
            + line(H0 + ": " + s.m(r"p = 0.74") + " &nbsp; " + HA + ": " + s.m(r"p \ne 0.74"), 21, top=12)
            + line("The test is ___ tailed.", 22, top=12)
            + answer("Two-tailed. A ≠ in " + HA + " splits the p-value between both tails.", 21, top=12, fragment=0)
        ), 64, 140, 360, 380),
        card("TRY IT 9.13", (
            line(H0 + ": " + s.m(r"p = 0.5") + " &nbsp; " + HA + ": " + s.m(r"p \ne 0.5"), 21, top=10)
            + line("The p-value is 0.2564. What type of test is this? Where is the area?", 19, MUTED, top=12)
            + answer("Two-tailed. 0.2564 is split: 0.1282 in each tail.", 21, top=14, fragment=1)
        ), 460, 140, 360, 380),
        card("PRACTICE · A COIN", (
            line("A coin is fair, so the probability of heads is 50%. You think this coin gives <b>less</b>.", 19, MUTED, top=10)
            + line(H0 + ": " + s.m(r"p = 0.50") + " &nbsp; " + HA + ": ___", 21, top=12)
            + answer(HA + ": " + s.m(r"p < 0.50") + ". Left-tailed.", 21, top=14, fragment=2)
        ), 856, 140, 360, 380),
        note_line("Read the words about the claim, not the numbers. Then write " + HA + " and name the tail.", 560, size=21),
    ], "Three to try. Three minutes. First click: chapter test question 2. The words say significantly different from 0.74, so the alternative is p not equal to 0.74 and the test is two-tailed. "
       "Second click: Try It 9.13. Alternative is not equal, so two-tailed, and the p-value of 0.2564 is the total of both tails, 0.1282 on each side. "
       "Third click: the coin. You think it is less than 50 percent heads, so the alternative is p less than 0.50 and the test is left-tailed. "
       "The likely mistake is calling a not-equal test one-tailed because only one tail looks like it holds the sample."))

    # five steps and conditions
    out.append(b.section([
        b.backdrop(),
        head("The procedure", "Five steps for every one-proportion test", 38),
        card("THE STEPS", (
            line("<b>1</b> &nbsp; " + H0 + " and " + HA + " about p. Name the tail.", 22, top=0)
            + line("<b>2</b> &nbsp; Check the conditions. Say what p-hat is.", 22, top=10)
            + line("<b>3</b> &nbsp; Test statistic: " + s.m(r"z=\dfrac{\hat{p}-p_0}{\sqrt{p_0q_0/n}}"), 22, top=12)
            + line("<b>4</b> &nbsp; p-value: the shaded area for the tail.", 22, top=14)
            + line("<b>5</b> &nbsp; Compare, decide, write the conclusion in words.", 22, top=10)
        ), 64, 140, 640, 400),
        card("CHECK FIRST", (
            line("A simple random sample.", 21, top=10)
            + line(s.m(r"np_0 > 5") + " and " + s.m(r"nq_0 > 5"), 24, top=14, weight=650)
            + line("Use the null value " + s.m(r"p_0") + " and " + s.m(r"q_0 = 1 - p_0") + ", not p-hat. The test assumes " + H0 + " is true.", 19, MUTED, top=14)
            + line("The sample proportion is " + s.m(r"\hat{p}=x/n") + ".", 20, top=14)
        ), 736, 140, 480, 400),
        note_line("The decision: <b>p-value ≤ α, reject " + H0 + ".</b> &nbsp; <b>p-value &gt; α, fail to reject " + H0 + ".</b> If α is not given, use 0.05.", 565, size=21, color="#1c242c"),
    ], "These are the five steps in the book's summary for section 9.5. Hypotheses, then the random variable and distribution, then the test statistic and p-value, then the decision and the conclusion in words. "
       "For a proportion the distribution is normal, provided it is a simple random sample and both n times p-naught and n times q-naught are greater than 5. Notice we use the null value, not the sample proportion, because the test starts by assuming the null is true. "
       "The sample proportion p-hat is x over n, where x is the number of successes. "
       "The decision rule from Unit 6 in the WAMAP form: if the p-value is less than or equal to alpha, reject. If it is greater than alpha, fail to reject. The book states it as alpha greater than p-value rejects, and the two agree except when they are exactly equal, which does not happen with real data. "
       "The likely mistake is checking n p-hat instead of n p-naught."))

    out.append(b.section([
        b.backdrop(),
        head("The test statistic", "z counts standard errors from p0", 40),
        card("THE FORMULA", (
            line(s.m(r"\hat{p}=\dfrac{x}{n}"), 26, top=4)
            + line(s.m(r"z=\dfrac{\hat{p}-p_0}{\sqrt{\dfrac{p_0\,q_0}{n}}}"), 28, top=14)
            + line("x successes in a sample of n. " + s.m(r"q_0=1-p_0") + ".", 19, MUTED, top=12)
        ), 64, 140, 560, 290),
        card("WHY p0, NOT p-HAT", (
            line("Under " + H0 + " the true proportion is " + s.m(r"p_0") + ", so the standard error uses " + s.m(r"p_0") + ".", 21, top=10)
            + line("In 8.3, a confidence interval has no null value, so it uses p-hat. A test uses " + s.m(r"p_0") + ".", 21, top=12)
            + line("Same shape, different center.", 19, TEAL, top=14, weight=650)
        ), 656, 140, 560, 290),
        calc_line("normaldist(p0, sqrt(p0*(1-p0)/n)).cdf(x/n)", "the left-tail area at p-hat", 470, graph="7"),
        b.text_block(
            '<p style="margin:0;color:#1c242c;font-size:20px;line-height:1.35;">'
            '<span style="color:#2a6f7a;font-size:14px;font-weight:700;letter-spacing:0.12em;">TI-84</span>'
            '&nbsp;&nbsp;STAT, TESTS, 5:1-PropZTest. Enter <span style="font-family:Menlo, Consolas, monospace;">p0, x, n</span>, '
            'choose &ne; p0, &lt; p0, or &gt; p0, then Calculate. It gives z and the p-value.</p>',
            64, 530, 1150,
        ),
        note_line("Keep p-hat unrounded in the calculator. Round z to three decimals and the p-value to four at the end.", 620, size=19),
    ], "The test statistic is a z-score. It counts how many standard errors the sample proportion sits from the null value. The standard error is the square root of p-naught times q-naught over n. "
       "Compare this with the confidence interval in 8.3. There we had no null value, so we used p-hat in the standard error. In a test we assume the null, so we use p-naught. "
       "In Desmos, normaldist with the mean p-naught and the standard deviation from the formula, cdf at p-hat, gives the left-tail area directly. On the TI-84, 1-PropZTest does everything and reports z and the p-value. "
       "Tell them to keep p-hat unrounded and round z to three decimals and the p-value to four, which is what WAMAP asks for. "
       "The likely mistake is using p-hat in the square root, which belongs to the interval."))

    out.append(b.section([
        b.backdrop(),
        head("From z to the p-value", "Left, right, or both tails", 40),
        card("LEFT-TAILED", (
            line("The area to the left of z.", 20, MUTED, top=8)
            + line(s.m(r"\text{p-value}=P(Z<z)"), 24, top=12)
            + line("Desmos: <span style=\"font-family:Menlo, Consolas, monospace;\">normaldist(0,1).cdf(z)</span>", 17, top=14)
            + line("z = " + f(Q5["zk"], 3) + " gives " + f(Q5["pk"]), 21, TEAL, top=16, weight=650)
        ), 64, 140, 360, 310),
        card("RIGHT-TAILED", (
            line("The area to the right of z.", 20, MUTED, top=8)
            + line(s.m(r"\text{p-value}=P(Z>z)"), 24, top=12)
            + line("Desmos: <span style=\"font-family:Menlo, Consolas, monospace;\">1-normaldist(0,1).cdf(z)</span>", 17, top=14)
            + line("z = " + f(E919["z"], 4) + " gives " + f(E919["p"]), 21, TEAL, top=16, weight=650)
        ), 460, 140, 360, 310),
        card("TWO-TAILED", (
            line("Double the tail beyond |z|.", 20, MUTED, top=8)
            + line(s.m(r"\text{p-value}=2\,P(Z>|z|)"), 24, top=12)
            + line("Desmos: <span style=\"font-family:Menlo, Consolas, monospace;\">2*(1-normaldist(0,1).cdf(abs(z)))</span>", 15, top=14)
            + line("z = " + f(Q4["z"], 4) + " gives " + f(Q4["pk"]), 21, TEAL, top=16, weight=650)
        ), 856, 140, 360, 310),
        note_line("Check the sign. If the sample points the wrong way for " + HA + ", the p-value is big. A right-tailed test with a negative z has a p-value above 0.5.", 480, size=21, color="#1c242c"),
        note_line("These z values come from test question 5, Example 9.19, and test question 4, coming up. The same z with a different " + HA + " gives a different p-value.", 560, size=19),
    ], "Three formulas, one for each tail. Left-tailed: the p-value is the area to the left of z, cdf of z. Right-tailed: the area to the right, one minus the cdf. Two-tailed: double the area beyond the absolute value of z. "
       "The numbers: z of negative 1.150 left-tailed gives 0.1251. z of 2.3163 right-tailed gives 0.0103. z of 1.6195 two-tailed gives 0.1054, the test key's value. We will see each of these in the examples. "
       "A good habit: look at the sign of z first. If the alternative says greater than and z is negative, the sample points the wrong way and the p-value will be larger than one half. "
       "The likely mistake is forgetting to double for a two-tailed test."))

    # Example 9.17 Joon
    j = E917
    out.append(b.section([
        b.backdrop(),
        head("Example 9.17 · first-time brides", "Joon's two-tailed test", 38),
        card("THE STORY", (
            line("Joon believes 50% of first-time brides in the U.S. are younger than their grooms. She tests whether the percentage is the same or different from 50%.", 19, MUTED, top=10)
            + line("She samples 100 brides. 53 are younger than their grooms. α = 0.01.", 20, top=12)
            + hyp(0.50, r"\ne", None, 24, top=18)
            + line("\"The same or different\" gives ≠: <b>two-tailed</b>.", 19, TEAL, top=12)
        ), 64, 140, 560, 440),
        card("CHECK AND COMPUTE", (
            line(s.m(r"np_0=50"), 22, top=8) + line("and " + s.m(r"nq_0=50"), 22, top=0)
            + line("Both greater than 5. A normal curve fits.", 18, MUTED, top=4)
            + answer(s.m(r"\hat{p}=\dfrac{53}{100}=0.53"), 22, top=14, fragment=0)
            + answer(s.m(r"\sqrt{\dfrac{0.5\cdot0.5}{100}}=0.05"), 22, top=8, fragment=1)
            + answer(s.m(r"z=\dfrac{0.53-0.50}{0.05}=0.6"), 24, top=8, fragment=2)
        ), 656, 140, 560, 440),
    ], "Example 9.17. Joon thinks 50 percent of first-time brides are younger than their grooms. She tests whether it is the same or different from 50 percent. The words the same or different say not equal, so two-tailed. "
       "Null: p equals 0.50. Alternative: p not equal to 0.50. She surveys 100 brides and 53 are younger than their grooms. The level of significance is 1 percent, so alpha is 0.01. "
       "Check the conditions with the null value: 100 times 0.5 is 50 and 100 times 0.5 is 50, both over 5. Click through: p-hat is 53 over 100, 0.53. The standard error is the square root of 0.5 times 0.5 over 100, which is 0.05. z is 0.03 over 0.05, which is 0.6. "
       "The likely mistake is thinking this is a test of a mean because it says percentage. Percentages are proportions."))

    out.append(b.section([
        b.backdrop(),
        head("Example 9.17, continued", "p-value, decision, conclusion", 38),
        tail_bell(
            64, 130, 560, 340, "THE CURVE UNDER H0 · CENTER 0.50, SE 0.05", 0.50, 0.05, "t", 0.03,
            [(0.50, "0.50"), (0.53, "0.53")], label=f(E917["p"] / 2) , label_size=16, label_gap=70,
        ),
        card("THE p-VALUE", (
            line("Two tails: " + s.m(r"2\,P(Z>0.6)=" + f(E917["p"])), 22, top=10)
            + line("0.5485 is more than " + s.m(r"\alpha=0.01") + ".", 21, top=10)
            + answer("Fail to reject " + H0 + ".", 26, top=14, fragment=0)
        ), 656, 130, 560, 220),
        card("CONCLUSION", (
            answer("At the 1% level of significance, the sample data do not show sufficient evidence that the percentage of first-time brides who are younger than their grooms is different from 50%.", 19, top=0, fragment=1)
        ), 656, 370, 560, 190),
        calc_line("2*(1-normaldist(0,1).cdf(0.6))", "0.5485, the book's value", 600, graph="7"),
    ], "The p-value is two-tailed. Z is 0.6, so we want the area above 0.6, which is about 0.2743, and we double it: 0.5485. The graph on the left shades 0.2743 in each tail. "
       "Compare with alpha, 0.01. The p-value 0.5485 is much bigger, so we fail to reject the null. "
       "The conclusion in words: at the 1 percent level, the data do not show sufficient evidence that the percentage is different from 50 percent. We do not say it is exactly 50 percent. "
       "The book also states the errors. A Type I error here would be concluding the percentage is different from 50 when it is 50. A Type II error would be not finding a difference when there is one. We practice the errors again on the sleep apnea problem. "
       "The likely mistake is forgetting to double the area.", ))

    # Test Q3
    out.append(b.section([
        b.activity_head("Your turn · test statistic only · 3 minutes", "Compute z to three decimals",
                        "A brokerage executive claims at least 45% of investors are confident of meeting their goals. A survey of 103 randomly selected people found 44 are confident."),
        card("THE SETUP", (
            line(H0 + ": " + s.m(r"p = 0.45") + " &nbsp; " + HA + ": " + s.m(r"p > 0.45"), 24, top=10)
            + line("Use the hypotheses you are given. Calculate " + s.m(r"z") + ", rounded to 3 decimals.", 20, MUTED, top=14)
            + line(s.m(r"np_0=46.35") + ", " + s.m(r"nq_0=56.65") + ". Both greater than 5.", 19, MUTED, top=12)
        ), 64, 210, 520, 330),
        card("THE WORK", (
            answer(s.m(r"\hat{p}=\dfrac{44}{103}=0.4272"), 22, top=0, fragment=0)
            + answer(s.m(r"\sqrt{\dfrac{0.45\cdot0.55}{103}}=0.0490"), 22, top=8, fragment=1)
            + answer(s.m(r"z=\dfrac{0.4272-0.45}{0.0490}=" + f(Q3["zk"], 3)), 26, top=12, fragment=2)
            + answer("z is negative: the sample proportion is below 0.45. A right-tailed p-value would be " + f(Q3["pk"], 4) + ".", 19, top=14, fragment=3)
        ), 620, 210, 596, 330),
        note_line("A claim of \"at least 45%\" would normally give " + s.m(r"H_a: p < 0.45") + ". This question gives you " + s.m(r"H_a: p > 0.45") + ", so work with what is stated.", 565, size=19),
        calc_line("(44/103-0.45)/sqrt(0.45*0.55/103)", "−0.465", 625, graph="7"),
    ], "Chapter test question 3 asks only for the test statistic. Give them three minutes. Note the hypotheses are given in the problem. Null p equals 0.45, alternative p greater than 0.45. "
       "Click through. p-hat is 44 over 103, 0.4272. The standard error is the square root of 0.45 times 0.55 over 103, 0.0490. z is the difference, negative 0.0228, over 0.0490, which is negative 0.465. The key says negative 0.465. "
       "Say out loud that the sample proportion is below 0.45, so z is negative. Pointing the wrong way for a greater-than alternative. The p-value would be 0.6792, which is nowhere near rejecting. "
       "A side remark: the story says at least 45 percent, which would normally make the alternative less than 0.45. The question hands you the greater-than alternative, so use it. On the test, always use the hypotheses printed in the problem. "
       "Type the answer with the minus sign. The likely mistake is dropping the sign or rounding p-hat before dividing."))

    # Test Q4, voters
    q = Q4
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · voter turnout", "Two-tailed z-test, step by step", 38),
        card("THE PROBLEM", (
            line("Only 14% of registered voters voted in the last election. Will voter participation <b>change</b> for the upcoming election?", 19, MUTED, top=10)
            + line("Of 379 randomly selected registered voters, 64 will vote. α = 0.01.", 20, top=10)
            + answer("This is a z-test for a population proportion. The data are a count out of n, not a mean.", 19, top=14, fragment=0)
            + answer(hyp(0.14, r"\ne", None, 24, top=0) + line("\"Change\" gives ≠. Two-tailed.", 19, TEAL, top=8), 20, top=10, fragment=1)
        ), 64, 140, 560, 500),
        card("CHECK AND COMPUTE", (
            line(s.m(r"np_0=53.06") + ", " + s.m(r"nq_0=325.94") + ". Both greater than 5.", 19, MUTED, top=10)
            + answer(s.m(r"\hat{p}=\dfrac{64}{379}=" + f(q["phat"], D4)), 22, top=10, fragment=2)
            + answer(s.m(r"\sqrt{\dfrac{0.14\cdot0.86}{379}}=" + f(q["se"], D4)), 22, top=8, fragment=3)
            + answer(s.m(r"z=\dfrac{" + f(q["phat"], D4) + "-0.14}{" + f(q["se"], D4) + r"}=" + f(q["zk"], 3)), 26, top=10, fragment=4)
            + line("The WAMAP test statistic is <b>z</b>, not t, because " + H0 + " is about a proportion.", 18, MUTED, top=16)
        ), 656, 140, 560, 500),
    ], "Chapter test question 4. Read the story. Only 14 percent voted last time, and the question asks whether participation will change. Change means different, so the alternative is not equal. "
       "First click: choose the test. We have counts out of 379 voters, a proportion, so this is a z-test for a population proportion, not a t-test for a mean. "
       "Second click: the hypotheses. Null p equals 0.14, alternative p not equal to 0.14, two-tailed. In WAMAP you pick the symbol p, not mu, then the equal sign, then enter 0.14 as a decimal. "
       "Conditions: 379 times 0.14 is 53.06, and 379 times 0.86 is 325.94. Both over 5. "
       "Click through the computation. p-hat is 64 over 379, 0.1689. The standard error is 0.0178. z is 1.620, matching the key. "
       "The likely mistake is typing the t option for the test statistic because a mean-style menu appears."))

    out.append(b.section([
        b.backdrop(),
        head("Voter turnout, continued", "p-value, then the decision", 40),
        tail_bell(
            64, 130, 560, 330, "THE CURVE UNDER H0 · CENTER 0.14", 0.14, q["se"], "t", q["phat"] - 0.14,
            [(0.14, "0.14"), (q["phat"], "0.1689")], label=f(q["pk"] / 2), label_size=16, label_gap=70,
        ),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(Z>1.6195)=" + f(q["pk"] / 2)), 22, top=10)
            + line(s.m(r"\text{p-value}=2(" + f(q["pk"] / 2) + ")=" + f(q["pk"])), 22, top=6)
            + line("The p-value is <b>&gt;</b> " + s.m(r"\alpha=0.01") + ".", 22, top=10)
            + answer("Fail to reject " + H0 + ". (Not \"accept\".)", 24, top=14, fragment=0)
            + line("The key doubles the tail after rounding it to 0.0527. Every digit of the tail, 0.052668, doubles to " + f(q["p4"]) + ". Same decision.", 16, MUTED, top=16)
        ), 656, 130, 560, 330),
        calc_line("2*round(1-normaldist(0,1).cdf(1.6195),4)", "0.1054, the key. Without round( ) the tail doubles to 0.1053.", 490, graph="7"),
        note_line("The p-value is not the probability that " + H0 + " is true. It is the chance of a sample this far from 0.14, or farther, if the proportion is 0.14.", 560, size=20, color="#1c242c"),
    ], "The p-value is two-tailed. z is 1.6195, the area above is about 0.0527, double it, 0.1054. The graph shades about 0.053 in each tail. "
       "The key for this question prints 0.1054. The area to the right of 1.6195 is 0.052668, which is 0.0527 to four places, and doubling 0.0527 gives 0.1054. A calculator that keeps every digit and then doubles gives 0.1053. That is the only key value that depends on the rounding path. If a student types 0.1053 and WAMAP marks it wrong, 0.1054 is what the key holds. The decision is the same. "
       "Compare with alpha 0.01. The p-value is greater than alpha, so the decision is fail to reject. Always use the words fail to reject. The WAMAP menu also has accept, and that is never the right choice. "
       "A quick reminder from last unit: the p-value is not the probability that the null is true. It assumes the null and asks how likely a sample this extreme is. "
       "The likely mistake is picking reject because 0.1054 looks small. Compare it with alpha."))

    out.append(b.section([
        b.backdrop(),
        head("Voter turnout, the conclusion", "Choose the sentence that fits the decision", 36),
        *choices([
            ("A", "The data suggest the population proportion is not significantly different from 14% at α = 0.01, so there is statistically <b>significant</b> evidence to conclude that the percentage of registered voters who will vote in the upcoming election will be <b>equal</b> to 14%."),
            ("B", "The data suggest the population proportion is not significantly different from 14% at α = 0.01, so there is statistically <b>insignificant</b> evidence to conclude that the percentage of registered voters who will vote in the upcoming election will be <b>different</b> from 14%."),
            ("C", "The data suggest the population proportion is <b>significantly different</b> from 14% at α = 0.01, so there is statistically significant evidence to conclude that the percentage of all registered voters who will vote in the upcoming election will be different from 14%."),
        ], 150, correct="B", step=140),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:20px;font-weight:650;line-height:1.35;">'
            'B matches \"fail to reject.\" A says the evidence shows the percentage is equal. A test never shows that. '
            'C says reject, but the p-value is above α.</p>',
            72, 580, 1136,
        ),
    ], "Chapter test question 4 asks you to pick the conclusion. Read the three choices out loud. A says not significantly different, which fits, but then says there is significant evidence the percentage will be equal. We never conclude equal. Fail to reject is not evidence for the null. "
       "C says the proportion is significantly different. That would be the conclusion if we rejected, and we did not. "
       "B says not significantly different and insignificant evidence to conclude it will be different. That matches fail to reject. Click to show B. The key says B. "
       "A habit: write the conclusion yourself first, in the form not enough evidence that the percentage is different from 14, then match it. "
       "The likely mistake is choosing A, because it sounds like the null was confirmed."))

    # Q5, left-tailed
    out.append(b.section([
        b.activity_head("Your turn · test-style practice · 5 minutes", "A left-tailed test",
                        "Test " + s.m(r"H_0: p = 0.71") + " against " + s.m(r"H_a: p < 0.71") + " at α = 0.10. A sample of n = 215 has 145 successes."),
        tail_bell(
            64, 190, 520, 330, "THE CURVE UNDER H0 · CENTER 0.71", 0.71, Q5["se"], "l", Q5["phat"],
            [(0.71, "0.71"), (Q5["phat"], "0.6744")], label=f(Q5["pk"]), label_size=16, label_gap=70,
        ),
        card("THE WORK", (
            answer(s.m(r"\hat{p}=\dfrac{145}{215}=" + f(Q5["phat"], D5)) + " &nbsp; " + s.m(r"np_0=152.65") + ", " + s.m(r"nq_0=62.35"), 20, top=0, fragment=0)
            + answer(s.m(r"z=\dfrac{" + f(Q5["phat"], D5) + "-0.71}{" + f(Q5["se"], D5) + "}=" + f(Q5["zk"], 3)), 24, top=10, fragment=1)
            + answer("p-value " + s.m(r"=P(Z<" + f(Q5["zk"], 3) + ")=" + f(Q5["pk"], 4)), 24, top=10, fragment=2)
            + answer("The p-value is <b>greater than</b> α = 0.10. Fail to reject " + H0 + ".", 22, top=10, fragment=3)
            + answer("The sample data suggest the population proportion is <b>not significantly less than 0.71</b> at α = 0.10.", 20, top=10, fragment=4)
        ), 616, 190, 600, 400),
        calc_line("normaldist(0,1).cdf(-1.150)", "0.1251", 625, graph="7"),
    ], "Chapter test question 5, a left-tailed test. Five minutes. The problem gives the hypotheses, the level of significance 0.10, n equal 215 and 145 successes. "
       "Click through. p-hat is 145 over 215, 0.6744. The conditions are fine: 215 times 0.71 is 152.65 and 215 times 0.29 is 62.35. z is negative 1.150. The key says negative 1.150. "
       "The p-value is the area to the left of z, 0.1251. The key says 0.1251. Compare with alpha 0.10: 0.1251 is greater than 0.10, so fail to reject. "
       "The conclusion: the data suggest the population proportion is not significantly less than 0.71. The test lists two options, and the one with not significantly less is the key. "
       "Notice that a p-value of 0.1251 would reject at alpha 0.15, so alpha really is the cutoff. "
       "The likely mistake is picking reject because the sample proportion 0.6744 is less than 0.71. It is less, but not by enough."))

    # Q6 sleep apnea
    s6 = Q6
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · sleep apnea", "A left-tailed test in context", 38),
        card("THE PROBLEM", (
            line("14% of all Americans suffer from sleep apnea. A researcher suspects a <b>lower</b> percentage of those who live in the inner city have it.", 19, MUTED, top=10)
            + line("Of 315 inner-city people surveyed, 32 have sleep apnea. α = 0.01.", 20, top=10)
            + answer("A z-test for a population proportion.", 20, top=14, fragment=0)
            + answer(hyp(0.14, "<", "\\ge", 24, top=0) + line("\"Lower\" gives <. Left-tailed.", 19, TEAL, top=8), 20, top=10, fragment=1)
        ), 64, 140, 560, 500),
        card("CHECK AND COMPUTE", (
            line(s.m(r"np_0=44.1") + ", " + s.m(r"nq_0=270.9") + ". Both greater than 5.", 19, MUTED, top=10)
            + answer(s.m(r"\hat{p}=\dfrac{32}{315}=" + f(s6["phat"], D6)), 22, top=10, fragment=2)
            + answer(s.m(r"\sqrt{\dfrac{0.14\cdot0.86}{315}}=" + f(s6["se"], D6)), 22, top=8, fragment=3)
            + answer(s.m(r"z=\dfrac{" + f(s6["phat"], D6) + "-0.14}{" + f(s6["se"], D6) + "}=" + f(s6["zk"], 3)), 26, top=10, fragment=4)
            + line("The sample proportion is below 0.14, so z is negative.", 18, MUTED, top=16)
        ), 656, 140, 560, 500),
    ], "Chapter test question 6, the sleep apnea study. Fourteen percent of all Americans have sleep apnea. A researcher suspects a lower percentage of inner-city residents have it. Lower is a less-than alternative, so left-tailed. "
       "First click: z-test for a population proportion. Second click: null p equals 0.14, alternative p less than 0.14. The book would write the null as p at least 0.14, and the question shows an equal sign. The test is the same either way. "
       "Conditions: 315 times 0.14 is 44.1 and 315 times 0.86 is 270.9. Click through: p-hat is 32 over 315, 0.1016. The standard error is the square root of 0.14 times 0.86 over 315, 0.0196. z is negative 1.965. The key says negative 1.965. "
       "The likely mistake is typing 0.10 for the null. The null value is the 14 percent from the claim, not the sample proportion."))

    out.append(b.section([
        b.backdrop(),
        head("Sleep apnea, continued", "p-value, decision, conclusion", 38),
        tail_bell(
            64, 130, 560, 330, "THE CURVE UNDER H0 · CENTER 0.14", 0.14, s6["se"], "l", s6["phat"],
            [(0.14, "0.14"), (s6["phat"], "0.1016")], label=f(s6["pk"]), label_size=16, label_gap=70,
        ),
        card("p-VALUE AND DECISION", (
            line(s.m(r"\text{p-value}=P(Z<" + f(s6["zk"], 3) + ")=" + f(s6["pk"])), 22, top=10)
            + line("The p-value is <b>&gt;</b> " + s.m(r"\alpha=0.01") + ".", 22, top=10)
            + answer("Fail to reject " + H0 + ".", 26, top=14, fragment=0)
        ), 656, 130, 560, 200),
        card("CONCLUSION", (
            answer("The data suggest the population proportion is not significantly smaller than 14% at α = 0.01, so there is <b>not sufficient evidence</b> to conclude that the proportion of inner-city residents with sleep apnea is smaller than 14%.", 18, top=0, fragment=1)
        ), 656, 350, 560, 220),
        calc_line("normaldist(0,1).cdf(-1.965)", "0.0247", 490, graph="7"),
        note_line("At α = 0.05 the same p-value would reject. The level α is chosen before the data, and it can change the decision.", 592, size=20),
    ], "Left-tailed, so the p-value is the area to the left of z equals negative 1.965. That is 0.0247. The key says 0.0247. "
       "Compare with alpha, 0.01. The p-value is greater than alpha, so we fail to reject. The conclusion: not sufficient evidence that the proportion of inner-city residents with sleep apnea is smaller than 14 percent. The key's option is the one with not sufficient evidence. "
       "Point out the near miss. Had alpha been 0.05, this p-value would reject. That is why alpha is picked before the test. The data are the same and the conclusion differs, because we demanded stronger evidence at 0.01. "
       "The likely mistake is the first conclusion option, which says there is sufficient evidence that the proportion is equal. A test never concludes equal."))

    out.append(b.section([
        b.backdrop(),
        head("Sleep apnea, the p-value", "What does 0.0247 mean here?", 38),
        *choices([
            ("A", "If the population proportion of inner-city residents who have sleep apnea is 14% and if another 315 inner-city residents are surveyed, there would be a 2.47% chance of fewer than 10% of the 315 surveyed having sleep apnea."),
            ("B", "There is a 2.47% chance that fewer than 14% of all inner-city residents have sleep apnea."),
            ("C", "There is a 14% chance of a Type I error."),
            ("D", "If the sample proportion is 10% and another 315 residents are surveyed, there would be a 2.47% chance of concluding that fewer than 14% have sleep apnea."),
        ], 130, correct="A", step=112),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:19px;font-weight:650;line-height:1.35;">'
            'A assumes 14% and describes a sample, which is what a p-value is. B puts a probability on the population, which is not a p-value. '
            'C mixes up 14%, the null value, with α. D assumes the sample proportion, not the null value.</p>',
            72, 590, 1136,
        ),
    ], "Chapter test question 6 asks you to interpret the p-value. Four options. The p-value is a probability about samples, calculated by assuming the null is true. Option A starts with if the population proportion is 14 percent, which is the null, and then describes what another sample would do. The key says A. "
       "Option B says there is a 2.47 percent chance that fewer than 14 percent of all inner-city residents have it. That puts a probability on the population, essentially the probability the null is false. That is never what a p-value says. "
       "Option C says there is a 14 percent chance of a Type I error. The 14 percent is the null value, and the chance of a Type I error is alpha. "
       "Option D says if the sample proportion is 10 percent. A p-value assumes the null proportion, 14 percent, not the sample result. "
       "Note that option A is a little loose, since the sample proportion was 10.16 percent and A says fewer than 10 percent. Treat it as the best choice on the key. A sharper wording: if the proportion is 14 percent, there is a 2.47 percent chance of a sample proportion as small as 0.1016 or smaller. "
       "The likely mistake is B, the probability that the null is false."))

    out.append(b.section([
        b.backdrop(),
        head("Sleep apnea, the errors", "α, Type I, and Type II in context", 38),
        card("WHAT α = 0.01 MEANS", (
            line("If the proportion of inner-city residents with sleep apnea <b>is 14%</b> and another 315 residents are surveyed, there is a <b>1% chance</b> of falsely concluding that the proportion is <b>smaller than 14%</b>.", 19, top=10)
            + line("That is the Type I error rate. It is the chance we choose to risk before the data.", 18, MUTED, top=12)
        ), 64, 140, 370, 400),
        card("TYPE I ERROR", (
            line("Reject " + H0 + " when " + H0 + " is true.", 19, MUTED, top=10)
            + line("Conclude that fewer than 14% of inner-city residents have sleep apnea when in fact 14% do.", 20, top=12)
            + line("Probability " + s.m(r"\alpha=0.01") + ".", 19, TEAL, top=14, weight=650)
        ), 454, 140, 370, 400),
        card("TYPE II ERROR", (
            line("Fail to reject " + H0 + " when " + H0 + " is false.", 19, MUTED, top=10)
            + line("Not find evidence that fewer than 14% have sleep apnea when in fact the inner-city rate <b>is</b> below 14%.", 20, top=12)
            + line("Probability " + s.m(r"\beta") + ". Our decision was fail to reject, so this is the error we could have made.", 19, TEAL, top=14, weight=650)
        ), 844, 140, 372, 400),
        note_line("A \"1% chance that the proportion is smaller than 14%\" is wrong. The population proportion is a fixed number, not something with a 1% chance.", 565, size=20, color="#1c242c"),
    ], "The same sleep apnea study, now the errors in context. Chapter test question 6 asks you to interpret the level of significance. The right option reads: if the proportion of inner-city residents with sleep apnea is 14 percent and another 315 are surveyed, there is a 1 percent chance that we would end up falsely concluding the proportion is smaller than 14 percent. "
       "That is the definition of a Type I error: we reject a true null. The probability is alpha. Do not let students choose the option that says there is a 1 percent chance the proportion is smaller than 14 percent. That treats the population proportion as random. "
       "Type I in this study: conclude that fewer than 14 percent have sleep apnea when 14 percent do. Type II: fail to reject, not find evidence that fewer than 14 percent have it, when the true rate really is below 14 percent. "
       "Which one could we have made? The decision was fail to reject, so only a Type II error is possible. If we had rejected, only a Type I. "
       "The likely mistake is mixing the errors up with the p-value. The p-value comes from the sample. Alpha is chosen before. Beta is the other kind of mistake."))

    # Example 9.18 and 9.19
    out.append(b.section([
        b.backdrop(),
        head("Examples 9.18 and 9.19", "No α given, and a close call", 38),
        card("EXAMPLE 9.18 · THREE CELL PHONES", (
            line("A group suspects 30% of households have three cell phones. A company thinks it is not 30%. 43 of 150 households have three.", 18, MUTED, top=10)
            + line(H0 + ": " + s.m(r"p=0.30") + " &nbsp; " + HA + ": " + s.m(r"p \ne 0.30"), 22, top=10)
            + line("α is not given, so use 0.05.", 19, TEAL, top=8, weight=650)
            + line(s.m(r"\hat{p}=" + f(E918["phat"], 4) + r",\ z=" + f(E918["z"], 3)), 21, top=10)
            + line("p-value = " + f(E918["p"]) + " &gt; 0.05. <b>Fail to reject</b> " + H0 + ".", 21, top=8)
            + line("Not sufficient evidence that the proportion of households with three cell phones is not 30%.", 18, MUTED, top=8)
        ), 64, 140, 560, 480),
        card("EXAMPLE 9.19 · FIDO'S FLEAS", (
            line("Bubble Hype killed 25% of the fleas. Fido had 42 fleas, and the new shampoo killed 17. Is it more than 25%? α = 0.01.", 18, MUTED, top=10)
            + line(H0 + ": " + s.m(r"p=0.25") + " &nbsp; " + HA + ": " + s.m(r"p > 0.25"), 22, top=10)
            + line("The book writes " + H0 + " as " + s.m(r"p \le 0.25") + ".", 16, MUTED, top=4)
            + line(s.m(r"\hat{p}=" + f(E919["phat"], 4) + r",\ z=" + f(E919["z"], 4)), 21, top=10)
            + line("p-value = " + f(E919["p"]) + " &gt; 0.01. <b>Fail to reject</b> " + H0 + ".", 21, top=8)
            + line("Close call: 0.0103 is barely above 0.01. The book suggests more tests.", 18, TEAL, top=8, weight=650)
        ), 656, 140, 560, 480),
        calc_line("2*(1-normaldist(0,1).cdf(abs(-0.356)))", "0.7216 &nbsp; and &nbsp; 1-normaldist(0,1).cdf(2.3163) = 0.0103", 640, graph="7"),
    ], "Two more from the book. Example 9.18: a consumer group suspects 30 percent of households have three cell phones. A company thinks it is not 30. A survey of 150 households found 43. Not equal, so two-tailed. The level of significance is not given, so use 0.05. "
       "p-hat is 43 over 150, 0.2867, z is negative 0.356, and the two-tailed p-value is 0.7216. That is greater than 0.05, so fail to reject. Not sufficient evidence the proportion is not 30 percent. "
       "Example 9.19: the flea shampoo poem. The new shampoo should kill more than 25 percent. 17 of 42 fleas were killed, p-hat 0.4048. z is 2.3163. Right-tailed p-value 0.0103. Alpha is 0.01. The p-value is just above alpha, so fail to reject. "
       "The book makes the point that this is a close call. A p-value just above alpha should lead to more testing, not to a firm claim. "
       "The likely mistake is rounding 0.0103 to 0.01 and calling them equal. Compare the digits."))

    # Try Its 9.17-9.19
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.17, 9.18, and 9.19 · 6 minutes", "Run the whole test"),
        card("TRY IT 9.17 · THE ZOO", (
            line("A teacher believes 85% of the class wants to go to the zoo. Test if it is the <b>same or different</b>. 39 of 50 say yes. α = 0.01.", 17, MUTED, top=10)
            + answer("Two-tailed. " + s.m(r"\hat{p}=0.78,\ z=" + f(T917["z"], 3)), 19, top=12, fragment=0)
            + answer("p-value = " + f(T917["p"]) + " &gt; 0.01.", 19, top=8, fragment=1)
            + answer("Fail to reject. Not enough evidence that the percentage differs from 85%.", 18, top=8, fragment=1)
        ), 64, 150, 360, 440),
        card("TRY IT 9.18 · CELL PHONES", (
            line("Marketers believe 92% of adults own a cell phone. A manufacturer thinks it is <b>lower</b>. 174 of 200 surveyed do. α = 0.05.", 17, MUTED, top=10)
            + answer("Left-tailed. " + s.m(r"\hat{p}=0.87,\ z=" + f(T918["z"], 3)), 19, top=12, fragment=2)
            + answer("p-value = " + f(T918["p"]) + " &lt; 0.05.", 19, top=8, fragment=3)
            + answer("Reject " + H0 + ". Sufficient evidence the percentage is lower than 92%.", 18, top=8, fragment=3)
        ), 460, 150, 360, 440),
        card("TRY IT 9.19 · CAR SOAP", (
            line("A soap removes 30% of stains. With a new compound it washes out 20 of 50. Is it <b>beneficial</b>? α = 0.01.", 17, MUTED, top=10)
            + answer("Right-tailed. " + s.m(r"\hat{p}=0.40,\ z=" + f(T919["z"], 3)), 19, top=12, fragment=4)
            + answer("p-value = " + f(T919["p"]) + " &gt; 0.01.", 19, top=8, fragment=5)
            + answer("Fail to reject. Not enough evidence the new compound helps.", 18, top=8, fragment=5)
        ), 856, 150, 360, 440),
        note_line("Each takes four steps: tail, z, p-value, decision in words. Check " + s.m(r"nq_0") + " in 9.17: 50 × 0.15 = 7.5, just over 5.", 610, size=18),
    ], "Three Try Its, six minutes total. Let them work, then click. "
       "Try It 9.17: the teacher believes 85 percent. Same or different is two-tailed. 39 of 50 is 0.78. z is negative 1.386, the two-tailed p-value is 0.1657, which is greater than 0.01, so fail to reject. Note n times q-naught is 50 times 0.15, which is 7.5, just over 5, so the normal curve is acceptable. "
       "Try It 9.18: the manufacturer thinks the percentage is lower, so left-tailed. 174 over 200 is 0.87. z is negative 2.606, p-value 0.0046, less than 0.05, so reject. Sufficient evidence that fewer than 92 percent own a cell phone. "
       "Try It 9.19: the new compound is beneficial if the rate is more than 30 percent, so right-tailed. 20 over 50 is 0.40, z is 1.543, p-value 0.0614. That is above 0.01, so fail to reject. The sample proportion 40 percent is higher than 30 percent, but not by enough at the 1 percent level. "
       "The likely mistake on 9.19 is rejecting because the sample showed an improvement. Compare the p-value with alpha."))

    out.append(b.quick("One proportion, the whole test", [
        ("The alternative is " + s.m(r"p < 0.30") + ". The test is",
         [("A", "Left-tailed"), ("B", "Right-tailed"), ("C", "Two-tailed")], "A",
         "Less than puts the area on the left."),
        ("The standard error in z uses",
         [("A", "p-hat"), ("B", "p0, the null value"), ("C", "The sample size only")], "B",
         "The test assumes " + H0 + " is true."),
        ("The p-value is 0.0247. α = 0.01. The decision is",
         [("A", "Reject " + H0), ("B", "Fail to reject " + H0), ("C", "Accept " + H0)], "B",
         "0.0247 is greater than 0.01."),
    ], "Answers: 1A, 2B, 3B. A less-than alternative is left-tailed. The standard error in a test uses the null value p-naught. The p-value 0.0247 is bigger than alpha 0.01, so fail to reject. "
       "The sleep apnea problem again. Homework is OpenStax 9.5, items 80, 83, 84, 98 through 100, 104, 105, and 107 through 111."))

    out.append(u.closing(
        "Before you leave",
        "One proportion, five steps",
        [
            "The alternative picks the tail. The null keeps the equal sign (WAMAP uses =).",
            "z uses " + s.m(r"p_0") + " in the standard error. Check " + s.m(r"np_0") + " and " + s.m(r"nq_0") + " above 5.",
            "p-value ≤ α: reject " + H0 + ". p-value &gt; α: fail to reject " + H0 + ".",
        ],
        ("10.3 Two proportions", "Compare two groups with a pooled proportion."),
        "Homework: OpenStax 9.5, items 80, 83, 84, 98–100, 104, 105, and 107–111. The other 9.5 problems are for means, in Unit 8.",
        "The Desmos lines on the slides give each p-value in one command. The class graph is the same test in one place: switch between one and two proportions, pick the tail, and the curve shades the p-value. It is preloaded with the test and book numbers. "
        "The other section 9.5 homework items are tests for a mean, and they belong with Unit 8.",
        graph="7",
    ))
    return out


# ---------------------------------------------------------------- 10.3

MONO = '<span style="font-family:Menlo, Consolas, monospace;">'


def diff_bell(left, top, width, height, res, tail, heading="THE CURVE UNDER H0 · CENTER 0", label=None, label_size=16):
    """The sampling distribution of p-hat 1 minus p-hat 2 when H0 is true."""
    cut = abs(res["diff"]) if tail == "t" else res["diff"]
    pv = res.get("pk", res["p"])
    shown = label if label is not None else f(pv / 2 if tail == "t" else pv)
    return tail_bell(
        left, top, width, height, heading, 0, res["se"], tail, cut,
        [(0, "0"), (res["diff"], f(res["diff"], 4))], label=shown, label_size=label_size, label_gap=70,
    )


def slides_103():
    out = []

    out.append(s.opening(
        "Two groups,<br>one comparison",
        "Is the difference between two sample proportions real, or just chance?",
        "SECTION 10.3",
        tail_bell(
            740, 140, 480, 400, "DIFFERENCE OF TWO PROPORTIONS · UNDER H0", 0, 1, "l", -1.9,
            [(0, "0"), (-1.9, "sample")], label="p-value", label_size=16, label_gap=60,
        ),
        "Say: Section 9.5 tested one proportion against a number. Section 10.3 compares two groups. The null says the two population proportions are the same, so the difference is zero, and the bell curve is centered at zero. "
        "We take the difference of the two sample proportions, turn it into a z-score, and find the area in the tail for the alternative. Everything else is the same as today's first half: tail, p-value, decision, conclusion in words. "
        "The new pieces are the pooled proportion, the new conditions, and being careful about which group is group 1. "
        "The likely mistake is treating the two samples as one group, or comparing them with a one-proportion test.",
        unit_line=UNIT,
    ))

    out.append(b.section([
        b.backdrop(),
        head("Which test?", "Count the groups, then count means or proportions", 36),
        card("ONE GROUP", (
            line("A claim about one population value.", 19, MUTED, top=10)
            + line("<b>z-test for a population proportion</b>", 22, top=12)
            + line("Data: x successes in n. Example: 64 of 379 voters.", 18, MUTED, top=8)
            + line("Test: 1-PropZTest. That was 9.5.", 18, TEAL, top=12, weight=650)
        ), 64, 140, 370, 295),
        card("TWO GROUPS, PROPORTIONS", (
            line("Compare two independent groups, each with a count of successes.", 19, MUTED, top=10)
            + line("<b>z-test for the difference between two population proportions</b>", 21, top=12)
            + line("Data: " + s.m(r"x_1/n_1") + " and " + s.m(r"x_2/n_2") + ".", 18, MUTED, top=8)
            + line("Test: 2-PropZTest. This is 10.3.", 18, TEAL, top=12, weight=650)
        ), 454, 140, 370, 295),
        card("MEANS", (
            line("The data are measurements, with a mean and a standard deviation.", 19, MUTED, top=10)
            + line("<b>t-tests</b> for one mean, two independent means, or two dependent means", 21, top=12)
            + line("Unit 8 and section 10.1.", 18, TEAL, top=12, weight=650)
        ), 844, 140, 372, 295),
        card("CHAPTER TEST, QUESTION 7", (
            line("Are couples that live together before they marry <b>less likely</b> to be divorced within five years than couples that live apart? 229 of 689 divorced, and 178 of 426.", 19, top=0)
            + answer("Two groups, each a count out of its own sample: <b>z-test for the difference between two population proportions</b>.", 19, top=10, fragment=0)
        ), 64, 455, 1152, 170),
    ], "Before computing anything, choose the test. One group compared with a number: a one-proportion z-test. Two independent groups, each with a count of successes out of its own sample size: the two-proportion z-test. Data that are measurements with a mean and standard deviation: a t-test. "
       "Chapter test question 7 is a good example. Couples who lived together before marriage versus couples who lived apart. Two groups, each a count of divorces out of its own total. Click: z-test for the difference between two population proportions. "
       "The WAMAP menu for that question has five choices, including the two-means t-tests. The answer is the proportion one. "
       "The likely mistake is picking the one-proportion z-test because the data are counts. Two groups need two samples."))

    out.append(b.section([
        b.backdrop(),
        head("The hypotheses", "The null says the two proportions are equal", 38),
        card("SET UP", (
            line("Name the groups: subscript 1 for the first, 2 for the second. The order matters for the tail.", 19, MUTED, top=10)
            + line(H0 + ": " + s.m(r"p_1 = p_2") + " &nbsp; (always the equal sign)", 24, top=14)
            + line(HA + ": " + s.m(r"p_1 < p_2") + " &nbsp; left-tailed", 24, top=10)
            + line(HA + ": " + s.m(r"p_1 > p_2") + " &nbsp; right-tailed", 24, top=6)
            + line(HA + ": " + s.m(r"p_1 \ne p_2") + " &nbsp; two-tailed", 24, top=6)
        ), 64, 140, 560, 400),
        card("TWO WAYS TO WRITE IT", (
            line("The book writes the null as a difference.", 19, MUTED, top=10)
            + line(H0 + ": " + s.m(r"p_1-p_2=0") + " &nbsp; " + HA + ": " + s.m(r"p_1-p_2<0"), 21, top=10)
            + line("That says the same thing as " + s.m(r"p_1=p_2") + ". The WAMAP menu shows the form " + s.m(r"p_1=p_2") + ".", 19, top=12)
            + line("Which group is group 1 decides the sign of the difference.", 19, TEAL, top=14, weight=650)
        ), 656, 140, 560, 400),
        note_line("Read the question: \"less likely\" for group 1 means " + s.m(r"p_1<p_2") + ". Say who group 1 is before you write " + HA + ".", 565, size=21, color="#1c242c"),
    ], "The null hypothesis for two proportions says the two population proportions are equal. The alternative says less than, greater than, or not equal, depending on the claim. "
       "The book also writes the null as the difference equals zero. It is the same statement, p1 minus p2 equals zero. The WAMAP menu uses p1 equals p2. "
       "Decide which group is group 1 and keep it consistent, because the order sets the sign of the difference. In question 7, group 1 is the couples who lived together, and the question asks if they are less likely to divorce, so the alternative is p1 less than p2. "
       "The likely mistake is reversing the groups after writing the hypotheses. If the groups switch, a less-than becomes a greater-than."))

    out.append(b.section([
        b.backdrop(),
        head("Conditions and the pooled proportion", "When the null is true, pool the two samples", 36),
        card("CHECK FIRST", (
            line("Two <b>independent simple random samples</b>.", 21, top=10)
            + line("At least <b>5 successes</b> and <b>5 failures</b> in each sample:", 21, top=10)
            + line(s.m(r"x_1,\ n_1-x_1,\ x_2,\ n_2-x_2\ \ge 5"), 22, top=12)
            + line("Each population should be at least 10 to 20 times the size of its sample.", 18, MUTED, top=12)
        ), 64, 140, 560, 330),
        card("THE POOLED PROPORTION", (
            line(s.m(r"p_c=\dfrac{x_1+x_2}{n_1+n_2}"), 28, top=6)
            + line("The null says both groups share one proportion. The best estimate of it uses all the data.", 19, MUTED, top=12)
            + line("This replaces the " + s.m(r"p_0") + " from 9.5 in the standard error.", 19, TEAL, top=12, weight=650)
        ), 656, 140, 560, 330),
        note_line("Use the counts of successes and failures, not the percentages, when you check the conditions. Keep " + s.m(r"p_c") + " unrounded in the calculator.", 500, size=20, color="#1c242c"),
    ], "The conditions are the book's for section 10.3. Simple random samples, independent of each other. At least five successes and five failures in each sample. And the populations should be much bigger than the samples. "
       "The pooled proportion combines the two samples. If the null is true, both groups have the same true proportion, so the best estimate adds the successes and divides by the total number of people. It plays the role p-naught played in 9.5. "
       "Check the conditions on the counts. A group with 3 successes fails the check. "
       "The likely mistake is averaging the two sample proportions instead of pooling the counts. When the samples are different sizes, those two numbers differ."))

    out.append(b.section([
        b.backdrop(),
        head("The test statistic", "z counts standard errors of the difference", 38),
        card("THE FORMULA", (
            line(s.m(r"\hat{p}_1=\dfrac{x_1}{n_1}\qquad \hat{p}_2=\dfrac{x_2}{n_2}"), 24, top=4)
            + line(s.m(r"z=\dfrac{\hat{p}_1-\hat{p}_2}{\sqrt{p_c(1-p_c)\left(\dfrac{1}{n_1}+\dfrac{1}{n_2}\right)}}"), 26, top=12)
            + line("The mean of the difference is 0 under " + H0 + ". The standard error is the denominator.", 19, MUTED, top=10)
        ), 64, 140, 640, 300),
        card("P-VALUE BY TAIL", (
            line("Left: " + s.m(r"P(Z<z)"), 22, top=8)
            + line("Right: " + s.m(r"P(Z>z)"), 22, top=8)
            + line("Two-tailed: " + s.m(r"2\,P(Z>|z|)"), 22, top=8)
            + line("Same as 9.5.", 18, TEAL, top=10, weight=650)
        ), 736, 140, 480, 300),
        calc_line("normaldist(0, sqrt(pc*(1-pc)*(1/n1+1/n2))).cdf(x1/n1-x2/n2)", "the left-tail area of the difference", 475, graph="7"),
        b.text_block(
            '<p style="margin:0;color:#1c242c;font-size:20px;line-height:1.35;">'
            '<span style="color:#2a6f7a;font-size:14px;font-weight:700;letter-spacing:0.12em;">TI-84</span>'
            '&nbsp;&nbsp;STAT, TESTS, 6:2-PropZTest. Enter ' + MONO + 'x1, n1, x2, n2</span>, '
            'choose p1 &ne; p2, &lt; p2, or &gt; p2, then Calculate. It shows z and the p-value.</p>',
            64, 535, 1150,
        ),
        note_line("Enter " + s.m(r"x_1/n_1") + " as group 1 and " + s.m(r"x_2/n_2") + " as group 2 in the same order as the hypotheses.", 620, size=19),
    ], "Here is the whole test statistic. The numerator is the observed difference between the two sample proportions. The denominator is the standard error of that difference, built from the pooled proportion and both sample sizes. "
       "The p-values by tail are the same ones from 9.5. In Desmos, normaldist with mean 0 and the standard error, cdf at the sample difference, gives the left-tail area. On the TI-84, 2-PropZTest takes x1, n1, x2, n2 and the tail, and gives z and the p-value. "
       "Keep group 1 in the same place in the calculator as in the hypotheses, because swapping the groups flips the sign of z and the tail. "
       "The likely mistake is entering the percentages instead of the counts."))

    e = E108
    out.append(b.section([
        b.backdrop(),
        head("Example 10.8 · hives", "A two-tailed test for a difference", 38),
        card("THE STORY", (
            line("Two medications for hives are tested for a difference in the proportions of adult patients who still had hives 30 minutes later. Use α = 0.01.", 19, MUTED, top=10)
            + line("Medication A: 20 of 200 still had hives. Medication B: 12 of 200.", 20, top=10)
            + hyp2(r"\ne", None, 24, top=16)
            + line("\"Is a difference\" gives ≠: <b>two-tailed</b>.", 19, TEAL, top=12)
        ), 64, 140, 560, 460),
        card("CHECK AND COMPUTE", (
            line("Successes 20, 12. Failures 180, 188. All at least 5.", 18, MUTED, top=10)
            + answer(s.m(r"\hat{p}_1=0.10,\ \ \hat{p}_2=0.06"), 22, top=10, fragment=0)
            + answer(s.m(r"p_c=\dfrac{20+12}{200+200}=0.08"), 22, top=8, fragment=1)
            + answer(s.m(r"\sqrt{0.08(0.92)\left(\dfrac1{200}+\dfrac1{200}\right)}=" + f(e["se"], 5)), 20, top=8, fragment=2)
            + answer(s.m(r"z=\dfrac{0.04}{" + f(e["se"], 5) + "}=" + f(e["z"], 3)), 26, top=10, fragment=3)
        ), 656, 140, 560, 460),
    ], "Example 10.8, hives. Two medications, a test for a difference, so two-tailed. Medication A: 20 of 200 still had hives. Medication B: 12 of 200. The book's wording in the solution says patients who did not react, but the data count patients who still had hives, so we use that. Alpha is 0.01. "
       "Conditions: successes 20 and 12, failures 180 and 188, all at least 5. Click through. The sample proportions are 0.10 and 0.06. The pooled proportion is 32 over 400, 0.08. The standard error is the square root of 0.08 times 0.92 times the sum of 1 over 200 and 1 over 200, about 0.0271. z is 0.04 over 0.0271, 1.474. The TI shows 1.47. "
       "The likely mistake is pooling the two proportions by averaging. Here the sizes are equal so it would work, but only by luck."))

    out.append(b.section([
        b.backdrop(),
        head("Example 10.8, continued", "p-value, decision, conclusion", 38),
        diff_bell(64, 130, 560, 340, E108, "t", "THE CURVE UNDER H0 · CENTER 0, SE 0.0271"),
        card("p-VALUE AND DECISION", (
            line("Two tails: " + s.m(r"2\,P(Z>" + f(e["z"], 3) + ")=" + f(e["p"])), 22, top=10)
            + line("0.1404 is <b>&gt;</b> " + s.m(r"\alpha=0.01") + ".", 22, top=10)
            + answer("Fail to reject " + H0 + ".", 26, top=14, fragment=0)
        ), 656, 130, 560, 220),
        card("CONCLUSION", (
            answer("At the 1% level of significance, the sample data do not show sufficient evidence of a difference in the proportions of adult patients who still had hives after 30 minutes on medication A and medication B.", 18, top=0, fragment=1)
        ), 656, 370, 560, 200),
        calc_line("2*(1-normaldist(0,1).cdf(1.4744))", "0.1404, the book's value", 600, graph="7"),
    ], "The p-value is two-tailed. z is 1.474, so the area above is about 0.0702, and doubling gives 0.1404. The graph shades 0.0702 in each tail, at plus and minus 0.04. "
       "Compare with alpha 0.01. The p-value 0.1404 is much larger, so fail to reject the null. Conclusion: not sufficient evidence of a difference between the two medications. "
       "The observed difference of 4 percentage points could easily be chance with samples this size. It does not show that the medicines work the same. "
       "The likely mistake is concluding the two medications are equally effective. Fail to reject only means not enough evidence."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 10.8 · 4 minutes", "Two valves, a difference?",
                        "Fifteen of 100 Valve A cracked under 4,500 psi. Six of 100 Valve B cracked. Test whether there is a difference in pressure tolerances at α = 0.05."),
        card("THE SETUP", (
            line("Group 1 is Valve A, group 2 is Valve B.", 20, top=10)
            + answer(hyp2(r"\ne", None, 22, top=0) + line("\"A difference\": two-tailed.", 18, TEAL, top=8), 20, top=8, fragment=0)
            + line("Check: successes 15, 6; failures 85, 94. All at least 5.", 18, MUTED, top=14)
        ), 64, 215, 520, 330),
        card("THE WORK", (
            answer(s.m(r"\hat{p}_1=0.15,\ \hat{p}_2=0.06,\ p_c=0.105"), 20, top=0, fragment=1)
            + answer(s.m(r"z=\dfrac{0.09}{" + f(T108["se"], 5) + "}=" + f(T108["z"], 3)), 24, top=10, fragment=2)
            + answer("p-value " + s.m("=" + f(T108["p"])) + " &lt; 0.05. <b>Reject</b> " + H0 + ".", 22, top=10, fragment=3)
            + answer("Sufficient evidence of a difference in the proportions of valves that crack under 4,500 psi.", 19, top=10, fragment=4)
        ), 616, 215, 600, 330),
        calc_line("2*(1-normaldist(0,1).cdf(2.076))", "0.0379", 575, graph="7"),
    ], "Try It 10.8. Four minutes. Two valves, Valve A and Valve B, 15 of 100 and 6 of 100 cracked. The book says there is a difference to test, so two-tailed, alpha 0.05. "
       "Click through. Null p1 equals p2, alternative not equal. The pooled proportion is 21 over 200, 0.105. The standard error is about 0.0434. z is 0.09 over 0.0434, 2.076. The two-tailed p-value is 0.0379. That is less than 0.05, so reject. "
       "Sufficient evidence of a difference between the proportions of valves that crack. Note the same difference of 0.09 between the sample proportions would not have been significant with smaller samples. "
       "The likely mistake is using the wrong tail. The test is two-tailed, so double."))

    e = E109
    out.append(b.section([
        b.backdrop(),
        head("Example 10.9 · seat belts", "A left-tailed test, women versus men", 36),
        card("THE STORY", (
            line("A researcher believes the proportion of women not wearing seat belts is <b>less than</b> the proportion of men not wearing seat belts. Random sample of U.S. adults. α = 0.01.", 18, MUTED, top=10)
            + line("Women: 156 of 2,169 do not wear one. Men: 183 of 2,231.", 20, top=10)
            + line("Group 1 is women, group 2 is men.", 19, TEAL, top=10, weight=650)
            + hyp2("<", None, 24, top=12)
            + line("\"Less than\" gives <: <b>left-tailed</b>.", 19, TEAL, top=10)
        ), 64, 140, 560, 470),
        card("CHECK AND COMPUTE", (
            line("Successes 156, 183. Failures 2,013, 2,048. All at least 5.", 18, MUTED, top=10)
            + answer(s.m(r"\hat{p}_1=" + f(e["p1"], 4) + r",\ \hat{p}_2=" + f(e["p2"], 4)), 21, top=10, fragment=0)
            + answer(s.m(r"p_c=\dfrac{339}{4400}=" + f(e["pc"], 4)), 22, top=8, fragment=1)
            + answer(s.m(r"\text{SE}=" + f(e["se"], 5)), 22, top=8, fragment=2)
            + answer(s.m(r"z=\dfrac{" + f(e["diff"], 5) + "}{" + f(e["se"], 5) + "}=" + f(e["z"], 3)), 26, top=10, fragment=3)
            + line("The difference is negative, so z is negative.", 18, MUTED, top=14)
        ), 656, 140, 560, 470),
    ], "Example 10.9. A study of gender differences in seat belt use. The researcher believes the proportion of women who do not wear seat belts is less than the proportion of men. Less than gives a left-tailed test. Alpha is 0.01. "
       "Say who is group 1. Women are group 1, so the alternative is p1 less than p2. If we made men group 1 it would be greater than. "
       "Women: 156 of 2169 do not wear seat belts, 0.0719. Men: 183 of 2231, 0.0820. Click through: the pooled proportion is 339 over 4400, 0.0770. The standard error is 0.0080. z is negative 0.0101 over 0.0080, negative 1.256, matching the TI in the book. "
       "The likely mistake is flipping the groups and getting a positive z in a left-tailed test."))

    out.append(b.section([
        b.backdrop(),
        head("Example 10.9, continued", "p-value, decision, conclusion", 38),
        diff_bell(64, 130, 560, 340, E109, "l", "THE CURVE UNDER H0 · CENTER 0, SE 0.0080"),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(Z<" + f(e["z"], 3) + ")=" + f(e["p"])), 22, top=10)
            + line("0.1045 is <b>&gt;</b> " + s.m(r"\alpha=0.01") + ".", 22, top=10)
            + answer("Fail to reject " + H0 + ".", 26, top=14, fragment=0)
        ), 656, 130, 560, 200),
        card("CONCLUSION", (
            answer("At the 1% level of significance, the sample data do not show sufficient evidence that the proportion of women not wearing seat belts is less than the proportion of men not wearing seat belts.", 18, top=0, fragment=1)
        ), 656, 350, 560, 200),
        calc_line("normaldist(0,1).cdf(-1.2565)", "0.1045", 600, graph="7"),
    ], "Left-tailed, so the p-value is the area to the left of z equals negative 1.2565. That is 0.1045, matching the book. "
       "Compare with alpha 0.01. 0.1045 is greater, so fail to reject. Not sufficient evidence that the proportion of women not wearing seat belts is less than the proportion of men. "
       "Notice what the sample showed: women 7.2 percent, men 8.2 percent, a difference in the direction of the claim. With over 2000 in each group, the data still do not meet the 1 percent standard. "
       "The likely mistake is concluding there is no difference. We only failed to find enough evidence for less."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 10.9 · 4 minutes", "Do men favor tea more than women?",
                        "Men: 16 of 230 favor tea. Women: 18 of 218. Is the proportion of men favoring tea more than women? Test at α = 0.01."),
        card("THE SETUP", (
            line("Group 1 is men, group 2 is women.", 20, top=10)
            + answer(hyp2(">", None, 22, top=0) + line("\"More than\": right-tailed.", 18, TEAL, top=8), 20, top=8, fragment=0)
            + line("Check: successes 16, 18; failures 214, 200. All at least 5.", 18, MUTED, top=14)
        ), 64, 215, 520, 330),
        card("THE WORK", (
            answer(s.m(r"\hat{p}_1=" + f(T109["p1"], 4) + r",\ \hat{p}_2=" + f(T109["p2"], 4)) + ", " + s.m(r"p_c=" + f(T109["pc"], 4)), 19, top=0, fragment=1)
            + answer(s.m(r"z=\dfrac{" + f(T109["diff"], 5) + "}{" + f(T109["se"], 5) + "}=" + f(T109["z"], 3)), 24, top=10, fragment=2)
            + answer("Right-tailed p-value " + s.m("=" + f(T109["p"])) + " &gt; 0.01. <b>Fail to reject</b> " + H0 + ".", 21, top=10, fragment=3)
            + answer("The sample is the wrong way for the claim: men are lower. z is negative, so the right-tail p-value is large.", 18, top=10, fragment=4)
        ), 616, 215, 600, 330),
        calc_line("1-normaldist(0,1).cdf(-0.5195)", "0.6983", 575, graph="7"),
    ], "Try It 10.9. Four minutes. The proportion of men favoring tea is more than the proportion of women favoring tea. If men are group 1, the alternative is p1 greater than p2, right-tailed. Alpha 0.01. "
       "Click through. The sample proportions are 16 over 230, 0.0696, and 18 over 218, 0.0826. So men are actually lower than women in the sample. The pooled proportion is 34 over 448, 0.0759. z is negative 0.5195, about negative 0.520. The right-tail p-value is 0.6983. Fail to reject. "
       "This is the test where the data point the wrong way. A sample that goes against the alternative gives a p-value above one half and a negative z. "
       "The likely mistake is switching the groups to make z positive. Keep the order from the hypotheses."))

    # Example 10.10 EV
    e = E1010
    out.append(b.section([
        b.backdrop(),
        head("Example 10.10 · electric vehicles", "A right-tailed test that rejects", 36),
        card("THE STORY", (
            line("A marketing firm claims the proportion of <b>younger</b> adults who own electric vehicles is <b>greater than</b> the proportion of older adults. Test at α = 0.05.", 18, MUTED, top=10)
            + line("Younger (34 or less): 10% of 1,343. Older (35 or more): 5% of 232.", 20, top=10)
            + line("Group 1 is younger adults, group 2 is older.", 19, TEAL, top=10, weight=650)
            + hyp2(">", None, 24, top=12)
            + line("\"Greater than\" gives >: <b>right-tailed</b>.", 19, TEAL, top=10)
        ), 64, 140, 560, 470),
        card("COMPUTE", (
            line("10% of 1,343 is about 135 successes. 5% of 232 is about 12.", 18, MUTED, top=10)
            + answer(s.m(r"\hat{p}_1=0.10,\ \hat{p}_2=0.05"), 21, top=10, fragment=0)
            + answer("With the percentages: " + s.m(r"z=" + f(e["z"], 3)) + ", p-value " + s.m("=" + f(e["p"])), 21, top=8, fragment=1)
            + answer("The TI-84, with counts 135 and 12: " + s.m(r"z=" + f(E1010T["z"], 3)) + ", p-value " + s.m("=" + f(E1010T["p"])), 20, top=8, fragment=2)
            + answer("Both are less than 0.05. <b>Reject</b> " + H0 + ".", 24, top=12, fragment=3)
            + line("The book prints 0.0077 and 0.0092. Rounding the counts changes the p-value a little and not the decision.", 16, MUTED, top=12)
        ), 656, 140, 560, 470),
    ], "Example 10.10, electric vehicles. The marketing firm claims the proportion of younger adults who own electric vehicles is greater than the proportion of older adults. Greater than, so right-tailed. Alpha is 0.05. "
       "The data are given as percentages: 10 percent of 1343 younger adults, 5 percent of 232 older adults. Younger adults are group 1. "
       "Click through. Using the percentages directly, z is 2.426 and the p-value is about 0.0076. The book prints 0.0077. If we convert to counts, about 135 and 12, the TI-84 gives z of 2.359 and the p-value 0.0092, and the book shows that too. "
       "In both cases the p-value is below 0.05, so reject the null. The conclusion: sufficient evidence that a larger proportion of younger adults own electric vehicles than older adults. "
       "The different p-values are a good teaching moment. They come from rounding the counts, and the decision does not change. On the test, enter what the question gives you and the answer will be close. "
       "The likely mistake is thinking the two p-values mean someone made an error."))

    out.append(b.section([
        b.backdrop(),
        head("Example 10.10, continued", "p-value, decision, conclusion", 38),
        diff_bell(64, 130, 560, 340, E1010, "r", "THE CURVE UNDER H0 · CENTER 0, SE " + f(e["se"], 5)),
        card("p-VALUE AND DECISION", (
            line("Right tail: " + s.m(r"P(Z>" + f(e["z"], 3) + ")=" + f(e["p"])), 22, top=10)
            + line("The p-value is <b>&lt;</b> " + s.m(r"\alpha=0.05") + ".", 22, top=10)
            + answer("Reject " + H0 + ".", 26, top=14, fragment=0)
        ), 656, 130, 560, 200),
        card("CONCLUSION", (
            answer("At the 5% level of significance, the sample data show sufficient evidence that a larger proportion of younger adults own electric vehicles than older adults.", 19, top=0, fragment=1)
        ), 656, 350, 560, 200),
        calc_line("1-normaldist(0,1).cdf(2.4257)", "0.0076", 600, graph="7"),
    ], "Right-tailed, so the p-value is the area to the right of z equals 2.426. About 0.0076. The graph shades the right tail beyond 0.05. "
       "The p-value is less than alpha 0.05, so reject the null. Sufficient evidence that a larger proportion of younger adults own electric vehicles. "
       "Contrast with the last two examples. There the observed difference was small compared with the standard error. Here, with 10 percent against 5 percent, the difference is 2.4 standard errors from zero in the direction of the claim. "
       "The likely mistake is saying we proved younger adults own more. A test gives evidence, not proof."))

    out.append(b.section([
        b.activity_head("Your turn · Try It 10.10 · 5 minutes", "Helmets in two regions",
                        "Northeast: 7,622 of 113,231 motorcyclists did not wear helmets. Southeast: 7,439 of 104,873. Is there a difference? α = 0.05."),
        card("THE BOOK'S QUESTIONS", (
            line("a. Two means or two proportions? &nbsp; b. Which distribution?", 19, top=6)
            + answer("Two proportions. The normal distribution, for the difference " + s.m(r"\hat{p}_1-\hat{p}_2") + ".", 19, top=6, fragment=0)
            + line("d. " + H0 + " and " + HA + "? &nbsp; e. Tails?", 19, top=12)
            + answer(H0 + ": " + s.m(r"p_1=p_2") + ", " + HA + ": " + s.m(r"p_1\ne p_2") + ". Two-tailed.", 19, top=6, fragment=1)
        ), 64, 215, 520, 330),
        card("THE REST", (
            line("f. p-value? &nbsp; g. Decision? &nbsp; h. Conclusion?", 19, top=6)
            + answer(s.m(r"\hat{p}_1=" + f(T1010["p1"], 4) + r",\ \hat{p}_2=" + f(T1010["p2"], 4) + r",\ z=" + f(T1010["z"], 3)), 19, top=6, fragment=2)
            + answer("p-value " + s.m("=" + f(T1010["p"])) + " &lt; 0.05. <b>Reject</b> " + H0 + ".", 21, top=8, fragment=3)
            + answer("Sufficient evidence of a difference in the proportions of unhelmeted motorcyclists in the two regions.", 18, top=8, fragment=4)
        ), 616, 215, 600, 330),
        note_line("The two sample proportions differ by only 0.0036. With over 100,000 in each sample the standard error is tiny, so a small gap is still significant.", 565, size=19),
    ], "Try It 10.10 has parts a to h in the book. Five minutes. The two regions, Northeast and Southeast, and is there a difference, so two-tailed with alpha 0.05. "
       "Click through. This is a test of two proportions and the distribution is normal. Null p1 equals p2, alternative p1 not equal to p2, two-tailed. The sample proportions are 0.0673 and 0.0709, z is negative 3.331, and the two-tailed p-value is 0.0009. That is less than 0.05, so reject. "
       "Sufficient evidence of a difference in the proportions of motorcyclists who did not wear helmets. "
       "A good discussion point: the difference in sample proportions is only about 0.36 percentage points, and it is still significant because the samples are enormous. Statistically significant is not always practically important. "
       "The likely mistake is only reading the sample proportions and saying they are almost equal, without comparing with the standard error."))

    # Test Q7
    q7 = Q7
    out.append(b.section([
        b.backdrop(),
        head("Test-style practice · living together before marriage", "Choose the test and the hypotheses", 34),
        card("THE PROBLEM", (
            line("Are couples that live together before they marry <b>less likely</b> to end up divorced within five years than couples that live apart before they marry?", 18, MUTED, top=10)
            + line("229 of 689 couples who lived together were divorced within five years. 178 of 426 who lived apart. α = 0.05.", 19, top=8)
            + answer("Two groups, two counts: <b>z-test for the difference between two population proportions</b>.", 19, top=10, fragment=0)
        ), 64, 140, 560, 360),
        card("THE HYPOTHESES", (
            line("Group 1 = lived together. Group 2 = lived apart.", 19, MUTED, top=10)
            + answer(hyp2("<", None, 24, top=0), 20, top=6, fragment=1)
            + line("\"Less likely\" for group 1 gives <: <b>left-tailed</b>.", 19, TEAL, top=10)
            + answer("The WAMAP menus: choose p, p, =, then &lt;.", 18, top=10, fragment=2)
        ), 656, 140, 560, 360),
        note_line("Check the conditions: successes 229 and 178, failures 460 and 248. All at least 5.", 530, size=21, color="#1c242c"),
    ], "Chapter test question 7. The study asks whether couples who live together before marriage are less likely to be divorced within five years than couples who live apart. Two groups, each a count out of its own total: the two-proportion z-test. Click to show. "
       "Group 1 is the couples who lived together. Less likely for group 1 gives the alternative p1 less than p2. Left-tailed. Click to show. "
       "In WAMAP, the two dropdowns say mu or p, then the symbol. Choose p, p, then equals for the null and less than for the alternative. The key has p, equals, p, less than. "
       "Conditions: 229 and 178 successes, 460 and 248 failures. All at least 5. "
       "The likely mistake is picking the t-test for two means. The data are divorced or not, so they are proportions."))

    out.append(b.section([
        b.backdrop(),
        head("Living together, the computation", "Pool, then standardize", 38),
        card("THE SAMPLE PROPORTIONS", (
            answer(s.m(r"\hat{p}_1=\dfrac{229}{689}=" + f(q7["p1"], 4)), 22, top=0, fragment=0)
            + answer(s.m(r"\hat{p}_2=\dfrac{178}{426}=" + f(q7["p2"], 4)), 22, top=8, fragment=0)
            + answer("The difference is " + s.m(f(q7["diff"], 5)) + ". The group that lived together is lower, which fits " + HA + ".", 19, top=12, fragment=1)
        ), 64, 140, 560, 330),
        card("POOLED PROPORTION AND z", (
            answer(s.m(r"p_c=\dfrac{229+178}{689+426}=\dfrac{407}{1115}=" + f(q7["pc"], 4)), 20, top=0, fragment=2)
            + answer(s.m(r"\text{SE}=\sqrt{" + f(q7["pc"], 4) + r"(1-" + f(q7["pc"], 4) + r")\left(\dfrac1{689}+\dfrac1{426}\right)}=" + f(q7["se"], D7)), 18, top=8, fragment=3)
            + answer(s.m(r"z=\dfrac{" + f(q7["diff"], D7) + "}{" + f(q7["se"], D7) + "}=" + f(q7["zk"], 3)), 26, top=12, fragment=4)
        ), 656, 140, 560, 330),
        calc_line("(229/689-178/426)/sqrt((407/1115)*(1-407/1115)*(1/689+1/426))", "−2.881", 500, graph="7"),
        note_line("If you used p-hat 1 and p-hat 2 in the standard error instead of the pooled proportion, z would be a little different. A test uses the pooled value.", 570, size=19),
    ], "The sample proportions: 229 over 689 is 0.3324 and 178 over 426 is 0.4178. The difference is negative 0.0854, in the direction of the alternative: the group that lived together is lower. "
       "Pooled proportion: add the successes, 229 plus 178 is 407, and the sample sizes, 689 plus 426 is 1115. 407 over 1115 is 0.3650. "
       "The standard error is the square root of 0.3650 times 0.6350 times 1 over 689 plus 1 over 426, about 0.0297. z is negative 0.0854 over 0.0297, negative 2.881. The key says negative 2.881. "
       "The Desmos line puts the whole thing in one expression so students can check without rounding. "
       "The likely mistake is rounding p-hat before dividing. Keep the full decimals and round z to three places at the end."))

    out.append(b.section([
        b.backdrop(),
        head("Living together, continued", "p-value, decision, conclusion", 38),
        diff_bell(64, 130, 560, 340, q7, "l", "THE CURVE UNDER H0 · CENTER 0, SE 0.0297"),
        card("p-VALUE AND DECISION", (
            line(s.m(r"P(Z<" + f(q7["zk"], 3) + ")=" + f(q7["pk"])), 22, top=10)
            + line("The p-value is <b>≤</b> " + s.m(r"\alpha=0.05") + ".", 22, top=10)
            + answer("Reject " + H0 + ".", 26, top=14, fragment=0)
        ), 656, 130, 560, 200),
        card("CONCLUSION", (
            answer("At α = 0.05 there is sufficient evidence that the percent of <b>all</b> couples who live together before marriage and are divorced within five years is smaller than the percent of <b>all</b> couples who live apart before marriage.", 18, top=0, fragment=1)
        ), 656, 350, 560, 230),
        calc_line("normaldist(0,1).cdf(-2.881)", "0.0020", 600, graph="7"),
    ], "Left-tailed, so the p-value is the area to the left of z equals negative 2.881. That is 0.0020. The key says 0.0020. "
       "The p-value is less than or equal to alpha, 0.05, so reject the null. In the WAMAP menu, the p-value is less than or equal to alpha. "
       "The conclusion, in words. The results are statistically significant, so there is sufficient evidence that the percent of all couples who live together before they get married and divorce within five years is smaller than the percent of all couples who live apart. All couples, not just the sample. "
       "The likely mistake is stating the conclusion about the 689 couples in the sample. We already know their divorce rate. The conclusion is about the populations."))

    out.append(b.section([
        b.backdrop(),
        head("Living together, the conclusion", "Choose the sentence that fits the decision", 36),
        *choices([
            ("A", "The results are statistically significant at α = 0.05, so there is sufficient evidence to conclude that the percent of <b>all couples</b> that live together before they get married who end up divorced within five years of marriage is <b>smaller</b> than the percent of all couples that live apart before they get married who end up divorced within five years of marriage."),
            ("B", "The results are statistically insignificant at α = 0.05, so there is <b>insufficient</b> evidence to conclude the percent of all couples that live together before they get married who end up divorced within five years of marriage is smaller than the percent of all couples that live apart."),
            ("C", "The results are statistically insignificant at α = 0.05, so there is statistically <b>significant</b> evidence to conclude that the divorce rate for all couples that live together before they get married is <b>equal</b> to the divorce rate for all couples that live apart before they get married."),
            ("D", "The results are statistically significant at α = 0.05, so there is sufficient evidence to conclude that the percent of <b>the 689 couples</b> that lived together before they got married who ended up divorced within five years of marriage is smaller than the percent of <b>the 426 couples</b> that lived apart."),
        ], 120, correct="A", step=127),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:18px;font-weight:650;line-height:1.35;">'
            'A matches \"reject\" and speaks about all couples. B and C say insignificant, which contradicts the reject. D is about the samples. We already know the sample percents. The test is about the populations.</p>',
            72, 628, 1136,
        ),
    ], "Chapter test question 7 asks for the conclusion. We rejected. So we need a significant sentence about the populations. "
       "Option A: statistically significant, sufficient evidence, percent of all couples. That matches. Click to show A. "
       "Option B says insignificant. That would follow from fail to reject, not reject. Option C also says insignificant, and then says significant evidence of equal, which is both contradictory and a conclusion we never draw. "
       "Option D is the trap. It looks like A, but it is about the 689 and 426 couples in the sample, not all couples. We know the sample proportions. They are the data, and the test is about populations. "
       "The likely mistake is picking D, because it uses the numbers from the problem."))

    out.append(b.section([
        b.backdrop(),
        head("Errors in two-proportion tests", "What went wrong if the decision is wrong?", 36),
        card("TYPE I ERROR", (
            line("Reject " + H0 + " when " + H0 + " is true.", 19, MUTED, top=10)
            + line("Conclude that couples who live together first are less likely to divorce within five years when the two divorce rates are really the same.", 20, top=12)
            + line("Probability " + s.m(r"\alpha=0.05") + ".", 19, TEAL, top=14, weight=650)
            + line("We rejected, so a Type I error is the one we could have made.", 18, MUTED, top=12)
        ), 64, 140, 560, 380),
        card("TYPE II ERROR", (
            line("Fail to reject " + H0 + " when " + H0 + " is false.", 19, MUTED, top=10)
            + line("Not find enough evidence of a difference when couples who live together first really are less likely to divorce.", 20, top=12)
            + line("Probability " + s.m(r"\beta") + ".", 19, TEAL, top=14, weight=650)
            + line("Possible only if the decision was fail to reject.", 18, MUTED, top=12)
        ), 656, 140, 560, 380),
        note_line("Two groups do not change the idea: " + H0 + " says the two proportions are equal, and a Type I error rejects that when it is true.", 550, size=20, color="#1c242c"),
    ], "The same two errors from Unit 6, now in a two-proportion test. The null says the divorce rates are equal. A Type I error: we reject the null when it is true. We conclude that couples who live together first are less likely to divorce when the rates are really the same. The probability is alpha, 0.05. "
       "A Type II error: we fail to reject the null when it is false. We find no evidence of a difference when one really exists. "
       "Our decision on question 7 was reject, so a Type I error is the one we could have made. If a test rejects, only a Type I error is possible. If it fails to reject, only a Type II. "
       "The likely mistake is thinking alpha is the probability that the null is true."))

    out.append(b.section([
        b.backdrop(),
        head("One proportion, two proportions", "What changes from 9.5 to 10.3", 38),
        card("SAME", (
            line("Hypotheses with the equal sign in " + H0 + ".", 21, top=10)
            + line("The alternative picks the tail.", 21, top=10)
            + line("The p-value is the shaded area for the tail.", 21, top=10)
            + line("p-value ≤ α: reject. Otherwise fail to reject.", 21, top=10)
            + line("The conclusion in words, about the population.", 21, top=10)
        ), 64, 140, 480, 390),
        card("DIFFERENT", (
            line("<b>Data:</b> one count " + s.m(r"x/n") + " compared with " + s.m(r"x_1/n_1") + " and " + s.m(r"x_2/n_2") + ".", 20, top=10)
            + line("<b>Null:</b> " + s.m(r"p=p_0") + " compared with " + s.m(r"p_1=p_2") + ".", 20, top=10)
            + line("<b>Standard error:</b> " + s.m(r"\sqrt{p_0q_0/n}") + " compared with the pooled " + s.m(r"\sqrt{p_c(1-p_c)(1/n_1+1/n_2)}") + ".", 20, top=10)
            + line("<b>Conditions:</b> " + s.m(r"np_0,nq_0>5") + " compared with 5 or more successes and 5 or more failures in each sample.", 20, top=10)
            + line("<b>TI-84:</b> 1-PropZTest compared with 2-PropZTest.", 20, top=10)
        ), 568, 140, 648, 390),
        note_line("Start every problem by counting the groups.", 560, size=22, color="#1c242c", weight=650),
    ], "A side-by-side summary. What stays the same: the logic. Hypotheses, tail, p-value, decision, conclusion in words. "
       "What changes: the data are two counts instead of one, the null compares the two proportions, the standard error uses the pooled proportion, the conditions apply to each sample, and the TI-84 menu changes from 5 to 6. "
       "If the problem has one sample and a number to compare with, it is 9.5. If it has two groups, it is 10.3."))

    out.append(b.quick("Two proportions, the whole test", [
        ("Group 1 is less likely than group 2. The alternative is",
         [("A", s.m(r"p_1<p_2")), ("B", s.m(r"p_1>p_2")), ("C", s.m(r"p_1\ne p_2"))], "A",
         "Less likely for group 1 puts the area on the left."),
        ("The pooled proportion combines",
         [("A", "The two sample percents"), ("B", "All the successes over all the people"), ("C", "Only group 1")], "B",
         "Add the successes and add the sample sizes."),
        ("We reject " + H0 + ". The conclusion is about",
         [("A", "Only the people in the samples"), ("B", "Neither group"), ("C", "The two populations")], "C",
         "A test is about populations."),
    ], "Answers: 1A, 2B, 3C. A less-than for group 1 is a left tail. The pooled proportion is the total successes over the total sample size. The conclusion is about the populations, not the samples. "
       "Homework is OpenStax 10.3, items 99, 100, 102, and 106 through 110, and 112."))

    out.append(u.closing(
        "Before you leave",
        "Two proportions, one pooled test",
        [
            H0 + ": " + s.m(r"p_1=p_2") + ". The alternative picks the tail, and the group order matters.",
            "Pool: " + s.m(r"p_c=\frac{x_1+x_2}{n_1+n_2}") + ", then " + s.m(r"z=\frac{\hat{p}_1-\hat{p}_2}{\text{SE}}") + ".",
            "Decide with p-value ≤ α. Say the conclusion about all of each population.",
        ],
        ("Unit 8 · Hypothesis testing for means", "One mean and two means, sections 9.5, 10.1, and 10.4."),
        "Homework: OpenStax 10.3, items 99, 100, 102, 106–110, and 112. Items 101 and 111 are for means.",
        "The Desmos lines on the slides give each p-value in one command. The class graph is the same test in one place: switch between one and two proportions, pick the tail, and the curve shades the p-value. It is preloaded with the test and book numbers. "
        "Items 103 to 105 use a p-value printed in the book that matches the left tail, so check the tail direction before trusting the book's answer.",
        graph="7",
    ))
    return out


DECKS = [
    ("9.5-one-proportion", "math117-9-5-one-proportion", "MATH 117 · 9.5 One population proportion",
     "A full z-test for one proportion, the tails, and the conclusion.", slides_95),
    ("10.3-two-proportions", "math117-10-3-two-proportions", "MATH 117 · 10.3 Two population proportions",
     "A z-test for the difference between two proportions, with the pooled proportion.", slides_103),
]


def main():
    for folder, slug, title, description, builder in DECKS:
        b.write_deck(folder, slug, title, description, builder)


if __name__ == "__main__":
    main()
