"""8 Jan 2020 Shift 2, Maths (Q1-Q25), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(23)

q(1, "Three Dimensional Geometry",
  p(r"The mirror image of the point \((1, 2, 3)\) in a plane is \(\left(-\frac{7}{3}, -\frac{4}{3}, -\frac{1}{3}\right)\). Which of the following points lies on this plane?"),
  opts(r"\((1, -1, 1)\)", r"\((-1, -1, 1)\)", r"\((1, 1, 1)\)", r"\((-1, -1, -1)\)"),
  ["A"],
  p(img(1, 23, (180, 555, 400, 815), "A plane drawn as a slanted parallelogram. The point P lies above it and its mirror image Q lies below it, joined by a vertical line that meets the plane at right angles at the mid-point M."),
    r"Mid point \(M = \left(\frac{-2}{3}, \frac{2 - \frac{4}{3}}{2}, \frac{3 - \frac{1}{3}}{2}\right) = \left(\frac{-2}{3}, \frac{1}{3}, \frac{4}{3}\right)\)",
    r"DR of \(PM = \left(1 + \frac{2}{3}, 2 - \frac{1}{3}, 3 - \frac{4}{3}\right) = \left(\frac{5}{3}, \frac{5}{3}, \frac{5}{3}\right) = (1, 1, 1)\)",
    r"Normal: \((\vec{r} - \vec{a}) \cdot \vec{n} = 0\)",
    r"\(\left(x + \frac{2}{3}\right) + \left(y - \frac{1}{3}\right) + \left(z - \frac{4}{3}\right) = 0\)",
    r"\(x + y + z = 1\)",
    r"\((1, -1, 1)\) satisfies this plane"))

q(2, "Binomial Theorem",
  p(r"If \(\alpha\) and \(\beta\) be the coefficients of \(x^4\) and \(x^2\) respectively in the expansion of \(\left(x + \sqrt{x^2 - 1}\right)^6 + \left(x - \sqrt{x^2 - 1}\right)^6\), then:"),
  opts(r"\(\alpha - \beta = -132\)", r"\(\alpha + \beta = -30\)", r"\(\alpha + \beta = 60\)", r"\(\alpha - \beta = 60\)"),
  ["A"],
  p(r"\(2\left[{}^6C_0\, x^6 + {}^6C_2\, x^4 (x^2 - 1) + {}^6C_4\, x^2 (x^2 - 1)^2 + {}^6C_6 (x^2 - 1)^3\right]\)",
    r"\(\alpha = 2\left[-{}^6C_2 - 2\,{}^6C_4 - 3\right] = -2[15 + 30 + 3] = -96\)",
    r"\(\beta = 2\left[{}^6C_4 + 3\right] = 2[15 + 3] = 36\)",
    r"\(\alpha - \beta = -96 - 36 = -132\)"))

at(24)

q(3, "Application of Integrals",
  p(r"The area (in sq. units) of the region \(\{(x, y) \in \mathbb{R}^2 : x^2 \le y \le 3 - 2x\}\), is:"),
  opts(r"\(\frac{32}{3}\)", r"\(\frac{29}{3}\)", r"\(\frac{31}{3}\)", r"\(\frac{34}{3}\)"),
  ["A"],
  p(r"\(x^2 \le y \le -2x + 3\)",
    r"\(x^2 = -2x + 3\)",
    r"\(x^2 + 2x - 3 = 0\)",
    r"\((x + 3)(x - 1) = 0\)",
    r"\(x = -3,\ x = 1\)",
    img(3, 24, (185, 620, 530, 795), "The upward parabola y = x squared with its vertex at the origin and the straight line y = 3 minus 2x falling from left to right; they meet at x = -3 and x = 1, marked on the x-axis with dashed vertical lines, and the region between the line above and the parabola below is shaded with slanted lines."),
    r"Area \(= \displaystyle\int_{-3}^{1} (-2x + 3 - x^2)\,dx\)",
    r"\(= \left(-x^2 + 3x - \frac{x^3}{3}\right)_{-3}^{1}\)",
    r"\(= \left(-1 + 3 - \frac{1}{3} + 9 + 9 - 9\right)\)",
    r"\(= 11 - \frac{1}{3} = \frac{32}{3}\) sq. units"))

q(4, "Relations and Functions",
  p(r"Let \(f : (1, 3) \to \mathbb{R}\) be a function defined by \(f(x) = \frac{x[x]}{1 + x^2}\), where \([x]\) denotes the greatest integer \(\le x\). Then the range of \(f\) is:"),
  opts(r"\(\left(\frac{2}{5}, \frac{3}{5}\right] \cup \left(\frac{3}{4}, \frac{4}{5}\right]\)", r"\(\left(\frac{2}{5}, \frac{1}{2}\right) \cup \left(\frac{3}{5}, \frac{4}{5}\right]\)",
       r"\(\left(\frac{2}{5}, \frac{4}{5}\right]\)", r"\(\left(\frac{3}{5}, \frac{4}{5}\right)\)"),
  ["B"],
  p(r"For \(1 \lt x \lt 2\): \(f(x) = \frac{x}{x^2 + 1} = \frac{1}{x + \frac{1}{x}}\)",
    r"For \(2 \le x \lt 3\): \(f(x) = \frac{2x}{x^2 + 1} = \frac{2}{x + \frac{1}{x}}\)",
    r"\(x + \frac{1}{x}\) is increasing for \(x \in (1, \infty)\)",
    r"So for \(1 \lt x \lt 2\), \(f(x) \in \left(\frac{2}{5}, \frac{1}{2}\right)\)",
    r"For \(2 \le x \lt 3\), \(f(x) \in \left(\frac{6}{10}, \frac{4}{5}\right] = \left(\frac{3}{5}, \frac{4}{5}\right]\)",
    r"Range \(= \left(\frac{2}{5}, \frac{1}{2}\right) \cup \left(\frac{3}{5}, \frac{4}{5}\right]\)"))

at(25)

q(5, "Probability",
  p(r"Let A and B be two events such that the probability that exactly one of them occurs is \(\frac{2}{5}\) and the probability that A or B occurs is \(\frac{1}{2}\), then the probability of both of them occur together is:"),
  opts(r"0.01", r"0.10", r"0.02", r"0.20"),
  ["B"],
  p(r"\(P(A) + P(B) - 2P(A \cap B) = \frac{2}{5}\) ... (1)",
    r"\(P(A) + P(B) - P(A \cap B) = \frac{1}{2}\) ... (2)",
    r"eq(2) \(-\) eq(1)",
    r"\(P(A \cap B) = \frac{1}{2} - \frac{2}{5} = \frac{5 - 4}{10} = \frac{1}{10} = 0.10\)"))

q(6, "Conic Sections",
  p(r"If a hyperbola passes through the point \(P(10, 16)\) and it has vertices at \((\pm 6, 0)\), then the equation of the normal to it at P is:"),
  opts(r"\(2x + 5y = 100\)", r"\(x + 2y = 42\)", r"\(x + 3y = 58\)", r"\(3x + 4y = 94\)"),
  ["A"],
  p(img(6, 25, (180, 1200, 490, 1370), "A hyperbola with two branches opening left and right, with vertices at (-6, 0) and (6, 0) on the x-axis. The point P(10, 16) lies on the right branch, and a dashed line joins P to the left vertex (-6, 0)."),
    r"\(a = 6\)",
    r"\(\frac{100}{36} - \frac{256}{b^2} = 1 \Rightarrow \frac{100}{36} - 1 = \frac{256}{b^2}\)",
    r"\(\frac{256}{b^2} = \frac{64}{36}\)",
    r"\(b^2 = \frac{256 \times 36}{64}\)",
    r"\(\Rightarrow b = \frac{16 \times 6}{8} = 12\)",
    r"\(\frac{x^2}{36} - \frac{y^2}{144} = 1\)",
    r"Equation of normal: \(\frac{a^2 x}{x_1} + \frac{b^2 y}{y_1} = a^2 + b^2\)",
    r"\(\frac{36x}{10} + \frac{144y}{16} = 36 + 144 = 180\)",
    r"\(\frac{4x}{10} + y = 20\)",
    r"\(2x + 5y = 100\)"))

at(26)

q(7, "Application of Derivatives",
  p(r"The length of the perpendicular from the origin, on the normal to the curve, \(x^2 + 2xy - 3y^2 = 0\) at the point \((2, 2)\) is:"),
  opts(r"\(2\sqrt{2}\)", r"\(4\sqrt{2}\)", r"\(2\)", r"\(\sqrt{2}\)"),
  ["A"],
  p(r"Differentiate the curve",
    r"\(2x + 2xy' + 2y - 6yy' = 0\)",
    r"\(2 + 2y' + 2 - 6y' = 0\)",
    r"\(y' = +1\)",
    r"Normal at \((2, 2)\)",
    r"\(y - 2 = -1(x - 2)\)",
    r"\(y + x = 4\)",
    r"distance from \(O\) is \(= \frac{4}{\sqrt{2}} = 2\sqrt{2}\)"))

q(8, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha = \frac{-1 + i\sqrt{3}}{2}\). If \(a = (1 + \alpha)\displaystyle\sum_{k=0}^{100} \alpha^{2k}\) and \(b = \displaystyle\sum_{k=0}^{100} \alpha^{3k}\), then a and b are the roots of the quadratic equation:"),
  opts(r"\(x^2 + 102x + 101 = 0\)", r"\(x^2 - 102x + 101 = 0\)", r"\(x^2 - 101x + 100 = 0\)", r"\(x^2 + 101x + 100 = 0\)"),
  ["B"],
  p(r"\(\alpha = \omega = -\frac{1}{2} + \frac{i\sqrt{3}}{2}\)",
    r"\(b = \displaystyle\sum_{k=0}^{100} \alpha^{3k} = \sum_{k=0}^{100} 1 = 101\)",
    r"\(a = (1 + \alpha)\displaystyle\sum_{k=0}^{100} \alpha^{2k}\)",
    r"\(= (1 + \omega)\,\frac{1 - (\omega^2)^{101}}{1 - \omega^2} = \frac{(1 + \omega)(1 - \omega)}{1 - \omega^2} = 1\)",
    r"roots are \(101\) and \(1\)",
    r"equation: \(x^2 - 102x + 101 = 0\)"))

at(27)

q(9, "Determinants",
  p(r"The system of linear equations",
    r"\(\lambda x + 2y + 2z = 5\)",
    r"\(2\lambda x + 3y + 5z = 8\)",
    r"\(4x + \lambda y + 6z = 10\) has:"),
  opts(r"infinitely many solutions when \(\lambda = 2\)", r"no solution when \(\lambda = 2\)",
       r"No solution when \(\lambda = 8\)", r"a unique solution when \(\lambda = -8\)"),
  ["B"],
  p(r"\(\Delta = \begin{vmatrix} \lambda & 2 & 2 \\ 2\lambda & 3 & 5 \\ 4 & \lambda & 6 \end{vmatrix}\)",
    r"\(= \lambda(18 - 5\lambda) - 2(12\lambda - 20) + 2(2\lambda^2 - 12)\)",
    r"\(= 18\lambda - 5\lambda^2 - 24\lambda + 40 + 4\lambda^2 - 24\)",
    r"\(= -\lambda^2 - 6\lambda + 16\)",
    r"If \(\Delta = 0 \Rightarrow \lambda^2 + 6\lambda - 16 = 0\)",
    r"\((\lambda + 8)(\lambda - 2) = 0\)",
    r"\(\lambda = -8\) or \(\lambda = 2\)",
    r"if \(\lambda = 2\): \(\Delta_x = \begin{vmatrix} 5 & 2 & 2 \\ 8 & 3 & 5 \\ 10 & 2 & 6 \end{vmatrix} = 5(18 - 10) - 2(48 - 50) + 2(16 - 30)\)",
    r"\(= 40 + 4 - 28 \ne 0\)",
    r"\(\Delta_y = \begin{vmatrix} 2 & 5 & 2 \\ 4 & 8 & 5 \\ 4 & 10 & 6 \end{vmatrix}\)",
    r"\(\Delta_z = \begin{vmatrix} 2 & 2 & 5 \\ 4 & 3 & 8 \\ 4 & 2 & 10 \end{vmatrix}\)",
    r"So no solution for \(\lambda = 2\)"))

at(28)

q(10, "Limits and Derivatives",
  p(r"\(\displaystyle\lim_{x \to 0} \frac{\int_0^x t\sin(10t)\,dt}{x}\) is equal to:"),
  opts(r"\(-\frac{1}{5}\)", r"\(\frac{1}{10}\)", r"\(-\frac{1}{10}\)", r"\(0\)"),
  ["D"],
  p(r"differentiate w.r.t. x",
    r"\(\displaystyle\lim_{x \to 0} \frac{x\sin(10x)}{1} = 0\)"))

q(11, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} - 2\hat{j} + \hat{k}\) and \(\vec{b} = \hat{i} - \hat{j} + \hat{k}\) be two vectors. If \(\vec{c}\) is a vector such that \(\vec{b} \times \vec{c} = \vec{b} \times \vec{a}\) and \(\vec{c} \cdot \vec{a} = 0\), then \(\vec{c} \cdot \vec{b}\) is equal to:"),
  opts(r"\(-1\)", r"\(\frac{1}{2}\)", r"\(-\frac{1}{2}\)", r"\(-\frac{3}{2}\)"),
  ["C"],
  p(r"\(\vec{b} \times (\vec{c} - \vec{a}) = 0\)",
    r"\((\vec{c} - \vec{a}) = \lambda\vec{b}\)",
    r"\(\vec{c} = \vec{a} + \lambda\vec{b}\)",
    r"\(\vec{a} \cdot \vec{c} = 0 = 6 + 4\lambda\)",
    r"\(\lambda = -3/2\)",
    r"So \(\vec{c} = \vec{a} - \frac{3}{2}\vec{b}\)",
    r"\(= (\hat{i} - 2\hat{j} + \hat{k}) - \frac{3}{2}(\hat{i} - \hat{j} + \hat{k})\)",
    r"\(2\vec{c} = 2\vec{a} - 3\vec{b}\)",
    r"\(2\vec{c} = (2\hat{i} - 4\hat{j} + 2\hat{k}) - (3\hat{i} - 3\hat{j} + 3\hat{k})\)",
    r"\(= -\hat{i} - \hat{j} - \hat{k}\)",
    r"So \(\vec{c} = -\frac{1}{2}(\hat{i} + \hat{j} + \hat{k})\)",
    r"So \(\vec{b} \cdot \vec{c} = -\frac{1}{2}(1 - 1 + 1) = -\frac{1}{2}\)"))

q(12, "Sets",
  p(r"Which of the following statements is a tautology?"),
  opts(r"\(p \vee (\sim q) \to p \wedge q\)", r"\(\sim(p \wedge \sim q) \to p \vee q\)",
       r"\(\sim(p \vee \sim q) \to p \wedge q\)", r"\(\sim(p \vee \sim q) \to p \vee q\)"),
  ["D"],
  p(r"<table><tr><th>\(p\)</th><th>\(q\)</th><th>\(\sim p\)</th><th>\(\sim q\)</th><th>\(p \vee \sim q\)</th><th>\(\sim(p \vee \sim q)\)</th><th>\(p \vee q\)</th><th>\(\sim(p \vee \sim q) \to (p \vee q)\)</th></tr>"
    "<tr><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>F</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td></tr>"
    "<tr><td>F</td><td>F</td><td>T</td><td>T</td><td>T</td><td>F</td><td>F</td><td>T</td></tr></table>"))

at(29)

q(13, "Continuity and Differentiability",
  p(r"Let S be the set of all functions \(f : [0, 1] \to \mathbb{R}\), which are continuous on \([0, 1]\) and differentiable on \((0, 1)\). Then for every f in S, there exists a \(c \in (0, 1)\), depending on f, such that:"),
  opts(r"\(\frac{f(1) - f(c)}{1 - c} = f'(c)\)", r"\(|f(c) - f(1)| \lt (1 - c)|f'(c)|\)",
       r"\(|f(c) - f(1)| \lt |f'(c)|\)", r"\(|f(c) + f(1)| \lt (1 + c)|f'(c)|\)"),
  ["A", "B", "C", "D"],
  p(r"S is set of all functions",
    r"If we consider a constant function, then option 2, 3 and 4 are incorrect.",
    r"For option 1:",
    r"\(\frac{f(1) - f(c)}{1 - c} = f'(c)\)",
    r"This may not be true for all the function",
    r"If we apply LMVT in \((c, 1)\) then",
    r"\(\exists\ c' \in (c, 1)\) such that",
    r"\(\frac{f(1) - f(c)}{1 - c} = f'(c')\)",
    r"None of the option are incorrect"),
  status="BONUS",
  key="Career Point answer key (Bonus)",
  note="The source marks the answer as Bonus. Recorded as BONUS with all four options accepted.")

q(14, "Sequences and Series",
  p(r"If the \(10^{th}\) term of an A.P is \(\frac{1}{20}\) and its \(20^{th}\) term is \(\frac{1}{10}\), then the sum of its first 200 terms is:"),
  opts(r"\(50\frac{1}{4}\)", r"\(100\frac{1}{2}\)", r"\(100\)", r"\(50\)"),
  ["B"],
  p(r"\(T_{10} = \frac{1}{20} = a + 9d\)",
    r"\(T_{20} = \frac{1}{10} = a + 19d\)",
    r"\(\frac{1}{20} - \frac{1}{10} = -10d\)",
    r"\(-10d = \frac{1 - 2}{20} = -\frac{1}{20}\)",
    r"\(d = \frac{1}{200}\)",
    r"So \(a = \frac{1}{20} - \frac{9}{200} = \frac{10 - 9}{200} = \frac{1}{200}\)",
    r"\(S = \frac{200}{2}\left[\frac{2}{200} + \frac{199}{200}\right] = 100 \cdot \frac{201}{200} = \frac{201}{2}\)"))

q(15, "Matrices",
  p(r"If \(A = \begin{pmatrix} 2 & 2 \\ 9 & 4 \end{pmatrix}\) and \(I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}\), then \(10A^{-1}\) is equal to:"),
  opts(r"\(4I - A\)", r"\(6I - A\)", r"\(A - 6I\)", r"\(A - 4I\)"),
  ["C"],
  p(r"\(|A - xI| = 0\)",
    r"\(\begin{vmatrix} 2 - x & 2 \\ 9 & 4 - x \end{vmatrix} = 0\)",
    r"\((2 - x)(4 - x) - 18 = 0\)",
    r"\(8 + x^2 - 6x - 18 = 0\)",
    r"\(x^2 - 6x - 10 = 0\)",
    r"\([A^2 - 6A - 10I = 0] \times A^{-1}\)",
    r"\(A - 6I - 10A^{-1} = 0\)",
    r"\(10A^{-1} = A - 6I\)"))

at(30)

q(16, "Complex Numbers and Quadratic Equations",
  p(r"Let S be the set of all real roots of the equation, \(3^x(3^x - 1) + 2 = |3^x - 1| + |3^x - 2|\). Then S:"),
  opts(r"is a singleton.", r"contains exactly two elements.", r"is an empty set.", r"contains at least four elements."),
  ["A"],
  p(img(16, 30, (185, 455, 490, 620), "Graph in the (t, y) plane of the piecewise-linear curve C1, which falls from the y-axis to a flat stretch between t = 1 and t = 2 and then rises, together with the dashed parabola C2, which has its minimum between 1/2 and 1 and meets C1 at a single point."),
    r"\(C_1 : y = |t - 1| + |t - 2|\)",
    r"\(C_2 : y = t^2 - t + 2\)",
    r"Let \(3^x = t \gt 0\)",
    r"\(t(t - 1) + 2 = |t - 1| + |t - 2|\)",
    r"\(t^2 - t + 2 = |t - 1| + |t - 2|\)",
    r"Minimum value of \(C_2\)",
    r"\(-\frac{D}{4a} = -\frac{1 - 8}{4} = \frac{7}{4}\)",
    r"Singleton solution"))

q(17, "Integrals",
  p(r"If \(I = \displaystyle\int_1^2 \frac{dx}{\sqrt{2x^3 - 9x^2 + 12x + 4}}\), then:"),
  opts(r"\(\frac{1}{8} \lt I^2 \lt \frac{1}{4}\)", r"\(\frac{1}{9} \lt I^2 \lt \frac{1}{8}\)",
       r"\(\frac{1}{16} \lt I^2 \lt \frac{1}{9}\)", r"\(\frac{1}{6} \lt I^2 \lt \frac{1}{2}\)"),
  ["B"],
  p(r"\(\displaystyle\int_1^2 \frac{dx}{\sqrt{2x^3 - 9x^2 + 12x + 4}}\)",
    r"Let \(f(x) = \frac{1}{\sqrt{2x^3 - 9x^2 + 12x + 4}}\)",
    r"\(f'(x) = \frac{6x^2 - 18x + 12}{\sqrt{2x^3 - 9x^2 + 12x + 4}}\)",
    r"\(= \frac{6(x - 1)(x - 2)}{\sqrt{2x^3 - 9x^2 + 12x + 4}}\)",
    r"Sign scheme: \(+\) for \(x \lt 1\), \(-\) for \(1 \lt x \lt 2\), \(+\) for \(x \gt 2\)",
    r"\(f_{max} = f(1)\)",
    r"\(f_{min} = f(2)\)",
    r"\((f_1) = \frac{1}{\sqrt{2 - 9 + 12 + 4}} = \frac{1}{\sqrt{9}} = \frac{1}{3}\)",
    r"\((f_2) = \frac{1}{\sqrt{16 - 36 + 24 + 4}} = \frac{1}{\sqrt{8}}\)",
    r"\(\frac{1}{3} \lt I \lt \frac{1}{\sqrt{8}}\)",
    r"So \(\frac{1}{9} \lt I^2 \lt \frac{1}{8}\)"),
  note="In the source's working, the derivative and the labels f_max and f_min refer to the cubic under the root, not to the integrand. The bounds 1/3 and 1/sqrt(8) and the answer are unaffected.")

at(31)

q(18, "Differential Equations",
  p(r"The differential equation of the family of curves, \(x^2 = 4b(y + b)\), \(b \in \mathbb{R}\), is:"),
  opts(r"\(x(y')^2 = 2yy' - x\)", r"\(x(y')^2 = x - 2yy'\)", r"\(x(y')^2 = x + 2yy'\)", r"\(xy'' = y'\)"),
  ["C"],
  p(r"\(x^2 = 4b(y + b)\)",
    r"\(2x = 4by' \Rightarrow b = \frac{x}{2y'}\)",
    r"\(x^2 = \frac{4x}{2y'}\left(y + \frac{x}{2y'}\right)\)",
    r"\(x = \frac{2}{2(y')^2}(2yy' + x)\)",
    r"\(x(y')^2 = 2yy' + x\)"))

q(19, "Conic Sections",
  p(r"If a line, \(y = mx + c\) is a tangent to the circle, \((x - 3)^2 + y^2 = 1\) and it is perpendicular to a line \(L_1\), where \(L_1\) is the tangent to the circle, \(x^2 + y^2 = 1\) at the point \(\left(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right)\); then:"),
  opts(r"\(c^2 + 7c + 6 = 0\)", r"\(c^2 + 6c + 7 = 0\)", r"\(c^2 - 6c + 7 = 0\)", r"\(c^2 - 7c + 6 = 0\)"),
  ["B"],
  p(r"tangent to \(c_2\) is",
    r"\(\frac{x}{\sqrt{2}} + \frac{y}{\sqrt{2}} = 1\)",
    r"Slope \(= -1\)",
    r"So here \(m = 1\)",
    r"So tangent to \(c_1\) is \(y = x + c\)",
    r"distance from \((3, 0)\) is",
    r"\(\frac{|3 + c|}{\sqrt{1 + 1}} = 1\)",
    r"\(9 + c^2 + 6c = 2\)",
    r"\(c^2 + 6c + 7 = 0\)"))

q(20, "Statistics",
  p(r"The mean and variance of 20 observations are found to be 10 and 4, respectively. On rechecking, it was found that an observation 9 was incorrect and the correct observation was 11. Then the correct variance is:"),
  opts(r"3.99", r"3.98", r"4.01", r"4.02"),
  ["A"],
  p(r"\(\frac{\sum x_i}{20} = 10\)",
    r"\(\sum x_i = 200\)",
    r"\(\frac{\sum x_i^2}{20} - 100 = 4\)",
    r"\(\sum x_i^2 = 2080\)",
    r"actual mean \(= \frac{200 - 9 + 11}{20} = \frac{202}{20} = \frac{101}{10} = 10.1\)",
    r"Variance \(= \frac{2080 - 81 + 121}{20} - (10.1)^2\)",
    r"\(= 106 - 102.01 = 3.99\)"))

at(32)

q(21, "Conic Sections",
  p(r"Let a line \(y = mx\) \((m \gt 0)\) intersect the parabola, \(y^2 = x\) at a point P, other than the origin. Let the tangent to it at P meet the x-axis at the point Q. If area \((\Delta OPQ) = 4\) sq. units, then m is equal to ________."),
  [],
  {"value": 0.5, "tolerance": 0},
  p(img(21, 32, (185, 600, 730, 860), "The parabola y squared equals x opening to the right with its vertex at the origin O. The point P(t squared, t) lies on its upper branch, the line from O through P is the line y = mx, and the tangent at P extends down to the left to meet the x-axis at the point Q."),
    r"Tangent at \(P \Rightarrow 2yt = x + t^2\)",
    r"\(Q(-t^2, 0)\)",
    r"Area \(\frac{t^2 \cdot t}{2} = 4 \Rightarrow t = 2 \Rightarrow P(4, 2)\)",
    r"P lies on \(y = mx\)",
    r"So \(2 = 4m\)",
    r"\(m = \frac{1}{2}\)"))

q(22, "Permutations and Combinations",
  p(r"The number of 4 letter words (with or without meaning) that can be formed from the eleven letters of the word 'EXAMINATION' is ________."),
  [],
  {"value": 2454, "tolerance": 0},
  p(r"2A, 2I, 2N, E, X, M, T, O",
    r"Total words = (all 4 different letters) + (2 alike & 2 different letters) + (2 alike & 2 other alike letters)",
    r"\({}^8P_4 + {}^3C_1 \cdot {}^7C_2 \cdot \frac{4!}{2!} + {}^3C_2 \cdot \frac{4!}{2! \times 2!}\)",
    r"\(\frac{8!}{4!} + 3 \cdot \frac{7 \cdot 6}{2} \cdot \frac{4 \cdot 3 \cdot 2}{2} + 3 \cdot 6\)",
    r"\(= 8 \cdot 7 \cdot 6 \cdot 5 + 63 \cdot 12 + 18\)",
    r"\(= 1680 + 756 + 18 = 2454\)"))

at(33)

q(23, "Sequences and Series",
  p(r"The sum, \(\displaystyle\sum_{n=1}^{7} \frac{n(n + 1)(2n + 1)}{4}\) is equal to ______."),
  [],
  {"value": 504, "tolerance": 0},
  p(r"\(\frac{1}{4}\displaystyle\sum_{n=1}^{7} (2n^3 + 3n^2 + n)\)",
    r"\(= \frac{1}{4}\left[2\left(\frac{7 \cdot 8}{2}\right)^2 + 3 \cdot \frac{7 \cdot 8 \cdot 15}{6} + \frac{7 \cdot 8}{2}\right]\)",
    r"\(= \frac{1}{4}[2 \cdot 49 \cdot 16 + 420 + 28]\)",
    r"\(= 98 \cdot 4 + 105 + 7\)",
    r"\(= 504\)"))

q(24, "Trigonometric Functions",
  p(r"If \(\frac{\sqrt{2}\sin\alpha}{\sqrt{1 + \cos 2\alpha}} = \frac{1}{7}\) and \(\sqrt{\frac{1 - \cos 2\beta}{2}} = \frac{1}{\sqrt{10}}\), \(\alpha, \beta \in \left(0, \frac{\pi}{2}\right)\), then \(\tan(\alpha + 2\beta)\) is equal to ________."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(\frac{\sqrt{2}\sin\alpha}{\sqrt{2}\cos\alpha} = \frac{1}{7}\)",
    r"\(\tan\alpha = \frac{1}{7}\)",
    r"\(\tan(\alpha + 2\beta) = \frac{\frac{1}{7} + \frac{3}{4}}{1 - \frac{1}{7} \cdot \frac{3}{4}} = \frac{4 + 21}{28 - 3} = \frac{25}{25} = 1\)"))

q(25, "Application of Derivatives",
  p(r"Let \(f(x)\) be a polynomial of degree 3 such that \(f(-1) = 10\), \(f(1) = -6\), \(f(x)\) has a critical point at \(x = -1\) and \(f'(x)\) has a critical point at \(x = 1\). Then \(f(x)\) has a local minima at \(x\) = ________."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(f''(x) = a(x - 1)\)",
    r"\(f'(x) = a\frac{x^2}{2} - ax + b\)",
    r"\(f'(-1) = a/2 + a + b = \frac{3a}{2} + b = 0 \Rightarrow -\frac{3a}{2} = b\)",
    r"so \(f'(x) = a\left(\frac{x^2}{2} - x - \frac{3}{2}\right)\)",
    r"\(= \frac{a}{2}(x^2 - 2x - 3)\)",
    r"\(= \frac{a}{2}(x + 1)(x - 3)\)",
    img(25, 33, (185, 1160, 500, 1375), "Sketch of the cubic f(x) on x and y axes, with the points x = -1, 1 and 3 marked on the x-axis and the values 10 and -6 marked on the y-axis. The curve has a local maximum at x = -1 (value 10), falls through the point (1, -6) and has a local minimum at x = 3. A dashed branch rising on the left of x = -1 is labelled 'This curvature is not possible'."),
    r"So local minima is at \(x = 3\)"))

paper.save()
