"""Unit 6, Hypothesis Testing, introduction.

OpenStax Introductory Statistics 2e, sections 9.1, 9.2, 9.3, and 9.4.
Examples and Try Its are from the book. Section 9.5 and the full tests belong to Units 7 and 8.
"""

import math

import build_2_2_to_2_7 as b
import build_6 as s

UNIT = "Unit 6 · Hypothesis testing, introduction"

# The class graphs for 9.3 and 9.4 are not saved yet. Run M117.build("9.3") and
# M117.build("9.4") from desmos_graphs.js, save each graph, and paste the URL here.
# While the URL says PLACEHOLDER the decks show a marked placeholder card, not a link.
b.GRAPHS["9.3"] = "https://www.desmos.com/calculator/1riykbboce"
b.GRAPHS["9.4"] = "https://www.desmos.com/calculator/ndi1fog5fy"

H0 = s.m(r"H_0")
HA = s.m(r"H_a")
LABEL = "color:#2a6f7a;font-size:15px;font-weight:700;letter-spacing:0.12em;"


def is_live(graph):
    return graph in b.GRAPHS and "PLACEHOLDER" not in b.GRAPHS[graph]


def calc_line(command, how, top, graph=None):
    tag = '<span style="color:#2a6f7a;font-size:14px;font-weight:700;letter-spacing:0.12em;">DESMOS{}</span>'
    if graph and is_live(graph):
        label = '<a href="' + b.GRAPHS[graph] + '" target="_blank" style="text-decoration:none;">' + tag.format(" ↗") + '</a>'
    else:
        label = tag.format("")
    return b.text_block(
        '<p style="margin:0;color:#1c242c;font-size:20px;line-height:1.35;">'
        + label
        + '&nbsp;&nbsp;<span style="font-family:Menlo, Consolas, monospace;">' + command + '</span>'
        '&nbsp;&nbsp;<span style="color:#5d6670;">' + how + '</span></p>',
        64, top, 1160,
    )


def card(label, inner, left, top, width, height, fragment=None):
    frag = ""
    body = (
        f'<p style="margin:0;{LABEL}">{label}</p>' if label else ""
    ) + inner
    html = b.card_shell(body, height)
    if fragment is not None:
        html = f'<div class="fragment" data-fragment-index="{fragment}">{html}</div>'
    return b.text_block(html, left, top, width)


def line(text, size=22, color="#1c242c", top=10, weight=None):
    w = f"font-weight:{weight};" if weight else ""
    return f'<p style="margin:{top}px 0 0;color:{color};font-size:{size}px;line-height:1.35;{w}">{text}</p>'


def answer(text, size=24, top=12, fragment=0):
    return (
        f'<p class="fragment" data-fragment-index="{fragment}" style="margin:{top}px 0 0;'
        f'color:#2a6f7a;font-size:{size}px;font-weight:650;line-height:1.35;">{text}</p>'
    )


def head(kick, ttl, size=40):
    return b.text_block(b.kicker(kick) + b.title(ttl, size), 64, 24, 1150)


def closing(kicker_text, heading, lines, nxt, practice, notes, graph=None):
    """Like b.closing. A graph with no saved URL gets a marked placeholder card."""
    if graph is None or is_live(graph):
        return b.closing(kicker_text, heading, lines, nxt, practice, notes, graph=graph)
    body = "".join(
        f'<p style="margin:0 0 14px;color:#1c242c;font-size:26px;line-height:1.35;">{x}</p>' for x in lines
    )
    placeholder = b.text_block(
        '<div style="background:#ffffff;border:2px dashed #2a6f7a;border-radius:18px;padding:18px 22px;'
        'height:190px;box-sizing:border-box;">'
        f'<p style="margin:0;{LABEL}">CLASS GRAPH · PLACEHOLDER</p>'
        '<p style="margin:10px 0 0;color:#1c242c;font-size:20px;line-height:1.3;">'
        'The Desmos class graph for this section is not saved yet. No link on this slide.</p>'
        '</div>',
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
    ], notes + " PLACEHOLDER: the Desmos class graph for this section is not saved yet. "
       "Build it with M117.build in slides/desmos_graphs.js, save it in the instructor account, "
       "and put the URL in build_9.py.")


# ---------------------------------------------------------------- 9.1

