"""JEE Advanced 2017 Paper 1, Maths (Q.37 - Q.54 as printed), from the official paper (answers printed in it) with Resonance's worked solutions (Code 4)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2017-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(24)

q(37, "Conic Sections",
  p(r"If \(2x - y + 1 = 0\) is a tangent to the hyperbola \(\frac{x^2}{a^2} - \frac{y^2}{16} = 1\), then which of the following CANNOT be sides of a right angled triangle?"),
  opts(r"\(a, 4, 1\)", r"\(a, 4, 2\)", r"\(2a, 8, 1\)", r"\(2a, 4, 1\)"),
  ["A", "B", "C"],
  p(r"\(y = 2x + 1\) is tangent to \(\frac{x^2}{a^2} - \frac{y^2}{16} = 1\).",
    r"\(c^2 = a^2m^2 - b^2 \Rightarrow 1 = 4a^2 - 16 \Rightarrow a^2 = \frac{17}{4}\).",
    r"[check if \(p^2 = q^2 + r^2\)]"),
  multi=True)

q(38, "Conic Sections",
  p(r"If a chord, which is not a tangent, of the parabola \(y^2 = 16x\) has the equation \(2x + y = p\), and midpoint \((h, k)\), then which of the following is(are) possible value(s) of \(p\), \(h\) and \(k\)?"),
  opts(r"\(p = -2, h = 2, k = -4\)", r"\(p = -1, h = 1, k = -3\)", r"\(p = 2, h = 3, k = -4\)", r"\(p = 5, h = 4, k = -3\)"),
  ["C"],
  p(r"Chord with midpoint \((h, k)\): \(8x - ky + (k^2 - 8h) = 0\).",
    r"\(2x + y - p = 0\)",
    r"Comparing coefficients of \(x\), \(y\) and the constant term, we get \(4 = -k = \frac{k^2 - 8h}{-p}\).",
    r"\(k = -4\)",
    r"\(16 - 8h = -4p\)",
    r"\(4 - 2h = -p \Rightarrow p = 2h - 4\)"),
  multi=True)

at(25)

q(39, "Continuity and Differentiability",
  p(r"Let \([x]\) be the greatest integer less than or equals to \(x\). Then, at which of the following point(s) the function \(f(x) = x\cos(\pi(x + [x]))\) is discontinuous?"),
  opts(r"\(x = -1\)", r"\(x = 0\)", r"\(x = 1\)", r"\(x = 2\)"),
  ["A", "B", "C", "D"],
  None,
  multi=True, status="BONUS",
  note="The official answer page says: due to a printing inconsistency in this question in Code 1 of Paper 1 (and the corresponding question in all other codes), +4 marks are awarded to all candidates. All options are therefore listed as correct.")

q(40, "Continuity and Differentiability",
  p(r"Let \(f: \mathbb{R} \to (0, 1)\) be a continuous function. Then, which of the following function(s) has(have) the value zero at some point in the interval \((0, 1)\)?"),
  opts(r"\(x^9 - f(x)\)", r"\(x - \int_0^{\frac{\pi}{2} - x} f(t)\cos t\, dt\)", r"\(e^x - \int_0^x f(t)\sin t\, dt\)", r"\(f(x) + \int_0^{\frac{\pi}{2}} f(t)\sin t\, dt\)"),
  ["A", "B"],
  p(r"\(e^x \in (1, e)\) for \(x \in (0, 1)\) and \(0 < \int_0^x f(t)\sin t\, dt < 1\) in \((0, 1)\) \(\Rightarrow\) \(e^x - \int_0^x f(t)\sin t\, dt\) is never zero, so option C is wrong.",
    r"\(f(x) + \int_0^{\pi/2} f(t)\sin t\, dt > 0 \Rightarrow\) option D is wrong.",
    r"Let \(g(x) = x - \int_0^{\frac{\pi}{2} - x} f(t)\cos t\, dt\). \(g(0) = -\int_0^{\pi/2} f(t)\cos t\, dt < 0\) and \(g(1) = 1 - \int_0^{\frac{\pi}{2} - 1} f(t)\cos t\, dt > 0 \Rightarrow\) option B is correct.",
    r"Let \(h(x) = x^9 - f(x)\). \(h(0) = -f(0) < 0\) and \(h(1) = 1 - f(1) > 0 \Rightarrow\) option A is correct."),
  multi=True)

q(41, "Matrices",
  p(r"Which of the following is(are) NOT the square of a \(3 \times 3\) matrix with real entries?"),
  opts(r"\(\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{bmatrix}\)",
       r"\(\begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}\)",
       r"\(\begin{bmatrix} -1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}\)"),
  ["B", "D"],
  p(r"\(A = B^2 \Rightarrow |A| = |B|^2 = \) positive.",
    r"For \(\mathrm{diag}(1, 1, -1)\): \(|A| = 1 \cdot 1 \cdot (-1) =\) negative, so matrix \(B\) cannot be possible.",
    r"For \(\mathrm{diag}(1, -1, -1)\): \(|A| = 1\), positive, so matrix \(B\) can be possible. Example: \(\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 2 & -1 \end{bmatrix}\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 2 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}\).",
    r"For \(-I\): \(|A| = -1\), negative, so matrix \(B\) cannot be possible.",
    r"For \(I\): \(|A| = 1\), positive, and \(B\) can be \(I\)."),
  multi=True)

at(26)

q(42, "Complex Numbers and Quadratic Equations",
  p(r"Let \(a, b, x\) and \(y\) be real numbers such that \(a - b = 1\) and \(y \neq 0\). If the complex number \(z = x + iy\) satisfies \(\mathrm{Im}\left(\frac{az + b}{z + 1}\right) = y\), then which of the following is(are) possible value(s) of \(x\)?"),
  opts(r"\(-1 + \sqrt{1 - y^2}\)", r"\(-1 - \sqrt{1 - y^2}\)", r"\(1 + \sqrt{1 + y^2}\)", r"\(1 - \sqrt{1 + y^2}\)"),
  ["A", "B"],
  p(r"\(\frac{a(x + iy) + b}{x + iy + 1} = \frac{ax + b + iay}{x + 1 + iy} \times \frac{(x + 1) - iy}{(x + 1) - iy} = \frac{(ax + b)(x + 1) + ay^2}{(x + 1)^2 + y^2} + \frac{i\,(ay(x + 1) - y(ax + b))}{(x + 1)^2 + y^2}\)",
    r"\(\Rightarrow \frac{ay(x + 1) - y(ax + b)}{(x + 1)^2 + y^2} = y \Rightarrow \frac{ay - by}{(x + 1)^2 + y^2} = y\) \((\because a - b = 1,\ y \neq 0)\)",
    r"\(\Rightarrow (x + 1)^2 + y^2 = 1 \Rightarrow x + 1 = \pm\sqrt{1 - y^2} \Rightarrow x = -1 \pm \sqrt{1 - y^2}\)"),
  multi=True)

q(43, "Probability",
  p(r"Let \(X\) and \(Y\) be two events such that \(P(X) = \frac{1}{3}\), \(P(X|Y) = \frac{1}{2}\) and \(P(Y|X) = \frac{2}{5}\). Then"),
  opts(r"\(P(Y) = \frac{4}{15}\)", r"\(P(X'|Y) = \frac{1}{2}\)", r"\(P(X \cap Y) = \frac{1}{5}\)", r"\(P(X \cup Y) = \frac{2}{5}\)"),
  ["A", "B"],
  p(r"\(\frac{P(X \cap Y)}{P(Y)} = \frac{1}{2}\)",
    r"\(\frac{P(Y \cap X)}{P(X)} = \frac{2}{5}\)",
    r"\(P(X \cap Y) = \frac{P(Y)}{2} = \frac{2}{5}P(X) = \frac{2}{5} \cdot \frac{1}{3} = \frac{2}{15} \Rightarrow P(Y) = \frac{4}{15}\)",
    r"\(\frac{P(\bar{X} \cap Y)}{P(Y)} = \frac{P(Y) - P(X \cap Y)}{P(Y)} = \frac{\frac{4}{15} - \frac{2}{15}}{\frac{4}{15}} = \frac{2}{4} = \frac{1}{2}\)",
    r"\(P(X \cup Y) = P(X) + P(Y) - P(X \cap Y) = \frac{1}{3} + \frac{4}{15} - \frac{2}{15} = \frac{7}{15}\)"),
  multi=True)

at(27)

q(44, "Conic Sections",
  p(r"For how many values of \(p\), the circle \(x^2 + y^2 + 2x + 4y - p = 0\) and the coordinate axes have exactly three common points?"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"<b>Case I</b> Passing through origin \(\Rightarrow p = 0\)",
    img(44, 42, (170, 1010, 370, 1160), "a circle passing through the origin O and cutting both axes", src="sol"),
    r"<b>Case II</b> Touches y-axis and cuts x-axis",
    img(44, 42, (170, 1200, 370, 1340), "a circle touching the y-axis and cutting the x-axis", src="sol"),
    r"\(f^2 - c = 0\) and \(g^2 - c > 0\)",
    r"\(4 + p = 0\), \(1 + p > 0\)",
    r"\(p = -4\). Not possible",
    r"<b>Case III</b> Touches x-axis and cuts y-axis",
    img(44, 43, (170, 225, 380, 395), "a circle touching the x-axis and cutting the y-axis", src="sol"),
    r"\(f^2 - c > 0\) and \(g^2 - c = 0\)",
    r"\(4 + p > 0\), \(1 + p = 0\)",
    "So two values of \\(p\\) are possible."))

q(45, "Integrals",
  p(r"Let \(f: \mathbb{R} \to \mathbb{R}\) be a differentiable function such that \(f(0) = 0\), \(f\left(\frac{\pi}{2}\right) = 3\) and \(f'(0) = 1\). If",
    r"\[g(x) = \int_x^{\frac{\pi}{2}} [f'(t)\,\mathrm{cosec}\,t - \cot t\ \mathrm{cosec}\,t\ f(t)]\, dt\]",
    r"for \(x \in \left(0, \frac{\pi}{2}\right]\), then \(\lim_{x \to 0} g(x) =\)"),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(g(x) = \int_x^{\pi/2} \frac{d}{dt}\left(f(t)\,\mathrm{cosec}\,t\right) dt\)",
    r"\(g(x) = f\left(\frac{\pi}{2}\right)\mathrm{cosec}\left(\frac{\pi}{2}\right) - f(x)\,\mathrm{cosec}\,x\)",
    r"\(g(x) = 3 - f(x)\,\mathrm{cosec}\,x\)",
    r"\(g(x) = 3 - \frac{f(x)}{\sin x}\)",
    r"\(\lim_{x \to 0} g(x) = 3 - \lim_{x \to 0}\frac{f(x)}{\sin x} = 3 - \lim_{x \to 0}\frac{f'(x)}{\cos x} = 3 - \frac{1}{1} = 2\)"))

at(28)

q(46, "Determinants",
  p(r"For a real number \(\alpha\), if the system",
    r"\[\begin{bmatrix} 1 & \alpha & \alpha^2 \\ \alpha & 1 & \alpha \\ \alpha^2 & \alpha & 1 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}\]",
    r"of linear equations, has infinitely many solutions, then \(1 + \alpha + \alpha^2 =\)"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(D = 0\)",
    r"\(\begin{vmatrix} 1 & \alpha & \alpha^2 \\ \alpha & 1 & \alpha \\ \alpha^2 & \alpha & 1 \end{vmatrix} = 0\)",
    r"\(\begin{vmatrix} 1 + \alpha + \alpha^2 & 2\alpha + 1 & \alpha^2 + \alpha + 1 \\ \alpha & 1 & \alpha \\ \alpha^2 & \alpha & 1 \end{vmatrix} = 0\)",
    r"\(\begin{vmatrix} 1 + \alpha + \alpha^2 & 2\alpha + 1 & 0 \\ \alpha & 1 & 0 \\ \alpha^2 & \alpha & 1 - \alpha^2 \end{vmatrix} = 0 \Rightarrow (1 - \alpha^2)(1 + \alpha + \alpha^2 - 2\alpha^2 - \alpha) = 0 \Rightarrow (1 - \alpha^2)^2 = 0\)",
    r"\(\alpha = -1\) or \(1\)",
    r"for \(\alpha = 1\), the system of linear equations has no solution",
    r"\(\therefore \alpha = -1\), so \(1 + \alpha + \alpha^2 = 1\)"))

q(47, "Permutations and Combinations",
  p(r"Words of length 10 are formed using the letters A, B, C, D, E, F, G, H, I, J. Let \(x\) be the number of such words where no letter is repeated; and let \(y\) be the number of such words where exactly one letter is repeated twice and no other letter is repeated. Then, \(\frac{y}{9x} =\)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(x = 10!\)",
    r"\(y = {}^{10}C_1 \cdot {}^{10}C_2 \cdot 8! \cdot {}^9C_8\)",
    r"\(\frac{y}{9x} = \frac{{}^{10}C_1 \cdot {}^{10}C_2 \cdot 8! \times 9}{9 \times 10!} = \frac{10! \times 45}{9 \times 10!} = 5\)"))

q(48, "Sequences and Series",
  p("The sides of a right angled triangle are in arithmetic progression. If the triangle has area 24, then what is the length of its smallest side?"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"Let the sides be \(a\), \(a + d\), \(a + 2d\).",
    r"\(\frac{1}{2}a(a + d) = 24 \Rightarrow a(a + d) = 48\) ........(1)",
    r"\(a^2 + (a + d)^2 = (a + 2d)^2 \Rightarrow 3d^2 + 2ad - a^2 = 0 \Rightarrow (3d - a)(a + d) = 0\)",
    r"\(\Rightarrow 3d = a\) \((\because a + d \neq 0)\)",
    r"\(\Rightarrow d = 2,\ a = 6\)",
    "so smallest side = 6"))

at(30)

TABLE1 = ("Columns 1, 2 and 3 contain conics, equations of tangents to the conics and points of contact, respectively."
          "<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr>"
          r"<tr><td>(I) \(x^2 + y^2 = a^2\)</td><td>(i) \(my = m^2x + a\)</td><td>(P) \(\left(\frac{a}{m^2}, \frac{2a}{m}\right)\)</td></tr>"
          r"<tr><td>(II) \(x^2 + a^2y^2 = a^2\)</td><td>(ii) \(y = mx + a\sqrt{m^2 + 1}\)</td><td>(Q) \(\left(\frac{-ma}{\sqrt{m^2 + 1}}, \frac{a}{\sqrt{m^2 + 1}}\right)\)</td></tr>"
          r"<tr><td>(III) \(y^2 = 4ax\)</td><td>(iii) \(y = mx + \sqrt{a^2m^2 - 1}\)</td><td>(R) \(\left(\frac{-a^2m}{\sqrt{a^2m^2 + 1}}, \frac{1}{\sqrt{a^2m^2 + 1}}\right)\)</td></tr>"
          r"<tr><td>(IV) \(x^2 - a^2y^2 = a^2\)</td><td>(iv) \(y = mx + \sqrt{a^2m^2 + 1}\)</td><td>(S) \(\left(\frac{-a^2m}{\sqrt{a^2m^2 - 1}}, \frac{-1}{\sqrt{a^2m^2 - 1}}\right)\)</td></tr></table>")

q(49, "Conic Sections",
  p("Answer Q.49, Q.50 and Q.51 by appropriately matching the information given in the three columns of the following table.",
    TABLE1,
    r"For \(a = \sqrt{2}\), if a tangent is drawn to a suitable conic (Column 1) at the point of contact \((-1, 1)\), then which of the following options is the only CORRECT combination for obtaining its equation?"),
  opts("(I) (i) (P)", "(I) (ii) (Q)", "(II) (ii) (Q)", "(III) (i) (P)"),
  ["B"],
  p(r"For \(a = \sqrt{2}\), the equation of the circle is \(x^2 + y^2 = 2\).",
    r"Equation of tangent at \((-1, 1)\) is \(-x + y = 2\).",
    r"Point of contact: \(\left(\frac{-ma}{\sqrt{m^2 + 1}}, \frac{a}{\sqrt{m^2 + 1}}\right) \Rightarrow \left(\frac{-\sqrt{2}}{\sqrt{2}}, \frac{\sqrt{2}}{\sqrt{2}}\right) \Rightarrow (-1, 1)\)"))

q(50, "Conic Sections",
  p("Answer Q.49, Q.50 and Q.51 by appropriately matching the information given in the three columns of the following table.",
    TABLE1,
    r"If a tangent to a suitable conic (Column 1) is found to be \(y = x + 8\) and its point of contact is \((8, 16)\), then which of the following options is the only CORRECT combination?"),
  opts("(I) (ii) (Q)", "(II) (iv) (R)", "(III) (i) (P)", "(III) (ii) (Q)"),
  ["C"],
  p(r"The equation of the given tangent is \(y = x + 8\).",
    r"Satisfying the point \((8, 16)\) in the curve \(y^2 = 4ax\) we get \(a = 8\).",
    r"Now comparing the given tangent with the general tangent to the parabola, \(y = mx + \frac{a}{m}\), we get \(m = 1\).",
    r"Point of contact is \(\left(\frac{a}{m^2}, \frac{2a}{m}\right) \Rightarrow (8, 16)\)"))

q(51, "Conic Sections",
  p("Answer Q.49, Q.50 and Q.51 by appropriately matching the information given in the three columns of the following table.",
    TABLE1,
    r"The tangent to a suitable conic (Column 1) at \(\left(\sqrt{3}, \frac{1}{2}\right)\) is found to be \(\sqrt{3}x + 2y = 4\), then which of the following options is the only CORRECT combination?"),
  opts("(IV) (iii) (S)", "(IV) (iv) (S)", "(II) (iii) (R)", "(II) (iv) (R)"),
  ["D"],
  p(r"For the conic \(x^2 + y^2 = \frac{13}{4}\), the equation of tangent at \(\left(\sqrt{3}, \frac{1}{2}\right)\) is \(x\sqrt{3} + \frac{y}{2} = \frac{13}{4}\), so this conic is incorrect.",
    r"Satisfying the point \(\left(\sqrt{3}, \frac{1}{2}\right)\) in the curve \(x^2 + a^2y^2 = a^2\), we get \(3 + \frac{a^2}{4} = a^2 \Rightarrow \frac{3a^2}{4} = 3 \Rightarrow a^2 = 4\), so the conic is \(x^2 + 4y^2 = 4\).",
    r"Equation of tangent at \(\left(\sqrt{3}, \frac{1}{2}\right)\) is \(\sqrt{3}x + 2y = 4\)."))

at(31)

TABLE2 = (r"Let \(f(x) = x + \log_e x - x\log_e x\), \(x \in (0, \infty)\). Column 1 contains information about zeros of \(f(x)\), \(f'(x)\) and \(f''(x)\). Column 2 contains information about the limiting behavior of \(f(x)\), \(f'(x)\) and \(f''(x)\) at infinity. Column 3 contains information about increasing/decreasing nature of \(f(x)\) and \(f'(x)\)."
          "<table><tr><th>Column 1</th><th>Column 2</th><th>Column 3</th></tr>"
          r"<tr><td>(I) \(f(x) = 0\) for some \(x \in (1, e^2)\)</td><td>(i) \(\lim_{x \to \infty} f(x) = 0\)</td><td>(P) \(f\) is increasing in \((0, 1)\)</td></tr>"
          r"<tr><td>(II) \(f'(x) = 0\) for some \(x \in (1, e)\)</td><td>(ii) \(\lim_{x \to \infty} f(x) = -\infty\)</td><td>(Q) \(f\) is decreasing in \((e, e^2)\)</td></tr>"
          r"<tr><td>(III) \(f'(x) = 0\) for some \(x \in (0, 1)\)</td><td>(iii) \(\lim_{x \to \infty} f'(x) = -\infty\)</td><td>(R) \(f'\) is increasing in \((0, 1)\)</td></tr>"
          r"<tr><td>(IV) \(f''(x) = 0\) for some \(x \in (1, e)\)</td><td>(iv) \(\lim_{x \to \infty} f''(x) = 0\)</td><td>(S) \(f'\) is decreasing in \((e, e^2)\)</td></tr></table>")
SOL2 = p(r"\(f(x) = x + \ln x - x\ln x\)",
         r"\(f'(x) = 1 + \frac{1}{x} - \ln x - x\left(\frac{1}{x}\right) = \frac{1}{x} - \ln x\)",
         r"\(f''(x) = -\frac{1}{x^2} - \frac{1}{x} < 0\ \forall x \in (0, \infty)\)",
         r"\(\therefore f'(x)\) is strictly decreasing function for \(x \in (0, \infty)\)",
         r"\(\lim_{x \to \infty} f'(x) = -\infty\) and \(\lim_{x \to 0^+} f'(x) = \infty\) \(\Rightarrow f'(x) = 0\) has only one real root in \((0, \infty)\)",
         r"\(f'(1) = 1 > 0\)",
         r"\(f'(e) = \frac{1}{e} - 1 < 0\)",
         r"\(\therefore f'(x) = 0\) has one root in \((1, e)\)",
         r"Let \(f'(\alpha) = 0\), where \(\alpha \in (1, e)\): \(f'\) is positive on \((0, \alpha)\) and negative on \((\alpha, \infty)\).",
         r"\(\therefore f(x)\) is increasing in \((0, \alpha)\) and decreasing in \((\alpha, \infty)\)",
         r"\(f(1) = 1\) and \(f(e^2) = e^2 + 2 - 2e^2 = 2 - e^2 < 0\)",
         r"\(\Rightarrow f(x) = 0\) has one root in \((1, e^2)\)",
         "From column 1: I and II are correct.",
         "From column 2: ii, iii, and iv are correct.",
         "From column 3: P, Q, S are correct.")

q(52, "Application of Derivatives",
  p("Answer Q.52, Q.53 and Q.54 by appropriately matching the information given in the three columns of the following table.",
    TABLE2, "Which of the following options is the only CORRECT combination?"),
  opts("(I) (i) (P)", "(II) (ii) (Q)", "(III) (iii) (R)", "(IV) (iv) (S)"),
  ["B"], SOL2)

q(53, "Application of Derivatives",
  p("Answer Q.52, Q.53 and Q.54 by appropriately matching the information given in the three columns of the following table.",
    TABLE2, "Which of the following options is the only CORRECT combination?"),
  opts("(I) (ii) (R)", "(II) (iii) (S)", "(III) (iv) (P)", "(IV) (i) (S)"),
  ["B"], SOL2)

q(54, "Application of Derivatives",
  p("Answer Q.52, Q.53 and Q.54 by appropriately matching the information given in the three columns of the following table.",
    TABLE2, "Which of the following options is the only <b>INCORRECT</b> combination?"),
  opts("(I) (iii) (P)", "(II) (iv) (Q)", "(III) (i) (R)", "(II) (iii) (P)"),
  ["C"], SOL2)

paper.save()
