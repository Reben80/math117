"""Build docs/units-6-8-review/index.html, the Units 6-8 click-to-reveal review for Exam 3.

Every number on the page is computed here and asserted against the instructor key
(Form 1 of units-6-8-review.docx). Run `python3 publish_site.py` afterwards; the
publish step preserves docs/units-6-8-review/.
"""

import math
import re
from pathlib import Path
from statistics import NormalDist, mean, stdev

from tdist import cdf as t_cdf

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "units-6-8-review" / "index.html"
TEMPLATE = ROOT / "docs" / "units-4-5-review" / "index.html"
Z = NormalDist()


def r(x, k):
    return f"{x:.{k}f}"


def left_p(t, df):
    return t_cdf(t, df)


def key_p(tail_area, two_sided=False):
    """Round the exact p-value to 4 decimals; two-sided doubles the exact tail first."""
    return round(2 * tail_area, 4) if two_sided else round(tail_area, 4)


def welch(m1, s1, n1, m2, s2, n2):
    v1, v2 = s1 ** 2 / n1, s2 ** 2 / n2
    se = math.sqrt(v1 + v2)
    df = (v1 + v2) ** 2 / (v1 ** 2 / (n1 - 1) + v2 ** 2 / (n2 - 1))
    return (m1 - m2) / se, df, se


def check(label, got, want):
    assert got == want, f"{label}: computed {got}, key {want}"


# ---- computations, each asserted against the key ------------------------------------

# Q5
n5, m5, s5, mu5 = 59, 2.2, 0.74, 2.4
se5 = s5 / math.sqrt(n5)
t5 = (m5 - mu5) / se5
check("Q5 t", round(t5, 3), -2.076)
p5 = key_p(left_p(t5, n5 - 1))
check("Q5 p", p5, 0.0212)

# Q6
d6 = [67, 67, 84, 69, 63, 68, 88, 76, 98, 87, 70, 99, 97]
n6, m6, s6 = len(d6), mean(d6), stdev(d6)
se6 = s6 / math.sqrt(n6)
t6 = (m6 - 75) / se6
check("Q6 t", round(t6, 3), 1.214)
p6 = key_p(1 - t_cdf(t6, n6 - 1))
check("Q6 p", p6, 0.1241)

# Q7
d7 = [1729, 1772, 1686, 1570, 1729, 1589, 1652, 1758, 1699, 1901, 1800, 1768, 2004, 1676, 1996, 1973]
n7, m7, s7 = len(d7), mean(d7), stdev(d7)
se7 = s7 / math.sqrt(n7)
t7 = (m7 - 1740) / se7
check("Q7 t", round(t7, 3), 0.851)
p7_exact = 2 * (1 - t_cdf(abs(t7), n7 - 1))
p7 = key_p(1 - t_cdf(abs(t7), n7 - 1), two_sided=True)
check("Q7 p", p7, 0.4081)
assert abs(100 * p7_exact - 40.80700846) < 1e-7, p7_exact
lo7, hi7 = 1740 - (m7 - 1740), m7
check("Q7 cutoffs", (round(lo7), round(hi7)), (1711, 1769))

# Q8
x8, n8, p0_8 = 45, 86, 0.6
ph8 = x8 / n8
se8 = math.sqrt(p0_8 * (1 - p0_8) / n8)
z8 = (ph8 - p0_8) / se8
check("Q8 z", round(z8, 3), -1.453)
p8 = key_p(Z.cdf(z8))
check("Q8 p", p8, 0.0731)
check("Q8 phat", round(100 * ph8), 52)

# Q10
alone = [76, 71, 76, 83, 87, 77, 77, 83]
room = [76, 76, 78, 88, 97, 83, 78, 84]
d10 = [a - c for a, c in zip(alone, room)]
n10, m10, s10 = len(d10), mean(d10), stdev(d10)
se10 = s10 / math.sqrt(n10)
t10 = m10 / se10
check("Q10 |t|", round(abs(t10), 3), 3.147)
assert t10 < 0
p10 = key_p(left_p(t10, n10 - 1))
check("Q10 p", p10, 0.0081)