def slides_91():
    out = []
    out.append(s.opening(
        "Two claims, one decision",
        "The null hypothesis is the status quo.<br>The alternative is what the researcher tries to show.",
        "SECTION 9.1",
        b.text_block(
            b.card_shell(
                f'<p style="margin:0;{LABEL}">NULL · ' + H0 + '</p>'
                + line("No difference. The status quo. It always holds the equal sign.", 22)
                + line(s.m(r"\mu \le 15"), 28, top=14),
                200,
            )
            + '<div style="height:20px;"></div>'
            + b.card_shell(
                f'<p style="margin:0;{LABEL}">ALTERNATIVE · ' + HA + '</p>'
                + line("The claim that contradicts " + H0 + ". It never has an equal sign.", 22)
                + line(s.m(r"\mu > 15"), 28, top=14),
                200,
            ),
            760, 130, 450,
        ),
        "Say: a hypothesis test starts with two opposing statements about a population. The null hypothesis is the status quo, no difference. "
        "The alternative hypothesis is the claim we are trying to find evidence for. We collect a sample and decide whether the sample is strong enough to reject the null. "
        "Today is only the setup: writing the two hypotheses. The bread example on the slide is Example 9.9 from section 9.4, which we reach at the end of the unit. "
        "Do not compute anything yet. The likely mistake is thinking the test proves the alternative. It only says whether the evidence is enough.",
        unit_line=UNIT,
    ))
    out.append(b.section([
        b.backdrop(),
        head("The words, then the symbols", "Which symbol goes where", 40),
        card("", (
            f'<p style="margin:0;{LABEL}">' + H0 + ' ALWAYS HAS AN EQUAL SIGN</p>'
            + line("<b>=</b> &nbsp; or &nbsp; <b>≤</b> &nbsp; or &nbsp; <b>≥</b>", 30, top=12)
            + f'<p style="margin:22px 0 0;{LABEL}">' + HA + ' NEVER DOES</p>'
            + line("<b>≠</b> &nbsp; or &nbsp; <b>&gt;</b> &nbsp; or &nbsp; <b>&lt;</b>", 30, top=12)
            + line("The two statements contradict each other.", 20, "#5d6670", top=18)
        ), 64, 150, 520, 360),
        card("PAIRS THAT MATCH", (
            line(H0 + ' has = &nbsp;→&nbsp; ' + HA + ' has ≠, &gt;, or &lt;', 22, top=14)
            + line(H0 + ' has ≤ &nbsp;→&nbsp; ' + HA + ' has &gt;', 22, top=14)
            + line(H0 + ' has ≥ &nbsp;→&nbsp; ' + HA + ' has &lt;', 22, top=14)
            + line("The hypotheses are about the population parameter: μ for a mean, p for a proportion. Never x&#772; or p-hat.", 20, "#5d6670", top=20)
        ), 616, 150, 600, 360),
        b.text_block(
            '<p style="margin:0;color:#1c242c;font-size:22px;line-height:1.35;">'
            'The decision is <b>reject ' + H0 + '</b>, or <b>fail to reject ' + H0 + '</b> (also said: do not reject ' + H0 + ').</p>',
            64, 540, 1150,
        ),
    ], "Say the words before the symbols. H-naught is the null hypothesis. H-a is the alternative. The null always has an equal sign in it: equal, at most, or at least. The alternative never does: not equal, greater than, or less than. "
       "Table 9.1 and Table 9.5 pair them: an equal sign in the null goes with not equal, greater than, or less than in the alternative. At most goes with greater than. At least goes with less than. "
       "The book notes that many researchers write just an equal sign in the null, even when the alternative is greater than or less than. That is acceptable, because the decision is only to reject or not. "
       "Both hypotheses are about the population, so the symbols are mu and p, not the sample statistics. "
       "The likely mistake is putting an equal sign in the alternative, or writing x-bar in a hypothesis."))
    out.append(b.section([
        b.backdrop(),
        head("From a sentence to two hypotheses", "Three moves", 40),
        *b.three_cards([
            ("Move 1", "Name the parameter", "A mean is μ. A proportion is p."),
            ("Move 2", "Find the key words", "The claim being tested tells you the symbol in " + HA + "."),
            ("Move 3", "Write the opposite for " + H0, "Same number. The symbol has an equal sign in it."),
        ], 140, 230),
        b.text_block(b.card_shell(
            f'<p style="margin:0;{LABEL}">KEY WORDS FOR ' + HA + '</p>'
            + line("<b>&gt;</b> &nbsp; more than, greater than, higher, exceeds, increased", 21, top=10)
            + line("<b>&lt;</b> &nbsp; less than, fewer than, lower, under, reduced", 21, top=6)
            + line("<b>≠</b> &nbsp; different from, not equal, changed", 21, top=6),
            210,
        ), 72, 400, 1136),
    ], "Three moves. First name the parameter: a mean or a proportion. Second, find the words that say what the researcher wants to show. More than, greater than, higher: that is a greater-than symbol in the alternative. Fewer than, less than, lower: a less-than symbol. Different from or changed: not equal. "
       "Third, write the null as the opposite, with the same number and an equal sign in it. "
       "The likely mistake is putting the claim in the null by default. Sometimes the claim is the null, as with a company that says the mean is exactly 66, so read the words before you write."))
    out.append(b.section([
        b.backdrop(),
        head("Example 9.1 and Example 9.4", "Two proportions, tested for more", 38),
        card("EXAMPLE 9.1 · SANTA CLARA COUNTY", (
            line("More than 30% of registered voters voted in the primary election.", 20, "#5d6670", top=10)
            + line(H0 + ': ' + s.m(r"p \le 0.30"), 28, top=16)
            + line(HA + ': ' + s.m(r"p > 0.30"), 28, top=8)
            + line("The book writes p &gt; .30 as 30. Use 0.30.", 17, "#5d6670", top=14)
        ), 64, 140, 560, 330),
        card("EXAMPLE 9.4 · ADVANCED PLACEMENT EXAMS", (
            line("Test if the share of U.S. students who take AP exams is more than 6.6%.", 20, "#5d6670", top=10)
            + line(H0 + ': ' + s.m(r"p \le 0.066"), 28, top=16)
            + line(HA + ': ' + s.m(r"p > 0.066"), 28, top=8)
            + line("6.6% is the number. As a proportion it is 0.066.", 17, "#5d6670", top=14)
        ), 656, 140, 560, 330),
        b.text_block(
            line("Both say \"more than,\" so " + HA + " has &gt;. The null gets ≤ and the same number.", 22),
            64, 500, 1150,
        ),
    ], "Example 9.1: more than 30 percent of registered voters voted. The proportion is p, and more than is greater than, so the alternative is p greater than 0.30. The null is p at most 0.30. "
       "Example 9.4: the share of U.S. students who take AP exams is more than 6.6 percent. Convert the percent to a proportion, 0.066. The alternative is p greater than 0.066, the null is p at most 0.066. "
       "The book prints the first alternative with a typo, p greater than 30. Write 0.30. "
       "The likely mistake is writing the percent, 6.6, instead of the proportion, 0.066."))
    out.append(b.section([
        b.backdrop(),
        head("Example 9.2 and Example 9.3", "Not equal, and less than", 40),
        card("EXAMPLE 9.2 · COLLEGE GPA", (
            line("Is the mean GPA of American college students <b>different from</b> 2.0?", 20, "#5d6670", top=10)
            + line(H0 + ': ' + s.m(r"\mu = 2.0"), 28, top=16)
            + line(HA + ': ' + s.m(r"\mu \ne 2.0"), 28, top=8)
        ), 64, 140, 560, 300),
        card("EXAMPLE 9.3 · YEARS TO GRADUATE", (
            line("Do college students take <b>less than</b> five years to graduate, on average?", 20, "#5d6670", top=10)
            + line(H0 + ': ' + s.m(r"\mu \ge 5"), 28, top=16)
            + line(HA + ': ' + s.m(r"\mu < 5"), 28, top=8)
        ), 656, 140, 560, 300),
        b.text_block(
            line("\"Different from\" is ≠. \"Less than\" is &lt;, and the null takes ≥.", 22),
            64, 480, 1150,
        ),
    ], "Example 9.2: is the mean GPA different from 2.0. Different from is not equal, so the alternative is mu not equal to 2.0, and the null is mu equal to 2.0. "
       "Example 9.3: do students take less than five years. Less than is the alternative, mu less than 5. The null is mu at least 5. "
       "The likely mistake is picking the wrong direction for the null. It is the opposite of the alternative, with the equal sign."))
    out.append(b.section([
        b.backdrop(),
        head("Which form to write", "Two ways to write " + H0, 40),
        card("THE FORM THE TEST USES · =", (
            line("Example 9.1, more than 30% voted:", 18, "#5d6670", top=10)
            + line(H0 + ': ' + s.m(r"p = 0.30") + " &nbsp;&nbsp; " + HA + ': ' + s.m(r"p > 0.30"), 24, top=6)
            + line("Example 9.3, less than five years:", 18, "#5d6670", top=18)
            + line(H0 + ': ' + s.m(r"\mu = 5") + " &nbsp;&nbsp; " + HA + ': ' + s.m(r"\mu < 5"), 24, top=6)
            + line("The test runs from the null value, 0.30 or 5. Write " + H0 + " with the = sign.", 19, "#2a6f7a", top=18, weight=650)
        ), 64, 140, 560, 370),
        card("THE BOOK FORM · ≤ OR ≥", (
            line("Example 9.1, more than 30% voted:", 18, "#5d6670", top=10)
            + line(H0 + ': ' + s.m(r"p \le 0.30") + " &nbsp;&nbsp; " + HA + ': ' + s.m(r"p > 0.30"), 24, top=6)
            + line("Example 9.3, less than five years:", 18, "#5d6670", top=18)
            + line(H0 + ': ' + s.m(r"\mu \ge 5") + " &nbsp;&nbsp; " + HA + ': ' + s.m(r"\mu < 5"), 24, top=6)
            + line("Equivalent. Same " + HA + ", same number, same decision.", 19, "#2a6f7a", top=18, weight=650)
        ), 656, 140, 560, 370),
        b.text_block(
            line("Either form is correct. In the book form, &gt; goes with ≤ and &lt; goes with ≥.", 22, top=0),
            64, 545, 1150,
        ),
    ], "Two ways to write the null, and both are right. The form the test actually uses is the equal sign, because the curve is centered at the null value, 0.30 in Example 9.1 and 5 in Example 9.3. "
       "The book writes the null with at most or at least, so that the two hypotheses cover every possibility. That is the equivalent book form. "
       "Left card: equal sign. Right card: at most for a greater-than alternative, at least for a less-than alternative. The alternative is the same in both, the number is the same, and so is the decision. "
       "The likely mistake is changing the alternative, or the number, when switching forms. Only the sign in the null changes."))
    out.append(b.section([
        b.backdrop(),
        head("The alternative names the tail", "Left-tailed, right-tailed, two-tailed", 38),
        *b.three_cards([
            (HA + " has &lt;", "Left-tailed", "The sample is rare if it falls far below the null value."),
            (HA + " has &gt;", "Right-tailed", "The sample is rare if it falls far above the null value."),
            (HA + " has ≠", "Two-tailed", "The sample is rare if it falls far from the null value on either side."),
        ], 140, 230),
        b.text_block(b.card_shell(
            f'<p style="margin:0;{LABEL}">EXAMPLE · NAME THE TEST</p>'
            + line(H0 + ': ' + s.m(r"\mu = 80") + " &nbsp;&nbsp; " + HA + ': ' + s.m(r"\mu < 80"), 26, top=10)
            + answer("Ha has &lt;, so the test is left-tailed.", 24, top=10, fragment=0),
            170,
        ), 72, 400, 1136),
        b.text_block(
            line("Read the tail from " + HA + " only. " + H0 + " has the same sign no matter the tail.", 20, "#5d6670", top=0),
            72, 590, 1136,
        ),
    ], "The alternative hypothesis names the tail of the test. Less than is left-tailed. Greater than is right-tailed. Not equal is two-tailed. "
       "Example: the null is mu equals 80 and the alternative is mu less than 80. The alternative has a less-than sign, so the test is left-tailed. Click to show the answer. "
       "Read the tail only from the alternative. The null is written with an equal sign, or at most or at least, whichever tail it is. "
       "Section 9.4 shades the tail for the p-value, and the full tests in the next units use all three. "
       "The likely mistake is reading the tail from the null."))
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.2 and Try It 9.3 · 3 minutes", "Fill in the symbols"),
        card("TRY IT 9.2 · EIGHTH GRADERS", (
            line("Test whether the mean height of eighth graders is 66 inches.", 20, "#5d6670", top=10)
            + line("a. " + H0 + ': μ __ 66', 26, top=14)
            + line("b. " + HA + ': μ __ 66', 26, top=6)
            + answer(H0 + ': μ = 66 &nbsp;&nbsp;' + HA + ': μ ≠ 66', 24, top=16, fragment=0)
        ), 64, 160, 560, 330),
        card("TRY IT 9.3 · TEACHING A LESSON", (
            line("Test if it takes fewer than 45 minutes to teach a lesson plan.", 20, "#5d6670", top=10)
            + line("a. " + H0 + ': μ __ 45', 26, top=14)
            + line("b. " + HA + ': μ __ 45', 26, top=6)
            + answer(H0 + ': μ ≥ 45 (or μ = 45) &nbsp;&nbsp;' + HA + ': μ &lt; 45', 22, top=16, fragment=1)
        ), 656, 160, 560, 330),
    ], "Two Try Its. Three minutes. Let them fill in the symbols before you click. First click shows Try It 9.2: the claim is that the mean is 66, so the null is mu equals 66 and the alternative is not equal. "
       "Second click shows Try It 9.3: fewer than 45 minutes is the alternative, mu less than 45, and the null is mu at least 45. "
       "The likely mistake on 9.2 is writing greater than or less than. Nothing in the words says which direction, so it is not equal."))
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.4 and Try It 9.1 · 3 minutes", "Proportion and a percent reduction"),
        card("TRY IT 9.4 · DRIVER'S TEST", (
            line("About 40% pass the state driver's test on the first try. Test if <b>more than</b> 40% pass.", 20, "#5d6670", top=10)
            + line("a. " + H0 + ': p __ 0.40', 26, top=14)
            + line("b. " + HA + ': p __ 0.40', 26, top=6)
            + answer(H0 + ': p ≤ 0.40 (or p = 0.40) &nbsp;&nbsp;' + HA + ': p &gt; 0.40', 22, top=16, fragment=0)
        ), 64, 160, 560, 330),
        card("TRY IT 9.1 · CHOLESTEROL", (
            line("Test whether a new medicine reduces cholesterol by 25%. μ is the mean percent reduction.", 20, "#5d6670", top=10)
            + line("State " + H0 + " and " + HA + ".", 26, top=14)
            + answer(H0 + ': μ ≤ 25 (or μ = 25) &nbsp;&nbsp;' + HA + ': μ &gt; 25', 22, top=26, fragment=1)
        ), 656, 160, 560, 330),
    ], "Try It 9.4: more than 40 percent pass, so the alternative is p greater than 0.40 and the null is p at most 0.40. "
       "Try It 9.1: the researcher wants to show the medicine reduces cholesterol by more than 25 percent, so the alternative is mu greater than 25, with mu the mean percent reduction. The null is mu at most 25. "
       "The book words this one loosely. If someone argues for not equal, say that the claim is a reduction of more than 25 percent, so the alternative has a direction. "
       "The likely mistake is writing the percent as 40 instead of 0.40 for a proportion."))
    out.append(b.section([
        b.activity_head("Your turn · 3 minutes", "When the claim is the null",
                        "A claim is made that employees at Joe's Pretty-Good Burgers work about 17 hours a week on average."),
        card("WRITE THE HYPOTHESES", (
            line("a. Name the parameter.", 22, top=10)
            + line("b. Write " + H0 + " and " + HA + ".", 22, top=8)
            + line("c. Name the tail.", 22, top=8)
            + answer("μ, the mean hours worked per week by all employees.", 20, top=16, fragment=0)
            + answer(H0 + ': μ = 17 &nbsp;&nbsp; ' + HA + ': μ ≠ 17', 24, top=8, fragment=1)
            + answer("Two-tailed.", 22, top=8, fragment=1)
        ), 64, 190, 700, 360),
        card("SAME CLAIM, A NEW STORY", (
            line("Suppose the workers say they work <b>more than</b> 17 hours a week.", 20, "#5d6670", top=10)
            + answer(H0 + ': μ = 17 (or μ ≤ 17) &nbsp;&nbsp; ' + HA + ': μ &gt; 17', 22, top=16, fragment=2)
            + answer("Right-tailed.", 22, top=8, fragment=2)
            + line("\"About 17\" and \"is 17\" say nothing about direction, so the claim is the null and " + HA + " is ≠.", 18, "#5d6670", top=18)
        ), 796, 190, 420, 360),
    ], "A claim of about 17 hours on average. Ask for the parameter first: the mean hours per week of all employees, mu. First click shows it. "
       "Second click: the claim is that the mean is 17, with no direction. A claim that holds an equal sign is the null, so the null is mu equals 17 and the alternative is mu not equal to 17. That is a two-tailed test. "
       "Third click: if the story says the workers work more than 17, the alternative is mu greater than 17, and the test is right-tailed. The null can be written as mu equals 17 or mu at most 17. "
       "The likely mistake is putting the claim in the alternative, or choosing greater than or less than when the words give no direction."))
    out.append(b.section([
        b.backdrop(),
        head("A mercury problem", "Random variable, sample mean, parameter", 36),
        *b.three_cards([
            ("Random variable", "One lake · X", "the mercury level in fish of a randomly selected Florida lake"),
            ("Sample mean", "55 lakes · x&#772;", "the mean mercury level in fish of 55 randomly selected Florida lakes. Never in a hypothesis."),
            ("Parameter", "All lakes · μ", "the mean mercury level in fish of all Florida lakes. This goes in " + H0 + " and " + HA + "."),
        ], 130, 280),
        b.text_block(b.card_shell(
            f'<p style="margin:0;{LABEL}">THE FDA ALLOWS AT MOST 1 mg/kg. IS THE MEAN HIGHER?</p>'
            + line(H0 + ': ' + s.m(r"\mu = 1") + " (book form " + s.m(r"\mu \le 1") + ") &nbsp;&nbsp; " + HA + ': ' + s.m(r"\mu > 1"), 26, top=12)
            + line("Right-tailed. The words \"of all\" mark the parameter. \"55 randomly selected\" marks the statistic.", 19, "#5d6670", top=10),
            150,
        ), 72, 440, 1136),
    ], "Here is the mercury problem from the practice set. The FDA allows at most 1 milligram per kilogram of mercury in fish. Bass were collected from 55 Florida lakes. Do the data show the mean mercury level of all Florida lakes is higher than the allowable amount? "
       "Three things to tell apart. The random variable X is the mercury level in fish of one randomly selected lake. The sample mean x-bar is the mean of the 55 lakes in the sample. The parameter mu is the mean of all Florida lakes. "
       "The hypotheses are about the parameter. The null is mu equals 1, or in the book form mu at most 1. The alternative is mu greater than 1, so the test is right-tailed. "
       "The words give it away: of all lakes is the population, 55 randomly selected lakes is the sample. "
       "The likely mistake is writing x-bar in the hypotheses, or describing the parameter as the mean of the 55 lakes."))
    out.append(b.section([
        b.backdrop(),
        head("What a decision can say", "Reject, or fail to reject", 40),
        card("IF THE SAMPLE FAVORS " + HA, (
            line("<b>Reject " + H0 + ".</b>", 28, top=14)
            + line("There is enough evidence for the alternative.", 22, "#5d6670", top=10)
        ), 64, 150, 560, 230),
        card("IF THE SAMPLE IS NOT ENOUGH", (
            line("<b>Fail to reject " + H0 + ".</b>", 28, top=14)
            + line("Also said: do not reject " + H0 + ".", 20, "#2a6f7a", top=8)
            + line("There is not enough evidence for the alternative.", 22, "#5d6670", top=10)
        ), 656, 150, 560, 230),
        b.text_block(
            line("Never say a claim is proven true or false. A test can only show strong or weak evidence.", 24, top=0),
            64, 430, 1150,
        ),
        b.text_block(
            line("Section 9.4 shows what \"enough evidence\" means. First, the two ways a decision can be wrong.", 20, "#5d6670", top=0),
            64, 520, 1150,
        ),
    ], "There are two decisions. Reject the null if the sample favors the alternative. Fail to reject, also said do not reject, if the sample is not enough. Use fail to reject and do not reject as the same decision. "
       "Notice the second one does not say the null is true. We just did not find enough evidence against it. "
       "Chapter review point 4: never state that a claim is proven true or false, because hypothesis testing is built on probability. "
       "Next is section 9.2, the errors, and then 9.4, where the evidence gets a number. "
       "The likely mistake is saying we accept the null."))
    out.append(b.quick("Read the hypotheses", [
        ("Test if the mean is <b>more than</b> 3 Mbps. The alternative is",
         [("A", "μ &gt; 3"), ("B", "μ ≤ 3"), ("C", "x&#772; &gt; 3")], "A",
         "Greater than goes in " + HA + "."),
        ("The null always has",
         [("A", "A &gt; or &lt;"), ("B", "An equal sign"), ("C", "The sample mean")], "B",
         "=, ≤, or ≥."),
        ("The sample is weak. The decision is",
         [("A", "Accept " + H0), ("B", "Reject " + H0), ("C", "Fail to reject " + H0)], "C",
         "Not enough evidence."),
    ], "Answers: 1A, 2B, 3C. Practice item 2 is the first one. The alternative is greater than, and hypotheses use mu, not x-bar. The null always has an equal sign. "
       "A weak sample means fail to reject (do not reject), never accept. Homework is OpenStax 9.1, items 62 through 65."))
    out.append(closing(
        "Before you leave",
        "Two statements that contradict",
        [
            "The null has an equal sign. The alternative never does.",
            "Hypotheses are about μ or p, the population parameter.",
            "The decision is reject " + H0 + ", or fail to reject " + H0 + " (do not reject).",
        ],
        ("9.2 Type I and Type II errors", "The two ways a decision can be wrong."),
        "Homework: OpenStax 9.1, items 62 through 65.",
        "The key words in the claim choose the symbol in the alternative. The null is the opposite, with the equal sign. "
        "Section 9.1 uses no calculator, so this deck has no class graph card.",
    ))
    return out


