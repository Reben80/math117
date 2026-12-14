"""Publish the lecture decks as a GitHub Pages site.

One shared lib folder, then a page for each section.
Run from the course folder: python3 slides/publish_site.py
"""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLIDES = ROOT / "slides"
DOCS = ROOT / "docs"
LIB_SOURCE = SLIDES / "1.1-key-terms" / "lib"

# unit, folder, section number, name, blurb
PRESERVED = ("calculators", "units-4-5-review")

DECKS = [
    ("1", "1.1-key-terms", "1.1", "Key terms", "Statistics, probability, and the six words in every study."),
    ("1", "1.2-data-sampling", "1.2", "Data and sampling", "Words or numbers, and how the sample is chosen."),
    ("1", "1.3-frequency", "1.3", "Frequency tables", "Nominal, ordinal, interval, ratio, and how often each value shows up."),
    ("1", "1.4-experiments", "1.4", "Experiments and ethics", "An observational study, or a study that assigns the treatment."),
    ("2", "2.1-graphs", "2.1", "Stem-and-leaf plots", "A small list, kept whole. Then a line graph and a bar graph."),
    ("2", "2.2-histograms", "2.2", "Histograms", "Bars that touch, for a long list of measurements."),
    ("2", "2.3-location", "2.3", "Quartiles", "Percentiles, quartiles, and the IQR."),
    ("2", "2.4-boxplots", "2.4", "Box plots", "The five-number summary as a picture."),
    ("2", "2.5-center", "2.5", "Center", "Mean, median, and mode."),
    ("2", "2.6-skewness", "2.6", "Skewness", "How the mean rides the tail."),
    ("2", "2.7-spread", "2.7", "Standard deviation", "How far the values sit from the mean."),
    ("3", "12.1-lines", "12.1", "Linear equations", "The line y = a + bx, before any data."),
    ("3", "12.2-scatter", "12.2", "Scatter plots", "One point for each pair, and the direction it shows."),
    ("3", "12.3-regression", "12.3", "The regression line", "The least-squares line, r, and r squared."),
    ("3", "12.5-prediction", "12.5", "Prediction", "Use the line inside the data. Stop outside it."),
    ("4", "6.1-standard-normal", "6.1", "The standard normal", "A z-score counts standard deviations from the mean."),
    ("4", "6.2-normal-area", "6.2", "Area under the curve", "The probability is the area. A percentile goes back to x."),
    ("4", "7.1-sample-means", "7.1", "The average of a sample", "Sample means have the same center and a smaller standard error."),
    ("4", "7.3-sample-proportions", "7.3", "Sample proportions (Exam 2 prep)", "p-hat mean and SE, the ≥10 check, probabilities, and sample size for a proportion."),
    ("5", "8.1-known-sigma", "8.1", "A known standard deviation", "The sample mean, plus and minus a margin of error."),
    ("5", "8.2-t-interval", "8.2", "The t interval", "When the population standard deviation is unknown, use s."),
    ("5", "8.3-proportion", "8.3", "A proportion", "Successes divided by n, plus and minus a margin of error."),
    ("6", "9.1-hypotheses", "9.1", "Null and alternative hypotheses", "H0 and Ha, and the decision to reject or not reject."),
    ("6", "9.2-errors", "9.2", "Type I and Type II errors", "Two ways a decision can be wrong, and the power of a test."),
    ("6", "9.3-distribution", "9.3", "The distribution for the test", "Normal or t, for a mean or a proportion."),
    ("6", "9.4-p-values", "9.4", "p-values and the decision", "Rare events, the p-value, and the reject or do not reject rule."),
    ("7", "9.5-one-proportion", "9.5", "One population proportion", "A full z-test for one proportion, the tails, and the conclusion in words."),
    ("7", "10.3-two-proportions", "10.3", "Two population proportions", "The z-test for a difference, with the pooled proportion."),
    ("8", "9.5-one-mean", "9.5", "One population mean", "A full test for one mean, with z or t, the tails, and the conclusion in words."),
    ("8", "10.1-two-means", "10.1", "Two independent population means", "The Welch t-test for the difference between two means."),
    ("8", "10.4-matched-pairs", "10.4", "Matched or paired samples", "Differences within pairs, a one-mean t-test, and the meaning of p and alpha."),
    ("9", "11.1-chi-square-distribution", "11.1", "Facts about the chi-square distribution", "The shape, the degrees of freedom, and why the test is always right-tailed."),
    ("9", "11.3-test-of-independence", "11.3", "Test of independence", "Do two categorical variables go together? Expected counts, the chi-square statistic, and the conclusion in words."),
    ("S1", "s1-bootstrap", "12", "Bootstrap intervals", "Resample the data. The middle 95% of those proportions is the interval."),
]