# Q11
bro = [9, 14, 12, 14, 3, 14, 8, 7, 6, 9, 4]
sis = [5, 8, 13, 15, 15, 5, 6, 15, 13, 19]
t11, df11, se11 = welch(mean(bro), stdev(bro), len(bro), mean(sis), stdev(sis), len(sis))
check("Q11 t", round(t11, 3), -1.164)
p11 = key_p(left_p(t11, df11))
check("Q11 p", p11, 0.1302)

# Q12
t12, df12, se12 = welch(7.4, 1.4, 50, 7, 1.8, 40)
check("Q12 t", round(t12, 3), 1.154)
p12 = key_p(1 - t_cdf(t12, df12))
check("Q12 p", p12, 0.1262)

# Q13: the key (and the question's "Not Pooled" note) uses the unpooled standard error.
x1, n1, x2, n2 = 379, 619, 514, 797
p1, p2 = x1 / n1, x2 / n2
se13 = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
z13 = (p1 - p2) / se13
check("Q13 z", round(z13, 3), -1.260)
p13 = key_p(Z.cdf(z13))
check("Q13 p", p13, 0.1038)
pool = (x1 + x2) / (n1 + n2)
sep13 = math.sqrt(pool * (1 - pool) * (1 / n1 + 1 / n2))
z13p = (p1 - p2) / sep13
p13p = key_p(Z.cdf(z13p))
check("Q13 pooled z", round(z13p, 3), -1.262)
check("Q13 pooled p", p13p, 0.1034)
check("Q13 diff pct", round(100 * (p2 - p1), 1), 3.3)

# Q12 interpretation size
check("Q12 diff", round(7.4 - 7, 1), 0.4)

# ---- page -------------------------------------------------------------------------------


def fill(text, **kw):
    for k, v in kw.items():
        text = text.replace(f"«{k}»", str(v))
    assert "«" not in text, text
    return text


def q(n, sect, prompt, hint, answer, pts=""):
    pts_html = f' <span class="tag pts">{pts}</span>' if pts else ""
    hint_html = f'\n<p class="hint">Desmos: {hint}</p>' if hint else ""
    return (
        f'<article class="q" id="q{n}">\n  <header>\n'
        f'    <p class="qnum">Question {n}{pts_html}</p>\n'
        f'    <p class="sect">Section {sect}</p>\n  </header>\n'
        f'  <div class="prompt">{prompt}{hint_html}</div>\n'
        f'  <details class="ans">\n    <summary>Show answer</summary>\n'
        f'    <div class="ans-body">{answer}\n'
        f'      <p class="sect-line"><em>Section.</em> {sect}</p>\n'
        f'    </div>\n  </details>\n</article>\n'
    )


def steps(items):
    return "<ol>\n" + "\n".join(f"<li>{i}</li>" for i in items) + "\n</ol>"


items = []

# 1
items.append(q(
    1, "9.1",
    "True/False: a police officer wants to find out whether the average speed of motorists on a "
    "highway with a speed limit of 55&nbsp;mph is <em>greater than</em> 55&nbsp;mph. Then the "
    "null hypothesis is 55.",
    "",
    "<p><strong>Answer.</strong> <strong>False.</strong></p>\n"
    "<p><em>Why.</em> A null hypothesis is a statement about the parameter that contains equality: "
    "\\(H_0:\\mu=55\\) (the textbook writes \\(\\mu\\le 55\\) for this one-sided claim). "
    "The claim to test, \\(\\mu&gt;55\\), is the alternative \\(H_a\\), so \"the null is 55\" "
    "gets the roles wrong.</p>",
))

