"""27 Aug 2021 Shift 2, Maths (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-27-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Integrals",
  p(r"The value of the integral \(\int_0^1 \frac{\sqrt{x}\,dx}{(1 + x)(1 + 3x)(3 + x)}\) is:"),
  opts(r"\(\frac{\pi}{4}\left(1 - \frac{\sqrt{3}}{2}\right)\)", r"\(\frac{\pi}{8}\left(1 - \frac{\sqrt{3}}{6}\right)\)",
       r"\(\frac{\pi}{8}\left(1 - \frac{\sqrt{3}}{2}\right)\)", r"\(\frac{\pi}{4}\left(1 - \frac{\sqrt{3}}{6}\right)\)"),
  ["C"],
  p(r"Let \(\sqrt{x} = t\)",
    r"\(= \int_0^1 \frac{2t^2\,dt}{(t^2 + 1)(3t^2 + 1)(t^2 + 3)} = \int_0^1 \frac{\left((3t^2 + 1) - (t^2 + 1)\right)dt}{(t^2 + 1)(3t^2 + 1)(t^2 + 3)} =\)",
    r"\(= \int_0^1 \left(\frac{1}{(t^2 + 3)(t^2 + 1)} - \frac{1}{(t^2 + 3)(3t^2 + 1)}\right)dt\)",
    r"\(= \int_0^1 \left(\frac{dt}{2(t^2 + 1)} - \frac{1}{8}\frac{3\,dt}{(3t^2 + 1)} - \frac{3}{8}\frac{dt}{(t^2 + 3)}\right)\)",
    r"\(= \left(\frac{1}{2}\tan^{-1}t - \frac{3\sqrt{3}}{8 \times 3}\tan^{-1}\sqrt{3}t - \frac{3}{8\sqrt{3}}\tan^{-1}\frac{t}{\sqrt{3}}\right)_0^1\)",
    r"\(= \frac{\pi}{8} - \frac{\sqrt{3}}{8} \times \frac{\pi}{3} - \frac{\sqrt{3}}{8}\frac{\pi}{6} = \frac{\pi}{8} - \frac{\sqrt{3}\pi}{16}\)"))

q(2, "Sets",
  p(r"The Boolean expression \((p \wedge q) \Rightarrow ((r \wedge q) \wedge p)\) is equivalent to:"),
  opts(r"\((p \wedge r) \Rightarrow (p \wedge q)\)", r"\((q \wedge r) \Rightarrow (p \wedge q)\)",
       r"\((p \wedge q) \Rightarrow (r \wedge q)\)", r"\((p \wedge q) \Rightarrow (r \vee q)\)"),
  ["C"],
  p(r"\((p \wedge q) \Rightarrow ((r \wedge q) \wedge p) \equiv (p \wedge q) \Rightarrow (r \wedge (p \wedge q))\) ......(i)",
    r"Case I: when \(p \wedge q = T\) and \(r = F\)",
    "Statement-(i) is false as well as (3) is also false",
    "option (1), option (2) are True so given expression is not equivalent to option (1), option (2)",
    r"option (4) may be true if we consider \(q = T\) \(\therefore\) option (4) is also not equivalent to option (1)",
    r"Case II: \(p \wedge q = \) False",
    "then statement (i) is true as well as option (3) is true.",
    "by both cases we can say option (3) is equivalent to given statement (1)"))

at(3)

q(3, "Application of Derivatives",
  p(r"A box open from top is made from a rectangular sheet dimension \(a \times b\) by cutting squares each of side x from each of the four corners and folding up the flaps. If the volume of the box is maximum, then x is equal to:"),
  opts(r"\(\frac{a + b + \sqrt{a^2 + b^2 - ab}}{6}\)", r"\(\frac{a + b - \sqrt{a^2 + b^2 - ab}}{12}\)",
       r"\(\frac{a + b - \sqrt{a^2 + b^2 - ab}}{6}\)", r"\(\frac{a + b - \sqrt{a^2 + b^2 + ab}}{6}\)"),
  ["C"],
  p(r"\(v(x) = (a - 2x)(b - 2x)x\)",
    r"\(v'(x) = 12x^2 - 4(a + b)x + ab = 0\)",
    r"for max \(x = \frac{a + b - \sqrt{a^2 + b^2 - ab}}{6}\)"))

q(4, "Inverse Trigonometric Functions",
  p(r"If \(y(x) = \cot^{-1}\left(\frac{\sqrt{1 + \sin x} + \sqrt{1 - \sin x}}{\sqrt{1 + \sin x} - \sqrt{1 - \sin x}}\right),\ x \in \left(\frac{\pi}{2}, \pi\right)\), then \(\frac{dy}{dx}\) at \(x = \frac{5\pi}{6}\) is:"),
  opts("0", "-1", r"\(\frac{-1}{2}\)", r"\(\frac{1}{2}\)"),
  ["C"],
  p(r"\(y(x) = \cot^{-1}\frac{\sqrt{1 + \sin x} + \sqrt{1 - \sin x}}{\sqrt{1 + \sin x} - \sqrt{1 - \sin x}}\)",
    r"\(y(x) = \cot^{-1}\frac{\left|\cos\frac{x}{2} + \sin\frac{x}{2}\right| + \left|\cos\frac{x}{2} - \sin\frac{x}{2}\right|}{\left|\cos\frac{x}{2} + \sin\frac{x}{2}\right| - \left|\cos\frac{x}{2} - \sin\frac{x}{2}\right|}\)",
    r"\(= \cot^{-1}\frac{\cos\frac{x}{2} + \sin\frac{x}{2} + \sin\frac{x}{2} - \cos\frac{x}{2}}{\cos\frac{x}{2} + \sin\frac{x}{2} - \sin\frac{x}{2} + \cos\frac{x}{2}}\) for \(x \in \left(\frac{\pi}{2}, \pi\right)\)",
    r"\(= \cot^{-1}\left(\frac{\sin\frac{x}{2}}{\cos\frac{x}{2}}\right) = \cot^{-1}\left(\tan\frac{x}{2}\right)\)",
    r"\(y(x) = \frac{\pi}{2} - \frac{x}{2}\)",
    r"\(y'(x) = -\frac{1}{2}\)"))

at(4)

q(5, "Limits and Derivatives",
  p(r"If \(\lim_{x \to \infty}\left(\sqrt{x^2 - x + 1} - ax\right) = b\), then the ordered pair \((a, b)\) is :"),
  opts(r"\(\left(1, -\frac{1}{2}\right)\)", r"\(\left(-1, \frac{1}{2}\right)\)", r"\(\left(-1, -\frac{1}{2}\right)\)", r"\(\left(1, \frac{1}{2}\right)\)"),
  ["A"],
  p(r"\(\lim_{x \to \infty}\left(\sqrt{x^2 - x + 1} - ax\right) = b\),",
    r"\(\Rightarrow \lim_{x \to \infty}\left(\sqrt{x^2 - x + 1} - ax\right) \times \frac{\sqrt{x^2 - x + 1} + ax}{\sqrt{x^2 - x + 1} + ax} = b\)",
    r"\(\Rightarrow \lim_{x \to \infty}\frac{(x^2 - x + 1) - (ax)^2}{\sqrt{x^2 - x + 1} + ax} = b\)",
    r"\(\Rightarrow\) Limit exist only If \(a^2 = 1\)",
    r"\(\therefore a = 1, -1\)",
    r"\(\Rightarrow \lim_{x \to \infty}\frac{-x + 1}{\sqrt{x^2 - x + 1} + ax} = b\)",
    r"\(\Rightarrow \lim_{x \to \infty}\frac{-1 + \frac{1}{x}}{\sqrt{1 - \frac{1}{x} + \frac{1}{x^2}} + a} = b\)",
    r"\(\Rightarrow \frac{-1}{1 + a} = b\)",
    r"But \(a \ne -1\),",
    r"So \(a = 1\)",
    r"\(b = \frac{-1}{2}\)",
    r"\((a, b) \equiv \left(1, \frac{-1}{2}\right)\)"))

q(6, "Trigonometric Functions",
  p(r"Two poles AB of length a metres and CD of length \(a + b\) (\(b \ne a\)) metres are erected at the same horizontal level with bases at B and D. If \(BD = x\) and \(\tan\angle ACB = \frac{1}{2}\), then :"),
  opts(r"\(x^2 + 2(a + 2b)x - b(a + b) = 0\)", r"\(x^2 + 2(a + 2b)x + a(a + b) = 0\)",
       r"\(x^2 - 2ax + b(a + b) = 0\)", r"\(x^2 - 2ax + a(a + b) = 0\)"),
  ["C"],
  p(img(6, 5, (170, 150, 335, 350), "Two vertical poles AB and CD stand on the same level ground with bases B and D a distance x apart. AB has length a and the taller pole CD is longer by b; E is the point on CD level with A, so CE = b. The line BC makes angle alpha with the pole AB at B; at C, theta is the angle ACB and alpha is the angle between CB and CE."),
    r"From Diagram \(\tan(\theta + \alpha) = \frac{x}{b}\), \(\tan\alpha = \frac{x}{a + b}\)",
    r"\(\Rightarrow \frac{\frac{1}{2} + \frac{x}{a + b}}{1 - \frac{1}{2}\cdot\frac{x}{a + b}} = \frac{x}{b} \Rightarrow \frac{a + b + 2x}{2(a + b) - x} = \frac{x}{b}\)",
    r"\(\Rightarrow ab + b^2 + 2bx = 2ax + 2bx - x^2\)",
    r"\(\Rightarrow x^2 - 2ax + ab + b^2 = 0\)"))

at(5)

q(7, "Relations and Functions",
  p(r"Let Z be the set of all integers,",
    r"\(A = \{(x, y) \in Z \times Z : (x - 2)^2 + y^2 \le 4\}\)",
    r"\(B = \{(x, y) \in Z \times Z : x^2 + y^2 \le 4\}\) and",
    r"\(C = \{(x, y) \in Z \times Z : (x - 2)^2 + (y - 2)^2 \le 4\}\)",
    r"If the total number of relations from \(A \cap B\) to \(A \cap C\) is \(2^p\), then the value of p is :"),
  opts("25", "9", "16", "49"),
  ["A"],
  p(r"\(A = \{(x, y) \in Z \times Z;\ (x - 2)^2 + y^2 \le 4\}\)",
    r"\(B = \{(x, y) \le Z \times Z;\ x^2 + y^2 \le 4\}\)",
    r"\(C = \{(x, y) \in Z \times Z;\ (x - 2)^2 + (y - 2)^2 \le 4\}\)",
    img(7, 5, (170, 1085, 480, 1275), "Two overlapping circles of radius 2 centred at the origin and at (2, 0), drawn on axes. They meet at (1, root 3) above and (1, minus root 3) below the x-axis; the lattice points (1, 1), (1, 0) and (1, -1) lie in the overlap, and the figure is labelled n(A intersection B) = 5."),
    r"Similarly \(n(A \cap C) = 5\)",
    r"Relation from \(A \cap B\) to \(A \cap C = 2^{5 \times 5} = 2^p \Rightarrow p = 25\)"))

at(6)

q(8, "Three Dimensional Geometry",
  p(r"The equation of the plane passing through the line of intersection of the planes \(\vec{r}\cdot(\hat{i} + \hat{j} + \hat{k}) = 1\) and \(\vec{r}\cdot(2\hat{i} + 3\hat{j} - \hat{k}) + 4 = 0\) and parallel to the x-axis is :"),
  opts(r"\(\vec{r}\cdot(\hat{i} + 3\hat{k}) + 6 = 0\)", r"\(\vec{r}\cdot(\hat{i} - 3\hat{k}) + 6 = 0\)",
       r"\(\vec{r}\cdot(\hat{j} - 3\hat{k}) - 6 = 0\)", r"\(\vec{r}\cdot(\hat{j} - 3\hat{k}) + 6 = 0\)"),
  ["D"],
  p("Equation of plane",
    r"\((1 + 2\lambda)x + (1 + 3\lambda)y + (1 - \lambda)z = 1 - 4\lambda\) .........(1)",
    "Parallel to x-axis",
    r"\((1 + 2\lambda)1 + (1 + 3\lambda)0 + (1 - \lambda)0 = 0\)",
    r"\(\lambda = -\frac{1}{2}\)",
    r"\(\left(1 - \frac{3}{2}\right)y + \left(1 + \frac{1}{2}\right)z = 1 + 2\)",
    r"\(3z - y = 6\)",
    r"\(\vec{r}\cdot(\hat{j} - 3\hat{k}) + 6 = 0\)"))

q(9, "Differential Equations",
  p(r"If the solution curve of the differential equation \((2x - 10y^3)\,dy + y\,dx = 0\), passes through the points \((0, 1)\) and \((2, \beta)\), then \(\beta\) is a root of the equation?"),
  opts(r"\(y^5 - 2y - 2 = 0\)", r"\(y^5 - y^2 - 1 = 0\)", r"\(2y^5 - y^2 - 2 = 0\)", r"\(2y^5 - 2y - 1 = 0\)"),
  ["B"],
  p(r"\((2x - 10y^3)\,dy + y\,dx = 0\)",
    r"\(\Rightarrow \frac{dx}{dy} + \frac{2x}{y} = 10y^2\)",
    r"\(\Rightarrow\) I.F. \(= e^{2\int\frac{1}{y}dy} = y^2\)",
    r"\(\Rightarrow x \cdot y^2 = \int 10y^4\,dy\)",
    r"\(\Rightarrow x \cdot y^2 = 2y^5 + c\)",
    r"\(\Rightarrow x = 0 \Rightarrow y = 1\), \(c = -2\)",
    r"\(\Rightarrow x \cdot y^2 = 2y^5 - 2\)",
    r"Passing Through \((2, \beta)\)",
    r"\(\Rightarrow 2 \cdot \beta^2 = 2\beta^5 - 2\)",
    r"\(\Rightarrow \beta^5 - \beta^2 - 1 = 0\)",
    "root of the equations",
    r"\(y^5 - y^2 - 1 = 0\)"))

at(7)

q(10, "Complex Numbers and Quadratic Equations",
  p(r"The set of all values of \(k \gt -1\), for which the equation \((3x^2 + 4x + 3)^2 - (k + 1)(3x^2 + 4x + 3)(3x^2 + 4x + 2) + k(3x^2 + 4x + 2)^2 = 0\) has real roots, is :"),
  opts(r"\(\left[-\frac{1}{2}, 1\right)\)", r"\(\left(1, \frac{5}{2}\right]\)", r"\(\left(\frac{1}{2}, \frac{3}{2}\right] - \{1\}\)", r"\([2, 3)\)"),
  ["B"],
  p(r"Let \(t = (3x^2 + 4x + 2)\)",
    r"\(\Rightarrow (t + 1)^2 - (K + 1)(t)(t + 1) + K(t)^2 = 0\)",
    r"\(\Rightarrow t(1 - K) = -1\)",
    r"\(3x^2 + 4x + 2 = t = \frac{1}{K - 1}\)",
    r"For real roots, \(D \ge 0 \Rightarrow \frac{3}{K - 1} \ge 2 \Rightarrow \frac{(2K - 5)}{(K - 1)} \le 0 \Rightarrow K \in \left(1, \frac{5}{2}\right]\)"))

q(11, "Conic Sections",
  p(r"If two tangents drawn from a point P to the parabola \(y^2 = 16(x - 3)\) are at right angles, then the locus of point P is:"),
  opts(r"\(x + 4 = 0\)", r"\(x + 2 = 0\)", r"\(x + 3 = 0\)", r"\(x + 1 = 0\)"),
  ["D"],
  p("Locus is directrix of parabola",
    r"\(x - 3 + 4 = 0 \Rightarrow x + 1 = 0\)"))

q(12, "Application of Integrals",
  p(r"The area of the region bounded by the parabola \((y - 2)^2 = (x - 1)\), the tangent to it at the point whose ordinate is 3 and the x-axis is :"),
  opts("4", "6", "9", "10"),
  ["C"],
  p(r"Given \(y = 3 \Rightarrow x = 2 \Rightarrow\) so point is \((2, 3)\)",
    r"Differentiate given equation w.r.t. x, we get",
    r"\(2(y - 2)y' = 1\)",
    r"\(y' = \frac{1}{2(y - 2)}\)",
    r"\(y'\big|_{(2, 3)} = \frac{1}{2}\)",
    r"so equation of tangent is \(x - 2y + 4 = 0\)",
    img(12, 8, (190, 130, 640, 545), "The parabola (y - 2)^2 = x - 1 opening to the right, with the tangent line through (2, 3) crossing the x-axis at (-4, 0). The parabola meets the x-axis at (5, 0). The region between the tangent line, the parabola and the x-axis, from (-4, 0) to (5, 0) up to the point (2, 3), is shaded with hatching."),
    r"\(\text{Area} = \int_0^3 \left[(y - 2)^2 + 1 - (2y - 4)\right]dy\)",
    r"\(\text{Area} = \int_0^3 (y^2 - 6y + 9)\,dy\)",
    r"\(\text{Area} = \left(\frac{y^3}{3} - 3y^2 + 9y\right)_0^3 = 9\) sq. unit"),
  note="The Hindi version of the question says the ordinate is 4; the English text (3), which the working uses, is followed.")

at(8)

q(13, "Probability",
  p(r"Each of the persons A and B independently tosses three fair coins. The probability that both of them get the same number of heads is :"),
  opts(r"\(\frac{5}{8}\)", r"\(\frac{1}{8}\)", r"\(\frac{5}{16}\)", "1"),
  ["C"],
  p("{HHH, TTT, HHT, HTH, THH, HTT, THT, TTH}",
    r"\(P = P_A(0H)\,P_B(0H) + P_A(1H)\,P_B(1H) + P_A(2H)\,P_B(2H) + P_A(3H)\,P_B(3H)\)",
    r"\(P = \frac{1}{8} \times \frac{1}{8} + \frac{3}{8} \times \frac{3}{8} + \frac{3}{8} \times \frac{3}{8} + \frac{1}{8} \times \frac{1}{8}\)",
    r"\(P = \frac{5}{16}\)"))

at(9)

q(14, "Inverse Trigonometric Functions",
  p(r"Let M and m respectively be the maximum and minimum values of the function \(f(x) = \tan^{-1}(\sin x + \cos x)\) in \(\left[0, \frac{\pi}{2}\right]\). Then the value of \(\tan(M - m)\) is equal to :"),
  opts(r"\(2 - \sqrt{3}\)", r"\(3 - 2\sqrt{2}\)", r"\(3 + 2\sqrt{2}\)", r"\(2 + \sqrt{3}\)"),
  ["B"],
  p(r"\(f(x) = \tan^{-1}(\sin x + \cos x)\)",
    r"\(1 \le \sin x + \cos x \le \sqrt{2}\); \(x \in \left[0, \frac{\pi}{2}\right]\)",
    r"\(M = \tan^{-1}(\sqrt{2})\), \(m = \tan^{-1}(1)\)",
    r"\(M - m = \tan^{-1}\left(\frac{\sqrt{2} - 1}{1 + \sqrt{2}}\right) = \tan^{-1}(3 - 2\sqrt{2})\)",
    r"\(\tan(M - m) = 3 - 2\sqrt{2}\)"))

q(15, "Three Dimensional Geometry",
  p(r"The angle between the straight lines, whose direction cosines are given by the equations \(2l + 2m - n = 0\) and \(mn + nl + lm = 0\), is :"),
  opts(r"\(\frac{\pi}{3}\)", r"\(\frac{\pi}{2}\)", r"\(\cos^{-1}\left(\frac{8}{9}\right)\)", r"\(\pi - \cos^{-1}\left(\frac{4}{9}\right)\)"),
  ["B"],
  p(r"\(2l + 2m - n = 0\)",
    r"\(mn + nl + lm = 0\)",
    r"\(lm + n(l + m) = 0\)",
    r"\(lm + 2(l + m)^2 = 0\)",
    r"\(2l^2 + 2m^2 + 5lm = 0\)",
    r"\(2\left(\frac{l}{m}\right)^2 + 2 + 5\left(\frac{l}{m}\right) = 0\)",
    r"Let \(\frac{l}{m} = t\)",
    r"\(2t^2 + 5t + 2 = 0\)",
    r"\(t = -2, -\frac{1}{2}\)",
    r"(i) \(\frac{l}{m} = -2\): \(l = -2m\), \(n = -2m\), \((-2m, m, -2m)\), \((-2, 1, -2)\)",
    r"(ii) \(\frac{l}{m} = -\frac{1}{2} \Rightarrow m = -2l\), \(n = -2l\), \((l, -2l, -2l)\), \((1, -2, -2)\)",
    r"\(\cos\theta = \frac{-2 - 2 + 4}{9} = 0 \Rightarrow \theta = \frac{\pi}{2}\)"))

at(10)

q(16, "Differential Equations",
  p(r"A differential equation representing the family of parabolas with axis parallel to y-axis and whose length of latus rectum is the distance of the point \((2, -3)\) from the line \(3x + 4y = 5\), is given by :"),
  opts(r"\(11\frac{d^2x}{dy^2} = 10\)", r"\(11\frac{d^2y}{dx^2} = 10\)", r"\(10\frac{d^2y}{dx^2} = 11\)", r"\(10\frac{d^2x}{dy^2} = 11\)"),
  ["B"],
  p(r"\((x - \alpha)^2 = 4a(y - \beta)\)",
    r"distance of point \((2, -3)\) from line \(3x + 4y = 5\) is",
    r"\(4a = \left|\frac{6 - 12 - 5}{5}\right|\)",
    r"\(4a = \frac{11}{5}\)",
    r"\(\therefore (x - \alpha)^2 = \frac{11}{5}(y - \beta)\)",
    r"Differentiate w.r.t. x",
    r"\(2(x - \alpha) = \frac{11}{5}\frac{dy}{dx}\)",
    r"\(2 = \frac{11}{5}\frac{d^2y}{dx^2}\)",
    r"\(11\frac{d^2y}{dx^2} = 10\)"))

q(17, "Determinants",
  p(r"Let \([\lambda]\) be the greatest integer less than or equal to \(\lambda\). The set of all values of \(\lambda\) for which the system of linear equations \(x + y + z = 4\), \(3x + 2y + 5z = 3\), \(9x + 4y + (28 + [\lambda])z = [\lambda]\) has a solution is :"),
  opts(r"\(\mathbb{R}\)", r"\((-\infty, -9) \cup [-8, \infty)\)", r"\((-\infty, -9) \cup (-9, \infty)\)", r"\([-9, -8)\)"),
  ["A"],
  p(r"\(x + y + z = 4\)",
    r"\(3x + 2y + 5z = 3\)",
    r"\(9x + 4y + (28 + [\lambda])z = [\lambda]\)",
    r"\(D = \begin{vmatrix} 1 & 1 & 1 \\ 3 & 2 & 5 \\ 9 & 4 & 28 + [\lambda] \end{vmatrix} = -([\lambda] + 9)\)",
    r"If \([\lambda] + 9 \ne 0\) then unique solution",
    r"If \([\lambda] + 9 = 0\) then \(D_1 = D_2 = D_3 = 0\) infinite solutions",
    r"So \(\lambda \in R\)"))

at(11)

q(18, "Sequences and Series",
  p(r"If \(0 \lt x \lt 1\) and \(y = \frac{1}{2}x^2 + \frac{2}{3}x^3 + \frac{3}{4}x^4 + \ldots\), then the value of \(e^{1 + y}\) at \(x = \frac{1}{2}\) is :"),
  opts(r"\(\frac{1}{2}e^2\)", "2e", r"\(2e^2\)", r"\(\frac{1}{2}\sqrt{e}\)"),
  ["A"],
  p(r"\(y = \left(1 - \frac{1}{2}\right)x^2 + \left(1 - \frac{1}{3}\right)x^3 + \left(1 - \frac{1}{4}\right)x^4 + \ldots\)",
    r"\(= (x^2 + x^3 + x^4 + \ldots) - \left(\frac{x^2}{2} + \frac{x^3}{3} + \frac{x^4}{4} + \ldots\right)\)",
    r"\(= \frac{x^2}{1 - x} + x - \left(x + \frac{x^2}{2} + \frac{x^3}{3} + \frac{x^4}{4} + \ldots\right) = \frac{x}{1 - x} + \ln(1 - x)\)",
    r"Put \(x = \frac{1}{2} \Rightarrow y = 1 - \ln 2\)    Then \(e^{1 + y} = e^{1 + 1 - \ln 2} = \frac{1}{2}e^2\)"))

q(19, "Determinants",
  p(r"Let \(A = \begin{pmatrix} [x + 1] & [x + 2] & [x + 3] \\ [x] & [x + 3] & [x + 3] \\ [x] & [x + 2] & [x + 4] \end{pmatrix}\), where \([t]\) denotes the greatest integer less than or equal to t. If \(\det(A) = 192\), then the set of values of x is in the interval:"),
  opts("[62, 63)", "[65, 66)", "[60, 61)", "[68, 69)"),
  ["A"],
  p(r"\(A = \begin{bmatrix} [x + 1] & [x + 2] & [x + 3] \\ [x] & [x + 3] & [x + 3] \\ [x] & [x + 2] & [x + 4] \end{bmatrix}\)",
    r"\(A = \begin{bmatrix} [x] + 1 & [x] + 2 & [x] + 3 \\ [x] & [x] + 3 & [x] + 3 \\ [x] & [x] + 2 & [x] + 4 \end{bmatrix}\)",
    r"\(R_1 \to R_1 - R_3,\ R_2 \to R_2 - R_3\)",
    r"\(A = \begin{vmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \\ [x] & [x] + 2 & [x] + 4 \end{vmatrix}\)",
    r"\(\det(A) = 1([x] + 4 + [x] + 2) - 1(-[x])\)",
    r"\(= 3[x] + 6\)",
    r"\(\det(A) = 192 = 3[x] + 6\)",
    r"\(3[x] = 186\)",
    r"\([x] = 62\)",
    r"\(x \in [62, 63)\)"))

at(12)

q(20, "Straight Lines",
  p(r"Let \(A(a, 0)\), \(B(b, 2b + 1)\) and \(C(0, b)\), \(b \ne 0\), \(|b| \ne 1\), be points such that the area of triangle ABC is 1 sq. unit, then the sum of all possible values of a is :"),
  opts(r"\(\frac{-2b}{b + 1}\)", r"\(\frac{2b^2}{b + 1}\)", r"\(\frac{-2b^2}{b + 1}\)", r"\(\frac{2b}{b + 1}\)"),
  ["C"],
  p(r"\(A(a, 0),\ B(b, 2b + 1),\ C(0, b)\)",
    r"\(\text{Area} = \left|\frac{1}{2}\begin{vmatrix} a & 0 & 1 \\ b & 2b + 1 & 1 \\ 0 & b & 1 \end{vmatrix}\right| \Rightarrow \frac{1}{2}\left[a(b + 1) + b^2\right] = \pm 1\)",
    r"\(a = \frac{2 - b^2}{b + 1} = \frac{-2 - b^2}{b + 1}\)",
    r"Sum of possible values of \(a = \frac{-2b^2}{b + 1}\)"))

q(21, "Trigonometric Functions",
  p(r"Let S be the sum of all solutions (in radians) of the equation \(\sin^4\theta + \cos^4\theta - \sin\theta\cos\theta = 0\) in \([0, 4\pi]\), then \(\frac{8S}{\pi}\) is equal to ________."),
  [],
  {"value": 56, "tolerance": 0},
  p(r"\(\sin^4\theta + \cos^4\theta - \sin\theta\cos\theta = 0\), \(\theta \in [0, 4\pi]\)",
    r"\(\Rightarrow 1 - 2\sin^2\theta\cos^2\theta - \sin\theta\cos\theta = 0 \Rightarrow 2 - \sin^2 2\theta - \sin 2\theta = 0\)",
    r"\(\Rightarrow \sin^2 2\theta + \sin 2\theta - 2 = 0 \Rightarrow \sin 2\theta = 1\), \(2\theta \in [0, 8\pi]\)",
    r"\(\theta = \frac{\pi}{4}, \frac{5\pi}{4}, \frac{9\pi}{4}, \frac{13\pi}{4}\)",
    r"\(\Rightarrow\) Sum of the solutions \(= S = \frac{28\pi}{4}\)",
    r"Then value of \(\frac{8S}{\pi} = 8 \times \left(\frac{28\pi}{4\pi}\right) = 56\)"),
  note="The Numerical Value section of the PDF is numbered 1 to 10 again; here it continues as 21 to 30 so that no two questions share a number.")

q(22, "Conic Sections",
  p(r"Let \(A(\sec\theta, 2\tan\theta)\) and \(B(\sec\phi, 2\tan\phi)\), where \(\theta + \phi = \pi/2\), be two points on the hyperbola \(2x^2 - y^2 = 2\). If \((\alpha, \beta)\) is the point of the intersection of the normals to the hyperbola at A and B, then \((2\beta)^2\) is equal to ________."),
  [],
  {"value": 0, "tolerance": 0},
  p(r"Let \(A(\sec\theta, 2\tan\theta)\) lie on hyperbola",
    r"\(2x^2 - y^2 = 2\)",
    r"\(2(1 + \tan^2\theta) - 4\tan^2\theta = 2\)",
    r"\(2\tan^2\theta = 0\)",
    r"\(\tan\theta = 0\)",
    r"Similarly point \(B(\sec\phi, 2\tan\phi)\)",
    r"\(\tan\phi = 0\)",
    r"but in Question given that \(\theta + \phi = \frac{\pi}{2}\)",
    "which is not possible"),
  status="BONUS",
  note="The source prints the answer as BONUS (the conditions cannot hold together, as its working shows). The numeric answer 0 is a placeholder only.")

at(13)

q(23, "Permutations and Combinations",
  p(r"Let \(S = \{1, 2, 3, 4, 5, 6, 9\}\). Then the number of elements in the set \(T = \{A \subseteq S : A \ne \phi\) the sum of all the elements of A is not a multiple of 3\(\}\) is ________."),
  [],
  {"value": 80, "tolerance": 0},
  p(r"3, 6, 9 (\(3n\) type)",
    r"2, 5 (\((3n - 1)\) type)",
    r"1, 4 (\((3n - 2)\) type)",
    r"Let \(N_p\) = Number of subsets of S containing p elements which are not divisible by 3",
    r"For \(p = 1\): \(^2C_1 + {}^2C_1 = 4\)",
    r"For \(p = 2\): \(^3C_1\,^2C_1 + {}^3C_1\,^2C_1 + {}^2C_2 + {}^2C_2 = 14\)",
    r"For \(p = 3\): \(^3C_1(^2C_2 + {}^2C_2) + {}^3C_2(^2C_1 + {}^2C_1) + {}^2C_2\,^2C_1 + {}^2C_1\,^2C_2 = 22\)",
    r"For \(p = 4\): \(^3C_1[(^2C_2\,^2C_1) + (^2C_1\,^2C_2)] + {}^3C_2(^2C_2 + {}^2C_2) + {}^3C_3(^2C_1 + {}^2C_1) = 22\)",
    r"For \(p = 5\): \(^3C_2[(^2C_2\,^2C_1) + (^2C_1\,^2C_2)] + {}^3C_3(^2C_2 + {}^2C_2) = 14\)",
    r"For \(p = 6\): \(^3C_3[(^2C_2\,^2C_1) + (^2C_1\,^2C_2)] = 4\)",
    r"\(\Rightarrow\) Total subsets satisfying given condition \(= 4 + 14 + 22 + 22 + 14 + 4 = 80\)"))

q(24, "Conic Sections",
  p(r"Two circles each of radius 5 units touch each other at the point \((1, 2)\). If the equation of their common tangent is \(4x + 3y = 10\), and \(C_1(\alpha, \beta)\) and \(C_2(\gamma, \delta)\), \(C_1 \ne C_2\) are their centres, then \(|(\alpha + \beta)(\gamma + \delta)|\) is equal to ________."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\((x - 1)^2 + (y - 2)^2 + \lambda(4x + 3y - 10) = 0\)",
    r"\(x^2 + y^2 + (2\lambda - 1)2x + \left(\frac{3}{2}\lambda - 2\right)2y + 5 - 10\lambda = 0\)",
    r"\(r = \sqrt{(2\lambda - 1)^2 + \left(\frac{3}{2}\lambda - 2\right)^2 - (5 - 10\lambda)} = 5\)",
    r"\(4\lambda^2 + 1 - 4\lambda + \frac{9}{4}\lambda^2 + 4 - 6\lambda - 5 + 10\lambda = 25\)",
    r"\(\frac{25}{4}\lambda^2 - 25 = 0\)",
    r"\(\lambda = \pm 2\)",
    r"for \(\lambda = 2\): \(x^2 + y^2 + 6x + 2y - 15 = 0\); \(C_1(-3, -1)\)",
    r"for \(\lambda = -2\): \(x^2 + y^2 - 10x - 10y + 25 = 0\); \(C_2(5, 5)\)",
    r"\(|(\alpha + \beta)(\gamma + \delta)| = 40\)"))

at(14)

q(25, "Binomial Theorem",
  p(r"\(3 \times 7^{22} + 2 \times 10^{22} - 44\) when divided by 18 leaves the remainder ________."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(3 \times (6 + 1)^{22} + 2 \times (9 + 1)^{22} - 44 = 18\lambda + 3 + 18\mu + 2 - 44\)",
    r"\(= 18\delta - 39\)",
    r"\(= 18\beta + 15 \Rightarrow\) remainder \(= 15\)"))

q(26, "Statistics",
  p(r"An online exam is attempted by 50 candidates out of which 20 are boys. The average marks obtained by boys is 12 with a variance 2. The variance of marks obtained by 30 girls is also 2. The average marks of all 50 candidates is 15. If \(\mu\) is the average marks of girls and \(\sigma^2\) is the variance of marks of 50 candidates, then \(\mu + \sigma^2\) is equal to ________."),
  [],
  {"value": 25, "tolerance": 0},
  p("20 Boys, 30 Girls",
    r"\(\sigma_B^2 = 2,\ \bar{X}_B = 12,\ \sigma_G^2 = 2\)",
    r"\(\bar{X}_G = \frac{50 \times 15 - 20 \times 12}{30} = \frac{510}{30} = 17 = \mu\)",
    "Variance of 50 candidates",
    r"\(\sigma^2 = \frac{20\sigma_B^2 + 30\sigma_G^2}{20 + 30} + \frac{20 \cdot 30}{(20 + 30)^2}\left(\bar{X}_B - \bar{X}_G\right)^2\)",
    r"\(= \frac{20 \times 2 + 30 \times 2}{50} + \frac{600}{2500}(25) = 8\)",
    r"\(\mu + \sigma^2 = 17 + 8 = 25\)"))

at(15)

q(27, "Integrals",
  p(r"\(\int \frac{2e^x + 3e^{-x}}{4e^x + 7e^{-x}}\,dx = \frac{1}{14}\left(ux + v\log_e(4e^x + 7e^{-x})\right) + C\), where C is a constant of integration, then \(u + v\) is equal to ________."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(I = \int \frac{2e^x + 3e^{-x}}{4e^x + 7e^{-x}}\,dx = \int \frac{2e^{2x} + 3}{4e^{2x} + 7}\,dx\)",
    r"Here \(2e^{2x} + 3 = A(8e^{2x}) + B(4e^{2x} + 7)\)",
    r"\(\Rightarrow 2e^{2x} + 3 = (8A + 4B)e^{2x} + 7B\)",
    r"\(\Rightarrow B = \frac{3}{7}\) & \(A = \frac{1}{28}\)",
    r"\(I = \int \frac{\frac{1}{28}(8e^{2x}) + \frac{3}{7}(4e^{2x} + 7)}{4e^{2x} + 7}\,dx\)",
    r"\(I = \frac{1}{28}\ln|4e^{2x} + 7| + \frac{3}{7}x + C\)",
    r"\(I = \frac{1}{28}\ln|e^x(4e^x + 7e^{-x})| + \frac{3}{7}x + C\)",
    r"\(\Rightarrow u = \frac{13}{2}\) & \(v = \frac{1}{2}\)",
    r"\(\Rightarrow u + v = \frac{13}{2} + \frac{1}{2} = 7\)"))

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z_1\) and \(z_2\) be two complex numbers such that \(\arg(z_1 - z_2) = \frac{\pi}{4}\) and \(z_1, z_2\) satisfy the equation \(|z - 3| = \text{Re}(z)\). Then the imaginary part \(z_1 + z_2\) is equal to ________."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Let \(z_1 = x_1 + iy_1\), \(z_2 = x_2 + iy_2\)",
    r"\(z_1 - z_2 = (x_1 - x_2) + i(y_1 - y_2)\)",
    r"\(\because \arg(z_1 - z_2) = \frac{\pi}{4} \Rightarrow \tan^{-1}\left(\frac{y_1 - y_2}{x_1 - x_2}\right) = \frac{\pi}{4}\)",
    r"\(\Rightarrow y_1 - y_2 = x_1 - x_2\) ------(1)",
    r"\(|z_1 - 3| = \text{Re}(z_1) \Rightarrow (x_1 - 3)^2 + y_1^2 = x_1^2\)",
    r"\(|z_2 - 3| = \text{Re}(z_2) \Rightarrow (x_2 - 3)^2 + y_2^2 = x_2^2\)",
    r"\(\Rightarrow (x_1 - 3)^2 - (x_2 - 3)^2 + (y_1^2 - y_2^2) = x_1^2 - x_2^2\)",
    r"\(\Rightarrow (x_1 - x_2)(x_1 + x_2 - 6) + (y_1 - y_2)(y_1 + y_2) = (x_1 + x_2)(x_1 - x_2)\)",
    r"\(\Rightarrow x_1 + x_2 - 6 + y_1 + y_2 = x_1 + x_2\)",
    r"\(\Rightarrow y_1 + y_2 = 6\)"))

at(16)

q(29, "Three Dimensional Geometry",
  p(r"Let S be the mirror image of the point \(Q(1, 3, 4)\) with respect to the plane \(2x - y + z + 3 = 0\) and let \(R(3, 5, \gamma)\) be a point of this plane. Then the square of the length of the line segment SR is ________."),
  [],
  {"value": 72, "tolerance": 0},
  p(r"Let point \(S(\alpha, \beta, \gamma)\)",
    r"\(\frac{\alpha - 1}{2} = \frac{\beta - 3}{-1} = \frac{\gamma - 4}{1} = \frac{-2(2 - 3 + 4 + 3)}{4 + 1 + 1} = -2\)",
    r"\(\Rightarrow S(\alpha, \beta, \gamma) = (-3, 5, 2)\)",
    r"and point \(R(3, 5, \gamma)\) lies on the plane \(2x - y + z + 3 = 0\)",
    r"\(\Rightarrow 6 - 5 + \gamma + 3 = 0 \Rightarrow \gamma = -4\)",
    r"\(\Rightarrow R(3, 5, -4)\) & \(S(-3, 5, 2)\)",
    r"\(SR = \sqrt{36 + 0 + 36} \Rightarrow (SR)^2 = 72\)"))

q(30, "Probability",
  "<p>The probability distribution of random variable X is given by :</p>"
  "<table><tr><td>X</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>"
  "<tr><td>P(X)</td><td>K</td><td>2K</td><td>2K</td><td>3K</td><td>K</td></tr></table>"
  + p(r"Let \(p = P(1 \lt X \lt 4 \mid X \lt 3)\). If \(5p = \lambda K\), then \(\lambda\) is equal to ________."),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(\Sigma P(x) = 1\)",
    r"\(\Rightarrow k + 2k + 2k + 3k + k = 1\)",
    r"\(k = \frac{1}{9}\)",
    r"\(p = P(1 \lt x \lt 4 \mid x \lt 3) = \frac{p(x = 2)}{p(x \lt 3)}\)",
    r"\(p = \frac{\frac{2k}{9k}}{\frac{k}{9k} + \frac{2k}{9k}} = \frac{2}{3}\)",
    r"\(5p = \lambda k\)",
    r"\(5 \times \frac{2}{3} = \lambda \times \frac{1}{9} \Rightarrow \lambda = 30\)"))

paper.save()