# Dates and sections follow the Fall 2026 second-half calendar.
# Homework, the unit test, and the discussion are due on the last day of each unit.
WEEKS = [
    ("October 28 – November 1", "Unit 1 · Sampling and Data", "OpenStax Introductory Statistics 2e, sections 1.1–1.4", "Homework, test, and discussion due November 1", "1"),
    ("November 2 – 6", "Unit 2 · Descriptive Statistics", "OpenStax Introductory Statistics 2e, sections 2.1–2.7", "Homework, test, and discussion due November 6", "2"),
    ("November 7 – 9", "Unit 3 · Linear Regression and Correlation", "OpenStax Introductory Statistics 2e, sections 12.1–12.3 and 12.5", "Homework, test, and discussion due November 9", "3"),
    ("November 10 – 11", "Exam 1", "Units 1, 2, and 3", "", ""),
    ("November 12 – 16", "Unit 4 · Normal Distribution, CLT", "OpenStax Introductory Statistics 2e, sections 6.1, 6.2, 7.1, and Exam 2 prep 7.3", "Homework, test, and discussion due November 16", "4"),
    ("November 17 – 19", "Unit 5 · Confidence Intervals", "OpenStax Introductory Statistics 2e, sections 8.1–8.3", "Homework, test, and discussion due November 19", "5"),
    ("November 20 – 21", "Unit S1 · Bootstrap Confidence Intervals", "Introduction to Modern Statistics, chapter 12", "Homework, test, and discussion due November 21", "S1"),
    ("November 22 – 23", "Exam 2", "Units 4 and 5. Unit S1 is not on this exam. Use the Unit 4 · 7.3 prep deck for p-hat gaps.", "", ""),
    ("November 24 – 28", "Unit 6 · Hypothesis Testing, introduction", "OpenStax Introductory Statistics 2e, sections 9.1–9.4", "Homework, test, and discussion due November 28", "6"),
    ("December 7 – 10 (target)", "Unit 7 · Hypothesis testing for proportions", "OpenStax Introductory Statistics 2e, sections 9.5 and 10.3", "Homework, test, and discussion due dates to be confirmed", "7"),
    ("December 15 – 16 (target)", "Unit 8 · Hypothesis testing for means", "OpenStax Introductory Statistics 2e, sections 9.5, 10.1, and 10.4", "Homework, test, and discussion due dates to be confirmed", "8"),
    ("December 16 (target)", "Unit 9 · Chi-square", "OpenStax Introductory Statistics 2e, sections 11.1 and 11.3", "Homework, test, and discussion due dates to be confirmed", "9"),
]