# 2
items.append(q(
    2, "9.1",
    "True/False: a researcher wants to test the claim that <em>more than 25%</em> of all students "
    "purchased their textbook online. Then the null and alternative hypotheses are "
    "\\(H_0:\\mu=0.25\\) and \\(H_a:\\mu&gt;0.25\\).",
    "",
    "<p><strong>Answer.</strong> <strong>False.</strong></p>\n"
    "<p><em>Why.</em> \"25% of students\" is a <em>proportion</em>, so the parameter is \\(p\\), "
    "not \\(\\mu\\). The correct pair is \\(H_0:p=0.25\\) and \\(H_a:p&gt;0.25\\). "
    "The direction (\\(&gt;\\)) and the value (0.25) are fine; the symbol is the error.</p>",
))

# 3
items.append(q(
    3, "9.2",
    "A restaurant is inspected. \\(H_0\\): the food is safe. \\(H_a\\): the food is not safe. "
    "The sample suggests the food is not safe, but the food actually is safe. What kind of "
    "error is this?",
    "",
    "<p><strong>Answer.</strong> <strong>Type I error.</strong></p>\n"
    "<p><em>Why.</em> The data led to rejecting \\(H_0\\) (\"not safe\"), but \\(H_0\\) is true "
    "(\"the food is safe\"). Rejecting a true null is a Type&nbsp;I error, and its probability is "
    "\\(\\alpha\\).</p>",
))

# 4
items.append(q(
    4, "9.2",
    "A local government studies whether the average school bus commute is <em>longer than 30 "
    "minutes</em>. What does a <strong>Type&nbsp;II</strong> error mean here?",
    "",
    "<p><strong>Answer.</strong> The government decides the data do <em>not</em> provide convincing "
    "evidence of an average commute time higher than 30 minutes, <strong>when the true average "
    "commute time is in fact higher than 30 minutes</strong>.</p>\n"
    "<p><em>Why.</em> Type&nbsp;II = fail to reject \\(H_0\\) when \\(H_a\\) is true. Here "
    "\\(H_0:\\mu=30\\), \\(H_a:\\mu&gt;30\\). The other choice, \"different than 30 when the true "
    "average is 30\", is a Type&nbsp;I error (and uses the wrong direction).</p>",
))

# 5
items.append(q(
    5, "9.5",
    "The average time for couples to communicate after a first date is 2.4 days. Is it "
    "<em>shorter</em> for blind dates? In a sample of \\(n=59\\) couples, \\(\\bar x=2.2\\) days and "
    "\\(s=0.74\\). Test at \\(\\alpha=0.05\\). Give the test, the hypotheses, the test statistic "
    "(3 decimals), the \\(p\\)-value (4 decimals), the decision, and the conclusion.",
    "<code>tdist(58).cdf(-2.076)</code>. Use the unrounded \\(t\\) when your calculator allows.",
    fill(
        steps([
            "<strong>Test:</strong> \\(t\\)-test for a population mean (\\(\\sigma\\) unknown).",
            "<strong>Hypotheses:</strong> \\(H_0:\\mu=2.4\\), \\(H_a:\\mu&lt;2.4\\).",
            "<strong>Statistic:</strong> \\(t=\\dfrac{\\bar x-\\mu_0}{s/\\sqrt n}"
            "=\\dfrac{2.2-2.4}{0.74/\\sqrt{59}}=\\mathbf{«t»}\\), \\(df=58\\).",
            "<strong>\\(p\\)-value:</strong> left tail, \\(P(T_{58}\\le «t»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»\\le\\alpha=0.05\\), so <strong>reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The mean time is significantly less than 2.4. There is "
            "statistically significant evidence that the population mean time for couples on a "
            "blind date to communicate after the date is <strong>less than 2.4 days</strong>.",
        ]),
        t=r(t5, 3), p=r(p5, 4),
    ),
    "10 pts",
))

