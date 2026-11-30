"""27 Jul 2022 Shift 2, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-07-27-s2-mat")
q, img, at = paper.q, paper.img, paper.at

at(22)

q(1, "Relations and Functions",
  p(r"The domain of the function \(f(x) = \sin^{-1}[2x^2 - 3] + \log_2(\log_{1/2}(x^2 - 5x + 5))\), where \([t]\) is the greatest integer function, is"),
  opts(r"\(\left(-\sqrt{\frac{5}{2}}, \frac{5 - \sqrt{5}}{2}\right)\)", r"\(\left(\frac{5 - \sqrt{5}}{2}, \frac{5 + \sqrt{5}}{2}\right)\)",
       r"\(\left(1, \frac{5 - \sqrt{5}}{2}\right)\)", r"\(\left(1, \frac{5 + \sqrt{5}}{2}\right)\)"),
  ["C"],
  p(r"\(-1 \le 2x^2 - 3 \lt 2\)",
    r"or \(2 \le 2x^2 \lt 5\)",
    r"or \(1 \le x^2 \lt \frac{5}{2}\)",
    r"\(x \in \left(-\sqrt{\frac{5}{2}}, -1\right] \cup \left[1, \sqrt{\frac{5}{2}}\right)\)",
    r"\(\log_{1/2}(x^2 - 5x + 5) > 0\)",
    r"\(0 \lt x^2 - 5x + 5 \lt 1\)",
    r"\(x^2 - 5x + 5 > 0\) and \(x^2 - 5x + 4 \lt 0\)",
    r"\(x \in \left(-\infty, \frac{5 - \sqrt{5}}{2}\right) \cup \left(\frac{5 + \sqrt{5}}{2}, \infty\right)\) and \(x \in (-\infty, 1) \cup (4, \infty)\)",
    r"Taking intersection, \(x \in \left(1, \frac{5 - \sqrt{5}}{2}\right)\)"))

q(2, "Complex Numbers and Quadratic Equations",
  p(r"Let \(S\) be the set of all \((\alpha, \beta)\), \(\pi \lt \alpha, \beta \lt 2\pi\), for which the complex number \(\frac{1 - i\sin\alpha}{1 + 2i\sin\alpha}\) is purely imaginary and \(\frac{1 + i\cos\beta}{1 - 2i\cos\beta}\) is purely real. Let \(Z_{\alpha\beta} = \sin 2\alpha + i\cos 2\beta\), \((\alpha, \beta) \in S\). Then \(\displaystyle\sum_{(\alpha, \beta) \in S}\left(iZ_{\alpha\beta} + \frac{1}{i\overline{Z}_{\alpha\beta}}\right)\) is equal to"),
  opts("3", "3i", "1", r"\(2 - i\)"),
  ["C"],
  p(r"\(\because \frac{1 - i\sin\alpha}{1 + 2i\sin\alpha}\) is purely imaginary",
    r"\(\therefore \frac{1 - i\sin\alpha}{1 + 2i\sin\alpha} + \frac{1 + i\sin\alpha}{1 - 2i\sin\alpha} = 0\)",
    r"\(\Rightarrow 1 - 2\sin^2\alpha = 0\)",
    r"\(\therefore \alpha = \frac{5\pi}{4}, \frac{7\pi}{4}\)",
    r"and \(\frac{1 + i\cos\beta}{1 - 2i\cos\beta}\) is purely real",
    r"\(\frac{1 + i\cos\beta}{1 - 2i\cos\beta} - \frac{1 - i\cos\beta}{1 + 2i\cos\beta} = 0\)",
    r"\(\Rightarrow \cos\beta = 0\)",
    r"\(\therefore \beta = \frac{3\pi}{2}\)",
    r"\(\therefore S = \left\{\left(\frac{5\pi}{4}, \frac{3\pi}{2}\right), \left(\frac{7\pi}{4}, \frac{3\pi}{2}\right)\right\}\)",
    r"\(Z_{\alpha\beta} = 1 - i\) and \(Z_{\alpha\beta} = -1 - i\)"
    ),
  note="The last step of the printed solution is garbled in the source (it prints \"2 + 1 2i over i - 2 = 1\"); the answer is unaffected.")

at(23)

q(3, "Complex Numbers and Quadratic Equations",
  p(r"If \(\alpha, \beta\) are the roots of the equation \(x^2 - \left(5 + 3^{\sqrt{\log_3 5}} - 5^{\sqrt{\log_5 3}}\right)x + 3\left(3^{(\log_3 5)^{\frac{1}{3}}} - 5^{(\log_5 3)^{\frac{2}{3}}} - 1\right) = 0\), then the equation, whose roots are \(\alpha + \frac{1}{\beta}\) and \(\beta + \frac{1}{\alpha}\), is"),
  opts(r"\(3x^2 - 20x - 12 = 0\)", r"\(3x^2 - 10x - 4 = 0\)", r"\(3x^2 - 10x + 2 = 0\)", r"\(3x^2 - 20x + 16 = 0\)"),
  ["B"],
  p(r"\(3^{\sqrt{\log_3 5}} - 5^{\sqrt{\log_5 3}} = 3^{\sqrt{\log_3 5}} - \left(3^{\log_3 5}\right)^{\sqrt{\log_5 3}} = 0\)",
    r"\(3^{(\log_3 5)^{\frac{1}{3}}} - 5^{(\log_5 3)^{\frac{2}{3}}} = 5^{(\log_5 3)^{\frac{2}{3}}} - 5^{(\log_5 3)^{\frac{2}{3}}} = 0\)",
    "Note : IN the given equation 'x' is missing.",
    r"So \(x^2 - 5x + 3(-1) = 0 \lt \begin{smallmatrix}\alpha \\ \beta\end{smallmatrix}\)",
    r"\(\alpha + \beta + \frac{1}{\alpha} + \frac{1}{\beta} = (\alpha + \beta) + \frac{\alpha + \beta}{\alpha\beta} = 5 - \frac{5}{3} = \frac{10}{3}\)",
    r"\(\left(\alpha + \frac{1}{\beta}\right)\left(\beta + \frac{1}{\alpha}\right) = 2 + \alpha\beta + \frac{1}{\alpha\beta} = 2 - 3 - \frac{1}{3} = \frac{-4}{3}\)",
    "So Equation must be option (2)."),
  key="Verified on review (printed key: option 2)",
  note="The printed question had two misprints, restored from the solution: the missing x after the middle bracket, and the term 3^(sqrt(log_5 3)) changed to 5^(sqrt(log_5 3)). Both exponential differences are then 0, the equation is x^2 - 5x - 3 = 0, and the new roots have sum 10/3 and product -4/3, giving option 2.")

q(4, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 4 & -2 \\ \alpha & \beta \end{pmatrix}\). If \(A^2 + \gamma A + 18I = 0\), then \(\det(A)\) is equal to ________ ."),
  opts("\\(-18\\)", "18", "\\(-50\\)", "50"),
  ["B"],
  p("Characteristic equation of A is given by",
    r"\(|A - \lambda I| = 0\)",
    r"\(\begin{vmatrix} 4 - \lambda & -2 \\ \alpha & \beta - \lambda \end{vmatrix} = 0\)",
    r"\(\Rightarrow \lambda^2 - (4 + \beta)\lambda + (4\beta + 2\alpha) = 0\)",
    r"So, \(A^2 - (4 + \beta)A + (4\beta + 2\alpha)I = 0\)",
    r"\(|A| = 4\beta + 2\alpha = 18\)"))

q(5, "Continuity and Differentiability",
  p(r"If for \(p \ne q \ne 0\), the function \(f(x) = \frac{\sqrt[7]{p(729 + x)} - 3}{\sqrt[3]{729 + qx} - 9}\) is continuous at \(x = 0\), then"),
  opts(r"\(7pq\,f(0) - 1 = 0\)", r"\(63q\,f(0) - p^2 = 0\)", r"\(21q\,f(0) - p^2 = 0\)", r"\(7pq\,f(0) - 9 = 0\)"),
  ["B"],
  p(r"\(f(x) = \frac{\sqrt[7]{p(729 + x)} - 3}{\sqrt[3]{729 + qx} - 9}\)",
    r"for continuity at \(x = 0\), \(\displaystyle\lim_{x \to 0} f(x) = f(0)\)",
    r"Now, \(\therefore \displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0} \frac{\sqrt[7]{p(729 + x)} - 3}{\sqrt[3]{729 + qx} - 9}\)",
    r"\(\Rightarrow p = 3\) (To make indeterminant form)",
    r"So, \(\displaystyle\lim_{x \to 0} f(x) = \lim_{x \to 0} \frac{(3^7 + 3x)^{\frac{1}{7}} - 3}{(729 + qx)^{\frac{1}{3}} - 9}\)",
    r"\(= \displaystyle\lim_{x \to 0} \frac{3\left[\left(1 + \frac{x}{3^6}\right)^{\frac{1}{7}} - 1\right]}{9\left[\left(1 + \frac{q}{729}x\right)^{\frac{1}{3}} - 1\right]} = \frac{1}{3} \cdot \frac{\frac{1}{7} \cdot \frac{1}{3^6}}{\frac{1}{3} \cdot \frac{q}{729}}\)",
    r"\(\therefore f(0) = \frac{1}{7q}\)",
    r"\(\therefore\) Option (2) is correct"))

at(24)

q(6, "Continuity and Differentiability",
  p(r"Let \(f(x) = 2 + |x| - |x - 1| + |x + 1|\), \(x \in R\). Consider",
    r"(S1) : \(f'\left(-\frac{3}{2}\right) + f'\left(-\frac{1}{2}\right) + f'\left(\frac{1}{2}\right) + f'\left(\frac{3}{2}\right) = 2\)",
    r"(S2) : \(\displaystyle\int_{-2}^{2} f(x)\,dx = 12\)",
    "Then,"),
  opts("Both (S1) and (S2) are correct", "Both (S1) and (S2) are wrong", "Only (S1) is correct", "Only (S2) is correct"),
  ["D"],
  p(r"\(f(x) = 2 + |x| - |x - 1| + |x + 1|\), \(x \in R\)",
    r"\(\therefore f(x) = \begin{cases} -x, & x \lt -1 \\ x + 2, & -1 \le x \lt 0 \\ 3x + 2, & 0 \le x \lt 1 \\ x + 4, & x \ge 1 \end{cases}\)",
    r"\(\therefore f'\left(-\frac{3}{2}\right) + f'\left(-\frac{1}{2}\right) + f'\left(\frac{1}{2}\right) + f'\left(\frac{3}{2}\right) = -1 + 1 + 3 + 1 = 4\)",
    r"and \(\displaystyle\int_{-2}^{2} f(x)\,dx = \int_{-2}^{-1} f(x)\,dx + \int_{-1}^{0} f(x)\,dx + \int_{0}^{1} f(x)\,dx + \int_{1}^{2} f(x)\,dx\)",
    r"\(= \left[-\frac{x^2}{2}\right]_{-2}^{-1} + \left[\frac{(x + 2)^2}{2}\right]_{-1}^{0} + \left[\frac{(3x + 2)^2}{6}\right]_{0}^{1} + \left[\frac{(x + 4)^2}{2}\right]_{1}^{2}\)",
    r"\(= \frac{3}{2} + \frac{3}{2} + \frac{7}{2} + \frac{11}{2} = \frac{24}{2} = 12\)",
    r"\(\therefore\) Only (S2) is correct"))

at(25)

q(7, "Sequences and Series",
  p(r"Let the sum of an infinite G.P., whose first term is \(a\) and the common ratio is \(r\), be 5. Let the sum of its first five terms be \(\frac{98}{25}\). Then the sum of the first 21 terms of an AP, whose first term is \(10\,ar\), \(n^{\text{th}}\) term is \(a_n\) and the common difference is \(10\,ar^2\), is equal to"),
  opts(r"\(21a_{11}\)", r"\(22a_{11}\)", r"\(15a_{16}\)", r"\(14a_{16}\)"),
  ["A"],
  p(r"Let first term of G.P. be \(a\) and common ratio is \(r\)",
    r"Then, \(\frac{a}{1 - r} = 5\) \(\ldots\)(i)",
    r"\(a\frac{(r^5 - 1)}{(r - 1)} = \frac{98}{25} \Rightarrow 1 - r^5 = \frac{98}{125}\)",
    r"\(\therefore r^5 = \frac{27}{125}\), \(r = \left(\frac{3}{5}\right)^{\frac{3}{5}}\)",
    r"\(\therefore\) Then, \(S_{21} = \frac{21}{2}\left[2 \times 10ar + 20 \times 10ar^2\right]\)",
    r"\(= 21\left[10ar + 10 \cdot 10ar^2\right]\)",
    r"\(= 21a_{11}\)"))

q(8, "Application of Integrals",
  p(r"The area of the region enclosed by \(y \le 4x^2\), \(x^2 \le 9y\) and \(y \le 4\), is equal to"),
  opts(r"\(\frac{40}{3}\)", r"\(\frac{56}{3}\)", r"\(\frac{112}{3}\)", r"\(\frac{80}{3}\)"),
  ["D"],
  p(img(8, 25, (185, 795, 590, 1080), "the parabolas y = 4x squared and y = x squared over 9 opening upward from the origin, and the horizontal line y = 4 meeting them at (1, 4) and (6, 4) on the right (and symmetrically on the left); the small regions between the two parabolas below y = 4, one on each side of the y-axis, are shaded"),
    r"\(y \le 4x^2\), \(x^2 \le 9y\), \(y \le 4\)",
    "So, required area",
    r"\(A = 2\displaystyle\int_0^4 \left(3\sqrt{y} - \frac{1}{2}\sqrt{y}\right)dy\)",
    r"\(= 2 \cdot \frac{5}{2}\left[\frac{2}{3}y^{\frac{3}{2}}\right]_0^4\)",
    r"\(= \frac{10}{3}\left[4^{\frac{3}{2}} - 0\right] = \frac{80}{3}\)"))

at(26)

q(9, "Integrals",
  p(r"\(\displaystyle\int_0^2 \left(\left|2x^2 - 3x\right| + \left[x - \frac{1}{2}\right]\right)dx\), where \([t]\) is the greatest integer function, is equal to"),
  opts(r"\(\frac{7}{6}\)", r"\(\frac{19}{12}\)", r"\(\frac{31}{12}\)", r"\(\frac{3}{2}\)"),
  ["B"],
  p(r"\(\displaystyle\int_0^2 \left|2x^2 - 3x\right|dx + \int_0^2 \left[x - \frac{1}{2}\right]dx\)",
    r"\(= \displaystyle\int_0^{3/2} (3x - 2x^2)\,dx + \int_{3/2}^{2} (2x^2 - 3x)\,dx + \int_0^{1/2} -1\,dx + \int_{1/2}^{3/2} 0\,dx + \int_{3/2}^{2} 1\,dx\)",
    r"\(= \left(\frac{3x^2}{2} - \frac{2x^3}{3}\right)\Big|_0^{3/2} + \left(\frac{2x^3}{3} - \frac{3x^2}{2}\right)\Big|_{3/2}^{2} - \frac{1}{2} + \frac{1}{2}\)",
    r"\(= \left(\frac{27}{8} - \frac{27}{12}\right) + \left(\frac{16}{3} - 6 - \frac{27}{12} + \frac{27}{8}\right)\)",
    r"\(= \frac{19}{12}\)"))

q(10, "Differential Equations",
  p(r"Consider a curve \(y = y(x)\) in the first quadrant as shown in the figure. Let the area \(A_1\) is twice the area \(A_2\). Then the normal to the curve perpendicular to the line \(2x - 12y = 15\) does NOT pass through the point",
    img(10, 26, (415, 678, 805, 915), "first-quadrant curve y = y(x) rising from the x-axis through the point (4, 2) and continuing upward to the right; the region between the curve and the x-axis from x = 4 up to the point (x, y) is hatched with vertical lines and labelled A1, and the region between the curve and the y-axis from y = 2 up to y is hatched with horizontal lines and labelled A2")),
  opts(r"\((6, 21)\)", r"\((8, 9)\)", r"\((10, -4)\)", r"\((12, -15)\)"),
  ["C"],
  p(img(10, 26, (185, 985, 570, 1225), "the same figure: first-quadrant curve y = y(x) through (4, 2) and the point (x, y), with the vertically hatched area A1 under the curve from x = 4 and the horizontally hatched area A2 between the curve and the y-axis from y = 2 to y"),
    r"\(A_1 + A_2 = xy - 8\) &amp; \(A_1 = 2A_2\)",
    r"\(A_1 + \frac{A_1}{2} = xy - 8\)",
    r"\(A_1 = \frac{2}{3}(xy - 8)\)",
    r"\(\displaystyle\int_4^x f(x)\,dx = \frac{2}{3}\left(xf(x) - 8\right)\)",
    "Differentiate w.r.t. x",
    r"\(f(x) = \frac{2}{3}\{xf'(x) + f(x)\}\)",
    r"\(\frac{2}{3}xf'(x) = \frac{1}{3}f(x)\)",
    r"\(2\displaystyle\int \frac{f'(x)}{f(x)}dx = \int \frac{dx}{x}\)",
    r"\(2\ln f(x) = \ln x + \ln c\)",
    r"\(f^2(x) = cx\)",
    "Which passes through (4, 2)",
    r"\(4 = c \times 4 \Rightarrow c = 1\)",
    "Equation of required curve",
    r"\(y^2 = x\)",
    r"Equation of normal having slope \((-6)\) is",
    r"\(y = -6x - 2\left(\frac{1}{4}\right)(-6) - \frac{1}{4}(-6)^3\)",
    r"\(y = -6x + 57\)",
    r"Which does not pass through \((10, -4)\)"))

at(27)

q(11, "Straight Lines",
  p(r"The equations of the sides \(AB\), \(BC\) and \(CA\) of a triangle \(ABC\) are \(2x + y = 0\), \(x + py = 39\) and \(x - y = 3\) respectively and \(P(2, 3)\) is its circumcentre. Then which of the following is <b>NOT</b> true?"),
  opts(r"\((AC)^2 = 9p\)", r"\((AC)^2 + p^2 = 136\)", r"\(32 \lt \text{area}(\triangle ABC) \lt 36\)", r"\(34 \lt \text{area}(\triangle ABC) \lt 38\)"),
  ["D"],
  p(r"Intersection of \(2x + y = 0\) and \(x - y = 3\) : \(A(1, -2)\)",
    img(11, 27, (180, 940, 520, 1145), "triangle ABC with A(1, -2) at the top, B at the bottom left and C at the bottom right; side AB lies on 2x + y = 0, side AC on x - y = 3 and the base BC on x + py = 39; the circumcentre P(2, 3) is marked inside the triangle"),
    r"Equation of perpendicular bisector of \(AB\) is",
    r"\(x - 2y = -4\)",
    r"Equation of perpendicular bisector of \(AC\) is",
    r"\(x + y = 5\)",
    r"Point \(B\) is the image of \(A\) in line \(x - 2y + 4 = 0\)",
    r"which can be obtained as \(B\left(\frac{-13}{5}, \frac{26}{5}\right)\)",
    r"Similarly vertex \(C\) : \((7, 4)\)",
    r"Equation of line \(BC\) : \(x + 8y = 39\)",
    r"So, \(p = 8\)",
    r"\(AC = \sqrt{(7 - 1)^2 + (4 + 2)^2} = 6\sqrt{2}\)",
    r"Area of triangle \(ABC = 32.4\)"))

at(28)

q(12, "Conic Sections",
  p(r"A circle \(C_1\) passes through the origin \(O\) and has diameter 4 on the positive \(x\)-axis. The line \(y = 2x\) gives a chord \(OA\) of circle \(C_1\). Let \(C_2\) be the circle with \(OA\) as a diameter. If the tangent to \(C_2\) at the point \(A\) meets the \(x\)-axis at \(P\) and \(y\)-axis at \(Q\), then \(QA : AP\) is equal to"),
  opts("1 : 4", "1 : 5", "2 : 5", "1 : 3"),
  ["A"],
  p(r"Equation of \(C_1\)",
    r"\(x^2 + y^2 - 4x = 0\)",
    "Intersection with",
    r"\(y = 2x\)",
    r"\(x^2 + 4x^2 - 4x = 0\)",
    r"\(5x^2 - 4x = 0 \Rightarrow x = 0, \frac{4}{5}\)",
    r"\(y = 0, \frac{8}{5}\)",
    r"\(A : \left(\frac{4}{5}, \frac{8}{5}\right)\)",
    img(12, 28, (185, 675, 640, 1015), "circle C1 through the origin O meeting the x-axis again at (4, 0) with centre (2, 0), the line y = 2x through O meeting C1 at A, and the smaller circle C2 drawn with OA as diameter"),
    r"Tangent of \(C_2\) at \(A\left(\frac{4}{5}, \frac{8}{5}\right)\)",
    r"\(x + 2y = 4 \Rightarrow P : (4, 0),\ Q : (0, 2)\)",
    r"\(QA : AP = 1 : 4\)"))

q(13, "Conic Sections",
  p(r"If the length of the latus rectum of a parabola, whose focus is \((a, a)\) and the tangent at its vertex is \(x + y = a\), is 16, then \(|a|\) is equal to :"),
  opts(r"\(2\sqrt{2}\)", r"\(2\sqrt{3}\)", r"\(4\sqrt{2}\)", "4"),
  ["C"],
  p(r"Equation of tangent at vertex : \(L \equiv x + y - a = 0\)",
    r"Focus : \(F \equiv (a, a)\)",
    r"Perpendicular distance of \(L\) from \(F\)",
    r"\(= \left|\frac{a + a - a}{\sqrt{2}}\right| = \left|\frac{a}{\sqrt{2}}\right|\)",
    r"Length of latus rectum \(= 4\left|\frac{a}{\sqrt{2}}\right|\)",
    r"Given \(4 \cdot \left|\frac{a}{\sqrt{2}}\right| = 16\)",
    r"\(\Rightarrow |a| = 4\sqrt{2}\)"))

at(29)

q(14, "Three Dimensional Geometry",
  p(r"If the length of the perpendicular drawn from the point \(P(a, 4, 2)\), \(a \gt 0\) on the line \(\frac{x + 1}{2} = \frac{y - 3}{3} = \frac{z - 1}{-1}\) is \(2\sqrt{6}\) units and \(Q(\alpha_1, \alpha_2, \alpha_3)\) is the image of the point \(P\) in this line, then \(a + \displaystyle\sum_{i=1}^{3} \alpha_i\) equal to :"),
  opts("7", "8", "12", "14"),
  ["B"],
  p(r"\(PR\) is perpendicular to given line, so",
    r"\(R(2\lambda - 1, 3\lambda + 3, -\lambda + 1)\)",
    r"\(2(2\lambda - 1 - a) + 3(3\lambda - 1) - 1(-\lambda - 1) = 0\)",
    r"\(\Rightarrow a = 7\lambda - 2\)",
    r"Now \(\because PR = 2\sqrt{6}\)",
    r"\(\Rightarrow (-5\lambda + 1)^2 + (3\lambda - 1)^2 + (\lambda + 1)^2 = 24\)",
    r"\(\Rightarrow 5\lambda^2 - 2\lambda - 3 = 0 \Rightarrow \lambda = 1\) or \(-\frac{3}{5}\)",
    r"\(\because a \gt 0\) so \(\lambda = 1\) and \(a = 5\)",
    r"Now \(\displaystyle\sum_{i=1}^{3} \alpha_i = 2(\text{Sum of co-ordinate of } R) - (\text{Sum of coordinates of } P)\)",
    r"\(= 2(7) - 11 = 3\)",
    r"\(a + \displaystyle\sum_{i=1}^{3} \alpha_i = 5 + 3 = 8\)"))

q(15, "Three Dimensional Geometry",
  p(r"If the line of intersection of the planes \(ax + by = 3\) and \(ax + by + cz = 0\), \(a \gt 0\) makes an angle \(30^\circ\) with the plane \(y - z + 2 = 0\), then the direction cosines of the line are :"),
  opts(r"\(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, 0\)", r"\(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 0\)", r"\(\frac{1}{\sqrt{5}}, -\frac{2}{\sqrt{5}}, 0\)", r"\(\frac{1}{2}, -\frac{\sqrt{3}}{2}, 0\)"),
  ["B"],
  p(r"\(P_1 : ax + by + 0z = 3\), normal vector : \(\vec{n}_1 = (a, b, 0)\)",
    r"\(P_2 : ax + by + cz = 0\), normal vector : \(\vec{n}_2 = (a, b, c)\)",
    r"Vector parallel to the line of intersection \(= \vec{n}_1 \times \vec{n}_2\)",
    r"\(\vec{n}_1 \times \vec{n}_2 = (bc, -ac, 0)\)",
    r"Vector normal to \(0 \cdot x + y - z + 2 = 0\) is \(\vec{n}_3 = (0, 1, -1)\)",
    "Angle between line and plane is \\(30^\\circ\\)",
    r"\(\Rightarrow \left|\frac{0 - ac + 0}{\sqrt{b^2c^2 + c^2a^2}\sqrt{2}}\right| = \frac{1}{2}\)",
    r"\(\Rightarrow a^2 = b^2\)",
    r"Hence, \(\vec{n}_1 \times \vec{n}_2 = (ac, -ac, 0)\)",
    r"Direction ratios \(= \left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}, 0\right)\)"))

at(30)

q(16, "Probability",
  p(r"Let \(X\) have a binomial distribution \(B(n, p)\) such that the sum and the product of the mean and variance of \(X\) are 24 and 128 respectively. If \(P(X \gt n - 3) = \frac{k}{2^n}\), then \(k\) is equal to"),
  opts("528", "529", "629", "630"),
  ["B"],
  p(r"Mean \(= np = 16\)",
    r"Variance \(= npq = 8\)",
    r"\(\Rightarrow q = p = \frac{1}{2}\) and \(n = 32\)",
    r"\(P(x \gt n - 3) = p(x = n - 2) + p(x = n - 1) + p(x = n)\)",
    r"\(= \left({}^{32}C_2 + {}^{32}C_1 + {}^{32}C_0\right) \cdot \frac{1}{2^n}\)",
    r"\(= \frac{529}{2^n}\)"))

q(17, "Probability",
  p(r"A six faced die is biased such that \(3 \times P\) (a prime number) \(= 6 \times P\) (a composite number) \(= 2 \times P(1)\). Let \(X\) be a random variable that counts the number of times one gets a perfect square on some throws of this die. If the die is thrown twice, then the mean of \(X\) is"),
  opts(r"\(\frac{3}{11}\)", r"\(\frac{5}{11}\)", r"\(\frac{7}{11}\)", r"\(\frac{8}{11}\)"),
  ["D"],
  p(r"Let \(P\)(a prime number) \(= \alpha\)",
    r"\(P\)(a composite number) \(= \beta\) and \(P(1) = \gamma\)",
    r"\(\because 3\alpha = 6\beta = 2\gamma = k\) (say) and \(3\alpha + 2\beta + \gamma = 1\)",
    r"\(\Rightarrow k + \frac{k}{3} + \frac{k}{2} = 1 \Rightarrow k = \frac{6}{11}\)",
    r"Mean \(= np\) where \(n = 2\)",
    "and \\(p\\) = probability of getting perfect square",
    r"\(= P(1) + P(4) = \frac{k}{2} + \frac{k}{6} = \frac{4}{11}\)",
    r"So, mean \(= 2 \cdot \left(\frac{4}{11}\right) = \frac{8}{11}\)"))

at(31)

q(18, "Trigonometric Functions",
  p(r"The angle of elevation of the top \(P\) of a vertical tower \(PQ\) of height 10 from a point \(A\) on the horizontal ground is \(45^\circ\). Let \(R\) be a point on \(AQ\) and from a point \(B\), vertically above \(R\), the angle of elevation of \(P\) is \(60^\circ\). If \(\angle BAQ = 30^\circ\), \(AB = d\) and the area of the trapezium \(PQRB\) is \(\alpha\), then the ordered pair \((d, \alpha)\) is"),
  opts(r"\(\left(10(\sqrt{3} - 1), 25\right)\)", r"\(\left(10(\sqrt{3} - 1), \frac{25}{2}\right)\)", r"\(\left(10(\sqrt{3} + 1), 25\right)\)", r"\(\left(10(\sqrt{3} + 1), \frac{25}{2}\right)\)"),
  ["A"],
  p(r"Let \(BR = x\)",
    img(18, 31, (185, 455, 570, 702), "vertical tower PQ of height 10 with P at the top and Q on the ground; point A on the ground at distance 10 from Q, with the line AP making 45 degrees (the marked 15 degrees and 30 degrees are the angles between AP, AB and the ground); B lies on AB of length d at 30 degrees to the ground, R is the foot of the vertical BR of height x on AQ, and the line from B to P makes 60 degrees with the horizontal"),
    r"\(\frac{x}{d} = \frac{1}{2} \Rightarrow x = \frac{d}{2}\)",
    r"\(\frac{10 - x}{10 - x\sqrt{3}} = \sqrt{3} \Rightarrow 10 - x = 10\sqrt{3} - 3x\)",
    r"\(2x = 10(\sqrt{3} - 1)\)",
    r"\(x = 5(\sqrt{3} - 1)\)",
    r"\(d = 2x = 10(\sqrt{3} - 1)\)",
    r"\(\alpha = \frac{1}{2}(x + 10)(10 - x\sqrt{3}) = \text{Area}(PQRB)\)",
    r"\(= \frac{1}{2}\left(5\sqrt{3} - 5 + 10\right)\left(10 - 5\sqrt{3}(\sqrt{3} - 1)\right)\)",
    r"\(= \frac{1}{2}\left(5\sqrt{3} + 5\right)\left(10 - 15 + 5\sqrt{3}\right) = \frac{1}{2}(75 - 25) = 25\)"))

q(19, "Trigonometric Functions",
  p(r"Let \(S = \left\{\theta \in \left(0, \frac{\pi}{2}\right) : \displaystyle\sum_{m=1}^{9} \sec\left(\theta + (m - 1)\frac{\pi}{6}\right)\sec\left(\theta + \frac{m\pi}{6}\right) = -\frac{8}{\sqrt{3}}\right\}\). Then"),
  opts(r"\(S = \left\{\frac{\pi}{12}\right\}\)", r"\(S = \left\{\frac{2\pi}{3}\right\}\)", r"\(\displaystyle\sum_{\theta \in S} \theta = \frac{\pi}{2}\)", r"\(\displaystyle\sum_{\theta \in S} \theta = \frac{3\pi}{4}\)"),
  ["C"],
  p(r"\(S = \left\{\theta \in \left(0, \frac{\pi}{2}\right) : \displaystyle\sum_{m=1}^{9} \sec\left(\theta + (m - 1)\frac{\pi}{6}\right)\sec\left(\theta + \frac{m\pi}{6}\right) = -\frac{8}{\sqrt{3}}\right\}\)",
    r"\(\displaystyle\sum_{m=1}^{9} \frac{1}{\cos\left(\theta + (m - 1)\frac{\pi}{6}\right)\cos\left(\theta + m\frac{\pi}{6}\right)}\)",
    r"\(\frac{1}{\sin\left(\frac{\pi}{6}\right)}\displaystyle\sum_{m=1}^{9} \frac{\sin\left[\left(\theta + \frac{m\pi}{6}\right) - \left(\theta + (m - 1)\frac{\pi}{6}\right)\right]}{\cos\left(\theta + (m - 1)\frac{\pi}{6}\right)\cos\left(\theta + m\frac{\pi}{6}\right)}\)",
    r"\(= 2\displaystyle\sum_{m=1}^{9} \left[\tan\left(\theta + \frac{m\pi}{6}\right) - \tan\left(\theta + (m - 1)\frac{\pi}{6}\right)\right]\)",
    r"Now, \(m = 1\): \(2\left[\tan\left(\theta + \frac{\pi}{6}\right) - \tan\theta\right]\)",
    r"\(m = 2\): \(2\left[\tan\left(\theta + \frac{2\pi}{6}\right) - \tan\left(\theta + \frac{\pi}{6}\right)\right]\)",
    r"\(\vdots\)",
    r"\(m = 9\): \(2\left[\tan\left(\theta + \frac{9\pi}{6}\right) - \tan\left(\theta + 8\frac{\pi}{6}\right)\right]\)",
    r"\(\therefore\ 2\left[\tan\left(\theta + \frac{3\pi}{2}\right) - \tan\theta\right] = \frac{-8}{\sqrt{3}}\)",
    r"\(= 2[\cot\theta + \tan\theta] = \frac{-8}{\sqrt{3}}\)",
    r"\(= -\frac{2 \times 2}{2\sin\theta\cos\theta} = \frac{-8}{\sqrt{3}}\)",
    r"\(= \frac{1}{\sin 2\theta} = \frac{2}{\sqrt{3}}\)",
    r"\(\Rightarrow \sin 2\theta = \frac{\sqrt{3}}{2}\)",
    r"\(2\theta = \frac{\pi}{3}\) or \(2\theta = \frac{2\pi}{3}\)",
    r"\(\theta = \frac{\pi}{6}\) or \(\theta = \frac{\pi}{3}\)",
    r"\(\displaystyle\sum \theta_1 = \frac{\pi}{6} + \frac{\pi}{3} = \frac{\pi}{2}\)"))

q(20, "Sets",
  p(r"If the truth value of the statement \((P \wedge (\sim R)) \rightarrow ((\sim R) \wedge Q)\) is \(F\), then the truth value of which of the following is \(F\) ?"),
  opts(r"\(P \vee Q \rightarrow \sim R\)", r"\(R \vee Q \rightarrow \sim P\)", r"\(\sim (P \vee Q) \rightarrow \sim R\)", r"\(\sim (R \vee Q) \rightarrow \sim P\)"),
  ["D"],
  p(r"\(P \wedge (\sim R) \rightarrow ((\sim R) \wedge Q) = \) False, where \(X = P \wedge (\sim R)\) and \(Y = (\sim R) \wedge Q\)",
    r"\(X \rightarrow Y = \) False",
    r"Truth table of \(X \rightarrow Y\): (X, Y, X\(\rightarrow\)Y) = (F, F, T), (T, T, T), (F, T, T), (T, F, F)",
    r"\(P \wedge \sim R = T\) and \((\sim R) \wedge Q = F\)",
    r"\(\Rightarrow P = T\)",
    r"\(\sim R = T \Rightarrow R = F\)",
    r"\(\Rightarrow P = T,\ Q = F\) and \(R = F\)",
    r"\(T \wedge Q = F\)",
    r"\(\Rightarrow Q = F\)",
    r"Now \(\sim (R \vee Q) \rightarrow \sim P\)",
    r"\(\sim (F \vee F) \rightarrow F\)",
    r"\(F \rightarrow F = \) False"))

at(33)

q(21, "Matrices",
  p(r"Consider a matrix \(A = \begin{bmatrix} \alpha & \beta & \gamma \\ \alpha^2 & \beta^2 & \gamma^2 \\ \beta + \gamma & \gamma + \alpha & \alpha + \beta \end{bmatrix}\), where \(\alpha, \beta, \gamma\) are three distinct natural numbers. If \(\frac{\det(\text{adj}(\text{adj}(\text{adj}\,A)))}{(\alpha - \beta)^{16}(\beta - \gamma)^{16}(\gamma - \alpha)^{16}} = 2^{32} \times 3^{16}\), then the number of such 3-tuples \((\alpha, \beta, \gamma)\) is ________ ."),
  [],
  {"value": 42, "tolerance": 0},
  p(r"\(\det(A) = \begin{vmatrix} \alpha & \beta & \gamma \\ \alpha^2 & \beta^2 & \gamma^2 \\ \beta + \gamma & \gamma + \alpha & \alpha + \beta \end{vmatrix}\)",
    r"\(R_3 \to R_3 + R_1\)",
    r"\(\Rightarrow (\alpha + \beta + \gamma)\begin{vmatrix} \alpha & \beta & \gamma \\ \alpha^2 & \beta^2 & \gamma^2 \\ 1 & 1 & 1 \end{vmatrix}\)",
    r"\(\therefore \det(A) = (\alpha + \beta + \gamma)(\alpha - \beta)(\beta - \gamma)(\gamma - \alpha)\)",
    r"Also, \(\det(\text{adj}(\text{adj}(\text{adj}(\text{adj}(A))))) = (\det(A))^{16}\)",
    r"\(\therefore \frac{(\alpha + \beta + \gamma)^{16}(\alpha - \beta)^{16}(\beta - \gamma)^{16}(\gamma - \alpha)^{16}}{(\alpha - \beta)^{16}(\beta - \gamma)^{16}(\gamma - \alpha)^{16}} = (4.3)^{16}\)",
    r"\(\Rightarrow \alpha + \beta + \gamma = 12\)",
    r"\(\Rightarrow (\alpha, \beta, \gamma)\) distinct natural triplets",
    r"\(= {}^{11}C_2 - 1 - {}^{3}C_2(4)\)",
    r"\(= 55 - 1 - 12\)",
    r"\(= 42\)"))

at(34)

q(22, "Relations and Functions",
  p(r"The number of functions \(f\), from the set \(A = \{x \in N : x^2 - 10x + 9 \le 0\}\) to the set \(B = \{n^2 : n \in N\}\) such that \(f(x) \le (x - 3)^2 + 1\), for every \(x \in A\), is ________ ."),
  [],
  {"value": 1440, "tolerance": 0},
  p(r"\(A = \{x \in N, x^2 - 10x + 9 \le 0\}\)",
    r"\(= \{1, 2, 3, \ldots, 9\}\)",
    r"\(B = \{1, 4, 9, 16, \ldots\}\)",
    r"\(f(x) \le (x - 3)^2 + 1\)",
    r"\(f(1) \le 5,\ f(2) \le 2, \ldots, f(9) \le 37\)",
    "x = 1 has 2 choices",
    "x = 2 has 1 choices",
    "x = 3 has 1 choice",
    "x = 4 has 1 choice",
    "x = 5 has 2 choices",
    "x = 6 has 3 choices",
    "x = 7 has 4 choices",
    "x = 8 has 5 choices",
    "x = 9 has 6 choices",
    r"\(\therefore\) Total functions \(= 2 \times 1 \times 1 \times 1 \times 2 \times 3 \times 4 \times 5 \times 6 = 1440\)"))

q(23, "Binomial Theorem",
  p(r"Let for the \(9^{\text{th}}\) term in the binomial expansion of \((3 + 6x)^n\), in the increasing powers of \(6x\), to be the greatest for \(x = \frac{3}{2}\), the least value of \(n\) is \(n_0\). If \(k\) is the ratio of the coefficient of \(x^6\) to the coefficient of \(x^3\), then \(k + n_0\) is equal to"),
  [],
  {"value": 24, "tolerance": 0},
  p(r"\((3 + 6x)^n = 3^n(1 + 2x)^n\)",
    r"If \(T_9\) is numerically greatest term",
    r"\(\therefore T_8 \le T_9 \ge T_{10}\)",
    r"\({}^nC_7\,3^{n-7}(6x)^7 \le {}^nC_8\,3^{n-8}(6x)^8 \ge {}^nC_9\,3^{n-9}(6x)^9\)",
    r"\(\Rightarrow \frac{n!}{(n - 7)!\,7!}9 \le \frac{n!}{(n - 8)!\,8!}3 \cdot (6x) \ge \frac{n!}{(n - 9)!\,9!}(6x)^2\)",
    r"\(\Rightarrow \frac{9}{(n - 7)(n - 8)} \le \frac{18\left(\frac{3}{2}\right)}{(n - 8)8} \ge \frac{36}{9 \cdot 8}\cdot\frac{9}{4}\)",
    r"\(72 \le 27(n - 7)\) and \(27 \ge 9(n - 8)\)",
    r"\(\frac{29}{3} \le n\) and \(n \le 11\)",
    r"\(\therefore n_0 = 10\)",
    r"For \((3 + 6x)^{10}\)",
    r"\(T_{r+1} = {}^{10}C_r\,3^{10-r}(6x)^r\)",
    r"For coeff. of \(x^6\)",
    r"\(r = 6 \Rightarrow {}^{10}C_6\,3^4 \cdot 6^6\)",
    r"For coeff. of \(x^3\)",
    r"\(r = 3 \Rightarrow {}^{10}C_3\,3^7 \cdot 6^3\)",
    r"\(\therefore k = \frac{{}^{10}C_6}{{}^{10}C_3} \cdot \frac{3^4 \cdot 6^6}{3^7 \cdot 6^3} = \frac{10!\,7!\,3!}{6!\,4!\,10!} \cdot 8\)",
    r"\(\Rightarrow k = 14\)",
    r"\(\therefore k + n_0 = 24\)"),
  note="The printed working has some garbled fractions in the inequality step; the final values n0 = 10 and k = 14 are consistent with the answer 24.")

at(35)

q(24, "Sequences and Series",
  p(r"\(\frac{2^3 - 1^3}{1 \times 7} + \frac{4^3 - 3^3 + 2^3 - 1^3}{2 \times 11} + \frac{6^3 - 5^3 + 4^3 - 3^3 + 2^3 - 1^3}{3 \times 15} + \ldots + \frac{30^3 - 29^3 + 28^3 - 27^3 + \ldots + 2^3 - 1^3}{15 \times 63}\) is equal to ________ ."),
  [],
  {"value": 120, "tolerance": 0},
  p(r"\(T_n = \frac{\displaystyle\sum_{k=1}^{n}\left[(2k)^3 - (2k - 1)^3\right]}{n(4n + 3)}\)",
    r"\(= \frac{\displaystyle\sum_{k=1}^{n} 4k^2 + (2k - 1)^2 + 2k(2k - 1)}{n(4n + 3)}\)",
    r"\(= \frac{\displaystyle\sum_{k=1}^{n} (12k^2 - 6k + 1)}{n(4n + 3)}\)",
    r"\(= \frac{2n(2n^2 + 3n + 1) - 3n^2 - 3n + n}{n(4n + 3)}\)",
    r"\(= \frac{n^2(4n + 3)}{n(4n + 3)} = n\)",
    r"\(\therefore T_n = n\)",
    r"\(S_n = \displaystyle\sum_{n=1}^{15} T_n = \frac{15 \times 16}{2} = 120\)"))

q(25, "Application of Derivatives",
  p(r"A water tank has the shape of a right circular cone with axis vertical and vertex downwards. Its semi-vertical angle is \(\tan^{-1}\frac{3}{4}\). Water is poured in it at a constant rate of 6 cubic meter per hour. The rate (in square meter per hour), at which the wet curved surface area of the tank is increasing, when the depth of water in the tank is 4 meters, is"),
  [],
  {"value": 5, "tolerance": 0},
  p(img(25, 35, (185, 1085, 550, 1385), "a right circular cone with its vertex downwards and axis vertical, water poured in from the top at 6 cu m per hr; the semi-vertical angle is theta with tan theta = 3/4, the radius of the water surface is r and the depth of water is 4"),
    r"\(v = \frac{1}{3}\pi r^2 h\) \(\ldots\)(i)",
    r"And \(\tan\theta = \frac{3}{4} = \frac{r}{h}\) \(\ldots\)(ii)",
    r"i.e. if \(h = 4,\ r = 3\)",
    r"\(v = \frac{1}{3}\pi r^2\left(\frac{4r}{3}\right)\)",
    r"\(\frac{dv}{dt} = \frac{4\pi}{9}3r^2\frac{dr}{dt} \Rightarrow 6 = \frac{4\pi}{3}(9)\frac{dr}{dt}\)",
    r"\(\Rightarrow \frac{dr}{dt} = \frac{1}{2\pi}\)",
    r"Curved area \(= \pi r\sqrt{r^2 + h^2}\)",
    r"\(= \pi r\sqrt{r^2 + \frac{16r^2}{9}} = \frac{5}{3}\pi r^2\)",
    r"\(\frac{dA}{dt} = \frac{10}{3}\pi r\frac{dr}{dt}\)",
    r"\(= \frac{10}{3}\pi \cdot 3 \cdot \frac{1}{2\pi} = 5\)"))

at(36)

q(26, "Application of Derivatives",
  p(r"For the curve \(C : (x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0\), the value of \(3y' - y^3 y''\), at the point \((\alpha, \alpha)\), \(\alpha \gt 0\), on \(C\) is equal to ________ ."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"\(C : (x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0\) for point \((\alpha, \alpha)\).",
    r"\(\alpha^2 + \alpha^2 - 3 + (\alpha^2 - \alpha^2 - 1)^5 = 0\)",
    r"\(\therefore \alpha = \sqrt{2}\).",
    r"On differentiating \((x^2 + y^2 - 3) + (x^2 - y^2 - 1)^5 = 0\) we get",
    r"\(x + yy' + 5(x^2 - y^2 - 1)^4(x - yy') = 0\) \(\ldots\)(i)",
    r"When \(x = y = \sqrt{2}\) then \(y' = \frac{3}{2}\)",
    "Again on differentiating eq. (i) we get :",
    r"\(1 + (y')^2 + yy'' + 20(x^2 - y^2 - 1)(2x - 2yy')(x - y'y) + 5(x^2 - y^2 - 1)^4(1 - y'^2 - yy'') = 0\)",
    r"For \(x = y = \sqrt{2}\) and \(y' = \frac{3}{2}\) we get \(y'' = -\frac{23}{4\sqrt{2}}\)",
    r"\(\therefore 3y' - y^3 y'' = 3 \cdot \frac{3}{2} - (\sqrt{2})^3 \cdot \left(-\frac{23}{4\sqrt{2}}\right) = 16\)"))

q(27, "Integrals",
  p(r"Let \(f(x) = \min\{[x - 1], [x - 2], \ldots, [x - 10]\}\) where \([t]\) denotes the greatest integer \(\le t\). Then \(\displaystyle\int_0^{10} f(x)\,dx + \int_0^{10} (f(x))^2\,dx + \int_0^{10} |f(x)|\,dx\) is equal to ________ ."),
  [],
  {"value": 385, "tolerance": 0},
  p(r"\(\because f(x) = \min\{[x - 1], [x - 2], \ldots, [x - 10]\} = [x - 10]\)",
    r"Also \(|f(x)| = \begin{cases} -f(x), & \text{if } x \le 10 \\ f(x), & \text{if } x \ge 10 \end{cases}\)",
    r"\(\therefore \displaystyle\int_0^{10} f(x)\,dx + \int_0^{10} (f(x))^2\,dx + \int_0^{10} (-f(x))\,dx\)",
    r"\(= \displaystyle\int_0^{10} (f(x))^2\,dx\)",
    r"\(= 10^2 + 9^2 + 8^2 + \ldots + 1^2\)",
    r"\(= \frac{10 \times 11 \times 21}{6} = 385\)"))

at(37)

q(28, "Differential Equations",
  p(r"Let \(f\) be a differential function satisfying \(f(x) = \frac{2}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} f\left(\frac{\lambda^2 x}{3}\right)d\lambda\), \(x \gt 0\) and \(f(1) = \sqrt{3}\). If \(y = f(x)\) passes through the point \((\alpha, 6)\), then \(\alpha\) is equal to ________ ."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(f(x) = \frac{2}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} f\left(\frac{\lambda^2 x}{3}\right)d\lambda,\ x \gt 0\) \(\ldots\)(i)",
    r"On differentiating both sides w.r.t., \(x\), we get",
    r"\(f'(x) = \frac{2}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} \frac{\lambda^2}{3}f'\left(\frac{\lambda^2 x}{3}\right)d\lambda\)",
    r"\(f'(x) = \frac{1}{\sqrt{3}}\displaystyle\int_0^{\sqrt{3}} \lambda \cdot \frac{2\lambda}{3}f'\left(\frac{\lambda^2 x}{3}\right)d\lambda\)",
    r"\(\therefore \sqrt{3}f'(x) = \left[\frac{\lambda}{x}\cdot f\left(\frac{\lambda^2 x}{3}\right)\right]_0^{\sqrt{3}} - \displaystyle\int_0^{\sqrt{3}} \frac{1}{x}f\left(\frac{\lambda^2 x}{3}\right)dx\)",
    r"\(\sqrt{3}x\,f'(x) = \sqrt{3}f(x) - \frac{\sqrt{3}}{2}f(x)\)",
    r"\(xf'(x) = \frac{f(x)}{2}\)",
    r"On integrating we get : \(\ln y = \frac{1}{2}\ln x + \ln c\)",
    r"\(\because f(1) = \sqrt{3}\) then \(c = \sqrt{3}\)",
    r"\(\therefore (\alpha, 6)\) lies on",
    r"\(\therefore y = \sqrt{3x}\)",
    r"\(\therefore 6 = \sqrt{3\alpha} \Rightarrow \alpha = 12\)."))

q(29, "Conic Sections",
  p(r"A common tangent \(T\) to the curves \(C_1 : \frac{x^2}{4} + \frac{y^2}{9} = 1\) and \(C_2 : \frac{x^2}{42} - \frac{y^2}{143} = 1\) does not pass through the fourth quadrant. If \(T\) touches \(C_1\) at \((x_1, y_1)\) and \(C_2\) at \((x_2, y_2)\), then \(|2x_1 + x_2|\) is equal to ________ ."),
  [],
  {"value": 20, "tolerance": 0},
  p(r"Equation of tangent to ellipse \(\frac{x^2}{4} + \frac{y^2}{9} = 1\) and given slope \(m\) is : \(y = mx + \sqrt{4m^2 + 9}\) \(\ldots\)(i)",
    r"For slope \(m\) equation of tangent to hyperbola is : \(y = mx + \sqrt{42m^2 - 143}\) \(\ldots\)(ii)",
    "Tangents from (i) and (ii) are identical then",
    r"\(4m^2 + 9 = 42m^2 - 143\)",
    r"\(\therefore m = \pm 2\) (+2 is not acceptable)",
    r"\(\therefore m = -2\).",
    r"Hence \(x_1 = \frac{8}{5}\) and \(x_2 = \frac{84}{5}\)",
    r"\(\therefore |2x_1 + x_2| = \left|\frac{16}{5} + \frac{84}{5}\right| = 20\)"))

at(38)

q(30, "Vector Algebra",
  p(r"Let \(\vec{a}, \vec{b}, \vec{c}\) be three non-coplanar vectors such that \(\vec{a} \times \vec{b} = 4\vec{c}\), \(\vec{b} \times \vec{c} = 9\vec{a}\) and \(\vec{c} \times \vec{a} = \alpha\vec{b}\), \(\alpha \gt 0\). If \(|\vec{a}| + |\vec{b}| + |\vec{c}| = \frac{1}{36}\) then \(\alpha\) is equal ________ ."),
  [],
  {"value": 0, "tolerance": 0},
  p(r"Given \(\vec{a} \times \vec{b} = 4 \cdot \vec{c}\) \(\ldots\)(i)",
    r"\(\vec{b} \times \vec{c} = 9 \cdot \vec{a}\) \(\ldots\)(ii)",
    r"\(\vec{c} \times \vec{a} = \alpha \cdot \vec{b}\) \(\ldots\)(iii)",
    r"Taking dot products with \(\vec{c}, \vec{a}, \vec{b}\) we get",
    r"\(\vec{a} \cdot \vec{b} = \vec{b} \cdot \vec{c} = \vec{c} \cdot \vec{a} = 0\)",
    r"Hence (i) \(\Rightarrow |\vec{a}| \cdot |\vec{b}| = 4 \cdot |\vec{c}|\) \(\ldots\)(iv)",
    r"(ii) \(\Rightarrow |\vec{b}| \cdot |\vec{c}| = 9 \cdot |\vec{a}|\) \(\ldots\)(v)",
    r"(iii) \(\Rightarrow |\vec{c}| \cdot |\vec{a}| = \alpha \cdot |\vec{b}|\) \(\ldots\)(vi)",
    r"Multiplying (iv), (v) and (vi)",
    r"\(\Rightarrow |\vec{a}| \cdot |\vec{b}| \cdot |\vec{c}| = 36\alpha\) \(\ldots\)(vii)",
    r"Dividing (vii) by (iv) \(\Rightarrow |\vec{c}|^2 = 9\alpha \Rightarrow |\vec{c}| = 3\sqrt{\alpha}\) \(\ldots\)(viii)",
    r"Dividing (vii) by (v) \(\Rightarrow |\vec{a}|^2 = 4\alpha \Rightarrow |\vec{a}| = 2\sqrt{\alpha}\)",
    r"Dividing (viii) by (vi) \(\Rightarrow |\vec{b}|^2 = 36 \Rightarrow |\vec{b}| = 6\)",
    r"Now, as given, \(3\sqrt{\alpha} + 2\sqrt{\alpha} + 6 = \frac{1}{36} \Rightarrow \sqrt{\alpha} = \frac{-43}{36}\)"),
  status="BONUS",
  key="Bonus on review (printed answer: 00)",
  note="No valid answer: the conditions force a, b, c to be mutually perpendicular with |b| = 6, so |a| + |b| + |c| > 6 can never equal 1/36 (the working gives sqrt(alpha) = -43/36). The printed 0 is kept and every answer is to be accepted.")

paper.save()