# Saved class graphs. Each click opens that section's Desmos activity.
# unit, section, deck folder, title, what the graph holds, url
DESMOS = [
    ("2", "2.2", "2.2-histograms", "Histograms",
     "Soccer-player heights and books bought. Change the bin width and the shape changes.",
     "https://www.desmos.com/calculator/yoeqvfiuf4"),
    ("2", "2.3", "2.3-location", "Quartiles and percentiles",
     "The 14 values, 29 ages, house prices, and salaries. quartile( ) matches the book.",
     "https://www.desmos.com/calculator/y0hzfaqwnu"),
    ("2", "2.4", "2.4-boxplots", "Box plots",
     "The 14 values, and the ten project times. Change a number and the box moves.",
     "https://www.desmos.com/calculator/o9i3yfz0zy"),
    ("2", "2.5", "2.5-center", "Mean, median, and mode",
     "Patient ages, town incomes, and 20 scores. Desmos has no mode command.",
     "https://www.desmos.com/calculator/wnxrjiwd9b"),
    ("2", "2.6", "2.6-skewness", "Skewness",
     "Compare the mean and the median. Then Terry, Davis, and Maris.",
     "https://www.desmos.com/calculator/7nvhtknq2r"),
    ("2", "2.7", "2.7-spread", "Standard deviation",
     "stdev( ) is the sample s. Fifth-graders, exam scores, and baseball ages.",
     "https://www.desmos.com/calculator/yw8qtxdbbz"),
    ("3", "12.1", "12.1-lines", "Linear equations",
     "The book's lines, y = a + bx. Turn one folder on at a time.",
     "https://www.desmos.com/calculator/95xebowpci"),
    ("3", "12.2", "12.2-scatter", "Scatter plots",
     "Age and vocabulary, and Amelia's six games. Points only. The line is section 12.3.",
     "https://www.desmos.com/calculator/mxsh8gz3ls"),
    ("3", "12.3", "12.3-regression", "The regression line",
     "The eleven exams, and the six dive times. Desmos prints R². r takes the sign of the slope.",
     "https://www.desmos.com/calculator/3c07limkyp"),
    ("3", "12.5", "12.5-prediction", "Prediction",
     "Drag a third-exam score along the book's line. 65 to 75 stays inside the data. 90 does not.",
     "https://www.desmos.com/calculator/86veidxfbr"),
    ("4", "6.1", "6.1-standard-normal", "Notebook",
     "The same examples as a short lesson: mean, standard deviation, z-scores, and the 68-95-99.7 rule.",
     "https://www.desmos.com/notebook/pzbf94y26h"),
    ("4", "6.2", "6.2-normal-area", "Calculator",
     "Class graph. Final exams, golf, computer hours, and phone ages.",
     "https://www.desmos.com/calculator/xa9guvmgpd"),
    ("4", "6.2", "6.2-normal-area", "Notebook",
     "The same examples as a short lesson: area, complement, cdf, and inversecdf.",
     "https://www.desmos.com/notebook/s3ainmd7q6"),
    ("4", "7.1", "7.1-sample-means", "Calculator",
     "Class graph. Sample means, soccer, and iPad ages. The second number is the standard error.",
     "https://www.desmos.com/calculator/r2hamz4ymv"),
    ("4", "7.1", "7.1-sample-means", "Notebook",
     "The same examples as a short lesson: sampling distribution, standard error, and sample means.",
     "https://www.desmos.com/notebook/alc4ousjbu"),
    ("4", "7.3", "7.3-sample-proportions", "Calculator",
     "Class graph. p-hat SE, normaldist for proportions, and sample size for p.",
     "https://www.desmos.com/calculator/b2mauih92w"),
    ("5", "8.1", "8.1-known-sigma", "Calculator",
     "Class graph. Exams, the error bound, and the pizza deliveries. Turn one folder on at a time.",
     "https://www.desmos.com/calculator/jrublef2f5"),
    ("5", "8.1", "8.1-known-sigma", "Notebook",
     "The same examples as a short lesson: point estimate, margin of error, and the exam intervals.",
     "https://www.desmos.com/notebook/k5kigk35he"),
    ("5", "8.2", "8.2-t-interval", "Calculator",
     "Class graph. Acupuncture, cord blood, and hours of sleep. tdist uses the area to the left.",
     "https://www.desmos.com/calculator/xs264vqhhe"),
    ("5", "8.2", "8.2-t-interval", "Notebook",
     "The same examples as a short lesson: s, degrees of freedom, and the t interval.",
     "https://www.desmos.com/notebook/xg33if0c12"),
    ("5", "8.3", "8.3-proportion", "Calculator",
     "Class graph. Smartphones, voters, plus four, and tablets.",
     "https://www.desmos.com/calculator/82gqmz8nj9"),
    ("5", "8.3", "8.3-proportion", "Notebook",
     "The same examples as a short lesson: sample proportion, error bound, and plus four.",
     "https://www.desmos.com/notebook/z7eemsa93g"),
    ("6", "9.3", "9.3-distribution", "Calculator",
     "Class graph. The standard error for a mean and for a proportion, and the t degrees of freedom.",
     "https://www.desmos.com/calculator/1riykbboce"),
    ("6", "9.4", "9.4-p-values", "Calculator",
     "Class graph. Right-tail p-values with normaldist, and the alpha versus p-value decision.",
     "https://www.desmos.com/calculator/ndi1fog5fy"),
    ("7", "9.5", "9.5-one-proportion", "Calculator",
     "Class graph. One-proportion z-test with the tail choice, and the curve shaded for the p-value. Preloaded with the test and book numbers.",
     "https://www.desmos.com/calculator/rtnongoaz7"),
    ("7", "10.3", "10.3-two-proportions", "Calculator",
     "The same class graph, switched to two proportions with the pooled proportion.",
     "https://www.desmos.com/calculator/rtnongoaz7"),
    ("8", "9.5", "9.5-one-mean", "Calculator",
     "Class graph. One-mean t-test with unknown standard deviation, the tail choice, and the t curve shaded for the p-value. Preloaded with the test and book numbers.",
     "https://www.desmos.com/calculator/tffp652tnl"),
    ("8", "10.1", "10.1-two-means", "Calculator",
     "The same class graph, switched to two independent means. The Welch degrees of freedom are not rounded.",
     "https://www.desmos.com/calculator/tffp652tnl"),
    ("8", "10.4", "10.4-matched-pairs", "Calculator",
     "The same class graph, switched to matched pairs, with the mean and standard deviation of the differences.",
     "https://www.desmos.com/calculator/tffp652tnl"),
    ("9", "11.1", "11.1-chi-square-distribution", "Calculator",
     "Class graph. The chi-square curve for any degrees of freedom, the right-tail area, a critical value, and the mean and standard deviation.",
     "https://www.desmos.com/calculator/f4dfsnalnt"),
    ("9", "11.3", "11.3-test-of-independence", "Calculator",
     "Class graph. Enter a contingency table, get the expected counts, the chi-square statistic, the degrees of freedom, and the p-value.",
     "https://www.desmos.com/calculator/whdn40tfrp"),
    ("S1", "12", "s1-bootstrap", "Calculator",
     "Class graph. The consultant’s 0 to 0.113, and the book’s ten tapper resamples.",
     "https://www.desmos.com/calculator/ybx1acxbuo"),
    ("S1", "12", "s1-bootstrap", "Notebook",
     "The same examples as a short lesson: resample, percentile interval, and one draw versus the interval.",
     "https://www.desmos.com/notebook/574zl9ghhq"),
]