# ---------------------------------------------------------------- 9.2

def outcome_table(left, top, width, height):
    cell = (
        'style="background:{bg};border:1px solid #e4e1da;border-radius:14px;padding:14px 16px;"'
    )
    def c(title, body, bg):
        return (
            f'<div {cell.format(bg=bg)}>'
            f'<p style="margin:0;color:#1c242c;font-size:22px;font-weight:700;line-height:1.2;">{title}</p>'
            f'<p style="margin:6px 0 0;color:#5d6670;font-size:17px;line-height:1.3;">{body}</p></div>'
        )
    head_style = f'style="margin:0;{LABEL}text-align:center;"'
    html = (
        '<div style="display:grid;grid-template-columns:150px 1fr 1fr;gap:10px;align-items:stretch;">'
        '<div></div>'
        f'<p {head_style}>' + H0 + ' IS TRUE</p>'
        f'<p {head_style}>' + H0 + ' IS FALSE</p>'
        f'<p style="margin:0;{LABEL}align-self:center;">FAIL TO REJECT ' + H0 + '</p>'
        + c("Correct", "Kept a true null.", "#ffffff")
        + c("Type II error", "Missed a false null. Probability β.", "#fdf0e6")
        + f'<p style="margin:0;{LABEL}align-self:center;">REJECT ' + H0 + '</p>'
        + c("Type I error", "Rejected a true null. Probability α.", "#fdf0e6")
        + c("Correct", "Caught a false null. Probability 1 − β is the power.", "#e7f3f4")
        + '</div>'
    )
    return b.text_block(html, left, top, width)