# 6
items.append(q(
    6, "9.5",
    "The average final exam score is 75%. A professor wants to see whether students given colored "
    "pens on the first day score <em>higher</em>. The 13 scores (assume normal): "
    "67, 67, 84, 69, 63, 68, 88, 76, 98, 87, 70, 99, 97. Test at \\(\\alpha=0.10\\).",
    "<code>mean([67,67,84,69,63,68,88,76,98,87,70,99,97])</code> and "
    "<code>stdev([…])</code>; then <code>tdist(12).cdf(-1.214)</code> for the right-tail area.",
    fill(
        steps([
            "<strong>Test:</strong> \\(t\\)-test for a population mean.",
            "<strong>Hypotheses:</strong> \\(H_0:\\mu=75\\), \\(H_a:\\mu&gt;75\\).",
            "<strong>Data:</strong> \\(n=13\\), \\(\\bar x=«m»\\), \\(s=«s»\\).",
            "<strong>Statistic:</strong> \\(t=\\dfrac{«m»-75}{«s»/\\sqrt{13}}=\\mathbf{«t»}\\), \\(df=12\\).",
            "<strong>\\(p\\)-value:</strong> right tail, \\(P(T_{12}\\ge «t»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»&gt;\\alpha=0.10\\), so <strong>fail to reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The mean is not significantly higher than 75, so there "
            "is statistically insufficient evidence to conclude that the population mean final "
            "exam score for students given colored pens is <strong>higher than 75</strong>.",
        ]),
        m=r(m6, 3), s=r(s6, 3), t=r(t6, 3), p=r(p6, 4),
    ),
    "10 pts",
))

# 7
items.append(q(
    7, "9.5",
    "Women are recommended to consume 1740 calories per day. You suspect the average calorie "
    "intake is <em>different</em> for women at your college. Data for 16 women (assume normal): "
    "1729, 1772, 1686, 1570, 1729, 1589, 1652, 1758, 1699, 1901, 1800, 1768, 2004, 1676, 1996, "
    "1973. Test at \\(\\alpha=0.10\\), then interpret the \\(p\\)-value and \\(\\alpha\\).",
    "<code>mean([…])</code>, <code>stdev([…])</code>, then <code>2*tdist(15).cdf(-0.851)</code> "
    "for a two-sided \\(p\\)-value.",
    fill(
        steps([
            "<strong>Test:</strong> \\(t\\)-test for a population mean.",
            "<strong>Hypotheses:</strong> \\(H_0:\\mu=1740\\), \\(H_a:\\mu\\ne1740\\).",
            "<strong>Data:</strong> \\(n=16\\), \\(\\bar x=«m»\\), \\(s=«s»\\).",
            "<strong>Statistic:</strong> \\(t=\\dfrac{«m»-1740}{«s»/\\sqrt{16}}=\\mathbf{«t»}\\), \\(df=15\\).",
            "<strong>\\(p\\)-value:</strong> two-sided, \\(2P(T_{15}\\ge «t»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»&gt;\\alpha=0.10\\), so <strong>fail to reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The mean is not significantly different from 1740, so "
            "there is insufficient evidence to conclude that the population mean calorie intake "
            "for women at your college is <strong>different from 1740</strong>.",
        ]) +
        "\n<p><strong>Interpret the \\(p\\)-value.</strong> If the population mean is 1740 and "
        "you survey another 16 women, there would be a <strong>40.80700846%</strong> chance that "
        "the <em>sample mean</em> would be either less than 1711 or greater than 1769. "
        "(1711 and 1769 sit \\(|«m»-1740|\\approx29\\) below and above 1740.) It is not the chance "
        "that \\(H_0\\) is true, and not a Type&nbsp;I error probability.</p>\n"
        "<p><strong>Interpret \\(\\alpha\\).</strong> If the population mean really is 1740 and you "
        "survey another 16 women, there is a <strong>10%</strong> chance we would end up falsely "
        "concluding that the population mean calorie intake is different from 1740.</p>",
        m=r(m7, 3), s=r(s7, 3), t=r(t7, 3), p=r(p7, 4),
    ),
    "12 pts",
))

