"""JEE Advanced 2008 Paper 1, Maths (Q1 - Q23 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-p1-mat")
q, img, at = paper.q, paper.img, paper.at

SR = opts("STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
          "STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
          "STATEMENT-1 is True, STATEMENT-2 is False",
          "STATEMENT-1 is False, STATEMENT-2 is True")

at(1)

q(1, "Conic Sections",
  p(r"Consider the two curves",
    r"\[C_1 : y^2 = 4x\]",
    r"\[C_2 : x^2 + y^2 - 6x + 1 = 0\]",
    "Then,"),
  opts(r"\(C_1\) and \(C_2\) touch each other only at one point",
       r"\(C_1\) and \(C_2\) touch each other exactly at two points",
       r"\(C_1\) and \(C_2\) intersect (but do not touch) at exactly two points",
       r"\(C_1\) and \(C_2\) neither intersect nor touch each other"),
  ["B"], None)

q(2, "Inverse Trigonometric Functions",
  p(r"If \(0 \lt x \lt 1\), then",
    r"\[\sqrt{1+x^2}\,\left[\{x\cos(\cot^{-1}x) + \sin(\cot^{-1}x)\}^2 - 1\right]^{1/2} =\]"),
  opts(r"\(\frac{x}{\sqrt{1+x^2}}\)", r"\(x\)", r"\(x\sqrt{1+x^2}\)", r"\(\sqrt{1+x^2}\)"),
  ["C"], None)

q(3, "Vector Algebra",
  p(r"The edges of a parallelopiped are of unit length and are parallel to non-coplanar unit vectors \(\hat{a}, \hat{b}, \hat{c}\) such that",
    r"\[\hat{a}\cdot\hat{b} = \hat{b}\cdot\hat{c} = \hat{c}\cdot\hat{a} = \frac{1}{2}.\]",
    "Then, the volume of the parallelopiped is"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{2\sqrt{2}}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{\sqrt{3}}\)"),
  ["A"], None)

q(4, "Conic Sections",
  p(r"Let \(a\) and \(b\) be non-zero real numbers. Then, the equation",
    r"\[(ax^2 + by^2 + c)(x^2 - 5xy + 6y^2) = 0\]",
    "represents"),
  opts(r"four straight lines, when \(c = 0\) and \(a, b\) are of the same sign",
       r"two straight lines and a circle, when \(a = b\), and \(c\) is of sign opposite to that of \(a\)",
       r"two straight lines and a hyperbola, when \(a\) and \(b\) are of the same sign and \(c\) is of sign opposite to that of \(a\)",
       r"a circle and an ellipse, when \(a\) and \(b\) are of the same sign and \(c\) is of sign opposite to that of \(a\)"),
  ["B"], None)

at(2)

q(5, "Limits and Derivatives",
  p(r"Let",
    r"\[g(x) = \frac{(x-1)^n}{\log \cos^m (x-1)}; \quad 0 \lt x \lt 2,\ m \text{ and } n \text{ are integers},\ m \neq 0,\ n \gt 0,\]",
    r"and let \(p\) be the left hand derivative of \(|x-1|\) at \(x = 1\).",
    r"If \(\displaystyle\lim_{x \to 1^+} g(x) = p\), then"),
  opts(r"\(n = 1,\ m = 1\)", r"\(n = 1,\ m = -1\)", r"\(n = 2,\ m = 2\)", r"\(n \gt 2,\ m = n\)"),
  ["C"], None)

q(6, "Application of Derivatives",
  p(r"The total number of local maxima and local minima of the function",
    r"\[f(x) = \begin{cases} (2+x)^3, & -3 \lt x \le -1 \\ x^{2/3}, & -1 \lt x \lt 2 \end{cases}\]",
    "is"),
  opts("0", "1", "2", "3"),
  ["C"], None)

q(7, "Straight Lines",
  p(r"A straight line through the vertex \(P\) of a triangle \(PQR\) intersects the side \(QR\) at the point \(S\) and the circumcircle of the triangle \(PQR\) at the point \(T\). If \(S\) is not the centre of the circumcircle, then"),
  opts(r"\(\frac{1}{PS} + \frac{1}{ST} \lt \frac{2}{\sqrt{QS \times SR}}\)",
       r"\(\frac{1}{PS} + \frac{1}{ST} \gt \frac{2}{\sqrt{QS \times SR}}\)",
       r"\(\frac{1}{PS} + \frac{1}{ST} \lt \frac{4}{QR}\)",
       r"\(\frac{1}{PS} + \frac{1}{ST} \gt \frac{4}{QR}\)"),
  ["B", "D"], None, multi=True)

at(3)

q(8, "Conic Sections",
  p(r"Let \(P(x_1, y_1)\) and \(Q(x_2, y_2)\), \(y_1 \lt 0\), \(y_2 \lt 0\), be the end points of the latus rectum of the ellipse \(x^2 + 4y^2 = 4\). The equations of parabolas with latus rectum \(PQ\) are"),
  opts(r"\(x^2 + 2\sqrt{3}\,y = 3 + \sqrt{3}\)",
       r"\(x^2 - 2\sqrt{3}\,y = 3 + \sqrt{3}\)",
       r"\(x^2 + 2\sqrt{3}\,y = 3 - \sqrt{3}\)",
       r"\(x^2 - 2\sqrt{3}\,y = 3 - \sqrt{3}\)"),
  ["B", "C"], None, multi=True)

q(9, "Integrals",
  p(r"Let",
    r"\[S_n = \sum_{k=1}^{n} \frac{n}{n^2 + kn + k^2} \quad \text{and} \quad T_n = \sum_{k=0}^{n-1} \frac{n}{n^2 + kn + k^2},\]",
    r"for \(n = 1, 2, 3, \dots\). Then,"),
  opts(r"\(S_n \lt \frac{\pi}{3\sqrt{3}}\)", r"\(S_n \gt \frac{\pi}{3\sqrt{3}}\)",
       r"\(T_n \lt \frac{\pi}{3\sqrt{3}}\)", r"\(T_n \gt \frac{\pi}{3\sqrt{3}}\)"),
  ["A", "D"], None, multi=True)

q(10, "Application of Derivatives",
  p(r"Let \(f(x)\) be a non-constant twice differentiable function defined on \((-\infty, \infty)\) such that \(f(x) = f(1-x)\) and \(f'\left(\frac{1}{4}\right) = 0\). Then,"),
  opts(r"\(f''(x)\) vanishes at least twice on \([0, 1]\)",
       r"\(f'\left(\frac{1}{2}\right) = 0\)",
       r"\(\displaystyle\int_{-1/2}^{1/2} f\left(x + \frac{1}{2}\right)\sin x\,dx = 0\)",
       r"\(\displaystyle\int_0^{1/2} f(t)\,e^{\sin \pi t}\,dt = \int_{1/2}^{1} f(1-t)\,e^{\sin \pi t}\,dt\)"),
  ["A", "B", "C", "D"], None, multi=True)

at(4)

q(11, "Limits and Derivatives",
  p(r"Let \(f\) and \(g\) be real valued functions defined on interval \((-1, 1)\) such that \(g''(x)\) is continuous, \(g(0) \neq 0\), \(g'(0) = 0\), \(g''(0) \neq 0\), and \(f(x) = g(x)\sin x\).",
    r"STATEMENT-1 : \(\displaystyle\lim_{x \to 0}\left[g(x)\cot x - g(0)\operatorname{cosec} x\right] = f''(0)\).",
    "and",
    r"STATEMENT-2 : \(f'(0) = g(0)\)."),
  SR, ["A"], None)

q(12, "Three Dimensional Geometry",
  p(r"Consider three planes",
    r"\(P_1 : x - y + z = 1\)",
    r"\(P_2 : x + y - z = -1\)",
    r"\(P_3 : x - 3y + 3z = 2\).",
    r"Let \(L_1, L_2, L_3\) be the lines of intersection of the planes \(P_2\) and \(P_3\), \(P_3\) and \(P_1\), and \(P_1\) and \(P_2\), respectively.",
    r"STATEMENT-1 : At least two of the lines \(L_1, L_2\) and \(L_3\) are non-parallel.",
    "and",
    r"STATEMENT-2 : The three planes do not have a common point."),
  SR, ["D"], None)

at(5)

q(13, "Determinants",
  p(r"Consider the system of equations",
    r"\(x - 2y + 3z = -1\)",
    r"\(-x + y - 2z = k\)",
    r"\(x - 3y + 4z = 1\).",
    r"STATEMENT-1 : The system of equations has no solution for \(k \neq 3\).",
    "and",
    r"STATEMENT-2 : The determinant \(\begin{vmatrix} 1 & 3 & -1 \\ -1 & -2 & k \\ 1 & 4 & 1 \end{vmatrix} \neq 0\), for \(k \neq 3\)."),
  SR, ["A"], None)

q(14, "Probability",
  p(r"Consider the system of equations \(ax + by = 0\), \(cx + dy = 0\), where \(a, b, c, d \in \{0, 1\}\).",
    r"STATEMENT-1 : The probability that the system of equations has a unique solution is \(\frac{3}{8}\).",
    "and",
    r"STATEMENT-2 : The probability that the system of equations has a solution is 1."),
  SR, ["B"], None)

at(6)

PARA1 = r"A circle \(C\) of radius 1 is inscribed in an equilateral triangle \(PQR\). The points of contact of \(C\) with the sides \(PQ, QR, RP\) are \(D, E, F\), respectively. The line \(PQ\) is given by the equation \(\sqrt{3}x + y - 6 = 0\) and the point \(D\) is \(\left(\frac{3\sqrt{3}}{2}, \frac{3}{2}\right)\). Further, it is given that the origin and the centre of \(C\) are on the same side of the line \(PQ\)."

q(15, "Conic Sections",
  p(PARA1, r"The equation of circle \(C\) is"),
  opts(r"\((x - 2\sqrt{3})^2 + (y - 1)^2 = 1\)",
       r"\((x - 2\sqrt{3})^2 + \left(y + \frac{1}{2}\right)^2 = 1\)",
       r"\((x - \sqrt{3})^2 + (y + 1)^2 = 1\)",
       r"\((x - \sqrt{3})^2 + (y - 1)^2 = 1\)"),
  ["D"], None)

q(16, "Conic Sections",
  p(PARA1, r"Points \(E\) and \(F\) are given by"),
  opts(r"\(\left(\frac{\sqrt{3}}{2}, \frac{3}{2}\right),\ (\sqrt{3}, 0)\)",
       r"\(\left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right),\ (\sqrt{3}, 0)\)",
       r"\(\left(\frac{\sqrt{3}}{2}, \frac{3}{2}\right),\ \left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)\)",
       r"\(\left(\frac{3}{2}, \frac{\sqrt{3}}{2}\right),\ \left(\frac{\sqrt{3}}{2}, \frac{1}{2}\right)\)"),
  ["A"], None)

q(17, "Straight Lines",
  p(PARA1, r"Equations of the sides \(QR, RP\) are"),
  opts(r"\(y = \frac{2}{\sqrt{3}}x + 1,\ y = -\frac{2}{\sqrt{3}}x - 1\)",
       r"\(y = \frac{1}{\sqrt{3}}x,\ y = 0\)",
       r"\(y = \frac{\sqrt{3}}{2}x + 1,\ y = -\frac{\sqrt{3}}{2}x - 1\)",
       r"\(y = \sqrt{3}\,x,\ y = 0\)"),
  ["D"], None)

PARA2 = r"Consider the functions defined implicitly by the equation \(y^3 - 3y + x = 0\) on various intervals in the real line. If \(x \in (-\infty, -2) \cup (2, \infty)\), the equation implicitly defines a unique real valued differentiable function \(y = f(x)\). If \(x \in (-2, 2)\), the equation implicitly defines a unique real valued differentiable function \(y = g(x)\) satisfying \(g(0) = 0\)."

q(18, "Application of Derivatives",
  p(PARA2, r"If \(f(-10\sqrt{2}) = 2\sqrt{2}\), then \(f''(-10\sqrt{2}) =\)"),
  opts(r"\(\frac{4\sqrt{2}}{7^3 3^2}\)", r"\(-\frac{4\sqrt{2}}{7^3 3^2}\)", r"\(\frac{4\sqrt{2}}{7^3 3}\)", r"\(-\frac{4\sqrt{2}}{7^3 3}\)"),
  ["B"], None)

at(7)

q(19, "Application of Integrals",
  p(PARA2, r"The area of the region bounded by the curve \(y = f(x)\), the \(x\)-axis, and the lines \(x = a\) and \(x = b\), where \(-\infty \lt a \lt b \lt -2\), is"),
  opts(r"\(\displaystyle\int_a^b \frac{x}{3\left((f(x))^2 - 1\right)}\,dx + bf(b) - af(a)\)",
       r"\(\displaystyle-\int_a^b \frac{x}{3\left((f(x))^2 - 1\right)}\,dx + bf(b) - af(a)\)",
       r"\(\displaystyle\int_a^b \frac{x}{3\left((f(x))^2 - 1\right)}\,dx - bf(b) + af(a)\)",
       r"\(\displaystyle-\int_a^b \frac{x}{3\left((f(x))^2 - 1\right)}\,dx - bf(b) + af(a)\)"),
  ["A"], None)

q(20, "Integrals",
  p(PARA2, r"\(\displaystyle\int_{-1}^{1} g'(x)\,dx =\)"),
  opts(r"\(2g(-1)\)", "0", r"\(-2g(1)\)", r"\(2g(1)\)"),
  ["D"], None)

PARA3 = [r"Let \(A, B, C\) be three sets of complex numbers as defined below",
         r"\[A = \{z : \operatorname{Im} z \ge 1\}\]",
         r"\[B = \{z : |z - 2 - i| = 3\}\]",
         r"\[C = \{z : \operatorname{Re}((1-i)z) = \sqrt{2}\}.\]"]

q(21, "Complex Numbers and Quadratic Equations",
  p(*PARA3, r"The number of elements in the set \(A \cap B \cap C\) is"),
  opts("0", "1", "2", r"\(\infty\)"),
  ["B"], None)

q(22, "Complex Numbers and Quadratic Equations",
  p(*PARA3, r"Let \(z\) be any point in \(A \cap B \cap C\). Then, \(|z + 1 - i|^2 + |z - 5 - i|^2\) lies between"),
  opts("25 and 29", "30 and 34", "35 and 39", "40 and 44"),
  ["C"], None)

at(8)

q(23, "Complex Numbers and Quadratic Equations",
  p(*PARA3, r"Let \(z\) be any point in \(A \cap B \cap C\) and let \(w\) be any point satisfying \(|w - 2 - i| \lt 3\). Then, \(|z| - |w| + 3\) lies between"),
  opts(r"\(-6\) and 3", r"\(-3\) and 6", r"\(-6\) and 6", r"\(-3\) and 9"),
  ["B", "C", "D"], None,
  note="The official paper prints three alternative answers: (B), or (C), or (D). All three are kept as accepted.")

paper.save()