def error_example(kick, ttl, h0_text, t1, t2, serious, notes, size=36):
    return b.section([
        b.backdrop(),
        head(kick, ttl, size),
        card(H0 + " IS", line(h0_text, 24, top=12), 64, 140, 1150, 120),
        card("TYPE I ERROR", line(t1, 21, top=10), 64, 280, 560, 250),
        card("TYPE II ERROR", line(t2, 21, top=10), 656, 280, 560, 250),
        b.text_block(line(serious, 22, "#2a6f7a", top=0, weight=650), 64, 565, 1150),
    ], notes)


def slides_92():
    out = []
    out.append(s.opening(
        "Two ways to be wrong",
        "A sample can mislead.<br>A test can reject a true null, or keep a false one.",
        "SECTION 9.2",
        outcome_table(740, 140, 480, 380),
        "Say: a decision from a sample can be right or wrong, and there are two different wrong answers. "
        "Reject a null that is true, that is a Type I error. Keep a null that is false, that is a Type II error. "
        "The table on the right is the book's Table 9.2. Students will see it again on the next slide. "
        "The likely mistake is mixing the two names. Type I is the one with the false alarm.",
        unit_line=UNIT,
    ))
    out.append(b.section([
        b.backdrop(),
        head("The four outcomes", "Right, wrong, wrong, right", 40),
        outcome_table(64, 140, 1150, 360),
        b.text_block(
            line("The error you fear most depends on the story. Ask what happens if each one occurs.", 22, top=0),
            64, 560, 1150,
        ),
    ], "Walk the table. Columns are the truth, which we never see. Rows are our decision. "
       "Fail to reject a true null: correct. Reject a false null: correct, and the probability of that is called the power. "
       "Reject a true null: Type I. Fail to reject, or do not reject, a false null: Type II. "
       "Read it in words: Type I is rejecting when we should not have. Type II is failing to reject when we should have. "
       "The likely mistake is memorizing the numbers instead of the words. Always say what the decision was and what the truth was."))
    out.append(b.section([
        b.backdrop(),
        head("The probabilities", "Alpha, beta, and power", 40),
        *b.three_cards([
            ("α", "P(Type I error)", "The probability of rejecting " + H0 + " when " + H0 + " is true."),
            ("β", "P(Type II error)", "The probability of failing to reject " + H0 + " when " + H0 + " is false."),
            ("Power", "1 − β", "The chance of correctly rejecting a false null. We want it close to 1."),
        ], 150, 250),
        b.text_block(
            line("α and β should be as small as possible, but they are rarely zero. A larger sample can raise the power.", 22, top=0),
            64, 440, 1150,
        ),
        b.text_block(
            line("Example: the power is 0.981. Then " + s.m(r"\beta = 1 - 0.981 = 0.019") + ".", 22, "#5d6670", top=0),
            64, 540, 1150,
        ),
    ], "Each error has a probability. Alpha is the probability of a Type I error. Beta is the probability of a Type II error. "
       "Power is 1 minus beta, the probability of correctly rejecting a false null. Practice item 17: if the power is 0.981, then beta is 0.019. "
       "Both alpha and beta should be small. You cannot make both zero. "
       "The book also says that increasing the sample size can increase the power. Say that once. "
       "The likely mistake is thinking alpha and beta add to 1. They do not. Power and beta add to 1."))
    out.append(b.section([
        b.backdrop(),
        head("Controlling the errors", "Lower α to lower the Type I risk", 40),
        *b.three_cards([
            ("Lower alpha", "Fewer Type I errors", "α is the probability of a Type I error. Choose α = 0.01 instead of 0.05 to cut that risk."),
            ("The cost", "More Type II errors", "With the same sample, a smaller α makes β larger and the power smaller."),
            ("Larger sample", "More power", "A bigger sample lowers β and raises the power. It does not change the α you choose."),
        ], 140, 250),
        b.text_block(b.card_shell(
            f'<p style="margin:0;{LABEL}">THE NULL WAS REJECTED. HOW CAN THE RISK OF THE ERROR BE REDUCED?</p>'
            + line("Rejecting can only be a Type I error.", 22, top=10)
            + answer("Choose a 0.01 significance level, not 0.05. A larger sample would not lower the Type I risk.", 22, top=8, fragment=0),
            170,
        ), 72, 420, 1136),
    ], "How to reduce each error. Alpha is the probability of a Type I error, and we choose it. A smaller alpha, 0.01 instead of 0.05, lowers the risk of a Type I error. "
       "The price is that, with the same sample, beta goes up and the power goes down. A larger sample lowers beta and raises the power, which is the point made on the previous slide. It does not change the alpha we pick. "
       "Practice question: the null was rejected, so a Type I error is possible. To reduce that risk, choose 0.01 instead of 0.05. Increasing the sample size is the tempting wrong answer. Click to show it. "
       "The likely mistake is saying a bigger sample lowers the Type I risk."))
    out.append(error_example(
        "Example 9.5 · rock climbing equipment", "Navah checks her equipment",
        "Navah's rock climbing equipment is safe.",
        "Navah thinks her equipment may not be safe when, in fact, it is safe.",
        "Navah thinks her equipment may be safe when, in fact, it is not safe.",
        "The Type II error has the greater consequence. She will go ahead and use unsafe equipment.",
        "Example 9.5. The null is that the equipment is safe. Type I: she rejects the null, so she thinks it may not be safe, when it is safe. "
        "Type II: she keeps the null, so she thinks it may be safe, when it is not. "
        "The book points out the Type II error is the one with the greater consequence here, because she will climb on unsafe equipment. "
        "The likely mistake is thinking the greater consequence is always Type I. It depends on the story.",
    ))
    out.append(error_example(
        "Example 9.6 · the accident victim", "The emergency room crew",
        "The victim of an automobile accident is alive when they arrive at the emergency room.",
        "The crew thinks the victim is dead when, in fact, the victim is alive.",
        "The crew does not know if the victim is alive when, in fact, the victim is dead.",
        "The Type I error has the greater consequence. If the crew thinks the victim is dead, they will not treat them.",
        "Example 9.6. The null is that the victim is alive. Type I is rejecting that: the crew thinks the victim is dead when alive. "
        "Type II: the crew does not know the victim is alive when the victim is dead. "
        "Here the Type I error is the serious one, because the crew will not treat a living victim. Compare with Example 9.5, where Type II was the serious one. "
        "The likely mistake is not rereading what the null says before naming the errors.",
    ))
    out.append(error_example(
        "Example 9.8 · a cure rate", "An experimental drug",
        "The cure rate is at least 75% for males with prostate cancer. As a symbol, " + s.m(r"p \ge 0.75") + ".",
        "A patient believes the cure rate is less than 75% when it actually is at least 75%.",
        "A patient believes the drug has at least a 75% cure rate when the rate is less than 75%.",
        "The Type II error is the more serious one. The patient and doctor may choose a drug that does not work well enough.",
        "Example 9.8. The null is that the cure rate is at least 75 percent. Type I: reject it, the patient thinks the rate is below 75 when it is at least 75. "
        "Type II: fail to reject it, the patient thinks the drug works at least 75 percent of the time when it works less. "
        "The book says Type II is more serious, because patients and doctors choose a treatment on that belief. "
        "The likely mistake is flipping the two sentences because of the word at least.",
    ))
    out.append(error_example(
        "Practice · food inspection", "Is the food safe?",
        "The food is safe.",
        "The sample suggests the food is not safe when it actually is safe.",
        "The sample suggests the food is safe when it actually is not safe.",
        "The Type II error is the dangerous one here. Unsafe food is judged safe.",
        "Food inspectors test samples to see if a product is safe. The null is that the food is safe. "
        "Type I rejects the null: the sample suggests the food is not safe, when it is safe. Type II keeps the null: the sample suggests the food is safe, when it is not. "
        "Read the question: the sample suggests the food is safe, but it actually is not. That keeps a false null, so it is a Type II error. "
        "The likely mistake is naming it Type I because the news is bad. Start from the null and the decision.",
    ))
    out.append(error_example(
        "Practice · the mercury problem again", "The errors in context",
        "The mean mercury level for all Florida lakes is 1 mg/kg.",
        "Reject that the mean is 1 mg/kg when the mean really is 1 mg/kg.",
        "Fail to reject that the mean is 1 mg/kg when the mean really is higher than that.",
        "Type II is a miss: the mean is higher, and the test did not show it.",
        "The mercury problem from section 9.1. The null is that the mean mercury level for all Florida lakes is 1. The alternative is that it is higher. "
        "Type I: reject that the mean is 1 when the mean really is 1. Type II: fail to reject that the mean is 1 when the mean really is higher than that, because higher is what the alternative says. "
        "Write each error as a decision plus the truth. The truth for Type II is the alternative, not just any other value. "
        "The likely mistake is picking lower or different for the truth in Type II. The alternative here is higher.",
    ))
    out.append(b.section([
        b.backdrop(),
        head("Read the conclusion", "Which error could the decision have made?", 38),
        card("A CONCLUSION OF NO DIFFERENCE", (
            line("A researcher compares the mean salaries of male and female electricians and decides, from the evidence, that there is <b>no difference</b>.", 20, "#5d6670", top=10)
            + line("The researcher could have made a ___ error.", 22, top=14)
            + answer("Type II. No difference means fail to reject " + H0 + ". If there really is a difference, that is a miss.", 22, top=14, fragment=0)
        ), 64, 140, 560, 380),
        card("THE RULE", (
            line("<b>Reject " + H0 + "</b> (found a difference or an effect)", 22, top=10)
            + line("Only a Type I error is possible.", 20, "#5d6670", top=6)
            + line("<b>Fail to reject " + H0 + "</b> (found no difference)", 22, top=18)
            + line("Only a Type II error is possible.", 20, "#5d6670", top=6)
            + line("The decision tells you which error could have happened. The truth tells you whether it did.", 19, "#2a6f7a", top=22, weight=650)
        ), 656, 140, 560, 380),
    ], "Read the conclusion first. A researcher compares mean salaries of male and female electricians and concludes there is no difference. The null is that there is no difference, so this conclusion is fail to reject. "
       "If we fail to reject, the only mistake available is a Type II error, missing a real difference. Click to show the answer. "
       "The rule on the right: reject can only be a Type I error. Fail to reject can only be a Type II error. We never see the truth, so we only say which error could have happened. "
       "The likely mistake is calling a conclusion of no difference a Type I error."))
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.5 and Try It 9.6 · 3 minutes", "Name the error, then the serious one"),
        card("TRY IT 9.5 · BLOOD CULTURES", (
            line(H0 + ": the blood cultures contain no traces of pathogen X. State the Type I and Type II errors.", 20, "#5d6670", top=10)
            + answer("Type I: conclude there are traces of pathogen X when there are none.", 22, top=16, fragment=0)
            + answer("Type II: conclude there are no traces when there are.", 22, top=8, fragment=0)
        ), 64, 160, 560, 360),
        card("TRY IT 9.6 · A PATIENT", (
            line(H0 + ": a patient is not sick. Which error has the greater consequence?", 20, "#5d6670", top=10)
            + answer("Type II: you decide the patient is not sick when the patient is sick.", 22, top=16, fragment=1)
            + answer("The patient is sent home without treatment.", 22, top=8, fragment=1)
        ), 656, 160, 560, 360),
    ], "Try It 9.5 and 9.6. Three minutes. First click: Try It 9.5. Type I rejects a true null, so you conclude there are traces of pathogen X when there are none. Type II is the opposite: conclude no traces when there are some. "
       "Second click: Try It 9.6. The null is that the patient is not sick. Type I is deciding the patient is sick when not. Type II is deciding the patient is not sick when they are. Type II is the serious one, since the patient goes without treatment. "
       "The likely mistake is naming the errors in the wrong order. Start from what the null says."))
    choices = [
        ("A", "Not to reject the null hypothesis that the percentage of adults with jobs is at least 88%, when that percentage is actually less than 88%."),
        ("B", "Not to reject the null hypothesis that the percentage is at least 88%, when the percentage is actually at least 88%."),
        ("C", "Reject the null hypothesis that the percentage is at least 88%, when the percentage is actually at least 88%."),
        ("D", "Reject the null hypothesis that the percentage is at least 88%, when that percentage is actually less than 88%."),
    ]
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.8 · 3 minutes", "Which statement is Type I, and which is Type II?",
                        "The null: the percentage of adults with jobs is at least 88%."),
        *[
            b.text_block(b.choice(letter, text), 72, 190 + i * 88, 1136)
            for i, (letter, text) in enumerate(choices)
        ],
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#2a6f7a;font-size:26px;font-weight:650;">'
            'Type I is C. Type II is A.</p>',
            72, 560, 1136,
        ),
        b.text_block(
            '<p class="fragment" data-fragment-index="0" style="margin:0;color:#5d6670;font-size:20px;line-height:1.35;">'
            'Type I rejects a true null. Type II keeps a false one. B and D are the correct decisions.</p>',
            72, 610, 1136,
        ),
    ], "Try It 9.8. Three minutes. The null is that the percentage of adults with jobs is at least 88. "
       "Type I rejects a true null: that is C, reject when the percentage is actually at least 88. Type II keeps a false null: that is A, fail to reject when the percentage is actually less than 88. "
       "B keeps a true null, correct. D rejects a false null, correct. "
       "The likely mistake is picking D for Type I because it has the words reject. Check what the truth was."))
    out.append(b.quick("Type I, Type II, power", [
        ("Reject " + H0 + " when " + H0 + " is true. This is",
         [("A", "Type I error"), ("B", "Type II error"), ("C", "The power")], "A",
         "A false alarm. Probability α."),
        ("Fail to reject " + H0 + " when " + H0 + " is false. This is",
         [("A", "Type I error"), ("B", "Type II error"), ("C", "A correct decision")], "B",
         "A miss. Probability β."),
        ("The power is 0.981. The chance of a Type II error is",
         [("A", "0.981"), ("B", "0.019"), ("C", "0.05")], "B",
         "β = 1 − power."),
    ], "Answers: 1A, 2B, 3B. A Type I error is a false alarm and goes with alpha. A Type II error is a miss and goes with beta. Power is 1 minus beta, so 1 minus 0.981 is 0.019. "
       "If they pick 0.981 they gave the power. Homework is OpenStax 9.2, items 66 through 71."))
    out.append(closing(
        "Before you leave",
        "Two errors, three probabilities",
        [
            "Type I: reject a true null. Its probability is α.",
            "Type II: fail to reject a false null. Its probability is β.",
            "The power is 1 − β. We want it high.",
        ],
        ("9.3 The distribution used", "Normal or t, for a mean or a proportion."),
        "Homework: OpenStax 9.2, items 66 through 71.",
        "Always reread the null before naming the errors. Which error is worse depends on the story. "
        "Section 9.2 uses no calculator, so this deck has no class graph card.",
    ))
    return out