# 8
items.append(q(
    8, "9.5",
    "A study asks whether the proportion of voters who prefer the Democratic candidate is "
    "<em>smaller than 60%</em>. In the sample, 45 of 86 prefer the Democratic candidate. "
    "Test at \\(\\alpha=0.01\\), then interpret the \\(p\\)-value and \\(\\alpha\\).",
    "<code>normaldist(0,1).cdf(-1.453)</code> for the left-tail \\(p\\)-value.",
    fill(
        steps([
            "<strong>Test:</strong> \\(z\\)-test for a population proportion.",
            "<strong>Hypotheses:</strong> \\(H_0:p=0.6\\), \\(H_a:p&lt;0.6\\).",
            "<strong>Sample:</strong> \\(\\hat p=45/86=«ph»\\). The standard error uses \\(p_0\\): "
            "\\(\\sqrt{0.6(0.4)/86}=«se»\\).",
            "<strong>Statistic:</strong> \\(z=\\dfrac{\\hat p-p_0}{\\sqrt{p_0(1-p_0)/n}}"
            "=\\dfrac{«ph»-0.6}{«se»}=\\mathbf{«z»}\\).",
            "<strong>\\(p\\)-value:</strong> left tail, \\(P(Z\\le «z»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»&gt;\\alpha=0.01\\), so <strong>fail to reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The proportion is not significantly smaller than 60%, so "
            "there is not sufficient evidence to conclude that the proportion of voters who prefer "
            "the Democratic candidate is <strong>smaller than 60%</strong>.",
        ]) +
        "\n<p><strong>Interpret the \\(p\\)-value.</strong> If the population proportion is 60% "
        "and another 86 voters are surveyed, there would be a <strong>7.31%</strong> chance that "
        "<em>fewer than 52%</em> of the 86 voters surveyed prefer the Democratic candidate "
        "(\\(\\hat p\\approx0.523\\)).</p>\n"
        "<p><strong>Interpret \\(\\alpha\\).</strong> If the population proportion is 60% and "
        "another 86 voters are surveyed, there is a <strong>1%</strong> chance that we would "
        "end up falsely concluding that the proportion who prefer the Democratic candidate is "
        "smaller than 60%.</p>",
        ph=r(ph8, 4), se=r(se8, 4), z=r(z8, 3), p=r(p8, 4),
    ),
    "12 pts",
))

# 9
items.append(q(
    9, "9.4",
    "True/False: a hypothesis test checks whether people living in the mountains live on average "
    "<em>longer</em> than people living at sea level. The \\(p\\)-value is \\(0.64\\) and "
    "\\(\\alpha=0.05\\). Then it can be concluded that the lifespan for people living in the "
    "mountains is <em>not longer</em> on average.",
    "",
    "<p><strong>Answer.</strong> <strong>False.</strong></p>\n"
    "<p><em>Why.</em> \\(p=0.64&gt;0.05\\), so we <strong>fail to reject</strong> \\(H_0\\). That "
    "means there is not enough evidence that mountain lifespan is longer. It does <em>not</em> "
    "prove it is not longer: failing to reject never shows that \\(H_0\\) is true.</p>",
    "2 pts",
))

