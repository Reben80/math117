// Desmos graphs for the Unit 2 decks. Every list is from OpenStax Introductory Statistics 2e.
// Paste into the console on https://www.desmos.com/calculator, then run M117.build("2.5").
window.M117 = (function () {
  var op = function (f, a) { return "\\operatorname{" + f + "}\\left(" + a + "\\right)"; };
  var list = function (xs) { return "\\left[" + xs.join(",") + "\\right]"; };
  var rep = function (v, n) {
    return "\\left[" + v + "\\ \\operatorname{for}\\ i=\\left[1..." + n + "\\right]\\right]";
  };

  function Graph() {
    this.items = [];
    this.n = 0;
    this.folder = undefined;
  }
  Graph.prototype.id = function () { return "m" + this.n++; };
  Graph.prototype.text = function (t) {
    this.items.push({ type: "text", id: this.id(), text: t, folderId: this.folder });
  };
  Graph.prototype.open = function (title, collapsed) {
    this.folder = this.id();
    this.items.push({ type: "folder", id: this.folder, title: title, collapsed: !!collapsed });
  };
  Graph.prototype.close = function () { this.folder = undefined; };
  Graph.prototype.ex = function (latex, extra) {
    var e = { type: "expression", id: this.id(), latex: latex, folderId: this.folder, color: "#2a6f7a" };
    for (var k in extra || {}) e[k] = extra[k];
    this.items.push(e);
  };
  Graph.prototype.five = function (v) {
    this.ex(op("min", v));
    this.ex(op("quartile", v + ",1"));
    this.ex(op("median", v));
    this.ex(op("quartile", v + ",3"));
    this.ex(op("max", v));
  };
  Graph.prototype.table = function (xi, xs, yi, ys) {
    this.items.push({
      type: "table",
      id: this.id(),
      folderId: this.folder,
      columns: [
        { latex: xi, values: xs.map(String) },
        { latex: yi, values: ys.map(String), color: "#2a6f7a", lines: false },
      ],
    });
  };
  Graph.prototype.fences = function (v, name) {
    this.ex(name + "=" + op("quartile", v + ",3") + "-" + op("quartile", v + ",1"));
    this.ex(op("quartile", v + ",1") + "-1.5" + name);
    this.ex(op("quartile", v + ",3") + "+1.5" + name);
  };

  var FOURTEEN = [1, 11.5, 6, 7.2, 4, 8, 9, 10, 6.8, 8.3, 2, 2, 10, 1];

  var specs = {
    "2.2": function (g) {
      g.text("MATH 117 · 2.2 Histograms. The book prints the counts, not the 100 heights, so each list below repeats a bar's label that many times. histogram( ) draws it. Change the bin width and the shape changes.");
      g.open("Example 2.7 · 100 soccer players, heights in inches");
      g.text("Bar labels and counts from the slide: 60 (5), 62 (3), 64 (15), 66 (40), 68 (17), 70 (12), 72 (7), 74 (1).");
      g.ex("H=" + op("join", [rep(60, 5), rep(62, 3), rep(64, 15), rep(66, 40), rep(68, 17), rep(70, 12), rep(72, 7), rep(74, 1)].join(",")));
      g.ex(op("length", "H"));
      g.ex(op("histogram", "H,2"));
      g.text("The book's bars are 2 inches wide, starting at 59.95. Desmos places its own edges, so compare the counts, not the edges.");
      g.close();
      g.open("Example 2.8 · books bought by 50 students", true);
      g.text("Counts: 1 book (11), 2 (10), 3 (16), 4 (6), 5 (5), 6 (2).");
      g.ex("K=" + op("join", [rep(1, 11), rep(2, 10), rep(3, 16), rep(4, 6), rep(5, 5), rep(6, 2)].join(",")));
      g.ex(op("length", "K"));
      g.ex(op("histogram", "K,1"), { hidden: true });
      g.text("Turn the histogram on. The bar for 3 runs from 2.5 to 3.5 in the book, and 16 of the 50 bought three books.");
      g.close();
      return { left: 58, right: 76, bottom: -5, top: 50 };
    },
    "2.3": function (g) {
      g.text("MATH 117 · 2.3 Quartiles and percentiles. Every list is from OpenStax Introductory Statistics 2e. Open a folder and change any number.");
      g.open("Warm-up · the 14 values");
      g.ex("V=" + list(FOURTEEN));
      g.ex(op("sort", "V"));
      g.five("V");
      g.text("The book's Q1 and Q3 are the medians of the two halves. Desmos quartile( ) matches: 2 and 9.");
      g.close();
      g.open("Example 2.16 · 29 ordered ages · percentiles", true);
      g.ex("G=" + list([18, 21, 22, 25, 26, 27, 29, 30, 31, 33, 36, 37, 41, 42, 47, 52, 55, 57, 58, 62, 64, 67, 69, 71, 72, 73, 74, 76, 77]));
      g.text("The book's rule: i = (k/100)(n + 1). If i is not whole, average the ages on each side. Drag k.");
      g.ex("k=70", { sliderBounds: { min: "4", max: "96", step: "1" } });
      g.ex("i=\\frac{k}{100}\\left(" + op("length", "G") + "+1\\right)");
      g.ex("\\frac{G\\left[\\operatorname{floor}\\left(i\\right)\\right]+G\\left[\\operatorname{ceil}\\left(i\\right)\\right]}{2}");
      g.text("Do not use Desmos quantile( ) here. It uses a different percentile rule than the book.");
      g.close();
      g.open("Example 2.13 · 13 house prices", true);
      g.ex("H=" + list([114950, 158000, 230500, 387000, 389950, 479000, 488800, 529000, 575000, 639000, 659000, 1095000, 5500000]));
      g.five("H");
      g.fences("H", "R_{H}");
      g.close();
      g.open("Try It 2.13 · 11 salaries", true);
      g.ex("S=" + list([28000, 33000, 40500, 42000, 54000, 54000, 64500, 68500, 69000, 72000, 120000]));
      g.five("S");
      g.fences("S", "R_{S}");
      g.close();
      return { left: -1, right: 13, bottom: -2, top: 4 };
    },
    "2.4": function (g) {
      g.text("MATH 117 · 2.4 Box plots. Every list is from OpenStax Introductory Statistics 2e. Change a number and watch the box move.");
      g.open("The 14 values");
      g.ex("V=" + list(FOURTEEN));
      g.five("V");
      g.ex("R_{V}=" + op("quartile", "V,3") + "-" + op("quartile", "V,1"));
      g.ex(op("boxplot", "V"));
      g.close();
      g.open("Try It 2.22 · 10 project times, in hours", true);
      g.ex("P=" + list([2, 3, 5, 3, 4, 4, 3, 11, 3, 2]));
      g.five("P");
      g.fences("P", "R_{P}");
      g.ex(op("boxplot", "P"), { hidden: true });
      g.text("Turn on the box plot above. Try changing 11 to 5: is it still past the fence?");
      g.close();
      return { left: -1, right: 13, bottom: -2, top: 4 };
    },
    "2.5": function (g) {
      g.text("MATH 117 · 2.5 Center. Every list is from OpenStax Introductory Statistics 2e. Open a folder and change any number.");
      g.open("Example 2.26 · 40 patient ages");
      g.ex("A=" + list([3, 4, 8, 8, 10, 11, 12, 13, 14, 15, 15, 16, 16, 17, 17, 18, 21, 22, 22, 24, 24, 25, 26, 26, 27, 27, 29, 29, 31, 32, 33, 33, 34, 34, 35, 37, 40, 44, 44, 47]));
      g.ex(op("length", "A"));
      g.ex(op("mean", "A"));
      g.ex(op("median", "A"));
      g.ex(op("dotplot", "A"));
      g.close();
      g.open("Example 2.27 · 50 incomes in a town", true);
      g.text("49 people earn $30,000. One person earns b. Drag b: the mean follows it, the median does not.");
      g.ex("b=5000000", { sliderBounds: { min: "30000", max: "5000000", step: "10000" } });
      g.ex("I=" + op("join", rep(30000, 49) + ",b"));
      g.ex(op("mean", "I"));
      g.ex(op("median", "I"));
      g.close();
      g.open("Try It 2.27 · 60 houses", true);
      g.text("29 houses at $280,000, 30 at $315,000, and one at $2,500,000.");
      g.ex("H=" + op("join", rep(280000, 29) + "," + rep(315000, 30) + ",\\left[2500000\\right]"));
      g.ex(op("length", "H"));
      g.ex(op("mean", "H"));
      g.ex(op("median", "H"));
      g.close();
      g.open("Example 2.28 · 20 scores", true);
      g.ex("S=" + list([50, 53, 59, 59, 63, 63, 72, 72, 72, 72, 72, 76, 78, 81, 83, 84, 84, 84, 90, 93]));
      g.ex(op("mean", "S"));
      g.ex(op("median", "S"));
      g.text("Desmos has no mode command. Count by eye: 72 appears five times, so the mode is 72.");
      g.close();
      return { left: -2, right: 52, bottom: -1, top: 8 };
    },
    "2.6": function (g) {
      g.text("MATH 117 · 2.6 Skewness. Every list is from OpenStax Introductory Statistics 2e. Compare the mean and the median in each folder.");
      g.open("Warm-up · three lists");
      g.ex("L_{1}=" + list([4, 5, 6, 6, 6, 7, 7, 7, 7, 7, 7, 8, 8, 8, 9, 10]));
      g.ex(op("mean", "L_{1}"));
      g.ex(op("median", "L_{1}"));
      g.ex("L_{2}=" + list([4, 5, 6, 6, 6, 7, 7, 7, 7, 8]));
      g.ex(op("mean", "L_{2}"));
      g.ex(op("median", "L_{2}"));
      g.ex("L_{3}=" + list([6, 7, 7, 7, 7, 8, 8, 8, 9, 10]));
      g.ex(op("mean", "L_{3}"));
      g.ex(op("median", "L_{3}"));
      g.close();
      g.open("Example 2.31 · Terry, Davis, Maris", true);
      g.ex("T=" + list([7, 9, 3, 3, 3, 4, 1, 3, 2, 2]));
      g.ex(op("mean", "T"));
      g.ex(op("median", "T"));
      g.ex("D=" + list([3, 3, 3, 4, 1, 4, 3, 2, 3, 1]));
      g.ex(op("mean", "D"));
      g.ex(op("median", "D"));
      g.ex("M=" + list([2, 3, 4, 4, 4, 6, 6, 6, 8, 3]));
      g.ex(op("mean", "M"));
      g.ex(op("median", "M"));
      g.text("Try it: change Terry's 9 to 30. Which center moves more?");
      g.close();
      return { left: -1, right: 12, bottom: -1, top: 6 };
    },
    "2.7": function (g) {
      g.text("MATH 117 · 2.7 Standard deviation. Every list is from OpenStax Introductory Statistics 2e. stdev( ) is the sample standard deviation s. stdevp( ) is the population σ.");
      g.open("Example 2.32 · 20 fifth-graders, a sample");
      g.text("Ages: 9 once, 9.5 twice, 10 four times, 10.5 four times, 11 six times, 11.5 three times.");
      g.ex("F=" + op("join", "\\left[9\\right]," + rep(9.5, 2) + "," + rep(10, 4) + "," + rep(10.5, 4) + "," + rep(11, 6) + "," + rep(11.5, 3)));
      g.ex(op("length", "F"));
      g.ex(op("mean", "F"));
      g.ex(op("stdev", "F"));
      g.close();
      g.open("Example 2.33 · 31 exam scores", true);
      g.ex("E=" + list([33, 42, 49, 49, 53, 55, 55, 61, 63, 67, 68, 68, 69, 69, 72, 73, 74, 78, 80, 83, 88, 88, 88, 90, 92, 94, 94, 94, 94, 96, 100]));
      g.ex(op("mean", "E"));
      g.ex(op("median", "E"));
      g.ex(op("stdev", "E"));
      g.ex(op("quartile", "E,1"));
      g.ex(op("quartile", "E,3"));
      g.close();
      g.open("Try It 2.32 · 25 baseball ages", true);
      g.ex("B=" + list([21, 21, 22, 23, 24, 24, 25, 25, 28, 29, 29, 31, 32, 33, 33, 34, 35, 36, 36, 36, 36, 38, 38, 38, 40]));
      g.ex(op("mean", "B"));
      g.ex(op("stdev", "B"));
      g.text("Two standard deviations above the mean:");
      g.ex(op("mean", "B") + "+2" + op("stdev", "B"));
      g.close();
      return { left: 8, right: 12.5, bottom: -1, top: 8 };
    },
    "12.1": function (g) {
      g.text("MATH 117 · 12.1 Linear equations. Every equation is from OpenStax. The scales differ, so turn one line on at a time.");
      g.open("Example 12.2 · y = -1 + 2x");
      g.ex("y=-1+2x");
      g.close();
      g.open("Example 12.1 and Try It 12.1", true);
      g.ex("y=3+2x", { hidden: true });
      g.ex("y=-0.01+1.2x", { hidden: true });
      g.ex("y=-0.125-3.5x", { hidden: true });
      g.text("Try It 12.1 falls: the slope is -3.5.");
      g.close();
      g.open("Example 12.3 · tax return, dollars", true);
      g.ex("y=31.50+32x", { hidden: true });
      g.text("31.50 is the one-time charge. 32 is the price of one more hour.");
      g.close();
      g.open("Try It 12.3 · Emma", true);
      g.ex("y=50+20x", { hidden: true });
      g.close();
      g.open("Example 12.4 · Svetlana, and Try It 12.4 · Ethan", true);
      g.ex("y=25+15x", { hidden: true });
      g.ex("y=25+20x", { hidden: true });
      g.close();
      return { left: -3, right: 10, bottom: -8, top: 20 };
    },
    "12.2": function (g) {
      g.text("MATH 117 · 12.2 Scatter plots. No line yet. That is section 12.3. Hide one table before you read the other, because the vertical scales are different.");
      g.open("Example 12.5 · age and vocabulary");
      g.table("x_1", [3, 4, 6, 7], "y_1", [655, 1098, 2463, 3195]);
      g.text("Four children. The points climb.");
      g.close();
      g.open("Try It 12.5 · Amelia's six games", true);
      g.table("x_2", [5, 7, 9, 10, 11, 12], "y_2", [15, 22, 28, 31, 33, 36]);
      g.text("Hours of jump-shot practice and points in the game. Hide the vocabulary table to see these six points.");
      g.close();
      return { left: 2, right: 8, bottom: 0, top: 3600 };
    },
    "12.3": function (g) {
      g.text("MATH 117 · 12.3 The regression line. Desmos prints R^2, not r. r is the square root of R^2, with the same sign as b. The book rounds the exam line to y-hat = -173.51 + 4.83x and r = 0.6631.");
      g.open("Example 12.6 · third exam and final exam");
      g.table("x_1", [65, 67, 71, 71, 66, 75, 67, 70, 71, 69, 69], "y_1", [175, 133, 185, 163, 126, 198, 153, 163, 159, 151, 159]);
      g.ex("y_1\\sim a+bx_1");
      g.close();
      g.open("Try It 12.6 · dive depth and maximum time", true);
      g.table("x_2", [50, 60, 70, 80, 90, 100], "y_2", [80, 55, 45, 35, 25, 22]);
      g.ex("y_2\\sim c+dx_2", { hidden: true });
      g.text("Turn the line on. At 110 feet the line is past the data: the depths stop at 100. Section 12.5 calls that extrapolation.");
      g.close();
      return { left: 60, right: 80, bottom: 80, top: 230 };
    },
    "12.5": function (g) {
      g.text("MATH 117 · 12.5 Prediction. The line is the book's rounded line. Drag p. Scores from 65 to 75 are interpolation. 50 and 90 are extrapolation.");
      g.open("Third exam and final exam");
      g.ex("y=-173.51+4.83x");
      g.ex("p=73", { sliderBounds: { min: "50", max: "90", step: "1" } });
      g.ex("-173.51+4.83p");
      g.ex("\\left(p,-173.51+4.83p\\right)");
      g.text("The book: x = 73 gives 179.08, x = 66 gives 145.27, and x = 90 gives 261.19, which cannot be a score out of 200.");
      g.close();
      g.open("Try It 12.11 · instrument practice and a math score", true);
      g.ex("y=72.5+2.8t", { hidden: true });
      g.ex("t=5", { hidden: true, sliderBounds: { min: "0", max: "10", step: "1" } });
      g.text("The book does not list the observed hours. At 5 hours the line gives 72.5 + 14 = 86.5.");
      g.close();
      return { left: 50, right: 95, bottom: 80, top: 280 };
    },
    "6.1": function (g) {
      g.text("MATH 117 · 6.1 The standard normal. Every number is from OpenStax. z = (x − mean) / sd. A positive z is to the right of the mean.");
      g.open("Example 6.1 · X ~ N(5, 6)");
      g.ex("\\frac{17-5}{6}");
      g.ex("\\frac{1-5}{6}");
      g.text("x = 17 is z = 2. x = 1 is z = −0.67, to two decimals.");
      g.close();
      g.open("Try It 6.1 · X ~ N(12, 3)", true);
      g.ex("\\frac{1-12}{3}");
      g.text("z = −3.67. The value 1 is 3.67 standard deviations left of 12.");
      g.close();
      g.open("Example 6.3 · Chile, 2009 to 2010, X ~ N(170, 6.28)", true);
      g.ex("\\frac{168-170}{6.28}");
      g.ex("170+1.27\\cdot 6.28");
      g.text("168 cm is z = −0.32. A z-score of 1.27 is 177.98 cm.");
      g.close();
      g.open("Example 6.5 · mean 50, standard deviation 6", true);
      g.ex("50-6");
      g.ex("50+6");
      g.ex("50-2\\cdot 6");
      g.ex("50+2\\cdot 6");
      g.ex("50-3\\cdot 6");
      g.ex("50+3\\cdot 6");
      g.text("68% from 44 to 56. 95% from 38 to 62. 99.7% from 32 to 68.");
      g.close();
      return { left: -4, right: 20, bottom: -5, top: 5 };
    },
    "6.2": function (g) {
      g.text("MATH 117 · 6.2 Area under the normal curve. A probability is an area: cdf, or the Left, Right, or Inner box. A percentile is a score: inversecdf. The book rounds these.");
      g.open("Example 6.8 · final exams, N(63, 5)");
      g.ex("N=\\operatorname{normaldist}\\left(63,5\\right)");
      g.ex("1-N.\\operatorname{cdf}\\left(65\\right)");
      g.ex("N.\\operatorname{inversecdf}\\left(0.90\\right)");
      g.ex("N.\\operatorname{inversecdf}\\left(0.70\\right)");
      g.text("P(X > 65) = 0.3446. The 90th percentile is 69.4: 90% of scores are at or below it. The 70th percentile is 65.6.");
      g.close();
      g.open("Try It 6.8 · golf, N(68, 3)", true);
      g.ex("\\operatorname{normaldist}\\left(68,3\\right).\\operatorname{cdf}\\left(65\\right)", { hidden: true });
      g.text("65 is one standard deviation below 68. Under this normal model, about 16% of golfers score below 65. The precise probability is 0.1587.");
      g.close();
      g.open("Example 6.9 · computer hours, N(2, 0.5)", true);
      g.ex("\\operatorname{normaldist}\\left(2,0.5\\right).\\operatorname{cdf}\\left(1.8,2.75\\right)", { hidden: true });
      g.ex("\\operatorname{normaldist}\\left(2,0.5\\right).\\operatorname{inversecdf}\\left(0.25\\right)", { hidden: true });
      g.text("Between 1.8 and 2.75 hours is 0.5886. The first quartile is a different task: 1.66 hours.");
      g.close();
      g.open("Example 6.11 · smartphone ages, N(36.9, 13.9)", true);
      g.ex("\\operatorname{normaldist}\\left(36.9,13.9\\right).\\operatorname{inversecdf}\\left(0.25\\right)", { hidden: true });
      g.ex("\\operatorname{normaldist}\\left(36.9,13.9\\right).\\operatorname{inversecdf}\\left(0.75\\right)", { hidden: true });
      g.ex("\\operatorname{normaldist}\\left(36.9,13.9\\right).\\operatorname{inversecdf}\\left(0.60\\right)", { hidden: true });
      g.text("Q1 = 27.52 and Q3 = 46.28, the book's 27.5246 and 46.2754. Forty percent are 40.4 or older, so use inversecdf(0.60).");
      g.close();
      return { left: 45, right: 85, bottom: -0.01, top: 0.1 };
    },
    "7.1": function (g) {
      g.text("MATH 117 · 7.1 The average of a sample. The second number inside normaldist is the standard error, σ divided by √n. The book rounds these.");
      g.open("Example 7.1 · mean 90, sd 15, n = 25");
      g.ex("\\operatorname{normaldist}\\left(90,15/\\sqrt{25}\\right).\\operatorname{cdf}\\left(85,92\\right)");
      g.ex("90+2\\cdot 3");
      g.text("Between 85 and 92 is 0.6997. Two standard errors above 90 is 96.");
      g.close();
      g.open("Try It 7.1 · mean 45, sd 8, n = 30", true);
      g.ex("\\operatorname{normaldist}\\left(45,8/\\sqrt{30}\\right).\\operatorname{cdf}\\left(42,50\\right)", { hidden: true });
      g.text("OpenStax prints the question. The worked answer is 0.9797, about 98% of the sample means.");
      g.close();
      g.open("Example 7.2 · soccer, mean 2, sd 0.5, n = 50", true);
      g.ex("\\operatorname{normaldist}\\left(2,0.5/\\sqrt{50}\\right).\\operatorname{cdf}\\left(1.8,2.3\\right)", { hidden: true });
      g.text("The sample mean is between 1.8 and 2.3 with probability 0.9977. One match, with standard deviation 0.5, is about 38%.");
      g.close();
      g.open("Example 7.3 · iPad ages, mean 34, sd 15, n = 100", true);
      g.ex("\\operatorname{normaldist}\\left(34,15/\\sqrt{100}\\right).\\operatorname{inversecdf}\\left(0.95\\right)", { hidden: true });
      g.ex("1-\\operatorname{normaldist}\\left(34,15/\\sqrt{100}\\right).\\operatorname{cdf}\\left(30\\right)", { hidden: true });
      g.text("The 95th percentile of the sample mean is 36.5. The probability the sample mean is over 30 is 0.9962.");
      g.close();
      return { left: 78, right: 102, bottom: -0.02, top: 0.16 };
    },
    "7.3": function (g) {
      g.text("MATH 117 · 7.3 Sample proportions. SE = √[p(1−p)/n]. Put that SE inside normaldist for Left / Right / Inner. Sample size uses (z/E)² p̂q̂; no prior → 0.5.");
      g.open("Worked · mean and SE, p = 0.64, n = 210");
      g.ex("\\sqrt{0.64\\cdot 0.36/210}");
      g.text("SE ≈ 0.03312 → 0.033. Mean of p-hat is just 0.64.");
      g.close();
      g.open("Worked · normal check, p = 0.6, n = 49", true);
      g.ex("\\sqrt{0.6\\cdot 0.4/49}", { hidden: true });
      g.text("SE ≈ 0.06999. np = 29.4 and n(1−p) = 19.6, both ≥ 10.");
      g.close();
      g.open("Worked · probability, p = 0.57, n = 580", true);
      g.ex("N=\\operatorname{normaldist}\\left(0.57,\\sqrt{0.57\\cdot 0.43/580}\\right)", { hidden: true });
      g.text("Inner from 324/580 to 336/580. About 0.3847. Counts must become shares first.");
      g.close();
      g.open("Your turn · p = 0.25, n = 71", true);
      g.ex("\\operatorname{normaldist}\\left(0.25,\\sqrt{0.25\\cdot 0.75/71}\\right)", { hidden: true });
      g.text("Left of 0.26 ≈ 0.5771. SE ≈ 0.0514.");
      g.close();
      g.open("Sample size · 90%, within 0.04", true);
      g.ex("(1.645/0.04)^{2}\\cdot 0.25", { hidden: true });
      g.text("422.816… round up → n = 423. No prior p-hat means use 0.5 × 0.5.");
      g.close();
      return { left: 0.50, right: 0.64, bottom: -2, top: 22 };
    },
    "7": function (g) {
      var L = function (xs) { return "\\left[" + xs.join(",") + "\\right]"; };
      var pick = function (name, mine, presets) {
        return name + "=" + L([mine].concat(presets)) + "\\left[k+1\\right]";
      };
      var cdf = function (a) { return "\\operatorname{normaldist}\\left(0,1\\right).\\operatorname{cdf}\\left(" + a + "\\right)"; };
      g.text("MATH 117 · Unit 7 Hypothesis tests for proportions. One proportion (9.5) or two proportions (10.3). Pick a case with k, or choose k = 0 and type your own numbers. The z-test curve below shades the p-value.");
      g.open("1 · Pick a case");
      g.ex("k=2", { sliderBounds: { min: "0", max: "10", step: "1" } });
      g.text("k = 0 your own numbers. One proportion: 1 test Q3 (44 of 103 vs 0.45, right), 2 test Q4 (64 of 379 vs 0.14, two-tailed), 3 test Q5 (145 of 215 vs 0.71, left), 4 test Q6 (32 of 315 vs 0.14, left), 5 Example 9.17 (53 of 100 vs 0.50, two-tailed), 6 Example 9.18 (43 of 150 vs 0.30, two-tailed), 7 Example 9.19 (17 of 42 vs 0.25, right). Two proportions: 8 test Q7 (229 of 689 vs 178 of 426, left), 9 Example 10.8 (20 of 200 vs 12 of 200, two-tailed), 10 Example 10.9 (156 of 2169 vs 183 of 2231, left).");
      g.close();
      g.open("2 · My own numbers (used when k = 0)", true);
      g.ex("u_m=1", { sliderBounds: { min: "1", max: "2", step: "1" } });
      g.text("u_m: 1 = one proportion, 2 = two proportions.");
      g.ex("u_t=3", { sliderBounds: { min: "1", max: "3", step: "1" } });
      g.text("u_t: 1 = left-tailed (Ha: p < p0), 2 = right-tailed (Ha: p > p0), 3 = two-tailed (Ha: p ≠ p0).");
      g.ex("x_1=64");
      g.ex("n_1=379");
      g.ex("p_0=0.14");
      g.text("p_0 is used only for one proportion.");
      g.ex("x_2=0");
      g.ex("n_2=1");
      g.text("x_2 and n_2 are used only for two proportions.");
      g.close();
      g.open("3 · What the case uses");
      g.ex(pick("M", "u_m", [1, 1, 1, 1, 1, 1, 1, 2, 2, 2]));
      g.ex(pick("T", "u_t", [2, 3, 1, 1, 3, 3, 2, 1, 3, 1]));
      g.ex(pick("x_a", "x_1", [44, 64, 145, 32, 53, 43, 17, 229, 20, 156]));
      g.ex(pick("n_a", "n_1", [103, 379, 215, 315, 100, 150, 42, 689, 200, 2169]));
      g.ex(pick("p_n", "p_0", [0.45, 0.14, 0.71, 0.14, 0.5, 0.3, 0.25, 0.5, 0.5, 0.5]));
      g.ex(pick("x_b", "x_2", [0, 0, 0, 0, 0, 0, 0, 178, 12, 183]));
      g.ex(pick("n_b", "n_2", [1, 1, 1, 1, 1, 1, 1, 426, 200, 2231]));
      g.text("M: 1 one proportion, 2 two proportions. T: 1 left, 2 right, 3 two-tailed. In the one-proportion test the null value is p_n.");
      g.close();
      g.open("4 · The test");
      g.ex("p_{a}=\\frac{x_a}{n_a}");
      g.text("p_a is the sample proportion p-hat. In two-proportion mode it is p-hat 1.");
      g.ex("p_{b}=\\left\\{M=2:\\frac{x_b}{n_b}\\right\\}");
      g.text("p_b is p-hat 2. It only shows for two proportions.");
      g.ex("p_{hc}=\\left\\{M=1:p_{a},\\frac{x_a+x_b}{n_a+n_b}\\right\\}");
      g.text("p_hc is p-hat for one proportion, the pooled proportion pc for two.");
      g.ex("S_{E}=\\left\\{M=1:\\sqrt{\\frac{p_n\\left(1-p_n\\right)}{n_a}},\\sqrt{p_{hc}\\left(1-p_{hc}\\right)\\left(\\frac{1}{n_a}+\\frac{1}{n_b}\\right)}\\right\\}");
      g.text("S_E, the standard error of the test. One proportion uses p0. Two proportions use the pooled pc.");
      g.ex("z_{0}=\\left\\{M=1:\\frac{p_a-p_n}{S_E},\\frac{p_a-p_b}{S_E}\\right\\}");
      g.ex("p_{val}=\\left\\{T=1:" + cdf("z_0") + ",T=2:1-" + cdf("z_0") + ",2\\left(1-" + cdf("\\left|z_0\\right|") + "\\right)\\right\\}");
      g.text("Left tail: the area left of z. Right tail: the area right of z. Two-tailed: twice the area beyond |z|.");
      g.close();
      g.open("5 · Rounded as WAMAP asks");
      g.ex("z_{r}=\\operatorname{round}\\left(z_0,3\\right)");
      g.ex("p_{r}=\\operatorname{round}\\left(p_{val},4\\right)");
      g.text("Test question 4 prints 0.1054 for z = 1.620. That is twice the tail rounded to 0.0527. The exact p-value is 0.1053.");
      g.ex("\\alpha=0.05", { sliderBounds: { min: "0.01", max: "0.1", step: "0.01" } });
      g.ex("d=\\left\\{p_{val}\\le\\alpha:1,0\\right\\}");
      g.text("d = 1: p-value ≤ α, reject H0. d = 0: p-value > α, fail to reject H0.");
      g.ex("c_{k}=\\left\\{M=1:\\min\\left(n_ap_n,n_a\\left(1-p_n\\right)\\right),\\min\\left(x_a,n_a-x_a,x_b,n_b-x_b\\right)\\right\\}");
      g.text("c_k is the smallest count the conditions check. It should be greater than 5.");
      g.close();
      g.open("6 · The curve and the p-value");
      g.ex("f\\left(x\\right)=\\frac{1}{\\sqrt{2\\pi}}e^{-x^{2}/2}");
      g.ex("y=f\\left(x\\right)\\left\\{-5\\le x\\le5\\right\\}", { color: "#2a6f7a" });
      g.ex("c_{L}=\\left\\{T=1:z_0,T=3:-\\left|z_0\\right|,-100\\right\\}", { hidden: true });
      g.ex("c_{R}=\\left\\{T=2:z_0,T=3:\\left|z_0\\right|,100\\right\\}", { hidden: true });
      g.ex("0\\le y\\le f\\left(x\\right)\\left\\{x\\le c_L\\right\\}", { color: "#c0392b", fillOpacity: "0.55", lines: false });
      g.ex("0\\le y\\le f\\left(x\\right)\\left\\{x\\ge c_R\\right\\}", { color: "#c0392b", fillOpacity: "0.55", lines: false });
      g.ex("\\left(z_0,0\\right)", { color: "#1c242c", showLabel: true, label: "z" });
      g.text("The curve is the standard normal. The red area is the p-value. For a two-tailed test both tails are shaded and their total is the p-value.");
      g.close();
      return { left: -5, right: 5, bottom: -0.08, top: 0.46 };
    },
    "8": function (g) {
      var L = function (xs) { return "\\left[" + xs.join(",") + "\\right]"; };
      var pick = function (name, mine, presets) {
        return name + "=" + L([mine].concat(presets)) + "\\left[k+1\\right]";
      };
      var tcdf = function (a) { return "\\operatorname{tdist}\\left(d_f\\right).\\operatorname{cdf}\\left(" + a + "\\right)"; };
      var zcdf = function (a) { return "\\operatorname{normaldist}\\left(0,1\\right).\\operatorname{cdf}\\left(" + a + "\\right)"; };
      g.text("MATH 117 · Unit 8 Hypothesis tests for means. One mean (9.5), two independent means (10.1) or matched pairs (10.4). σ is unknown, so the curve is Student's t. Pick a case with k, or choose k = 0 and type your own numbers.");
      g.open("1 · Pick a case");
      g.ex("k=6", { sliderBounds: { min: "0", max: "18", step: "1" } });
      g.text("k = 0 your own numbers. One mean: 1 test Q4 (n 618, 80.6 vs 79.9, right), 2 test Q5 (6 values vs 57.2, left), 3 Example 9.16 (10 scores vs 65, right), 4 Example 9.20 (11 values vs 1, right), 5 Try It 9.20 (15 boiling points vs 200, right). Two means: 6 test Q6 (poor vs rich shower times, two-tailed), 7 Example 10.1 (girls vs boys, two-tailed), 8 Example 10.2 (College A vs B, right), 9 Try It 10.2 (Company A vs B, right), 10 Example 10.3 (online vs face-to-face, left). Matched pairs, d is the difference list: 11 test Q7 (n 18, mean −13.7, s 18.1, left), 12 test Q8 (memory, before − after, left), 13 Example 10.11 (left), 14 Try It 10.11 (left), 15 Example 10.12 (right), 16 Example 10.13 (two-tailed), 17 Try It 10.12 (right), 18 Try It 10.13 (two-tailed).");
      g.close();
      g.open("2 · My own numbers (used when k = 0)", true);
      g.ex("u_m=2", { sliderBounds: { min: "1", max: "3", step: "1" } });
      g.text("u_m: 1 = one mean, 2 = two independent means, 3 = matched pairs.");
      g.ex("u_t=3", { sliderBounds: { min: "1", max: "3", step: "1" } });
      g.text("u_t: 1 = left-tailed, 2 = right-tailed, 3 = two-tailed.");
      g.ex("n_1=11");
      g.ex("m_1=27.4545");
      g.ex("s_1=7.8786");
      g.text("n_1, m_1, s_1: sample size, mean and standard deviation. For one mean and matched pairs these are the only sample values. For matched pairs use the mean d-bar and the standard deviation s_d of the differences, and n = number of pairs.");
      g.ex("n_2=12");
      g.ex("m_2=41.0833");
      g.ex("s_2=11.1719");
      g.text("n_2, m_2, s_2: used only for two independent means.");
      g.ex("h_u=0");
      g.text("h_u: the number in H0 for one mean. Matched pairs use 0. Two means use the difference 0.");
      g.close();
      g.open("3 · What the case uses");
      g.ex(pick("M", "u_m", ["1", "1", "1", "1", "1", "2", "2", "2", "2", "2", "3", "3", "3", "3", "3", "3", "3", "3"]));
      g.ex(pick("T", "u_t", ["2", "1", "2", "2", "2", "3", "3", "2", "2", "1", "1", "1", "1", "1", "2", "3", "2", "3"]));
      g.ex(pick("n_a", "n_1", ["618", "6", "10", "11", "15", "11", "9", "11", "15", "30", "18", "10", "8", "9", "4", "7", "4", "5"]));
      g.ex(pick("m_a", "m_1", ["80.6", "\\operatorname{mean}\\left(\\left[53.2,39.5,42,42.5,47.5,42.5\\right]\\right)", "\\operatorname{mean}\\left(\\left[65,65,70,67,66,63,63,68,72,71\\right]\\right)", "\\operatorname{mean}\\left(\\left[1.11,1.07,1.11,1.07,1.12,1.08,0.98,0.98,1.02,0.95,0.95\\right]\\right)", "\\operatorname{mean}\\left(\\left[205,206,206,202,199,194,197,198,198,201,201,202,207,211,205\\right]\\right)", "\\operatorname{mean}\\left(\\left[22,38,25,30,35,15,36,21,24,36,20\\right]\\right)", "2", "4", "5", "\\operatorname{mean}\\left(\\left[67.6,41.2,85.3,55.9,82.4,91.2,73.5,94.1,64.7,64.7,70.6,38.2,61.8,88.2,70.6,58.8,91.2,73.5,82.4,35.5,94.1,88.2,64.7,55.9,88.2,97.1,85.3,61.8,79.4,79.4\\right]\\right)", "-13.7", "\\operatorname{mean}\\left(\\left[4,2,2,-10,-9,0,-2,5,-6,-8\\right]\\right)", "\\operatorname{mean}\\left(\\left[0.2,-4.1,-1.6,-1.8,-3.2,-2,-2.9,-9.6\\right]\\right)", "\\operatorname{mean}\\left(\\left[-10,-3,-16,11,1,-15,-27,-17,-21\\right]\\right)", "\\operatorname{mean}\\left(\\left[90,11,-8,-8\\right]\\right)", "\\operatorname{mean}\\left(\\left[2,12,7,-1,2,0,4\\right]\\right)", "\\operatorname{mean}\\left(\\left[80,200,280,-50\\right]\\right)", "\\operatorname{mean}\\left(\\left[15,2,37,29,26\\right]\\right)"]));
      g.ex(pick("s_a", "s_1", ["11.9", "\\operatorname{stdev}\\left(\\left[53.2,39.5,42,42.5,47.5,42.5\\right]\\right)", "\\operatorname{stdev}\\left(\\left[65,65,70,67,66,63,63,68,72,71\\right]\\right)", "\\operatorname{stdev}\\left(\\left[1.11,1.07,1.11,1.07,1.12,1.08,0.98,0.98,1.02,0.95,0.95\\right]\\right)", "\\operatorname{stdev}\\left(\\left[205,206,206,202,199,194,197,198,198,201,201,202,207,211,205\\right]\\right)", "\\operatorname{stdev}\\left(\\left[22,38,25,30,35,15,36,21,24,36,20\\right]\\right)", "\\sqrt{0.75}", "1.5", "1.2", "\\operatorname{stdev}\\left(\\left[67.6,41.2,85.3,55.9,82.4,91.2,73.5,94.1,64.7,64.7,70.6,38.2,61.8,88.2,70.6,58.8,91.2,73.5,82.4,35.5,94.1,88.2,64.7,55.9,88.2,97.1,85.3,61.8,79.4,79.4\\right]\\right)", "18.1", "\\operatorname{stdev}\\left(\\left[4,2,2,-10,-9,0,-2,5,-6,-8\\right]\\right)", "\\operatorname{stdev}\\left(\\left[0.2,-4.1,-1.6,-1.8,-3.2,-2,-2.9,-9.6\\right]\\right)", "\\operatorname{stdev}\\left(\\left[-10,-3,-16,11,1,-15,-27,-17,-21\\right]\\right)", "\\operatorname{stdev}\\left(\\left[90,11,-8,-8\\right]\\right)", "\\operatorname{stdev}\\left(\\left[2,12,7,-1,2,0,4\\right]\\right)", "\\operatorname{stdev}\\left(\\left[80,200,280,-50\\right]\\right)", "\\operatorname{stdev}\\left(\\left[15,2,37,29,26\\right]\\right)"]));
      g.ex(pick("n_b", "n_2", ["2", "2", "2", "2", "2", "12", "16", "9", "20", "30", "2", "2", "2", "2", "2", "2", "2", "2"]));
      g.ex(pick("m_b", "m_2", ["0", "0", "0", "0", "0", "\\operatorname{mean}\\left(\\left[25,40,32,53,45,47,51,55,54,28,35,28\\right]\\right)", "3.2", "3.5", "4.5", "\\operatorname{mean}\\left(\\left[77.9,95.3,81.2,74.1,98.8,88.2,85.9,92.9,87.1,88.2,69.4,57.6,69.4,67.1,97.6,85.9,88.2,91.8,78.8,71.8,98.8,61.2,92.9,90.6,97.6,100,95.3,83.5,92.9,89.4\\right]\\right)", "0", "0", "0", "0", "0", "0", "0", "0"]));
      g.ex(pick("s_b", "s_2", ["1", "1", "1", "1", "1", "\\operatorname{stdev}\\left(\\left[25,40,32,53,45,47,51,55,54,28,35,28\\right]\\right)", "1", "1", "0.8", "\\operatorname{stdev}\\left(\\left[77.9,95.3,81.2,74.1,98.8,88.2,85.9,92.9,87.1,88.2,69.4,57.6,69.4,67.1,97.6,85.9,88.2,91.8,78.8,71.8,98.8,61.2,92.9,90.6,97.6,100,95.3,83.5,92.9,89.4\\right]\\right)", "1", "1", "1", "1", "1", "1", "1", "1"]));
      g.ex(pick("h_0", "h_u", ["79.9", "57.2", "65", "1", "200", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"]));
      g.text("M: 1 one mean, 2 two independent means, 3 matched pairs. T: 1 left, 2 right, 3 two-tailed. h_0 is the number in H0 for one mean. Matched pairs and two means test against 0.");
      g.close();
      g.open("4 · The test");
      g.ex("v_{a}=\\frac{s_a^{2}}{n_a}");
      g.ex("v_{b}=\\left\\{M=2:\\frac{s_b^{2}}{n_b},0\\right\\}");
      g.text("v_a and v_b are the squared standard errors of each sample mean. v_b is 0 unless there are two independent samples.");
      g.ex("S_{E}=\\sqrt{v_a+v_b}");
      g.text("S_E, the standard error. One mean and matched pairs: s over the square root of n. Two means: the unpooled square root of s1²/n1 + s2²/n2.");
      g.ex("t_{0}=\\left\\{M=2:\\frac{m_a-m_b}{S_E},\\frac{m_a-h_0}{S_E}\\right\\}");
      g.ex("d_{f}=\\left\\{M=2:\\frac{\\left(v_a+v_b\\right)^{2}}{\\frac{v_a^{2}}{n_a-1}+\\frac{v_b^{2}}{n_b-1}},n_a-1\\right\\}");
      g.text("df. One mean and matched pairs: n − 1. Two means: the Welch formula, which is usually not a whole number. Do not round it.");
      g.ex("p_{t}=\\left\\{T=1:" + tcdf("t_0") + ",T=2:1-" + tcdf("t_0") + ",1-" + tcdf("\\left|t_0\\right|") + "\\right\\}");
      g.text("p_t is the area in the tail: left of t, right of t, or beyond |t| for a two-tailed test.");
      g.ex("p_{val}=\\left\\{T=3:2p_t,p_t\\right\\}");
      g.text("p-value. Two-tailed: twice the tail.");
      g.close();
      g.open("5 · Rounded as WAMAP asks");
      g.ex("t_{r}=\\operatorname{round}\\left(t_0,3\\right)");
      g.ex("p_{k}=\\left\\{T=3:2\\operatorname{round}\\left(p_t,4\\right),\\operatorname{round}\\left(p_{val},4\\right)\\right\\}");
      g.text("p_k is the test key's p-value. The key rounds the tail to 4 places first, then doubles for two tails. Test question 6 shows 0.0028. The exact p-value is 0.00286, which is 0.0029 to four places. The decision is the same.");
      g.ex("\\alpha=0.05", { sliderBounds: { min: "0.01", max: "0.1", step: "0.01" } });
      g.ex("d=\\left\\{p_{val}\\le\\alpha:1,0\\right\\}");
      g.text("d = 1: p-value ≤ α, reject H0. d = 0: p-value > α, fail to reject H0.");
      g.ex("p_{z}=\\left\\{T=1:" + zcdf("t_0") + ",T=2:1-" + zcdf("t_0") + ",2\\left(1-" + zcdf("\\left|t_0\\right|") + "\\right)\\right\\}");
      g.text("p_z is what a z-test (normal curve) would give for the same statistic. It is too small when the sample is small. Use it only when σ is known.");
      g.close();
      g.open("6 · The curve and the p-value");
      g.ex("f\\left(x\\right)=\\operatorname{tdist}\\left(d_f\\right).\\operatorname{pdf}\\left(x\\right)");
      g.ex("y=f\\left(x\\right)\\left\\{-5\\le x\\le5\\right\\}", { color: "#2a6f7a" });
      g.ex("c_{L}=\\left\\{T=1:t_0,T=3:-\\left|t_0\\right|,-100\\right\\}", { hidden: true });
      g.ex("c_{R}=\\left\\{T=2:t_0,T=3:\\left|t_0\\right|,100\\right\\}", { hidden: true });
      g.ex("0\\le y\\le f\\left(x\\right)\\left\\{x\\le c_L\\right\\}", { color: "#c0392b", fillOpacity: "0.55", lines: false });
      g.ex("0\\le y\\le f\\left(x\\right)\\left\\{x\\ge c_R\\right\\}", { color: "#c0392b", fillOpacity: "0.55", lines: false });
      g.ex("\\left(t_0,0\\right)", { color: "#1c242c", showLabel: true, label: "t" });
      g.text("The curve is Student's t with df = d_f. The red area is the p-value. For a two-tailed test both tails are shaded. If t is beyond ±5 the point is off the chart and the p-value is almost 0.");
      g.close();
      return { left: -5, right: 5, bottom: -0.08, top: 0.46 };
    },
    "11.3": function (g) {
      var L = function (xs) { return "\\left[" + xs.join(",") + "\\right]"; };
      var cases = function (name, rows) {
        var parts = rows.map(function (r, i) { return "k=" + (i + 1) + ":" + L(r); });
        return name + "=\\left\\{" + parts.join(",") + "," + "U_" + name.slice(-1) + "\\right\\}";
      };
      var cdf = function (a) { return "\\operatorname{chisqdist}\\left(d_f\\right).\\operatorname{cdf}\\left(" + a + "\\right)"; };
      g.text("MATH 117 · 11.3 Test of independence. Two categorical variables, one contingency table. Pick a case with k, or choose k = 0 and type your own counts. The curve is chi-square with df = (rows − 1)(columns − 1). The p-value is always the area to the right.");
      g.open("1 · Pick a case");
      g.ex("k=1", { sliderBounds: { min: "0", max: "5", step: "1" } });
      g.text("k = 0 your own table. 1 movie preference by age group (3 by 3). 2 volunteer hours by type of volunteer (3 by 3, book). 3 breakfast by commuter or resident (2 by 2). 4 Try It A, work status and class format (2 by 2). 5 Try It B, pizza topping by section (2 by 3).");
      g.close();
      g.open("2 · My own table (used when k = 0)", true);
      g.ex("n_r=3", { sliderBounds: { min: "2", max: "3", step: "1" } });
      g.ex("n_c=3", { sliderBounds: { min: "2", max: "4", step: "1" } });
      g.text("n_r rows (2 or 3) and n_c columns (2, 3 or 4). Put the counts, not percents, in U_1, U_2, U_3. Leave zeros in unused spots.");
      g.ex("U_1=" + L([52, 38, 20, 0]));
      g.ex("U_2=" + L([41, 45, 44, 0]));
      g.ex("U_3=" + L([22, 37, 61, 0]));
      g.close();
      g.open("3 · Observed counts for the case");
      g.ex("r_{o}=" + L(["n_r", "3", "3", "2", "2", "2"]) + "\\left[k+1\\right]", { hidden: true });
      g.ex("c_{o}=" + L(["n_c", "3", "3", "2", "2", "3"]) + "\\left[k+1\\right]", { hidden: true });
      g.ex(cases("O_1", [[52, 38, 20, 0], [111, 96, 48, 0], [48, 32, 0, 0], [68, 52, 0, 0], [34, 41, 25, 0]]));
      g.ex(cases("O_2", [[41, 45, 44, 0], [96, 133, 61, 0], [27, 43, 0, 0], [44, 76, 0, 0], [38, 36, 26, 0]]));
      g.ex(cases("O_3", [[22, 37, 61, 0], [91, 150, 53, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]));
      g.text("Each list is one row of the table, in order. The row for the case is cut to its n_c columns below.");
      g.ex("P_1=O_1\\left[1...c_o\\right]");
      g.ex("P_2=O_2\\left[1...c_o\\right]");
      g.ex("P_3=O_3\\left[1...c_o\\right]");
      g.close();
      g.open("4 · Totals and expected counts");
      g.ex("R_1=\\operatorname{total}\\left(P_1\\right)");
      g.ex("R_2=\\operatorname{total}\\left(P_2\\right)");
      g.ex("R_3=\\operatorname{total}\\left(P_3\\right)");
      g.text("R_1, R_2, R_3 are the row totals. R_3 is 0 for a 2-row table.");
      g.ex("C=P_1+P_2+P_3");
      g.text("C is the list of column totals.");
      g.ex("N=R_1+R_2+R_3");
      g.text("N is the grand total.");
      g.ex("E_1=\\frac{R_1C}{N}");
      g.ex("E_2=\\frac{R_2C}{N}");
      g.ex("E_3=\\left\\{r_o\\ge3:\\frac{R_3C}{N},0P_3\\right\\}");
      g.text("E = (row total)(column total) / grand total, one list for each row. Every expected count must be at least 5.");
      g.ex("m_E=\\min\\left(\\min\\left(E_1\\right),\\min\\left(E_2\\right),\\left\\{r_o\\ge3:\\min\\left(E_3\\right),\\min\\left(E_1\\right)\\right\\}\\right)");
      g.ex("c_k=\\left\\{m_E\\ge5:1,0\\right\\}");
      g.text("m_E is the smallest expected count. c_k = 1: every E is at least 5, the test may be used. c_k = 0: combine categories or collect more data.");
      g.close();
      g.open("5 · The test statistic and the p-value");
      g.ex("X_1=\\frac{\\left(P_1-E_1\\right)^{2}}{E_1}");
      g.ex("X_2=\\frac{\\left(P_2-E_2\\right)^{2}}{E_2}");
      g.ex("X_3=\\left\\{r_o\\ge3:\\frac{\\left(P_3-E_3\\right)^{2}}{E_3},0P_3\\right\\}");
      g.text("Each X is (O − E)² / E for one cell. Add every cell.");
      g.ex("\\chi_0=\\operatorname{total}\\left(X_1\\right)+\\operatorname{total}\\left(X_2\\right)+\\operatorname{total}\\left(X_3\\right)");
      g.ex("d_{f}=\\left(r_o-1\\right)\\left(c_o-1\\right)");
      g.ex("p_{val}=1-" + cdf("\\chi_0"));
      g.text("p-value: the area to the right of the test statistic under the chi-square curve with d_f degrees of freedom. Never two-tailed.");
      g.ex("\\alpha=0.05", { sliderBounds: { min: "0.01", max: "0.1", step: "0.01" } });
      g.ex("d=\\left\\{p_{val}\\le\\alpha:1,0\\right\\}");
      g.text("d = 1: p-value ≤ α, reject H0, the variables are dependent. d = 0: p-value > α, do not reject H0, no evidence of dependence.");
      g.close();
      g.open("6 · The curve and the p-value");
      g.ex("f\\left(x\\right)=\\operatorname{chisqdist}\\left(d_f\\right).\\operatorname{pdf}\\left(x\\right)");
      g.ex("y=f\\left(x\\right)\\left\\{0.05\\le x\\le45\\right\\}", { color: "#2a6f7a" });
      g.ex("0\\le y\\le f\\left(x\\right)\\left\\{\\chi_0\\le x\\le45\\right\\}", { color: "#c0392b", fillOpacity: "0.55", lines: false });
      g.ex("\\left(\\chi_0,0\\right)", { color: "#1c242c", showLabel: true, label: "χ²" });
      g.text("The red area to the right of χ² is the p-value. If χ² is past the right edge of the chart, the p-value is almost 0.");
      g.close();
      return { left: -2, right: 45, bottom: -0.04, top: 0.3 };
    },
    "9.3": function (g) {
      g.text("MATH 117 · 9.3 The distribution for the test. The curve is centered at the null value. Mean: SE = σ/√n. Proportion: SE = √[pq/n], with np and nq both over 5. σ unknown: Student's t with n − 1 degrees of freedom.");
      g.open("Mean, σ known · σ = 0.5, n = 10");
      g.ex("0.5/\\sqrt{10}");
      g.text("SE ≈ 0.1581. Section 9.4 baker example.");
      g.close();
      g.open("Mean, σ known · σ = 5, n = 108", true);
      g.ex("5/\\sqrt{108}", { hidden: true });
      g.text("SE ≈ 0.4811. Practice 25: use the normal distribution.");
      g.close();
      g.open("Proportion · p = 0.42, n = 100", true);
      g.ex("\\sqrt{0.42\\cdot 0.58/100}", { hidden: true });
      g.text("SE ≈ 0.0494. np = 42 and nq = 58, both over 5. Practice 26: normal, centered at 0.42.");
      g.close();
      g.open("Mean, σ unknown · n = 20", true);
      g.ex("20-1", { hidden: true });
      g.text("df = 19. Practice 24: Student's t.");
      g.close();
      return { left: 0, right: 25, bottom: -2, top: 22 };
    },
    "9.4": function (g) {
      g.text("MATH 117 · 9.4 The p-value. Assume the null is true. The p-value is the area as extreme or more extreme than the sample. Reject H0 when α > p-value.");
      g.open("Example 9.9 · baker, right tail");
      g.ex("1-\\operatorname{normaldist}\\left(15,0.5/\\sqrt{10}\\right).\\operatorname{cdf}\\left(17\\right)");
      g.text("About 0. 17 cm is about 12.6 standard errors above 15.");
      g.close();
      g.open("Try It 9.9 · right tail", true);
      g.ex("1-\\operatorname{normaldist}\\left(12,1/\\sqrt{36}\\right).\\operatorname{cdf}\\left(12.5\\right)", { hidden: true });
      g.text("0.00135. The book gives 0.0013.");
      g.close();
      g.open("Decision · compare with α", true);
      g.ex("\\alpha=0.05", { hidden: true });
      g.ex("p=0.03", { hidden: true });
      g.text("α > p, so reject H0. If α ≤ p, do not reject.");
      g.close();
      return { left: 10, right: 20, bottom: -2, top: 22 };
    },
  };

  return {
    build: function (section) {
      var g = new Graph();
      var bounds = specs[section](g);
      Calc.setBlank();
      Calc.setExpressions(g.items);
      Calc.setMathBounds(bounds);
      return g.items.length;
    },
    sections: Object.keys(specs),
  };
})();