# ---------------------------------------------------------------- 9.3

def slides_93():
    out = []
    se_mean = 0.5 / math.sqrt(10)
    se_prop = math.sqrt(0.42 * 0.58 / 100)
    out.append(s.opening(
        "Which distribution?",
        "The test uses a normal curve or a t curve.<br>The question and the data choose it.",
        "SECTION 9.3",
        s.bell_at(
            740, 140, 480, 400, "NORMAL OR t, CENTERED AT THE NULL VALUE",
            mean=0, sd=1, marks=[(0, "null value")], z0=-3.4, z1=3.4, label_size=16,
        ),
        "Say: before we find a p-value we need a distribution. It is centered at the value in the null hypothesis. "
        "There are only two: the normal distribution and the Student's t distribution. A mean with a known sigma uses normal. A mean with an unknown sigma uses t. A proportion uses normal. "
        "No calculations today beyond the standard deviation of that curve. "
        "The likely mistake is picking by the sample size alone. The first question is whether sigma is known.",
        unit_line=UNIT,
    ))
    out.append(b.section([
        b.backdrop(),
        head("Table 9.3", "One question, three answers", 40),
        *b.three_cards([
            ("Mean · σ known", "Normal", "Population standard deviation is given. Use σ."),
            ("Mean · σ unknown", "Student's t", "Use the sample standard deviation s. The degrees of freedom are n − 1."),
            ("Proportion", "Normal", "Mean p. Check that np and nq are both greater than 5."),
        ], 140, 270),
        b.text_block(
            line("In real life σ is rarely known, so the t test is the usual one for a mean.", 22, top=0),
            64, 450, 1150,
        ),
        b.text_block(
            line("The center of each curve is the value in " + H0 + ".", 22, "#5d6670", top=0),
            64, 510, 1150,
        ),
    ], "The book's Table 9.3. Test for a mean, population standard deviation known: normal distribution. Test for a mean, standard deviation unknown, and the sample mean approximately normal: Student's t. Test for a proportion: normal. "
       "Say that in practice sigma is rarely known, which is why the t test is the common one for means. "
       "The likely mistake is using normal because the sample is large and a standard deviation is printed. A standard deviation printed from the sample is s, not sigma."))
    out.append(b.section([
        b.backdrop(),
        head("What has to be true", "Assumptions for each test", 40),
        *b.three_cards([
            ("Normal test, mean", "Simple random sample", "The population is normal, or the sample is large. σ is known."),
            ("t test, mean", "Simple random sample", "The population is about normal, or n is large. s replaces σ."),
            ("Normal test, proportion", "Binomial setting", "np and nq both greater than 5. q = 1 − p."),
        ], 140, 270),
        b.text_block(
            line("If np is 5 or less, the normal curve does not fit. You need a larger sample.", 22, top=0),
            64, 450, 1150,
        ),
    ], "Each test needs a simple random sample. For a mean, the population is normal or the sample is large enough. For a proportion we need the binomial conditions and np and nq both greater than 5. "
       "Here the book's check is more than 5. The Unit 4 prep deck for sample proportions used at least 10 for probabilities about p-hat. In this chapter use the book's more than 5. "
       "Practice item 30: if np is less than 5, you need a larger sample before the test is valid. "
       "The likely mistake is checking only np and skipping nq."))
    out.append(b.section([
        b.backdrop(),
        head("The center and the spread", "The curve under the null", 40),
        s.bell_at(
            64, 130, 560, 330, "A MEAN · EXAMPLE 9.9 BREAD",
            mean=15, sd=se_mean, marks=[(15, "μ = 15"), (15 + se_mean, "+1 SE")], z0=-3.4, z1=3.4,
            label_size=15, label_gap=70,
        ),
        s.bell_at(
            656, 130, 560, 330, "A PROPORTION · PRACTICE 26",
            mean=0.42, sd=se_prop, marks=[(0.42, "p = 0.42"), (0.42 + se_prop, "+1 SE")], z0=-3.4, z1=3.4,
            label_size=15, label_gap=70,
        ),
        b.text_block(
            line("Mean: " + s.m(r"\mu_{\bar{x}}=\mu,\ \ \sigma_{\bar{x}}=\dfrac{\sigma}{\sqrt{n}}"), 24, top=0),
            64, 480, 560,
        ),
        b.text_block(
            line("Proportion: " + s.m(r"\mu_{\hat{p}}=p,\ \ \sigma_{\hat{p}}=\sqrt{\dfrac{pq}{n}}"), 24, top=0),
            656, 480, 560,
        ),
        calc_line("0.5/sqrt(10)", "bread: 0.1581. &nbsp; <span style=\"font-family:Menlo, Consolas, monospace;\">sqrt(0.42*0.58/100)</span> proportion: 0.0494", 600, "9.3"),
    ], "Say: under the null hypothesis, the curve is centered at the null value. For a mean, the center is mu and the standard deviation is sigma over the square root of n. That is the standard error from section 7.1. "
       "For a proportion, the center is p and the standard deviation is the square root of p times q over n, where q is 1 minus p. That is from section 7.3. "
       "Left: the bread example from section 9.4, mean 15, standard deviation 0.5 over the square root of 10, which is 0.1581. Right: Practice item 26, p = 0.42, n = 100, standard deviation 0.0494. "
       "The likely mistake is using sigma instead of sigma over the square root of n."))
    out.append(b.section([
        b.backdrop(),
        head("Practice 24, 25, and 26", "Name the distribution", 40),
        card("PRACTICE 24", (
            line("Population mean 13. Sample mean 12.8, sample standard deviation 2, n = 20. The population is normal.", 19, "#5d6670", top=10)
            + answer("t, with 19 degrees of freedom", 24, top=18, fragment=0)
            + answer("σ is not known, so use s.", 18, top=8, fragment=0)
        ), 64, 140, 360, 360),
        card("PRACTICE 25", (
            line("Population mean 25, standard deviation 5. Sample mean 24, n = 108.", 19, "#5d6670", top=10)
            + answer("Normal. SD = 5/√108 = 0.4811", 24, top=18, fragment=1)
            + answer("σ is known.", 18, top=8, fragment=1)
        ), 460, 140, 360, 360),
        card("PRACTICE 26", (
            line("42% are thought to prefer Brand A. In a test of 100 people, 39% did.", 19, "#5d6670", top=10)
            + answer("Normal. Mean 0.42, SD = √(0.42 × 0.58/100) = 0.0494", 22, top=18, fragment=2)
            + answer("np = 42 and nq = 58, both greater than 5.", 18, top=8, fragment=2)
        ), 856, 140, 360, 360),
        calc_line("5/sqrt(108)", "0.4811. &nbsp; <span style=\"font-family:Menlo, Consolas, monospace;\">sqrt(0.42*0.58/100)</span> 0.0494", 560, "9.3"),
    ], "Three items from the section 9.3 practice list. Ask the class first, then click each card. "
       "Practice 24: the standard deviation of 2 is a sample standard deviation, and n is 20, so use t with 19 degrees of freedom. "
       "Practice 25: the population standard deviation is 5, so use the normal distribution. The standard deviation of the curve is 5 divided by the square root of 108, which is 0.4811. "
       "Practice 26: a proportion. Mean 0.42. The standard deviation is the square root of 0.42 times 0.58 over 100, which is 0.0494. Check np = 42 and nq = 58. The 39 percent is the sample result, not the center. "
       "The likely mistake on 26 is centering at 0.39."))
    out.append(b.section([
        b.activity_head("Your turn · 3 minutes", "Which distribution, and why?"),
        card("A", (
            line("A study tests the mean sleep of LTCC students. n = 22, sample mean 7.24 hours, sample standard deviation 1.93. The population is about normal.", 19, "#5d6670", top=10)
            + answer("t with 21 degrees of freedom", 24, top=20, fragment=0)
        ), 64, 160, 360, 320),
        card("B", (
            line("Test whether a mean differs from 100. n = 40 and σ = 3.2 is known. The population is normal.", 19, "#5d6670", top=10)
            + answer("Normal. SD = 3.2/√40 = 0.506", 24, top=20, fragment=1)
        ), 460, 160, 360, 320),
        card("C", (
            line("Nationally 80% of adults own a car. A sample of 100 adults is used to test the same proportion in your community.", 19, "#5d6670", top=10)
            + answer("Normal. Mean 0.80, SD = 0.04", 24, top=20, fragment=2)
            + answer("np = 80 and nq = 20.", 18, top=8, fragment=2)
        ), 856, 160, 360, 320),
    ], "Three to try. A: this is homework item 72, the LTCC sleep problem. n is 22 and only s is given, so t, with 21 degrees of freedom. The book's answer choices write it as t21. "
       "B: sigma is known, so normal. The standard deviation of the curve is 3.2 over the square root of 40, which is 0.506. "
       "C: a proportion. np is 80 and nq is 20, both greater than 5. The standard deviation is the square root of 0.8 times 0.2 over 100, which is 0.04. "
       "The likely mistake on A is writing t22 instead of t21, because degrees of freedom are n minus 1."))
    out.append(b.quick("Pick the distribution", [
        ("Mean, sigma unknown, sample of 25. Use",
         [("A", "Normal"), ("B", "Student's t, df 24"), ("C", "Binomial")], "B",
         "df = n − 1 = 24."),
        ("Mean, sigma = 5 is given, n = 108. Use",
         [("A", "Normal"), ("B", "Student's t"), ("C", "Chi-square")], "A",
         "σ known gives normal."),
        ("A proportion test is allowed when",
         [("A", "n is over 30"), ("B", "np and nq are both over 5"), ("C", "p-hat is small")], "B",
         "The normal curve needs both."),
    ], "Answers: 1B, 2A, 3B. If sigma is unknown, use s and a t curve with n minus 1 degrees of freedom. If sigma is known, normal. For a proportion test, np and nq must both be greater than 5. "
       "Homework is OpenStax 9.3, item 72."))
    out.append(closing(
        "Before you leave",
        "Sigma known? Mean or proportion?",
        [
            "Mean, σ known: normal. Mean, σ unknown: t with n − 1.",
            "Proportion: normal, if np and nq are both greater than 5.",
            "The curve is centered at the null value.",
        ],
        ("9.4 The p-value", "How rare is the sample, if the null is true?"),
        "Homework: OpenStax 9.3, item 72.",
        "The two Desmos lines on the slides give the standard deviation of the curve. The class graph is the same lines in one place.",
        graph="9.3",
    ))
    return out