# 10
items.append(q(
    10, "10.4",
    "Do students perform worse when they take an exam alone than in a classroom? Eight students "
    "took two tests of equal difficulty, one alone and one in a room with other students "
    "(assume normal). Test at \\(\\alpha=0.05\\).<br>"
    "Alone: 76, 71, 76, 83, 87, 77, 77, 83<br>Classroom: 76, 76, 78, 88, 97, 83, 78, 84",
    "Enter the differences, then <code>tdist(7).cdf(-3.147)</code>. "
    "Use <code>mean([…])</code> and <code>stdev([…])</code> on the differences.",
    fill(
        steps([
            "<strong>Test:</strong> \\(t\\)-test for the difference between two <em>dependent</em> "
            "(matched-pairs) population means. The same students take both tests.",
            "<strong>Differences</strong> \\(d=\\) Alone \\(-\\) Classroom: «d». "
            "\\(\\bar d=«md»\\), \\(s_d=«sd»\\), \\(n=8\\).",
            "<strong>Hypotheses:</strong> \\(H_0:\\mu_d=0\\), \\(H_a:\\mu_d&lt;0\\) "
            "(alone is lower, so Alone \\(-\\) Classroom is negative).",
            "<strong>Statistic:</strong> \\(t=\\dfrac{\\bar d-0}{s_d/\\sqrt n}"
            "=\\dfrac{«md»}{«sd»/\\sqrt8}=\\mathbf{«t»}\\), \\(df=7\\). "
            "(The key accepts \\(\\pm3.147\\); it is negative with this ordering.)",
            "<strong>\\(p\\)-value:</strong> left tail, \\(P(T_7\\le «t»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»\\le\\alpha=0.05\\), so <strong>reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The results are statistically significant, so there is "
            "sufficient evidence that the population mean test score taking the exam alone is "
            "<strong>less than</strong> the population mean score in a classroom setting.",
        ]),
        d=", ".join(str(x) for x in d10), md=r(m10, 3), sd=r(s10, 3), t=r(t10, 3), p=r(p10, 4),
    ),
    "10 pts",
))

# 11
items.append(q(
    11, "10.1",
    "Do fraternity brothers work <em>fewer</em> volunteer hours on average than sorority sisters? "
    "Eleven brothers and ten sisters were sampled (assume both normal). Test at "
    "\\(\\alpha=0.01\\).<br>"
    "Brothers: 9, 14, 12, 14, 3, 14, 8, 7, 6, 9, 4<br>"
    "Sisters: 5, 8, 13, 15, 15, 5, 6, 15, 13, 19",
    "<code>mean</code> and <code>stdev</code> for each list, then "
    "<code>tdist(17.24).cdf(-1.164)</code> (Desmos accepts a non-integer \\(df\\)).",
    fill(
        steps([
            "<strong>Test:</strong> \\(t\\)-test for the difference between two "
            "<em>independent</em> population means (two separate groups).",
            "<strong>Hypotheses:</strong> \\(H_0:\\mu_1=\\mu_2\\), \\(H_a:\\mu_1&lt;\\mu_2\\) "
            "(1 = brothers, 2 = sisters).",
            "<strong>Data:</strong> brothers \\(n_1=11\\), \\(\\bar x_1=«m1»\\), \\(s_1=«s1»\\); "
            "sisters \\(n_2=10\\), \\(\\bar x_2=«m2»\\), \\(s_2=«s2»\\).",
            "<strong>Statistic</strong> (unpooled/Welch): "
            "\\(t=\\dfrac{\\bar x_1-\\bar x_2}{\\sqrt{s_1^2/n_1+s_2^2/n_2}}=\\mathbf{«t»}\\), "
            "\\(df\\approx«df»\\).",
            "<strong>\\(p\\)-value:</strong> left tail, \\(P(T_{«df»}\\le «t»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»&gt;\\alpha=0.01\\), so <strong>fail to reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The results are statistically insignificant, so there is "
            "insufficient evidence to conclude that the population mean volunteer hours for "
            "fraternity brothers is <strong>less than</strong> that for sorority sisters.",
        ]),
        m1=r(mean(bro), 3), s1=r(stdev(bro), 3), m2=r(mean(sis), 3), s2=r(stdev(sis), 3),
        t=r(t11, 3), df=r(df11, 2), p=r(p11, 4),
    ),
    "10 pts",
))