DESMOS_UNITS = {
    "2": ("Unit 2 · Descriptive statistics", "November 2–6"),
    "3": ("Unit 3 · Linear regression and correlation", "November 7–9"),
    "4": ("Unit 4 · The normal distribution", "November 12–16"),
    "5": ("Unit 5 · Confidence intervals", "November 17–19"),
    "S1": ("Unit S1 · Bootstrap confidence intervals", "November 20–21"),
    "6": ("Unit 6 · Hypothesis testing, introduction", "November 24–28"),
    "7": ("Unit 7 · Hypothesis testing for proportions", "December 7–10 (target)"),
    "8": ("Unit 8 · Hypothesis testing for means", "December 15–16 (target)"),
    "9": ("Unit 9 · Chi-square", "December 16 (target)"),
}


def rewrite(html):
    return (
        html.replace('href="lib/', 'href="../lib/')
        .replace("src=\"lib/", "src=\"../lib/")
        .replace("fonts_url = 'lib/fonts/'", "fonts_url = '../lib/fonts/'")
    )


def landing():
    cards_by_unit = {}
    for unit, folder, number, name, blurb in DECKS:
        tools = ""
        tool_links = {
            "6.1-standard-normal": (
                None,
                "https://www.desmos.com/notebook/pzbf94y26h",
            ),
            "6.2-normal-area": (
                "https://www.desmos.com/calculator/xa9guvmgpd",
                "https://www.desmos.com/notebook/s3ainmd7q6",
            ),
            "7.1-sample-means": (
                "https://www.desmos.com/calculator/r2hamz4ymv",
                "https://www.desmos.com/notebook/alc4ousjbu",
            ),
            "7.3-sample-proportions": (
                "https://www.desmos.com/calculator/b2mauih92w",
                None,
            ),
            "8.1-known-sigma": (
                "https://www.desmos.com/calculator/jrublef2f5",
                "https://www.desmos.com/notebook/k5kigk35he",
            ),
            "8.2-t-interval": (
                "https://www.desmos.com/calculator/xs264vqhhe",
                "https://www.desmos.com/notebook/xg33if0c12",
            ),
            "8.3-proportion": (
                "https://www.desmos.com/calculator/82gqmz8nj9",
                "https://www.desmos.com/notebook/z7eemsa93g",
            ),
            "9.3-distribution": (
                "https://www.desmos.com/calculator/1riykbboce",
                None,
            ),
            "9.4-p-values": (
                "https://www.desmos.com/calculator/ndi1fog5fy",
                None,
            ),
            "9.5-one-proportion": (
                "https://www.desmos.com/calculator/rtnongoaz7",
                None,
            ),
            "10.3-two-proportions": (
                "https://www.desmos.com/calculator/rtnongoaz7",
                None,
            ),
            "9.5-one-mean": (
                "https://www.desmos.com/calculator/tffp652tnl",
                None,
            ),
            "10.1-two-means": (
                "https://www.desmos.com/calculator/tffp652tnl",
                None,
            ),
            "10.4-matched-pairs": (
                "https://www.desmos.com/calculator/tffp652tnl",
                None,
            ),
            "11.1-chi-square-distribution": (
                "https://www.desmos.com/calculator/f4dfsnalnt",
                None,
            ),
            "11.3-test-of-independence": (
                "https://www.desmos.com/calculator/whdn40tfrp",
                None,
            ),
            "s1-bootstrap": (
                "https://www.desmos.com/calculator/ybx1acxbuo",
                "https://www.desmos.com/notebook/574zl9ghhq",
            ),
        }
        if folder in tool_links:
            calculator, notebook = tool_links[folder]
            links = []
            if calculator and "PLACEHOLDER" not in calculator:
                links.append(
                    f'<a href="{calculator}" target="_blank" rel="noopener">Desmos calculator</a>'
                )
            if notebook and "PLACEHOLDER" not in notebook:
                links.append(
                    f'<a href="{notebook}" target="_blank" rel="noopener">Desmos notebook</a>'
                )
            if links:
                tools = '<p class="tools">' + "".join(links) + "</p>"
        cards_by_unit.setdefault(unit, []).append(
            f'<div class="card">'
            f'<a class="cardlink" href="{folder}/">'
            f'<p class="num">Section {number}</p>'
            f'<h2>{name}</h2>'
            f'<p class="blurb">{blurb}</p>'
            f'</a>'
            f'{tools}'
            f'</div>'
        )
    # Exam 2 week is not a unit key in DECKS; keep review + 7.3 cards on the homepage.
    exam2_cards = [
        (
            '<div class="card">'
            '<a class="cardlink" href="calculators/">'
            '<p class="num">Exam tools</p>'
            '<h2>Available Calculators</h2>'
            '<p class="blurb">Subedi, Desmos, StatKey, and LibreText calculators — click a name to open it.</p>'
            '</a>'
            '</div>'
        ),
        (
            '<div class="card">'
            '<a class="cardlink" href="units-4-5-review/">'
            '<p class="num">Review</p>'
            '<h2>Units 4–5 solutions</h2>'
            '<p class="blurb">Click Show answer after you try each WAMAP review question. Desmos tips included.</p>'
            '</a>'
            '</div>'
        ),
        (
            '<div class="card">'
            '<a class="cardlink" href="7.3-sample-proportions/">'
            '<p class="num">Section 7.3</p>'
            '<h2>Sample proportions</h2>'
            '<p class="blurb">Exam 2 prep for p-hat mean, SE, probabilities, and sample size.</p>'
            '</a>'
            '</div>'
        ),
    ]
    weeks = []
    for dates, title, source, due, unit in WEEKS:
        exam = title.startswith("Exam")
        klass = "week exam" if exam else "week"
        due_html = f'<p class="due">{due}</p>' if due else ""
        cards = cards_by_unit.get(unit, [])
        if title == "Exam 2":
            cards = list(exam2_cards)
        decks_html = f'<div class="grid">{"".join(cards)}</div>' if cards else ""
        weeks.append(
            f'<li class="{klass}">'
            f'<p class="dates">{dates}</p>'
            f'<div>'
            f'<h2>{title}</h2>'
            f'<p class="src">{source}</p>'
            f'{due_html}'
            f'{decks_html}'
            f'</div>'
            f'</li>'
        )
    schedule = "".join(weeks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MATH 117 · Lecture decks</title>
<link rel="stylesheet" href="lib/fonts/montserrat/montserrat.css">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: #eef6f4;
    color: #1c242c;
    font-family: Montserrat, sans-serif;
  }}
  main {{
    max-width: 980px;
    margin: 0 auto;
    padding: 72px 28px 96px;
  }}
  .badge {{
    display: inline-block;
    background: #2a6f7a;
    color: #fff;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.12em;
    padding: 6px 12px;
  }}
  .course {{
    margin: 0 0 0 12px;
    color: #5d6670;
    font-size: 18px;
  }}
  h1 {{
    margin: 22px 0 0;
    font-size: 56px;
    line-height: 0.98;
    letter-spacing: -0.04em;
    font-weight: 700;
  }}
  .lead {{
    margin: 18px 0 0;
    max-width: 640px;
    font-size: 20px;
    line-height: 1.4;
  }}
  .who {{
    margin: 28px 0 0;
    color: #5d6670;
    font-size: 16px;
  }}
  h3 {{
    margin: 56px 0 8px;
    color: #2a6f7a;
    font-size: 14px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
  }}
  .note {{
    margin: 8px 0 0;
    color: #5d6670;
    font-size: 16px;
  }}
  .cal {{
    list-style: none;
    margin: 18px 0 0;
    padding: 0;
  }}
  .week {{
    display: grid;
    grid-template-columns: 210px 1fr;
    gap: 8px 28px;
    background: #fff;
    border: 1px solid #e4e1da;
    border-radius: 18px;
    padding: 22px 24px;
    margin-top: 12px;
  }}
  .week.exam {{
    background: #e7f3f4;
  }}
  .dates {{
    margin: 4px 0 0;
    color: #2a6f7a;
    font-size: 15px;
    font-weight: 700;
  }}
  .week h2 {{
    margin: 0;
    font-size: 22px;
    letter-spacing: -0.03em;
  }}
  .src, .due {{
    margin: 6px 0 0;
    color: #5d6670;
    font-size: 15px;
    line-height: 1.45;
  }}
  .grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-top: 18px;
  }}
  .card {{
    display: block;
    background: #fff;
    border: 1px solid #e4e1da;
    border-radius: 18px;
    padding: 22px 24px;
    text-decoration: none;
    color: inherit;
  }}
  .card:hover {{ border-color: #2a6f7a; }}
  .num {{
    margin: 0;
    color: #2a6f7a;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
  }}
  .card h2 {{
    margin: 8px 0 0;
    font-size: 26px;
    letter-spacing: -0.03em;
  }}
  .cardlink {{
    display: block;
    text-decoration: none;
    color: inherit;
  }}
  .blurb {{
    margin: 8px 0 0;
    color: #5d6670;
    font-size: 16px;
    line-height: 1.4;
  }}
  .tools {{
    margin: 14px 0 0;
    font-size: 14px;
    font-weight: 700;
  }}
  .tools a {{
    display: inline-block;
    color: #2a6f7a;
    margin: 4px 16px 0 0;
  }}
  footer {{
    margin-top: 64px;
    padding-top: 8px;
    border-top: 1px solid #d5e0de;
  }}
  footer h3 {{
    margin-top: 28px;
  }}
  footer p {{
    margin: 0;
    max-width: 720px;
    color: #5d6670;
    font-size: 16px;
    line-height: 1.55;
  }}
  footer p + p {{
    margin-top: 12px;
  }}
  footer a {{
    color: #2a6f7a;
  }}
  @media (max-width: 720px) {{
    h1 {{ font-size: 40px; }}
    .week, .grid {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<main>
  <p><span class="badge">MATH 117</span><span class="course">Elements of Statistics</span></p>
  <h1>Lecture decks</h1>
  <p class="lead">Follow the calendar below. Open a section to follow along in class.</p>
  <p class="who">Prof. Rebin Muhammad · Montgomery College · Fall 2026, second half · CRN 22470</p>
  <p class="note">October 28 – December 20. Subject to changes announced on Blackboard.</p>
  <h3>Calendar</h3>
  <p class="note">A unit shows its sections once the decks are ready.</p>
  <ol class="cal">
    {schedule}
  </ol>
  <footer>
    <h3>The book</h3>
    <p>These decks follow <a href="https://openstax.org/details/books/introductory-statistics-2e">Introductory Statistics 2e</a>. Unit S1 follows <a href="https://openintrostat.github.io/ims/">Introduction to Modern Statistics</a>.</p>
    <h3>Desmos</h3>
    <p>Notebooks are ready for sections 6.1, 6.2, 7.1, 8.1, 8.2, 8.3, and chapter 12. Section 6.1 has a notebook. The other sections on the <a href="desmos/">Desmos page</a> have a class calculator.</p>
    <h3>Available Calculators</h3>
    <p>Exam tools in one place: <a href="calculators/">Available Calculators</a> (Subedi, Desmos, StatKey, and LibreText).</p>
    <h3>StatKey</h3>
    <p><a href="https://lock5stat.com/StatKey/">StatKey</a></p>
  </footer>
</main>
</body>
</html>
"""


def desmos_page():
    # Unit 2 is six graphs, a 3 by 2 block. Unit 3 is four, a 2 by 2 block.
    columns = {"2": 3, "3": 2, "4": 2, "5": 3, "6": 2, "7": 2, "8": 3, "9": 2, "S1": 2}
    groups = []
    for unit, (title, dates) in DESMOS_UNITS.items():
        cells = []
        for row_unit, section, folder, name, blurb, url in DESMOS:
            if row_unit != unit:
                continue
            if "PLACEHOLDER" in url:
                continue
            cells.append(
                f'<div class="cell">'
                f'<a class="tool" href="{url}" target="_blank" rel="noopener" title="{blurb}">'
                f'<span class="sec">Section {section}</span>'
                f'<span class="name">{name}</span>'
                f'</a>'
                f'<a class="slides" href="../{folder}/">Slides</a>'
                f'</div>'
            )
        groups.append(
            f'<section class="group">'
            f'<h2>{title}</h2>'
            f'<p class="dates">{dates}</p>'
            f'<div class="matrix" style="--cols:{columns[unit]}">{"".join(cells)}</div>'
            f'</section>'
        )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MATH 117 · Desmos</title>
<link rel="stylesheet" href="../lib/fonts/montserrat/montserrat.css">
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    background: #eef6f4;
    color: #1c242c;
    font-family: Montserrat, sans-serif;
  }}
  main {{
    max-width: 980px;
    margin: 0 auto;
    padding: 56px 28px 80px;
  }}
  .back {{
    color: #2a6f7a;
    font-size: 15px;
    font-weight: 700;
    text-decoration: none;
  }}
  h1 {{
    margin: 22px 0 0;
    font-size: 56px;
    line-height: 0.98;
    letter-spacing: -0.04em;
    font-weight: 700;
  }}
  .lead {{
    margin: 18px 0 0;
    max-width: 640px;
    font-size: 20px;
    line-height: 1.4;
  }}
  .group {{
    margin-top: 32px;
  }}
  h2 {{
    margin: 0;
    font-size: 22px;
    letter-spacing: -0.03em;
  }}
  .dates {{
    margin: 4px 0 0;
    color: #2a6f7a;
    font-size: 15px;
    font-weight: 700;
  }}
  .matrix {{
    display: grid;
    grid-template-columns: repeat(var(--cols), minmax(0, 1fr));
    gap: 12px;
    margin-top: 14px;
  }}
  .cell {{
    display: flex;
    flex-direction: column;
    background: #fff;
    border: 1px solid #e4e1da;
    border-radius: 16px;
  }}
  .cell:hover {{ border-color: #2a6f7a; }}
  .tool {{
    display: block;
    flex: 1;
    padding: 16px 16px 6px;
    text-decoration: none;
    color: inherit;
  }}
  .tool:hover .name {{ color: #2a6f7a; }}
  .sec {{
    display: block;
    color: #2a6f7a;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
  }}
  .name {{
    display: block;
    margin-top: 4px;
    color: #1c242c;
    font-size: 20px;
    line-height: 1.2;
    font-weight: 650;
    letter-spacing: -0.02em;
  }}
  .slides {{
    display: inline-block;
    margin: 8px 16px 14px;
    color: #2a6f7a;
    font-size: 13px;
    font-weight: 700;
    text-decoration: none;
  }}
  .slides:hover {{ text-decoration: underline; }}
  .note {{
    margin: 28px 0 0;
    color: #5d6670;
    font-size: 15px;
    line-height: 1.5;
  }}
  .note a {{ color: #2a6f7a; }}
  @media (max-width: 800px) {{
    .matrix {{ grid-template-columns: 1fr 1fr; }}
  }}
  @media (max-width: 520px) {{
    h1 {{ font-size: 40px; }}
    .matrix {{ grid-template-columns: 1fr; }}
  }}
</style>
</head>
<body>
<main>
  <a class="back" href="../">Lecture decks</a>
  <h1>Desmos</h1>
  <p class="lead">A calculator is the class graph, with the book's numbers ready to use. A notebook is a short lesson. Notebooks are ready for 6.1, 6.2, 7.1, 8.1, 8.2, 8.3, and chapter 12. Section 6.1 has a notebook only.</p>
  {"".join(groups)}
  <p class="note">Section 6.1 has a notebook. Sections 6.2, 7.1, 8.1, 8.2, 8.3, and chapter 12 each have both a calculator and a notebook. A blank calculator, with none of these lists, is at <a href="https://www.desmos.com/calculator" target="_blank" rel="noopener">desmos.com/calculator</a>. For Exam&nbsp;2, see the full <a href="../calculators/">Available Calculators</a> list.</p>
</main>
</body>
</html>
"""


def main():
    if not LIB_SOURCE.is_dir():
        raise SystemExit(f"missing deck library: {LIB_SOURCE}")
    kept = {}
    keep_dir = ROOT / ".docs-keep"
    if keep_dir.exists():
        shutil.rmtree(keep_dir)
    keep_dir.mkdir()
    for name in PRESERVED:
        if (DOCS / name).is_dir():
            shutil.copytree(DOCS / name, keep_dir / name)
            kept[name] = keep_dir / name
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(LIB_SOURCE, DOCS / "lib", ignore=shutil.ignore_patterns(".DS_Store"))
    (DOCS / ".nojekyll").write_text("")
    (DOCS / "index.html").write_text(landing())
    desmos = DOCS / "desmos"
    desmos.mkdir()
    (desmos / "index.html").write_text(desmos_page())
    for _unit, folder, _number, _name, _blurb in DECKS:
        source = SLIDES / folder
        if not (source / "index.html").is_file():
            raise SystemExit(f"missing deck: {source}")
        target = DOCS / folder
        target.mkdir()
        (target / "index.html").write_text(rewrite((source / "index.html").read_text()))
        for child in source.iterdir():
            if child.name in ("index.html", "lib") or child.name.startswith("."):
                continue
            dest = target / child.name
            if child.is_dir():
                shutil.copytree(child, dest, ignore=shutil.ignore_patterns(".DS_Store"))
            else:
                shutil.copy2(child, dest)
    for name, saved in kept.items():
        shutil.copytree(saved, DOCS / name)
    if keep_dir.exists():
        shutil.rmtree(keep_dir)
    print(f"site {DOCS}")
    print(f"decks {len(DECKS)}")


if __name__ == "__main__":
    main()
