"""JEE Advanced 2009 Paper 1, Maths (Q23 - Q40 as printed), from the official archived paper.

Skipped (matrix-match grid, no options): Q39, Q40.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-p1-mat")
q, img, at = paper.q, paper.img, paper.at

at(7)

q(23, "Integrals",
  p(r"Let \(f\) be a non-negative function defined on the interval \([0, 1]\). If",
    r"\[\int_0^x \sqrt{1-(f'(t))^2}\,dt = \int_0^x f(t)\,dt, \quad 0 \le x \le 1,\]",
    r"and \(f(0) = 0\), then"),
  opts(r"\(f\left(\frac{1}{2}\right) \lt \frac{1}{2}\) and \(f\left(\frac{1}{3}\right) \gt \frac{1}{3}\)",
       r"\(f\left(\frac{1}{2}\right) \gt \frac{1}{2}\) and \(f\left(\frac{1}{3}\right) \gt \frac{1}{3}\)",
       r"\(f\left(\frac{1}{2}\right) \lt \frac{1}{2}\) and \(f\left(\frac{1}{3}\right) \lt \frac{1}{3}\)",
       r"\(f\left(\frac{1}{2}\right) \gt \frac{1}{2}\) and \(f\left(\frac{1}{3}\right) \lt \frac{1}{3}\)"),
  ["C"], None)

q(24, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = x + iy\) be a complex number where \(x\) and \(y\) are integers. Then the area of the rectangle whose vertices are the roots of the equation",
    r"\[z\bar{z}^3 + \bar{z}z^3 = 350\]",
    "is"),
  opts("48", "32", "40", "80"),
  ["A"], None)

q(25, "Conic Sections",
  p(r"The line passing through the extremity \(A\) of the major axis and extremity \(B\) of the minor axis of the ellipse",
    r"\[x^2 + 9y^2 = 9\]",
    r"meets its auxiliary circle at the point \(M\). Then the area of the triangle with vertices at \(A\), \(M\) and the origin \(O\) is"),
  opts(r"\(\frac{31}{10}\)", r"\(\frac{29}{10}\)", r"\(\frac{21}{10}\)", r"\(\frac{27}{10}\)"),
  ["D"], None)

q(26, "Vector Algebra",
  p(r"If \(\vec{a}, \vec{b}, \vec{c}\) and \(\vec{d}\) are unit vectors such that",
    r"\[(\vec{a} \times \vec{b}) \cdot (\vec{c} \times \vec{d}) = 1 \quad \text{and} \quad \vec{a} \cdot \vec{c} = \frac{1}{2},\]",
    "then"),
  opts(r"\(\vec{a}, \vec{b}, \vec{c}\) are non-coplanar",
       r"\(\vec{b}, \vec{c}, \vec{d}\) are non-coplanar",
       r"\(\vec{b}, \vec{d}\) are non-parallel",
       r"\(\vec{a}, \vec{d}\) are parallel and \(\vec{b}, \vec{c}\) are parallel"),
  ["C"], None)

q(27, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z = \cos\theta + i\sin\theta\). Then the value of",
    r"\[\sum_{m=1}^{15} \mathrm{Im}\left(z^{2m-1}\right)\]",
    r"at \(\theta = 2^\circ\) is"),
  opts(r"\(\frac{1}{\sin 2^\circ}\)", r"\(\frac{1}{3\sin 2^\circ}\)", r"\(\frac{1}{2\sin 2^\circ}\)", r"\(\frac{1}{4\sin 2^\circ}\)"),
  ["D"], None)

at(8)

q(28, "Permutations and Combinations",
  p("The number of seven digit integers, with sum of the digits equal to 10 and formed by using the digits 1, 2 and 3 only, is"),
  opts("55", "66", "77", "88"),
  ["C"], None)

q(29, "Application of Integrals",
  p(r"Area of the region bounded by the curve \(y = e^x\) and lines \(x = 0\) and \(y = e\) is"),
  opts(r"\(e - 1\)", r"\(\int_1^e \ln(e + 1 - y)\,dy\)", r"\(e - \int_0^1 e^x\,dx\)", r"\(\int_1^e \ln y\,dy\)"),
  ["B", "C", "D"], None, multi=True)

q(30, "Limits and Derivatives",
  p("Let",
    r"\[L = \lim_{x \to 0} \frac{a - \sqrt{a^2 - x^2} - \frac{x^2}{4}}{x^4}, \quad a \gt 0.\]",
    r"If \(L\) is finite, then"),
  opts(r"\(a = 2\)", r"\(a = 1\)", r"\(L = \frac{1}{64}\)", r"\(L = \frac{1}{32}\)"),
  ["A", "C"], None, multi=True)

q(31, "Trigonometric Functions",
  p(r"In a triangle \(ABC\) with fixed base \(BC\), the vertex \(A\) moves such that",
    r"\[\cos B + \cos C = 4\sin^2\frac{A}{2}.\]",
    r"If \(a, b\) and \(c\) denote the lengths of the sides of the triangle opposite to the angles \(A, B\) and \(C\), respectively, then"),
  opts(r"\(b + c = 4a\)", r"\(b + c = 2a\)", r"locus of point \(A\) is an ellipse", r"locus of point \(A\) is a pair of straight lines"),
  ["B", "C"], None, multi=True)

at(9)

q(32, "Trigonometric Functions",
  p("If",
    r"\[\frac{\sin^4 x}{2} + \frac{\cos^4 x}{3} = \frac{1}{5},\]",
    "then"),
  opts(r"\(\tan^2 x = \frac{2}{3}\)",
       r"\(\frac{\sin^8 x}{8} + \frac{\cos^8 x}{27} = \frac{1}{125}\)",
       r"\(\tan^2 x = \frac{1}{3}\)",
       r"\(\frac{\sin^8 x}{8} + \frac{\cos^8 x}{27} = \frac{2}{125}\)"),
  ["A", "B"], None, multi=True)

_para1 = r"Let \(\mathscr{A}\) be the set of all \(3 \times 3\) symmetric matrices all of whose entries are either 0 or 1. Five of these entries are 1 and four of them are 0."

q(33, "Matrices",
  p(_para1, r"The number of matrices in \(\mathscr{A}\) is"),
  opts("12", "6", "9", "3"),
  ["A"], None)

q(34, "Matrices",
  p(_para1,
    r"The number of matrices \(A\) in \(\mathscr{A}\) for which the system of linear equations",
    r"\[A\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}\]",
    "has a unique solution, is"),
  opts("less than 4", "at least 4 but less than 7", "at least 7 but less than 10", "at least 10"),
  ["B"], None)

q(35, "Matrices",
  p(_para1,
    r"The number of matrices \(A\) in \(\mathscr{A}\) for which the system of linear equations",
    r"\[A\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}\]",
    "is inconsistent, is"),
  opts("0", "more than 2", "2", "1"),
  ["B"], None)

at(10)

_para2 = r"A fair die is tossed repeatedly until a six is obtained. Let \(X\) denote the number of tosses required."

q(36, "Probability",
  p(_para2, r"The probability that \(X = 3\) equals"),
  opts(r"\(\frac{25}{216}\)", r"\(\frac{25}{36}\)", r"\(\frac{5}{36}\)", r"\(\frac{125}{216}\)"),
  ["A"], None)

q(37, "Probability",
  p(_para2, r"The probability that \(X \ge 3\) equals"),
  opts(r"\(\frac{125}{216}\)", r"\(\frac{25}{36}\)", r"\(\frac{5}{36}\)", r"\(\frac{25}{216}\)"),
  ["B"], None)

q(38, "Probability",
  p(_para2, r"The conditional probability that \(X \ge 6\) given \(X \gt 3\) equals"),
  opts(r"\(\frac{125}{216}\)", r"\(\frac{25}{216}\)", r"\(\frac{5}{36}\)", r"\(\frac{25}{36}\)"),
  ["D"], None)

paper.save()
