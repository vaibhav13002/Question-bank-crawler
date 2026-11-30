"""JEE Advanced 2010 Paper 2, Maths (Q20 - Q38 as printed), from the archived official paper with answers.

Skipped (matrix-match grid, no options): Q37, Q38.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2010-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(8)

q(20, "Binomial Theorem",
  p(r"For \(r = 0, 1, \ldots, 10\), let \(A_r\), \(B_r\) and \(C_r\) denote, respectively, the coefficient of \(x^r\) in the expansions of \((1+x)^{10}\), \((1+x)^{20}\) and \((1+x)^{30}\). Then",
    r"\[\sum_{r=1}^{10} A_r\,(B_{10}B_r - C_{10}A_r)\]",
    "is equal to"),
  opts(r"\(B_{10} - C_{10}\)", r"\(A_{10}\left(B_{10}^2 - C_{10}A_{10}\right)\)", "0", r"\(C_{10} - B_{10}\)"),
  ["D"], None)

q(21, "Permutations and Combinations",
  p(r"Let \(S = \{1, 2, 3, 4\}\). The total number of unordered pairs of disjoint subsets of \(S\) is equal to"),
  opts("25", "34", "42", "41"),
  ["D"], None)

at(9)

q(22, "Continuity and Differentiability",
  p(r"Let \(f\) be a real-valued function defined on the interval \((-1, 1)\) such that",
    r"\[e^{-x} f(x) = 2 + \int_0^x \sqrt{t^4 + 1}\,dt,\ \text{for all } x \in (-1, 1),\]",
    r"and let \(f^{-1}\) be the inverse function of \(f\). Then \((f^{-1})'(2)\) is equal to"),
  opts("1", r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{e}\)"),
  ["B"], None)

q(23, "Three Dimensional Geometry",
  p(r"If the distance of the point \(P(1, -2, 1)\) from the plane \(x + 2y - 2z = \alpha\), where \(\alpha > 0\), is 5, then the foot of the perpendicular from \(P\) to the plane is"),
  opts(r"\(\left(\frac{8}{3}, \frac{4}{3}, -\frac{7}{3}\right)\)", r"\(\left(\frac{4}{3}, -\frac{4}{3}, \frac{1}{3}\right)\)",
       r"\(\left(\frac{1}{3}, \frac{2}{3}, \frac{10}{3}\right)\)", r"\(\left(\frac{2}{3}, -\frac{1}{3}, \frac{5}{2}\right)\)"),
  ["A"], None)

q(24, "Vector Algebra",
  p(r"Two adjacent sides of a parallelogram \(ABCD\) are given by",
    r"\[\overrightarrow{AB} = 2\hat{i} + 10\hat{j} + 11\hat{k}\ \text{ and }\ \overrightarrow{AD} = -\hat{i} + 2\hat{j} + 2\hat{k}\]",
    r"The side \(AD\) is rotated by an acute angle \(\alpha\) in the plane of the parallelogram so that \(AD\) becomes \(AD'\). If \(AD'\) makes a right angle with the side \(AB\), then the cosine of the angle \(\alpha\) is given by"),
  opts(r"\(\frac{8}{9}\)", r"\(\frac{\sqrt{17}}{9}\)", r"\(\frac{1}{9}\)", r"\(\frac{4\sqrt{5}}{9}\)"),
  ["B"], None)

q(25, "Probability",
  p(r"A signal which can be green or red with probability \(\frac{4}{5}\) and \(\frac{1}{5}\) respectively, is received by station \(A\) and then transmitted to station \(B\). The probability of each station receiving the signal correctly is \(\frac{3}{4}\). If the signal received at station \(B\) is green, then the probability that the original signal was green is"),
  opts(r"\(\frac{3}{5}\)", r"\(\frac{6}{7}\)", r"\(\frac{20}{23}\)", r"\(\frac{9}{20}\)"),
  ["C"], None)

at(10)

q(26, "Trigonometric Functions",
  p(r"Two parallel chords of a circle of radius 2 are at a distance \(\sqrt{3} + 1\) apart. If the chords subtend, at the center, angles of \(\frac{\pi}{k}\) and \(\frac{2\pi}{k}\), where \(k > 0\), then the value of \([k]\) is",
    r"[Note: \([k]\) denotes the largest integer less than or equal to \(k\)]"),
  [], {"value": 3, "tolerance": 0}, None)

q(27, "Trigonometric Functions",
  p(r"Consider a triangle \(ABC\) and let \(a\), \(b\) and \(c\) denote the lengths of the sides opposite to vertices \(A\), \(B\) and \(C\) respectively. Suppose \(a = 6\), \(b = 10\) and the area of the triangle is \(15\sqrt{3}\). If \(\angle ACB\) is obtuse and if \(r\) denotes the radius of the incircle of the triangle, then \(r^2\) is equal to"),
  [], {"value": 3, "tolerance": 0}, None)

q(28, "Application of Derivatives",
  p(r"Let \(f\) be a function defined on \(\mathbf{R}\) (the set of all real numbers) such that",
    r"\[f'(x) = 2010(x-2009)(x-2010)^2(x-2011)^3(x-2012)^4,\ \text{for all } x \in \mathbf{R}.\]",
    r"If \(g\) is a function defined on \(\mathbf{R}\) with values in the interval \((0, \infty)\) such that",
    r"\[f(x) = \ln\left(g(x)\right),\ \text{for all } x \in \mathbf{R},\]",
    r"then the number of points in \(\mathbf{R}\) at which \(g\) has a local maximum is"),
  [], {"value": 1, "tolerance": 0}, None)

q(29, "Sequences and Series",
  p(r"Let \(a_1, a_2, a_3, \ldots, a_{11}\) be real numbers satisfying",
    r"\[a_1 = 15,\quad 27 - 2a_2 > 0\ \text{ and }\ a_k = 2a_{k-1} - a_{k-2}\ \text{ for } k = 3, 4, \ldots, 11.\]",
    r"If \(\dfrac{a_1^2 + a_2^2 + \cdots + a_{11}^2}{11} = 90\), then the value of \(\dfrac{a_1 + a_2 + \cdots + a_{11}}{11}\) is equal to"),
  [], {"value": 0, "tolerance": 0}, None)

at(11)

q(30, "Determinants",
  p(r"Let \(k\) be a positive real number and let",
    r"\[A = \begin{bmatrix} 2k-1 & 2\sqrt{k} & 2\sqrt{k} \\ 2\sqrt{k} & 1 & -2k \\ -2\sqrt{k} & 2k & -1 \end{bmatrix}\ \text{ and }\ B = \begin{bmatrix} 0 & 2k-1 & \sqrt{k} \\ 1-2k & 0 & 2\sqrt{k} \\ -\sqrt{k} & -2\sqrt{k} & 0 \end{bmatrix}.\]",
    r"If \(\det(\operatorname{adj} A) + \det(\operatorname{adj} B) = 10^6\), then \([k]\) is equal to",
    r"[Note: \(\operatorname{adj} M\) denotes the adjoint of a square matrix \(M\) and \([k]\) denotes the largest integer less than or equal to \(k\).]"),
  [], {"value": 4, "tolerance": 0}, None)

PARA1 = p(r"Consider the polynomial \(f(x) = 1 + 2x + 3x^2 + 4x^3\).",
          r"Let \(s\) be the sum of all distinct real roots of \(f(x)\) and let \(t = |s|\).")

q(31, "Application of Derivatives",
  PARA1 + p(r"The real number \(s\) lies in the interval"),
  opts(r"\(\left(-\frac{1}{4}, 0\right)\)", r"\(\left(-11, -\frac{3}{4}\right)\)", r"\(\left(-\frac{3}{4}, -\frac{1}{2}\right)\)", r"\(\left(0, \frac{1}{4}\right)\)"),
  ["C"], None)

q(32, "Application of Integrals",
  PARA1 + p(r"The area bounded by the curve \(y = f(x)\) and the lines \(x = 0\), \(y = 0\) and \(x = t\), lies in the interval"),
  opts(r"\(\left(\frac{3}{4}, 3\right)\)", r"\(\left(\frac{21}{64}, \frac{11}{16}\right)\)", r"\((9, 10)\)", r"\(\left(0, \frac{21}{64}\right)\)"),
  ["A"], None)

at(12)

q(33, "Application of Derivatives",
  PARA1 + p(r"The function \(f'(x)\) is"),
  opts(r"increasing in \(\left(-t, -\frac{1}{4}\right)\) and decreasing in \(\left(-\frac{1}{4}, t\right)\)",
       r"decreasing in \(\left(-t, -\frac{1}{4}\right)\) and increasing in \(\left(-\frac{1}{4}, t\right)\)",
       r"increasing in \((-t, t)\)", r"decreasing in \((-t, t)\)"),
  ["B"], None)

PARA2 = p(r"Tangents are drawn from the point \(P(3, 4)\) to the ellipse \(\frac{x^2}{9} + \frac{y^2}{4} = 1\) touching the ellipse at points \(A\) and \(B\).")

q(34, "Conic Sections",
  PARA2 + p(r"The coordinates of \(A\) and \(B\) are"),
  opts(r"\((3, 0)\) and \((0, 2)\)",
       r"\(\left(-\frac{8}{5}, \frac{2\sqrt{161}}{15}\right)\) and \(\left(-\frac{9}{5}, \frac{8}{5}\right)\)",
       r"\(\left(-\frac{8}{5}, \frac{2\sqrt{161}}{15}\right)\) and \((0, 2)\)",
       r"\((3, 0)\) and \(\left(-\frac{9}{5}, \frac{8}{5}\right)\)"),
  ["D"], None)

q(35, "Conic Sections",
  PARA2 + p(r"The orthocenter of the triangle \(PAB\) is"),
  opts(r"\(\left(5, \frac{8}{7}\right)\)", r"\(\left(\frac{7}{5}, \frac{25}{8}\right)\)", r"\(\left(\frac{11}{5}, \frac{8}{5}\right)\)", r"\(\left(\frac{8}{25}, \frac{7}{5}\right)\)"),
  ["C"], None)

at(13)

q(36, "Conic Sections",
  PARA2 + p(r"The equation of the locus of the point whose distances from the point \(P\) and the line \(AB\) are equal, is"),
  opts(r"\(9x^2 + y^2 - 6xy - 54x - 62y + 241 = 0\)", r"\(x^2 + 9y^2 + 6xy - 54x + 62y - 241 = 0\)",
       r"\(9x^2 + 9y^2 - 6xy - 54x - 62y - 241 = 0\)", r"\(x^2 + y^2 - 2xy + 27x + 31y - 120 = 0\)"),
  ["A"], None)

paper.save()
