"""JEE Advanced 2007 Paper 1, Maths (Q45 - Q63 as printed), from the official archived paper.

Skipped (matrix-match grid, no options): Q64, Q65, Q66.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-p1-mat")
q, img, at = paper.q, paper.img, paper.at

SR = opts("Statement-1 is True, Statement-2 is True; Statement-2 is a correct explanation for Statement-1",
          "Statement-1 is True, Statement-2 is True; Statement-2 is NOT a correct explanation for Statement-1",
          "Statement-1 is True, Statement-2 is False",
          "Statement-1 is False, Statement-2 is True")

P5860 = (r"Let \(V_r\) denote the sum of the first \(r\) terms of an arithmetic progression (A.P.) whose first term is \(r\) and the common difference is \((2r - 1)\). Let",
         r"\[T_r = V_{r+1} - V_r - 2 \text{ and } Q_r = T_{r+1} - T_r \text{ for } r = 1, 2, \ldots\]")
P6163 = (r"Consider the circle \(x^2 + y^2 = 9\) and the parabola \(y^2 = 8x\). They intersect at \(P\) and \(Q\) in the first and the fourth quadrants, respectively. Tangents to the circle at \(P\) and \(Q\) intersect the \(x\)-axis at \(R\) and tangents to the parabola at \(P\) and \(Q\) intersect the \(x\)-axis at \(S\).",)

at(22)

q(45, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\alpha, \beta\) be the roots of the equation \(x^2 - px + r = 0\) and \(\frac{\alpha}{2}, 2\beta\) be the roots of the equation \(x^2 - qx + r = 0\). Then the value of \(r\) is"),
  opts(r"\(\frac{2}{9}(p - q)(2q - p)\)", r"\(\frac{2}{9}(q - p)(2p - q)\)",
       r"\(\frac{2}{9}(q - 2p)(2q - p)\)", r"\(\frac{2}{9}(2p - q)(2q - p)\)"),
  ["D"], None)

q(46, "Continuity and Differentiability",
  p(r"Let \(f(x)\) be differentiable on the interval \((0, \infty)\) such that \(f(1) = 1\), and",
    r"\[\lim_{t \to x} \frac{t^2 f(x) - x^2 f(t)}{t - x} = 1\]",
    r"for each \(x \gt 0\). Then \(f(x)\) is"),
  opts(r"\(\frac{1}{3x} + \frac{2x^2}{3}\)", r"\(\frac{-1}{3x} + \frac{4x^2}{3}\)",
       r"\(\frac{-1}{x} + \frac{2}{x^2}\)", r"\(\frac{1}{x}\)"),
  ["A"], None)

q(47, "Probability",
  p(r"One Indian and four American men and their wives are to be seated randomly around a circular table. Then the conditional probability that the Indian man is seated adjacent to his wife given that each American man is seated adjacent to his wife is"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{5}\)", r"\(\frac{1}{5}\)"),
  ["C"], None)

q(48, "Application of Derivatives",
  p(r"The tangent to the curve \(y = e^x\) drawn at the point \((c, e^c)\) intersects the line joining the points \((c - 1, e^{c-1})\) and \((c + 1, e^{c+1})\)"),
  opts(r"on the left of \(x = c\)", r"on the right of \(x = c\)", "at no point", "at all points"),
  ["A"], None)

at(23)

q(49, "Limits and Derivatives",
  p(r"\[\lim_{x \to \frac{\pi}{4}} \frac{\displaystyle\int_2^{\sec^2 x} f(t)\,dt}{x^2 - \frac{\pi^2}{16}}\] equals"),
  opts(r"\(\frac{8}{\pi} f(2)\)", r"\(\frac{2}{\pi} f(2)\)", r"\(\frac{2}{\pi} f\left(\frac{1}{2}\right)\)", r"\(4 f(2)\)"),
  ["A"], None)

q(50, "Conic Sections",
  p(r"A hyperbola, having the transverse axis of length \(2\sin\theta\), is confocal with the ellipse \(3x^2 + 4y^2 = 12\). Then its equation is"),
  opts(r"\(x^2 \operatorname{cosec}^2\theta - y^2 \sec^2\theta = 1\)", r"\(x^2 \sec^2\theta - y^2 \operatorname{cosec}^2\theta = 1\)",
       r"\(x^2 \sin^2\theta - y^2 \cos^2\theta = 1\)", r"\(x^2 \cos^2\theta - y^2 \sin^2\theta = 1\)"),
  ["A"], None)

q(51, "Vector Algebra",
  p(r"The number of distinct real values of \(\lambda\), for which the vectors \(-\lambda^2\hat{i} + \hat{j} + \hat{k}\), \(\hat{i} - \lambda^2\hat{j} + \hat{k}\) and \(\hat{i} + \hat{j} - \lambda^2\hat{k}\) are coplanar, is"),
  opts("zero", "one", "two", "three"),
  ["C"], None)

at(24)

q(52, "Complex Numbers and Quadratic Equations",
  p(r"A man walks a distance of 3 units from the origin towards the north-east (\(N\,45^\circ E\)) direction. From there, he walks a distance of 4 units towards the north-west (\(N\,45^\circ W\)) direction to reach a point \(P\). Then the position of \(P\) in the Argand plane is"),
  opts(r"\(3e^{i\pi/4} + 4i\)", r"\((3 - 4i)e^{i\pi/4}\)", r"\((4 + 3i)e^{i\pi/4}\)", r"\((3 + 4i)e^{i\pi/4}\)"),
  ["D"], None)

q(53, "Trigonometric Functions",
  p(r"The number of solutions of the pair of equations",
    r"\[2\sin^2\theta - \cos 2\theta = 0\]",
    r"\[2\cos^2\theta - 3\sin\theta = 0\]",
    r"in the interval \([0, 2\pi]\) is"),
  opts("zero", "one", "two", "four"),
  ["C"], None)

q(54, "Probability",
  p(r"Let \(H_1, H_2, \ldots, H_n\) be mutually exclusive and exhaustive events with \(P(H_i) \gt 0\), \(i = 1, 2, \ldots, n\). Let \(E\) be any other event with \(0 \lt P(E) \lt 1\).",
    r"STATEMENT-1 : \(P(H_i \mid E) \gt P(E \mid H_i) \cdot P(H_i)\) for \(i = 1, 2, \ldots, n\).",
    "because",
    r"STATEMENT-2 : \(\sum_{i=1}^{n} P(H_i) = 1\)."),
  SR, ["D"], None)

at(25)

q(55, "Conic Sections",
  p(r"Tangents are drawn from the point \((17, 7)\) to the circle \(x^2 + y^2 = 169\).",
    "STATEMENT-1 : The tangents are mutually perpendicular.",
    "because",
    r"STATEMENT-2 : The locus of the points from which mutually perpendicular tangents can be drawn to the given circle is \(x^2 + y^2 = 338\)."),
  SR, ["A"], None)

q(56, "Vector Algebra",
  p(r"Let the vectors \(\overrightarrow{PQ}, \overrightarrow{QR}, \overrightarrow{RS}, \overrightarrow{ST}, \overrightarrow{TU}\) and \(\overrightarrow{UP}\) represent the sides of a regular hexagon.",
    r"STATEMENT-1 : \(\overrightarrow{PQ} \times \left(\overrightarrow{RS} + \overrightarrow{ST}\right) \neq \vec{0}\).",
    "because",
    r"STATEMENT-2 : \(\overrightarrow{PQ} \times \overrightarrow{RS} = \vec{0}\) and \(\overrightarrow{PQ} \times \overrightarrow{ST} \neq \vec{0}\)."),
  SR, ["C"], None)

at(26)

q(57, "Integrals",
  p(r"Let \(F(x)\) be an indefinite integral of \(\sin^2 x\).",
    r"STATEMENT-1 : The function \(F(x)\) satisfies \(F(x + \pi) = F(x)\) for all real \(x\).",
    "because",
    r"STATEMENT-2 : \(\sin^2(x + \pi) = \sin^2 x\) for all real \(x\)."),
  SR, ["D"], None)

q(58, "Sequences and Series",
  p(*P5860, r"The sum \(V_1 + V_2 + \ldots + V_n\) is"),
  opts(r"\(\frac{1}{12} n(n + 1)(3n^2 - n + 1)\)", r"\(\frac{1}{12} n(n + 1)(3n^2 + n + 2)\)",
       r"\(\frac{1}{2} n(2n^2 - n + 1)\)", r"\(\frac{1}{3}(2n^3 - 2n + 3)\)"),
  ["B"], None)

at(27)

q(59, "Sequences and Series",
  p(*P5860, r"\(T_r\) is always"),
  opts("an odd number", "an even number", "a prime number", "a composite number"),
  ["D"], None)

q(60, "Sequences and Series",
  p(*P5860, "Which one of the following is a correct statement?"),
  opts(r"\(Q_1, Q_2, Q_3, \ldots\) are in A.P. with common difference 5",
       r"\(Q_1, Q_2, Q_3, \ldots\) are in A.P. with common difference 6",
       r"\(Q_1, Q_2, Q_3, \ldots\) are in A.P. with common difference 11",
       r"\(Q_1 = Q_2 = Q_3 = \ldots\)"),
  ["B"], None)

q(61, "Conic Sections",
  p(*P6163, r"The ratio of the areas of the triangles \(PQS\) and \(PQR\) is"),
  opts(r"\(1 : \sqrt{2}\)", "1 : 2", "1 : 4", "1 : 8"),
  ["C"], None)

q(62, "Conic Sections",
  p(*P6163, r"The radius of the circumcircle of the triangle \(PRS\) is"),
  opts("5", r"\(3\sqrt{3}\)", r"\(3\sqrt{2}\)", r"\(2\sqrt{3}\)"),
  ["B"], None)

at(28)

q(63, "Conic Sections",
  p(*P6163, r"The radius of the incircle of the triangle \(PQR\) is"),
  opts("4", "3", r"\(\frac{8}{3}\)", "2"),
  ["D"], None)

paper.save()