# 12
items.append(q(
    12, "10.1",
    "Do men take <em>more</em> time than women to get out of bed? The 50 men averaged 7.4 minutes "
    "(SD 1.4). The 40 women averaged 7 minutes (SD 1.8). Test at \\(\\alpha=0.05\\), then "
    "interpret the \\(p\\)-value and \\(\\alpha\\).",
    "<code>tdist(" + r(df12, 2) + ").cdf(-1.154)</code> gives the right-tail area.",
    fill(
        steps([
            "<strong>Test:</strong> \\(t\\)-test for the difference between two "
            "<em>independent</em> population means (summary statistics).",
            "<strong>Hypotheses:</strong> \\(H_0:\\mu_1=\\mu_2\\), \\(H_a:\\mu_1&gt;\\mu_2\\) "
            "(1 = men, 2 = women).",
            "<strong>Statistic:</strong> "
            "\\(t=\\dfrac{7.4-7}{\\sqrt{1.4^2/50+1.8^2/40}}=\\dfrac{0.4}{«se»}=\\mathbf{«t»}\\), "
            "\\(df\\approx«df»\\).",
            "<strong>\\(p\\)-value:</strong> right tail, \\(P(T_{«df»}\\ge «t»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»&gt;\\alpha=0.05\\), so <strong>fail to reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The results are statistically insignificant, so there is "
            "insufficient evidence to conclude that the population mean time for men to get out of "
            "bed is <strong>more than</strong> the population mean time for women.",
        ]) +
        "\n<p><strong>Interpret the \\(p\\)-value.</strong> If the population mean time for men "
        "is the same as for women and another 50 men and 40 women are observed, there would be a "
        "<strong>12.62%</strong> chance that the sample mean time for the 50 men would be at least "
        "0.4 minutes more than the sample mean time for the 40 women.</p>\n"
        "<p><strong>Interpret \\(\\alpha\\).</strong> If the population mean times are the same and "
        "another 50 men and 40 women are observed, there is a <strong>5%</strong> chance we would "
        "end up falsely concluding that the population mean time for men is <em>more than</em> the "
        "population mean time for women.</p>",
        se=r(se12, 4), t=r(t12, 3), df=r(df12, 2), p=r(p12, 4),
    ),
    "12 pts",
))

# 13
items.append(q(
    13, "10.3",
    "Are blonde female college students <em>less likely</em> to have boyfriends than brunette "
    "female college students? Of 619 blondes surveyed, 379 had boyfriends; of 797 brunettes, "
    "514 had boyfriends. Test at \\(\\alpha=0.10\\). If the calculator asks, use the "
    "&ldquo;Not Pooled&rdquo; option. Then interpret the \\(p\\)-value and \\(\\alpha\\).",
    "<code>normaldist(0,1).cdf(-1.260)</code> for the left-tail \\(p\\)-value.",
    fill(
        steps([
            "<strong>Test:</strong> \\(z\\)-test for the difference between two population "
            "proportions.",
            "<strong>Hypotheses:</strong> \\(H_0:p_1=p_2\\), \\(H_a:p_1&lt;p_2\\) "
            "(1 = blondes, 2 = brunettes).",
            "<strong>Samples:</strong> \\(\\hat p_1=379/619=«p1»\\), \\(\\hat p_2=514/797=«p2»\\), "
            "difference \\(«diff»\\).",
            "<strong>Statistic</strong> (not pooled, as this question directs): "
            "\\(z=\\dfrac{\\hat p_1-\\hat p_2}{\\sqrt{\\hat p_1(1-\\hat p_1)/n_1"
            "+\\hat p_2(1-\\hat p_2)/n_2}}=\\dfrac{«diff»}{«se»}=\\mathbf{«z»}\\).",
            "<strong>\\(p\\)-value:</strong> left tail, \\(P(Z\\le «z»)=\\mathbf{«p»}\\).",
            "<strong>Compare:</strong> \\(p=«p»&gt;\\alpha=0.10\\), so <strong>fail to reject</strong> \\(H_0\\).",
            "<strong>Conclusion:</strong> The results are statistically insignificant, so there is "
            "insufficient evidence to conclude that the population proportion of blonde college "
            "students who have a boyfriend is <strong>less than</strong> the proportion for brunettes.",
        ]) +
        "\n<p><strong>Interpret the \\(p\\)-value.</strong> If the percent of all blonde students "
        "with a boyfriend is the same as for all brunette students and another 619 blondes and 797 "
        "brunettes are surveyed, there would be a <strong>10.38%</strong> chance that the percent "
        "of the surveyed blondes with a boyfriend would be at least 3.3% less than the percent of "
        "the surveyed brunettes.</p>\n"
        "<p><strong>Interpret \\(\\alpha\\).</strong> If the two population percents are the same "
        "and another 619 blondes and 797 brunettes are surveyed, there is a <strong>10%</strong> "
        "chance we would end up falsely concluding that the population proportion of blonde "
        "students with a boyfriend is less than that of brunette students.</p>\n"
        "<p class=\"hint\">Note: Section 10.3 of the textbook pools the two samples under "
        "\\(H_0\\) (\\(\\hat p=\\frac{893}{1416}=«pool»\\)), which gives \\(z=«zp»\\), "
        "\\(p=«pp»\\). The decision is the same. On this question, give the \\(-1.260\\) / "
        "\\(0.1038\\) the \"Not Pooled\" instruction asks for.</p>",
        p1=r(p1, 4), p2=r(p2, 4), diff=r(p1 - p2, 4), se=r(se13, 4), z=r(z13, 3), p=r(p13, 4),
        pool=r(pool, 4), zp=r(z13p, 3), pp=r(p13p, 4),
    ),
    "12 pts",
))

