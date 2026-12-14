// Desmos class graph for section 11.1, Facts About the Chi-Square Distribution.
// Paste into the console on https://www.desmos.com/calculator, then run M117_11_1.build().
// Desmos has no chi-square command, so the graph writes the density with (k/2-1)! and
// finds right-tail areas by integrating it. It matches the book's table to 3 decimals.
window.M117_11_1 = (function () {
  var items = [];
  var n = 0;
  var folder;
  function id() { return "c" + n++; }
  function text(t) { items.push({ type: "text", id: id(), text: t, folderId: folder }); }
  function open(title, collapsed) {
    folder = id();
    items.push({ type: "folder", id: folder, title: title, collapsed: !!collapsed });
  }
  function close() { folder = undefined; }
  function ex(latex, extra) {
    var e = { type: "expression", id: id(), latex: latex, folderId: folder, color: "#2a6f7a" };
    for (var k in extra || {}) e[k] = extra[k];
    items.push(e);
  }
  var top = "c+12\\sqrt{2k}+60";

  return {
    build: function () {
      items = []; n = 0; folder = undefined;
      text("MATH 117 · 11.1 Facts about the chi-square distribution. Slide k to change the degrees of freedom. The shaded area is the right tail, the same area the book's table and the TI-84 χ²cdf( ) give.");
      open("The curve and its right tail");
      ex("k=5", { sliderBounds: { min: "1", max: "30", step: "1" } });
      ex("c=11.07", { sliderBounds: { min: "0", max: "50", step: "0.001" } });
      ex("f\\left(x\\right)=\\frac{x^{k/2-1}e^{-x/2}}{2^{k/2}\\left(k/2-1\\right)!}\\left\\{x>0\\right\\}", { hidden: false, lineStyle: "SOLID" });
      ex("0\\le y\\le f\\left(x\\right)\\left\\{x\\ge c\\right\\}", { fillOpacity: 0.35, lines: false });
      ex("x=c", { lineStyle: "DASHED" });
      ex("p=\\int_{c}^{" + top + "}f\\left(x\\right)dx");
      text("p is the right-tail area P(χ² > c). With k = 5 and c = 11.07, p = 0.050, so 11.07 is the 5% critical value for 5 degrees of freedom.");
      close();
      open("Mean, spread, and peak");
      ex("\\mu=k");
      ex("\\sigma=\\sqrt{2k}");
      ex("\\left(k,0\\right)", { pointStyle: "POINT", label: "mean = df", showLabel: true });
      ex("\\max\\left(k-2,0\\right)", {});
      text("The mean equals k. The standard deviation is the square root of 2k. The peak (mode) is at k − 2 for k ≥ 2, so the mean sits to the right of the peak: the curve is skewed right.");
      close();
      open("Critical value from alpha", true);
      ex("\\alpha=0.05", { sliderBounds: { min: "0.001", max: "0.25", step: "0.001" } });
      ex("c_{est}=k\\left(1-\\frac{2}{9k}+\\operatorname{normaldist}\\left(0,1\\right).\\operatorname{inversecdf}\\left(1-\\alpha\\right)\\sqrt{\\frac{2}{9k}}\\right)^{3}");
      text("c_est is the Wilson-Hilferty estimate of the critical value (close for k ≥ 3). Type its value into c and read p. Nudge c until p equals α. For k = 5 and α = 0.05 the table says 11.070.");
      close();
      open("Z squared is chi-square with 1 df", true);
      ex("2\\left(1-\\operatorname{normaldist}\\left(0,1\\right).\\operatorname{cdf}\\left(1.96\\right)\\right)");
      text("P(|Z| > 1.96) = 0.05, and Z² > 3.841 is the same event. That is the right-tail 5% point of chi-square with 1 df: 3.841 = 1.96².");
      close();
      open("Between two values", true);
      ex("a=4", { sliderBounds: { min: "0", max: "40", step: "0.1" } });
      ex("b=10", { sliderBounds: { min: "0", max: "40", step: "0.1" } });
      ex("\\int_{a}^{b}f\\left(x\\right)dx");
      text("The area between a and b is P(a < χ² < b). Left tail is 1 − right tail.");
      close();
      Calc.setBlank();
      Calc.setExpressions(items);
      Calc.setMathBounds({ left: -2, right: 30, bottom: -0.05, top: 0.3 });
      return items.length;
    },
  };
})();