# ---------------------------------------------------------------- 9.4

def slides_94():
    out = []
    se_bread = 0.5 / math.sqrt(10)
    out.append(s.opening(
        "How rare is the sample?",
        "If the null is true, how likely is a sample this extreme?<br>That probability is the p-value.",
        "SECTION 9.4",
        s.bell_at(
            740, 140, 480, 400, "P-VALUE · AREA BEYOND THE SAMPLE",
            mean=0, sd=1, shade=(1.8, None), shade_label="p-value",
            marks=[(0, "null value"), (1.8, "sample")], z0=-3.4, z1=3.4, label_size=16, label_gap=60,
        ),
        "Say: the picture is an illustration, not a problem. Assume the null is true. The curve is centered at the null value. Our sample sits somewhere on it. "
        "The shaded area, the part as far out or farther, is the p-value. A small shaded area means the sample would be rare if the null were true. "
        "Today the numbers come from the section 9.4 examples. "
        "The likely mistake is reading the p-value as the probability that the null is true.",
        unit_line=UNIT,
    ))
    out.append(b.section([
        b.backdrop(),
        head("Rare events", "A rare event makes you doubt the assumption", 36),
        card("DIDI AND ALI · THE BIRTHDAY PARTY", (
            line("A basket holds 200 plastic bubbles. They were told only one holds a $100 bill. Didi pulls out one bubble, and it holds the $100 bill.", 22, top=12)
            + line("P(Didi gets the $100 bill) = " + s.m(r"1/200 = 0.005"), 26, "#1c242c", top=16, weight=650)
        ), 64, 150, 640, 330),
        card("WHAT ALI THINKS", (
            line("That is so unlikely that Ali doubts the assumption. Maybe there are more $100 bills in the basket.", 22, top=12)
            + line("The assumption is like " + H0 + ". The sample is the bubble Didi drew.", 20, "#5d6670", top=16)
        ), 736, 150, 480, 330),
        b.text_block(
            line("The sample data are real. They may contradict an assumption.", 24, top=0, weight=650),
            64, 520, 1150,
        ),
    ], "Say the story. Two friends are told there is one $100 bill in 200 bubbles. Didi draws the first bubble, and it is the $100 bill. The chance is 1 in 200, 0.005. That is so unlikely that Ali starts to doubt what they were told. "
       "A null hypothesis is an assumption like that. The sample is real data. If the sample would be very unlikely under the assumption, we doubt the assumption. "
       "The likely mistake is saying it could not have happened. A rare event is unlikely, not impossible."))
    out.append(b.section([
        b.backdrop(),
        head("The definition", "The p-value", 44),
        card("THE BOOK'S SENTENCE", (
            line("The p-value is the probability that, if the null hypothesis is true, the results from another randomly selected sample will be as extreme or more extreme than the results from the given sample.", 24, top=14)
        ), 64, 150, 700, 300),
        card("HOW TO READ IT", (
            line("<b>Small</b> p-value: the sample is unlikely under " + H0 + ". Strong evidence against " + H0 + ".", 21, top=12)
            + line("<b>Large</b> p-value: the sample is not unusual. Fail to reject " + H0 + ".", 21, top=14)
            + line("Draw a graph that shows the p-value.", 20, "#2a6f7a", top=18, weight=650)
        ), 796, 150, 420, 300),
        b.text_block(
            line("The p-value is a probability about the sample, given " + H0 + ". It is not the probability that " + H0 + " is true.", 22, "#5d6670", top=0),
            64, 490, 1150,
        ),
    ], "Read the book's sentence once. The p-value is the probability, if the null is true, of getting a sample as extreme or more extreme than the one we got. "
       "Small p-value: the sample is very unlikely if the null is true, so the evidence against the null is strong. Large p-value: the sample is not unusual, so we fail to reject. "
       "The book says to draw a graph that shows the p-value, because the test is easier to see. The shaded area depends on what the alternative says. Students will practice the three shapes in the next units. "
       "The likely mistake is the probability that the null is true. The p-value assumes the null is true."))
    out.append(b.section([
        b.backdrop(),
        head("A common misreading", "What a p-value does not say", 40),
        card("TRUE OR FALSE?", (
            line("A left-tailed test for a mean has " + H0 + ': μ = 22 and a p-value of 0.04.', 20, "#5d6670", top=10)
            + line("\"There is a 4% chance that the population mean is equal to 22.\"", 24, top=16, weight=650)
            + answer("False.", 30, top=18, fragment=0)
        ), 64, 140, 560, 340),
        card("WHAT 0.04 DOES SAY", (
            line("If " + H0 + " is true, there is a 4% chance of a sample this extreme or more extreme.", 22, top=12)
            + answer("It is a probability about the sample, given " + H0 + ". It is not the chance that " + H0 + " is true.", 21, top=16, fragment=1)
        ), 656, 140, 560, 340),
        b.text_block(
            line("The mean is either 22 or it is not. The p-value does not put a probability on that.", 22, "#5d6670", top=0),
            64, 520, 1150,
        ),
    ], "A common misreading, written as a true or false question. A left-tailed test for a mean has the null mu equals 22 and a p-value of 0.04. The statement: there is a 4 percent chance that the population mean is equal to 22. That is false. Click to show it. "
       "The p-value assumes the null is true and asks how likely a sample this extreme is. 0.04 means: if the mean is 22, a sample this extreme or more happens about 4 percent of the time. "
       "It does not tell us the probability that the mean is 22. The mean is a fixed number, either 22 or not. "
       "The likely mistake is reading the p-value as the probability that the null is true, the same one flagged on the opening slide."))
    out.append(b.section([
        b.backdrop(),
        head("Example 9.9 · the baker", "Is the mean bread height more than 15 cm?", 34),
        card("THE SETUP", (
            line(H0 + ': ' + s.m(r"\mu \le 15") + " &nbsp;&nbsp; " + HA + ': ' + s.m(r"\mu > 15"), 24, top=10)
            + line("10 loaves, sample mean 17 cm. σ = 0.5 cm is known. The heights are normal.", 19, "#5d6670", top=12)
            + line("Normal, mean 15, " + s.m(r"\dfrac{0.5}{\sqrt{10}}=0.1581"), 22, top=14)
            + line("17 is " + s.m(r"\dfrac{17-15}{0.1581}\approx 12.6") + " standard errors above 15.", 21, top=14)
        ), 64, 130, 560, 360),
        s.bell_at(
            656, 130, 560, 360, "THE CURVE UNDER " + "H0",
            mean=15, sd=se_bread, marks=[(15, "μ = 15")], z0=-3.4, z1=3.4, label_size=16,
        ),
        b.text_block(
            line("17 cm is so far to the right that it is off this picture. P(x&#772; &gt; 17) is about 0.", 22, top=0, weight=650),
            64, 520, 1150,
        ),
        calc_line("1-normaldist(15, 0.5/sqrt(10)).cdf(17)", "about 0", 600, "9.4"),
    ], "Example 9.9. The baker says his bread is more than 15 cm tall. The alternative is mu greater than 15, the null is mu at most 15. He bakes 10 loaves, the mean is 17, and sigma is known to be 0.5, so the distribution is normal. "
       "Under the null, the sample mean has mean 15 and standard deviation 0.5 over the square root of 10, which is 0.1581. 17 is about 12.6 standard errors above 15. The right-tail area, the p-value, is approximately zero. "
       "The book says that tells us it is highly unlikely that a loaf rises no more than 15 cm on average. The evidence is strongly against the null. There is sufficient evidence that the true mean height is greater than 15 cm. "
       "In Desmos, 1 minus normaldist of 15 and 0.5 over root 10, cdf at 17, is about 0. "
       "The likely mistake is the wrong tail. The alternative says greater than, so the tail is on the right."))
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.9 · 4 minutes", "Draw the p-value",
                        "σ = 1. Test the claim that the mean is greater than 12. A sample of 36 has mean 12.5."),
        s.bell_at(
            64, 190, 640, 380, "THE CURVE UNDER H0 · MEAN 12, SE 1/6",
            mean=12, sd=1 / 6, shade=(12.5, None), shade_label="p = 0.0013",
            marks=[(12, "12"), (12.5, "12.5")], z0=-3.4, z1=3.4, label_size=16,
        ),
        card("THE WORK", (
            line(H0 + ': μ ≤ 12 &nbsp;&nbsp; ' + HA + ': μ &gt; 12', 22, top=10)
            + line("SE = 1/√36 = 1/6. Sample mean 12.5.", 20, "#5d6670", top=10)
            + answer("z = (12.5 − 12)/(1/6) = 3", 22, top=14, fragment=0)
            + answer("p-value = P(x&#772; &gt; 12.5) = 0.0013", 24, top=8, fragment=0)
        ), 740, 190, 476, 380),
        calc_line("1-normaldist(12, 1/6).cdf(12.5)", "0.00135, the book's 0.0013", 610, "9.4"),
    ], "Try It 9.9. The book gives the p-value, 0.0013, and asks for the graph. We show the work too. Normal with mean 12 and standard deviation 1 over 6. The sample mean 12.5 is 3 standard errors above 12. "
       "The area to the right of 12.5 is 0.0013. The graph on the slide shades that tail. "
       "The likely mistake is shading both tails or the left tail. The alternative is greater than, so only the right tail is shaded."))
    out.append(b.section([
        b.backdrop(),
        head("The decision rule", "Compare the p-value with α", 42),
        card("α &gt; p-VALUE", (
            line("<b>Reject " + H0 + ".</b>", 30, top=12)
            + line("The results are significant. There is sufficient evidence for " + HA + ".", 21, "#5d6670", top=12)
        ), 64, 150, 560, 230),
        card("α ≤ p-VALUE", (
            line("<b>Fail to reject " + H0 + ".</b>", 30, top=12)
            + line("Also said: do not reject " + H0 + ".", 18, "#2a6f7a", top=6)
            + line("The results are not significant. There is not sufficient evidence for " + HA + ".", 21, "#5d6670", top=12)
        ), 656, 150, 560, 230),
        b.text_block(
            line("<b>If the p-value is low, the null must go. If the p-value is high, the null must fly.</b>", 24, top=0),
            64, 420, 1150,
        ),
        b.text_block(
            line("α is the preset level of significance. If none is given, use α = 0.05. \"Fail to reject\" does not mean " + H0 + " is true.", 20, "#5d6670", top=0),
            64, 500, 1150,
        ),
    ], "The rule. Alpha is the level of significance, set before the test. It is the probability of a Type I error, which links back to section 9.2. "
       "If alpha is greater than the p-value, reject the null: the results are significant. If alpha is less than or equal to the p-value, fail to reject, also said do not reject. "
       "Memory device from Example 9.10: if the p-value is low, the null must go; if the p-value is high, the null must fly. "
       "If no alpha is given, use 0.05. "
       "Fail to reject is not the same as the null is true. The sample just failed to give enough evidence. "
       "The likely mistake is comparing the wrong way around. A small p-value is the one that rejects."))
    out.append(b.section([
        b.backdrop(),
        head("Practice 36 and 38", "Compare each p-value with α", 40),
        *b.three_cards([
            ("α = 0.05 · p = 0.07", "Fail to reject", "0.07 is greater than 0.05, so α ≤ p-value."),
            ("α = 0.01 · p = 0.006", "Reject", "0.01 is greater than 0.006, so α &gt; p-value."),
            ("α = 0.01 · p = 0.0264", "Fail to reject", "0.0264 is greater than 0.01. Not significant at the 1% level."),
        ], 150, 270),
        b.text_block(
            line("Smaller p-value, stronger evidence. A p-value of 0.001 is stronger than 0.04, even though both reject at 0.05.", 22, top=0),
            64, 460, 1150,
        ),
        b.text_block(
            line("Close call: p = 0.01117 and α = 0.01. Since 0.01117 is greater than 0.01, <b>fail to reject " + H0 + "</b>.", 22, "#2a6f7a", top=0, weight=650),
            64, 540, 1150,
        ),
    ], "Three comparisons. The first two are made up to show the rule (practice item 38 asks what to do when alpha is greater than the p-value). Alpha 0.05 and p-value 0.07: alpha is smaller, so fail to reject. "
       "Alpha 0.01 and p-value 0.006: alpha is greater, so reject. "
       "The third is practice item 36: the mean age of graduate students is at most 31, the p-value is 0.0264, and the level is 1 percent. 0.0264 is greater than 0.01, so the data are not significant at the 1 percent level. "
       "The book adds: a smaller p-value gives more confidence in rejecting, even if the decision at 0.05 is the same. "
       "Close call: a p-value of 0.01117 at the 1 percent level. 0.01117 is just above 0.01, so alpha is smaller than the p-value and we fail to reject. Compare the digits, not the first look. "
       "The likely mistake is reading 0.006 as large because it has zeros."))
    out.append(b.section([
        b.activity_head("Your turn · Try It 9.10 · 3 minutes", "Interpret the result in plain words",
                        "It's a Boy Genetics Labs claims its procedures improve the chances of a boy being born."),
        card("THE TEST", (
            line(H0 + ': p = 0.50 &nbsp;&nbsp; ' + HA + ': p &gt; 0.50', 26, top=12)
            + line("α = 0.01 &nbsp;&nbsp; p-value = 0.025", 26, top=12)
            + line("Compare, decide, and write a conclusion a non-statistician can read.", 20, "#5d6670", top=16)
        ), 64, 210, 520, 300),
        card("THE ANSWER", (
            answer("The p-value 0.025 is greater than α = 0.01. Fail to reject " + H0 + " (do not reject).", 24, top=10, fragment=0)
            + answer("There is not sufficient evidence that the procedures improve the chance of having a boy.", 24, top=14, fragment=0)
        ), 620, 210, 596, 300),
    ], "Try It 9.10. Ask them to compare first. The p-value is 0.025 and alpha is 0.01. Alpha is smaller than the p-value, so fail to reject the null. "
       "The conclusion in plain words: there is not sufficient evidence that the procedure improves the chances of having a boy. Not: the procedure does not work. "
       "The likely mistake is rejecting because 0.025 looks small. Small compared to what? The answer is alpha."))
    out.append(b.quick("p-values and decisions", [
        ("α = 0.05 and the p-value is 0.03. The decision is",
         [("A", "Reject " + H0), ("B", "Fail to reject " + H0), ("C", "Accept " + H0)], "A",
         "0.05 &gt; 0.03."),
        ("The p-value is the probability of",
         [("A", "A sample this extreme or more, if " + H0 + " is true"), ("B", "That " + H0 + " is true"), ("C", "A Type II error")], "A",
         "It assumes " + H0 + " is true."),
        ("The chance of winning a game is 0.005. Michele wins. This is",
         [("A", "A common event"), ("B", "A rare event"), ("C", "Certain")], "B",
         "Very unlikely, but it happened."),
    ], "Answers: 1A, 2A, 3B. If alpha is greater than the p-value, reject. The p-value assumes the null is true. A win with probability 0.005 is a rare event, practice items 33 and 34. "
       "Homework is OpenStax 9.4, item 73. That item continues into the full test steps, which come after this intro."))
    out.append(closing(
        "Before you leave",
        "Low p-value, the null must go",
        [
            "The p-value is the probability of a sample this extreme or more, if " + H0 + " is true.",
            "α &gt; p-value: reject " + H0 + ". α ≤ p-value: fail to reject " + H0 + " (do not reject).",
            "Draw the graph, then write the conclusion in words.",
        ],
        ("Next · Full hypothesis tests", "Left, right, and two-tailed tests."),
        "Homework: OpenStax 9.4, item 73.",
        "This closes the intro. Section 9.5, the tails and the full tests, comes next. "
        "The Desmos lines on the slides compute the right-tail p-values. The class graph is those lines in one place.",
        graph="9.4",
    ))
    return out


DECKS = [
    ("9.1-hypotheses", "math117-9-1-hypotheses", "MATH 117 · 9.1 Null and alternative hypotheses",
     "The null and alternative hypotheses, and the decision.", slides_91),
    ("9.2-errors", "math117-9-2-errors", "MATH 117 · 9.2 Type I and Type II errors",
     "Two ways a decision can be wrong, and the power of a test.", slides_92),
    ("9.3-distribution", "math117-9-3-distribution", "MATH 117 · 9.3 The distribution used",
     "Normal or t, for a mean or a proportion.", slides_93),
    ("9.4-p-values", "math117-9-4-p-values", "MATH 117 · 9.4 The p-value",
     "Rare events, the p-value, and the decision.", slides_94),
]


def main():
    for folder, slug, title, description, builder in DECKS:
        b.write_deck(folder, slug, title, description, builder)


if __name__ == "__main__":
    main()