# ---- assemble from the Units 4-5 shell -------------------------------------------------

shell = TEMPLATE.read_text()
head = shell[: shell.index("<body>")]
head = head.replace("MATH 117 · Units 4–5 Review", "MATH 117 · Units 6–8 Review")
head = head.replace(
    "  .tag.omit {",
    "  .tag.pts { background: var(--teal-soft); color: var(--teal); }\n  .tag.omit {",
)
assert ".tag.pts" in head
toc = "".join(f'<a class="" href="#q{i}">{i}</a>' for i in range(1, len(items) + 1))

body = f"""<body>
<main>
  <div class="top">
    <span class="badge">MATH 117</span>
    <a class="back" href="../">← Lecture decks</a>
  </div>
  <h1>Units 6–8 review</h1>
  <p class="lead">
    Extra-credit WAMAP review for Exam&nbsp;3. Try each question first, then open
    <strong>Show answer</strong> to check your work.
  </p>
  <div class="meta">
    Covers <strong>9.1, 9.2, 9.4, 9.5, 10.1, 10.3, 10.4</strong>. Use Desmos
    (<code>normaldist</code>, <code>tdist</code>, <code>mean</code>, <code>stdev</code>) — not a TI menu.
    Give the test statistic to 3 decimals and the \\(p\\)-value to 4 decimals. Compute \\(p\\) from the
    unrounded statistic when you can. Always compare \\(p\\) with \\(\\alpha\\): \\(p\\le\\alpha\\) means
    reject \\(H_0\\); \\(p&gt;\\alpha\\) means fail to reject \\(H_0\\). Never "accept" \\(H_0\\).
  </div>
  <div class="toolbar">
    <button type="button" id="show-all">Show all answers</button>
    <button type="button" id="hide-all">Hide all answers</button>
  </div>
  <nav class="toc" aria-label="Jump to question">
    {toc}
  </nav>
  
{"".join(items)}  <footer>
    <p>Answers match the instructor key (Form 1). Course site: <a href="../">MATH 117 lecture decks</a>.</p>
  </footer>
</main>
"""

tail = shell[shell.index("<script>"):]
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(head + body + tail)
print(f"wrote {OUT} with {len(items)} items")
