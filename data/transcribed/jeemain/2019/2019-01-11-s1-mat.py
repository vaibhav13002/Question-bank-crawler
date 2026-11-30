"""11 Jan 2019 Shift 1, Maths (Q1-Q30), from Career Point's whole-paper questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-11-s1-mat")
q, img, at = paper.q, paper.img, paper.at

at(26)

q(1, "Integrals",
  p(r"The value of the integral \(\displaystyle\int_{-2}^{2} \frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}}\,dx\) (where \([x]\) denotes the greatest integer less than or equal to \(x\)) is"),
  opts(r"0", r"4", r"\(4 - \sin 4\)", r"\(\sin 4\)"),
  ["A"],
  p(r"\(I = \displaystyle\int_{-2}^{2} \frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}}\,dx\)",
    r"\(I = \displaystyle\int_0^2 \left(\frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}} + \frac{\sin^2(-x)}{\left[-\frac{x}{\pi}\right] + \frac{1}{2}}\right)dx\)",
    r"\(\left[\frac{x}{\pi}\right] + \left[\frac{-x}{\pi}\right] = -1\) as \(x \ne n\pi\)",
    r"\(I = \displaystyle\int_0^2 \left(\frac{\sin^2 x}{\left[\frac{x}{\pi}\right] + \frac{1}{2}} + \frac{\sin^2 x}{-1 - \left[\frac{x}{\pi}\right] + \frac{1}{2}}\right)dx = 0\)"))

q(2, "Trigonometric Functions",
  p(r"In a triangle, the sum of lengths of two sides is \(x\) and the product of the lengths of the same two sides is \(y\). If \(x^2 - c^2 = y\), where \(c\) is the length of the third side of the triangle, then the circumradius of the triangle is :"),
  opts(r"\(\frac{y}{\sqrt{3}}\)", r"\(\frac{c}{3}\)", r"\(\frac{c}{\sqrt{3}}\)", r"\(\frac{3}{2}y\)"),
  ["C"],
  p(r"\(a + b = x\) and \(ab = y\)",
    r"\(x^2 - c^2 = y \Rightarrow (a + b)^2 - c^2 = ab\)",
    r"\(\Rightarrow a^2 + b^2 - c^2 = -ab\)",
    r"\(\Rightarrow \frac{a^2 + b^2 - c^2}{2ab} = -\frac{1}{2}\)",
    r"\(\cos C = -\frac{1}{2}\)",
    r"\(\angle C = \frac{2\pi}{3}\)",
    r"\(R = \frac{c}{2\sin C} = \frac{c}{\sqrt{3}}\)"))

at(27)

q(3, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} -1, & -2 \le x \lt 0 \\ x^2 - 1, & 0 \le x \le 2 \end{cases}\) and \(g(x) = |f(x)| + f(|x|)\). Then, in the interval \((-2, 2)\), \(g\) is :"),
  opts(r"non continuous", r"differentiable at all points", r"not differentiable at two points", r"not differentiable at one point"),
  ["D"],
  p(r"\(|f(x)| = \begin{cases} 1 & -2 \le x \lt 0 \\ 1 - x^2 & 0 \le x \lt 1 \\ x^2 - 1 & 1 \le x \le 2 \end{cases}\)",
    r"\(f(|x|) = x^2 - 1, \quad x \in [-2, 2]\)",
    r"\(g(x) = \begin{cases} x^2 & x \in [-2, 0) \\ 0 & x \in [0, 1) \\ 2(x^2 - 1) & x \in [1, 2] \end{cases}\)",
    r"not differentiable at \(x = 1\)"))

q(4, "Sequences and Series",
  p(r"The sum of an infinite geometric series with positive terms is 3 and the sum of the cubes of its terms is \(\frac{27}{19}\). Then the common ratio of this series is :"),
  opts(r"\(\frac{4}{9}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)", r"\(\frac{2}{9}\)"),
  ["C"],
  p(r"\(\frac{a}{1 - r} = 3\)",
    r"\(\frac{a^3}{1 - r^3} = \frac{27}{19}\)",
    r"\(\frac{27(1 - r)^3}{1 - r^3} = \frac{27}{19}\)",
    r"\(6r^2 - 13r + 6 = 0\)",
    r"\(r = 2/3\) as \(|r| \lt 1\)"))

q(5, "Binomial Theorem",
  p(r"The value of \(r\) for which \({}^{20}C_r\,{}^{20}C_0 + {}^{20}C_{r-1}\,{}^{20}C_1 + {}^{20}C_{r-2}\,{}^{20}C_2 + \ldots + {}^{20}C_0\,{}^{20}C_r\) is maximum, is"),
  opts(r"20", r"15", r"10", r"11"),
  ["A"],
  p(r"Given : sum = coefficient of \(x^r\) in the expansion of \((1 + x)^{20}(1 + x)^{20}\) which is equal to \({}^{40}C_r\). It is maximum when",
    r"\(r = 20\)"))

at(28)

q(6, "Conic Sections",
  p(r"Equation of a common tangent to the parabola \(y^2 = 4x\) and the hyperbola \(xy = 2\) is"),
  opts(r"\(x + y + 1 = 0\)", r"\(4x + 2y + 1 = 0\)", r"\(x - 2y + 4 = 0\)", r"\(x + 2y + 4 = 0\)"),
  ["D"],
  p(r"Equation of tangent to the parabola \(y^2 = 4x\) is \(y = mx + \frac{1}{m}\). Also tangent to the hyperbola \(xy = 2\) is",
    r"\(x\left(mx + \frac{1}{m}\right) = 2\)",
    r"\(x^2 m + \frac{x}{m} - 2 = 0\)",
    r"\(D = 0\) ; \(m = \frac{1}{2}\)",
    r"equation of tangent is \(2y + x + 4 = 0\)"))

q(7, "Determinants",
  p(r"If the system of linear equations",
    r"\(2x + 2y + 3z = a\)",
    r"\(3x - y + 5z = b\)",
    r"\(x - 3y + 2z = c\)",
    r"where \(a, b, c\) are non zero real numbers, has more than one solution, then :"),
  opts(r"\(b - c - a = 0\)", r"\(a + b + c = 0\)", r"\(b - c + a = 0\)", r"\(b + c - a = 0\)"),
  ["A"],
  p(r"\(p_1 : 2x + 2y + 3z = a\)",
    r"\(p_2 : 3x - y + 5z = b\)",
    r"\(p_3 : x - 3y + 2z = c\)",
    r"we find \(p_1 + p_3 = p_2\)",
    r"\(a + c = b\)"))

q(8, "Integrals",
  p(r"If \(\displaystyle\int \frac{\sqrt{1 - x^2}}{x^4}\,dx = A(x)\left(\sqrt{1 - x^2}\right)^m + c\), for a suitable chosen integer \(m\) and a function \(A(x)\), where \(C\) is a constant of integration, then \((A(x))^m\) equals :"),
  opts(r"\(\frac{1}{27x^6}\)", r"\(\frac{-1}{27x^9}\)", r"\(\frac{1}{9x^4}\)", r"\(\frac{1}{3x^3}\)"),
  ["B"],
  p(r"\(\displaystyle\int \frac{\sqrt{1 - x^2}}{x^4}\,dx\)",
    r"\(\displaystyle\int \frac{x\sqrt{\frac{1}{x^2} - 1}}{x^4}\,dx\)",
    r"\(\frac{1}{x^2} - 1 = t\)",
    r"\(\left(\frac{-2}{x^3}\right)dx = dt\)",
    r"\(\displaystyle\int \sqrt{t}\left(-\frac{1}{2}\right)dt\)",
    r"\(= -\frac{2}{2}\frac{(t)^{3/2}}{3} + c\)",
    r"\(= -\frac{1}{3}\left(\frac{1}{x^2} - 1\right)^{3/2} + c\)",
    r"\(= -\frac{1}{3}\left(\frac{1 - x^2}{x^2}\right)^{3/2} + c\)",
    r"\(= -\frac{1}{3x^3}\sqrt{1 - x^2}\,(1 - x^2) + c\)",
    r"\(= -\frac{1}{3x^3}\left(\sqrt{1 - x^2}\right)^3 + c\)",
    r"\(A(x) = \frac{-1}{3x^3}, \quad m = 3\)",
    r"\((A(x))^m = \left(\frac{-1}{3x^3}\right)^3 = \frac{-1}{27x^9}\)"))

at(29)

q(9, "Binomial Theorem",
  p(r"The sum of the real values of \(x\) for which the middle term in the binomial expansion of \(\left(\frac{x^3}{3} + \frac{3}{x}\right)^8\) equals 5670 is :"),
  opts(r"0", r"8", r"6", r"4"),
  ["A"],
  p(r"\(n = 8\)",
    r"\(T_{\text{middle term}} = \left(\frac{n}{2} + 1\right)^{\text{th}} = (5^{\text{th}})\)",
    r"\({}^8C_4\left(\frac{x^3}{3}\right)^4\left(\frac{3}{x}\right)^4 = 5670\)",
    r"\({}^8C_4 \times \frac{x^{12}}{3^4} \times \frac{3^4}{x^4} = 5670\)",
    r"\(x = \pm\sqrt{3}\)",
    r"sum \(= 0\)"))

q(10, "Vector Algebra",
  p(r"Let \(\vec{a} = \hat{i} + 2\hat{j} + 4\hat{k}\), \(\vec{b} = \hat{i} + \lambda\hat{j} + 4\hat{k}\) and \(\vec{c} = 2\hat{i} + 4\hat{j} + (\lambda^2 - 1)\hat{k}\) be coplanar vectors. Then the non-zero vector \(\vec{a} \times \vec{c}\) is :"),
  opts(r"\(-10\hat{i} - 5\hat{j}\)", r"\(-10\hat{i} + 5\hat{j}\)", r"\(-14\hat{i} + 5\hat{j}\)", r"\(-14\hat{i} - 5\hat{j}\)"),
  ["B"],
  p(r"\(\begin{vmatrix} 1 & 2 & 4 \\ 1 & \lambda & 4 \\ 2 & 4 & \lambda^2 - 1 \end{vmatrix} = 0\)",
    r"\([(\lambda^3 - \lambda) - 16] - 2(\lambda^2 - 1 - 8) + 4(4 - 2\lambda) = 0\)",
    r"\((\lambda^3 - \lambda - 16) - 2\lambda^2 + 18 + 16 - 8\lambda = 0\)",
    r"\(\lambda^3 - 2\lambda^2 - 9\lambda + 18 = 0\)",
    r"\(\lambda = 2, 3, -3\)",
    r"\(\lambda = 2\) is only option (4) \(\lambda = \pm 3\)",
    r"\(\vec{a}\) is \(\parallel \vec{c}\)",
    r"\(\vec{a} \times \vec{c} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 2 & 4 \\ 2 & 4 & 3 \end{vmatrix} = -10\hat{i} + 5\hat{j}\)"))

at(30)

q(11, "Three Dimensional Geometry",
  p(r"The plane containing the line \(\frac{x - 3}{2} = \frac{y + 2}{-1} = \frac{z - 1}{3}\) and also containing its projection on the plane \(2x + 3y - z = 5\), contains which one of the following points ?"),
  opts(r"\((-2, 2, 2)\)", r"\((2, 2, 0)\)", r"\((2, 0, -2)\)", r"\((0, -2, 2)\)"),
  ["C"],
  p(r"normal of required plane \((2\hat{i} - \hat{j} + 3\hat{k}) \times (2\hat{i} + 3\hat{j} - \hat{k}) = -8\hat{i} + 8\hat{j} + 8\hat{k}\)",
    r"required plane whose d.r. of normal is \((-1, 1, 1)\) is",
    r"\(-(x - 3) + (y + 2) + (z - 1) = 0\)",
    r"\(-x + y + z + 4 = 0\)",
    r"satisfied by \((2, 0, -2)\)"))

q(12, "Application of Derivatives",
  p(r"The maximum value of the function \(f(x) = 3x^3 - 18x^2 + 27x - 40\) on the set \(S = \{x \in R : x^2 + 30 \le 11x\}\) is :"),
  opts(r"\(-222\)", r"\(-122\)", r"122", r"222"),
  ["C"],
  p(r"\(S : x^2 - 11x + 30 \le 0\)",
    r"\((x - 6)(x - 5) \le 0\)",
    r"\(5 \le x \le 6\)",
    r"\(f'(x) = 3 \cdot 3x^2 - 18 \cdot 2x + 27\)",
    r"\(= 9x^2 - 36x + 27\)",
    r"\(= 9(x^2 - 4x + 3)\)",
    r"for maximum and minimum \(f'(x) = 0\) at \(x = 1, x = 3\)",
    r"But in \([5, 6]\) \(f'(x) \gt 0\)",
    r"So \(f(x)\) is an increasing function",
    r"maximum at \(x = 6\)",
    r"\(3(6)^3 - 18(6)^2 + 27(6) - 40 = 122\)"))

q(13, "Sets",
  p(r"If \(q\) is false and \(p \wedge q \leftrightarrow r\) is true, then which one of the following statements is a tautology ?"),
  opts(r"\(p \wedge r\)", r"\((p \vee r) \rightarrow (p \wedge r)\)", r"\(p \vee r\)", r"\((p \wedge r) \rightarrow (p \vee r)\)"),
  ["D"],
  p(r"If \(q\) is false, \(p \wedge q \leftrightarrow r\) is true",
    r"Truth table of \(p, q, r, p \wedge q, p \wedge q \leftrightarrow r\), with \(q\) false :",
    r"T, F, T, F, F",
    r"T, F, F, F, T",
    r"F, F, T, F, F",
    r"F, F, F, F, T",
    r"check option \((p \wedge r) \rightarrow (p \vee r)\)",
    r"If \(p \wedge q \leftrightarrow r\) is true then (columns \(p, q, r, p \wedge r, p \vee r, (p \wedge r) \rightarrow (p \vee r)\)) :",
    r"T, F, F, F, T, T",
    r"F, F, F, F, F, T"))

at(31)

q(14, "Statistics",
  p(r"The outcome of each of 30 items was observed; 10 items gave an outcome \(\frac{1}{2} - d\) each, 10 items gave outcome \(\frac{1}{2}\) each and the remaining 10 items gave outcome \(\frac{1}{2} + d\) each. If the variance of this outcome data is \(\frac{4}{3}\) then \(|d|\) equals :"),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{\sqrt{5}}{2}\)", r"\(\sqrt{2}\)", r"2"),
  ["C"],
  p(r"Variance is independent of origin, we shift data by \(\frac{1}{2}\)",
    r"\(\frac{10d^2 + 10 \times (0)^2 + 10(d)^2}{30} - (0)^2 = \frac{4}{3}\)",
    r"\(\Rightarrow d^2 = 2 \Rightarrow |d| = \sqrt{2}\)"))

q(15, "Conic Sections",
  p(r"The straight line \(x + 2y = 1\) meets the coordinate axes at A and B. A circle is drawn through A, B and the origin. Then the sum of perpendicular distances from A and B on the tangent to the circle at the origin is"),
  opts(r"\(4\sqrt{5}\)", r"\(\frac{\sqrt{5}}{2}\)", r"\(2\sqrt{5}\)", r"\(\frac{\sqrt{5}}{4}\)"),
  ["B"],
  p(img(15, 32, (185, 130, 500, 405), "the line x + 2y = 1 meeting the y-axis at B(0, 1/2) and the x-axis at A(1, 0), with the circle through A, B and the origin (0, 0)"),
    r"equation of circle",
    r"\((x - 1)(x) + (y - 0)\left(y - \frac{1}{2}\right) = 0\)",
    r"\(x^2 - x + y^2 - \frac{y}{2} = 0\)",
    r"equation of tangent at \((0, 0)\)",
    r"\(x(0) - \frac{1}{2}(x + 0) + y(0) - \frac{1}{4}(y + 0) = 0\)",
    r"\(-\frac{x}{2} - \frac{y}{4} = 0\)",
    r"\(\frac{x}{2} + \frac{y}{4} = 0\)",
    r"\(2x + y = 0\)",
    r"Sum of \(\perp\) distance",
    r"\(= \frac{|2|}{\sqrt{5}} + \frac{\left|\frac{1}{2}\right|}{\sqrt{5}} = \frac{2}{\sqrt{5}} + \frac{1}{2\sqrt{5}} = \frac{4 + 1}{2\sqrt{5}} = \frac{5}{2\sqrt{5}} = \frac{\sqrt{5}}{2}\)"))

at(32)

q(16, "Complex Numbers and Quadratic Equations",
  p(r"If one real root of the quadratic equation \(81x^2 + kx + 256 = 0\) is cube of the other root, then a value of \(k\) is :"),
  opts(r"\(-81\)", r"\(-300\)", r"100", r"144"),
  ["B"],
  p(r"Roots \(\alpha, \alpha^3\)",
    r"\(\alpha + \alpha^3 = \frac{-k}{81}\)",
    r"\(\alpha \cdot \alpha^3 = \frac{256}{81}\)",
    r"\(\alpha^4 = \frac{256}{81} = \frac{4^4}{3^4}\)",
    r"\(\alpha = \frac{4}{3}\)",
    r"\(\frac{4}{3} + \frac{64}{27} = \frac{-k}{81}\)",
    r"\(\frac{36 + 64}{27} = \frac{-k}{81}\)",
    r"\(\Rightarrow k = -300\)"))

at(33)

q(17, "Conic Sections",
  p(r"A square is inscribed in the circle \(x^2 + y^2 - 6x + 8y - 103 = 0\) with its sides parallel to the coordinate axes. Then the distance of the vertex of this square which is nearest to the origin is :"),
  opts(r"\(\sqrt{137}\)", r"6", r"\(\sqrt{41}\)", r"13"),
  ["C"],
  p(r"\(R = \sqrt{9 + 16 + 103} = 8\sqrt{2}\)",
    img(17, 33, (180, 247, 530, 430), "a square ABCD inscribed in a circle with sides parallel to the axes, with vertices A(-5, -12), B(11, -12), C(11, 4) and D(-5, 4)"),
    r"\(OA = 13\)",
    r"\(OB = \sqrt{265}\)",
    r"\(OC = \sqrt{137}\)",
    r"\(OD = \sqrt{41}\)"))

q(18, "Differential Equations",
  p(r"If \(y(x)\) is the solution of the differential equation \(\frac{dy}{dx} + \left(\frac{2x + 1}{x}\right)y = e^{-2x}\), \(x \gt 0\), where \(y(1) = \frac{1}{2}e^{-2}\), then :"),
  opts(r"\(y(\log_e 2) = \log_e 4\)", r"\(y(x)\) is decreasing in \((0, 1)\)",
       r"\(y(\log_e 2) = \frac{\log_e 2}{4}\)", r"\(y(x)\) is decreasing in \(\left(\frac{1}{2}, 1\right)\)"),
  ["D"],
  p(r"\(\frac{dy}{dx} + \left(\frac{2x + 1}{x}\right)y = e^{-2x}\), \((x \gt 0)\)",
    r"I.F. \(= e^{\int \frac{2x + 1}{x}dx} = e^{\int \left(2 + \frac{1}{x}\right)dx} = e^{2x + \ln x} = e^{2x} \cdot e^{\ln x} = xe^{2x}\)",
    r"Sol. given by",
    r"\(y \cdot (xe^{2x}) = \displaystyle\int e^{-2x} \cdot x \cdot e^{2x}\,dx + c\)",
    r"\(yxe^{2x} = \frac{x^2}{2} + c\)",
    r"at \(x = 1\)",
    r"\(\frac{1}{2}e^{-2} \times 1 \times e^2 = \frac{1}{2} + c\)",
    r"\(c = 0\)",
    r"\(yxe^{2x} = \frac{x^2}{2}\)",
    r"\(y = \frac{xe^{-2x}}{2}\)",
    r"\(\frac{dy}{dx} = \frac{1}{2}e^{-2x}(-2x + 1)\)",
    r"\(f(x)\) is decreasing in \(\left(\frac{1}{2}, 1\right)\)"))

at(34)

q(19, "Limits and Derivatives",
  p(r"Let \([x]\) denote the greatest integer less than or equal to \(x\). Then \(\displaystyle\lim_{x \to 0} \frac{\tan(\pi\sin^2 x) + (|x| - \sin(x[x]))^2}{x^2}\)"),
  opts(r"equals \(\pi + 1\)", r"equals 0", r"does not exist", r"equals \(\pi\)"),
  ["C"],
  p(r"\(\displaystyle\lim_{x \to 0} \frac{\tan(\pi\sin^2 x) + (|x| - \sin(x[x]))^2}{x^2}\)",
    r"RHL :",
    r"\(\displaystyle\lim_{x \to 0^+} \frac{\tan(\pi\sin^2 x) + (x)^2}{x^2}\)",
    r"\(= \displaystyle\lim_{x \to 0^+} 1 + \frac{\tan(\pi\sin^2 x)}{x^2 \pi\sin^2 x} \times \pi\sin^2 x\)",
    r"\(= 1 + \displaystyle\lim_{x \to 0^+} \pi\frac{\sin^2 x}{x^2}\)",
    r"\(= 1 + \pi\)",
    r"LHL :",
    r"\(\displaystyle\lim_{x \to 0^-} \frac{\tan(\pi\sin^2 x) + (x - \sin(x))^2}{x^2}\)",
    r"\(= \displaystyle\lim_{x \to 0^-} \frac{\tan(\pi\sin^2 x) + (x - \sin x)^2}{x^2}\)",
    r"\(= \displaystyle\lim_{x \to 0^-} \frac{\tan(\pi\sin^2 x) + (x^2 + \sin^2 x - 2x\sin x)}{x^2}\)",
    r"\(= 1 + \displaystyle\lim_{x \to 0^-}\left(\frac{\tan\pi(\sin^2 x)}{x^2} + \frac{\sin^2 x}{x^2} - \frac{2\sin x}{x}\right)\)",
    r"\(= 1 + (\pi + 1 - 2) = \pi\)",
    r"RHL \(\ne\) LHL",
    r"limit does not exist"))

q(20, "Three Dimensional Geometry",
  p(r"The direction ratios of normal to the plane through the points \((0, -1, 0)\) and \((0, 0, 1)\) and making an angle \(\frac{\pi}{4}\) with the plane \(y - z + 5 = 0\) are :"),
  opts(r"\(2, -1, 1\)", r"\(2\sqrt{3}, 1, -1\)", r"\(\sqrt{2}, 1, -1\)", r"\(2, \sqrt{2}, -\sqrt{2}\)"),
  ["C"],
  p(r"Plane passing through the points \((0, -1, 0)\) and \((0, 0, 1)\)",
    r"\(a(x - 0) + b(y + 1) + c(z - 0) = 0\)",
    r"where \((a, b, c)\) are d.r. of normal to plane, also passes through \((0, 0, 1)\)",
    r"\(a(0) + b(1) + c(1) = 0\)",
    r"\(b + c = 0 \quad \ldots(1)\)",
    r"also making an \(\pi/4\) angle with \(y - z + 5 = 0\)",
    r"\(\cos\left(\frac{\pi}{4}\right) = \frac{|a \cdot (0) + b(1) + c(-1)|}{\sqrt{a^2 + b^2 + c^2}\sqrt{1 + 1}}\)",
    r"\(a^2 + b^2 + c^2 = (b - c)^2\)",
    r"put \(b = -c\)",
    r"\(a^2 + c^2 + c^2 = (-2c)^2\)",
    r"\(a^2 + 2c^2 = 4c^2\)",
    r"\(a^2 = 2c^2\)",
    r"\(a = \pm\sqrt{2}\,c\)",
    r"\(\pm\sqrt{2}\,c, -c, c\)",
    r"\((\pm\sqrt{2}, -1, 1)\)",
    r"\((\sqrt{2}, -1, 1)\) or \((-\sqrt{2}, -1, 1)\)",
    r"\((\sqrt{2}, -1, 1)\) or \((\sqrt{2}, 1, -1)\)",
    r"Both can be possible"))

at(35)

q(21, "Matrices",
  p(r"Let \(A = \begin{pmatrix} 0 & 2q & r \\ p & q & -r \\ p & -q & r \end{pmatrix}\). If \(AA^T = I_3\), then \(|p|\) is"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\frac{1}{\sqrt{5}}\)", r"\(\frac{1}{\sqrt{6}}\)", r"\(\frac{1}{\sqrt{3}}\)"),
  ["A"],
  p(r"\(AA^T = I_3\)",
    r"\(\begin{pmatrix} 0 & 2q & r \\ p & q & -r \\ p & -q & r \end{pmatrix}\begin{pmatrix} 0 & p & p \\ 2q & q & -q \\ r & -r & r \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}\)",
    r"\(\begin{pmatrix} 4q^2 + r^2 & 2q^2 - r^2 & -2q^2 + r^2 \\ 2q^2 - r^2 & p^2 + q^2 + r^2 & p^2 - q^2 - r^2 \\ -2q^2 + r^2 & p^2 - q^2 - r^2 & p^2 + q^2 + r^2 \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}\)",
    r"Compare",
    r"\(p^2 + q^2 + r^2 = 1\)",
    r"\(4q^2 + r^2 = 1\)",
    r"\(2q^2 = r^2\)",
    r"\(r^2 = 2p^2\)",
    r"\(p^2 = q^2 + r^2\)",
    r"\(p^2 = \frac{r^2}{2} + r^2\)",
    r"\(p^2 = \frac{3r^2}{2}\)",
    r"\(p^2 + \frac{3r^2}{2} = 1\)",
    r"\(p^2 + p^2 = 1\)",
    r"\(2p^2 = 1\)",
    r"\(p^2 = \frac{1}{2}\)",
    r"\(|p| = \frac{1}{\sqrt{2}}\)"))

q(22, "Conic Sections",
  p(r"If tangents are drawn to the ellipse \(x^2 + 2y^2 = 2\) at all points on the ellipse other than its four vertices then the mid points of the tangents intercepted between the coordinate axes lie on the curve :"),
  opts(r"\(\frac{x^2}{2} + \frac{y^2}{4} = 1\)", r"\(\frac{1}{2x^2} + \frac{1}{4y^2} = 1\)",
       r"\(\frac{1}{4x^2} + \frac{1}{2y^2} = 1\)", r"\(\frac{x^2}{4} + \frac{y^2}{2} = 1\)"),
  ["B"],
  p(r"equation of tangent \(\frac{x}{a\sec\theta} + \frac{y}{b\,\mathrm{cosec}\,\theta} = 1\)",
    r"\(a = \sqrt{2}, \; b = 1\)",
    r"\(\frac{x}{\sqrt{2}\sec\theta} + \frac{y}{\mathrm{cosec}\,\theta} = 1\)",
    r"mid point \((h, k)\)",
    r"\(h = \frac{\sqrt{2}\sec\theta}{2} \Rightarrow \cos\theta = \frac{1}{\sqrt{2}h}\)",
    r"similarly \(\sin\theta = \frac{1}{2k}\)",
    r"square and add",
    r"\(\frac{1}{2x^2} + \frac{1}{4y^2} = 1\)"))

at(36)

q(23, "Continuity and Differentiability",
  p(r"If \(x\log_e(\log_e x) - x^2 + y^2 = 4\) \((y \gt 0)\), then \(\frac{dy}{dx}\) at \(x = e\) is equal to :"),
  opts(r"\(\frac{(1 + 2e)}{2\sqrt{4 + e^2}}\)", r"\(\frac{(1 + 2e)}{\sqrt{4 + e^2}}\)",
       r"\(\frac{(2e - 1)}{2\sqrt{4 + e^2}}\)", r"\(\frac{e}{\sqrt{4 + e^2}}\)"),
  ["C"],
  p(r"\(x\log_e(\log_e x) - x^2 + y^2 = 4\) \((y \gt 0)\)",
    r"\(\log_e(\log_e x) + x\left[\frac{1}{\log_e x} \times \frac{1}{x}\right] - 2x + 2y\frac{dy}{dx} = 0\)",
    r"at \(x = e\)",
    r"\(e\log_e(\log_e e) - e^2 + y^2 = 4\)",
    r"\(y^2 = 4 + e^2\)",
    r"\(y = \sqrt{4 + e^2}\)",
    r"at \(x = e\)",
    r"\(0 + \left[\frac{1}{\log_e e}\right] - 2e + 2\sqrt{4 + e^2}\frac{dy}{dx} = 0\)",
    r"\(1 - 2e = -2\sqrt{4 + e^2}\frac{dy}{dx}\)",
    r"\(2e - 1 = 2\sqrt{4 + e^2}\frac{dy}{dx}\)",
    r"\(\frac{2e - 1}{2\sqrt{4 + e^2}} = \frac{dy}{dx}\)"))

at(37)

q(24, "Application of Integrals",
  p(r"The area (in sq. units) of the region bounded by the curve \(x^2 = 4y\) and the straight line \(x = 4y - 2\) is :"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{5}{4}\)", r"\(\frac{7}{8}\)", r"\(\frac{9}{8}\)"),
  ["D"],
  p(r"\(x^2 = 4y\)",
    r"and \(x = 4y - 2\)",
    img(24, 37, (185, 268, 480, 500), "the upward parabola x squared equals 4y and the straight line x = 4y - 2 crossing it at x = -1 and x = 2, with the region between the line and the parabola shaded"),
    r"\(x + 2 = 4y \quad \ldots(1)\)",
    r"\(y = \frac{x + 2}{4}\)",
    r"\((4y - 2)^2 = 4y\)",
    r"\(16y^2 + 4 - 16y = 4y\)",
    r"\(16y^2 - 20y + 4 = 0\)",
    r"\(4y^2 - 5y + 1 = 0\)",
    r"\(4y^2 - 4y - y + 1 = 0\)",
    r"\(4y(y - 1) - 1(y - 1) = 0\)",
    r"\(y = 1\) or \(y = \frac{1}{4}\)",
    r"Put in (1)",
    r"\(x = 2\) or \(x = -1\)",
    r"calculate \(= \frac{9}{8}\)"))

q(25, "Relations and Functions",
  p(r"Let \(f : R \to R\) be defined by \(f(x) = \frac{x}{1 + x^2}\), \(x \in R\). Then the range of \(f\) is"),
  opts(r"\(\left[-\frac{1}{2}, \frac{1}{2}\right]\)", r"\(R - \left[-\frac{1}{2}, \frac{1}{2}\right]\)", r"\((-1, 1) - \{0\}\)", r"\(R - [-1, 1]\)"),
  ["A"],
  p(r"\(f(x) = \frac{x}{1 + x^2}\) ; \(x \in R\)",
    r"Range",
    r"\(y = \frac{x}{1 + x^2}\)",
    r"\(y + yx^2 = x\)",
    r"\(yx^2 - x + y = 0\)",
    r"\(D \ge 0\)",
    r"\(1 - 4y^2 \ge 0\)",
    r"\(4y^2 - 1 \le 0\)",
    r"\(y \in \left[-\frac{1}{2}, \frac{1}{2}\right]\)"))

at(38)

q(26, "Sequences and Series",
  p(r"Let \(a_1, a_2, \ldots, a_{10}\) be a G.P. If \(\frac{a_3}{a_1} = 25\), then \(\frac{a_9}{a_5}\) equals"),
  opts(r"\(5^3\)", r"\(2(5^2)\)", r"\(4(5^2)\)", r"\(5^4\)"),
  ["D"],
  p(r"\(\frac{ar^2}{a} = 25\)",
    r"\(\frac{a_9}{a_5} = \frac{a \cdot r^8}{a \cdot r^4} = r^4 = (25)^2 = 5^4\)"))

q(27, "Trigonometric Functions",
  p(r"Let \(f_k(x) = \frac{1}{k}(\sin^k x + \cos^k x)\) for \(k = 1, 2, 3, \ldots\). Then for all \(x \in R\), the value of \(f_4(x) - f_6(x)\) is equal to"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{5}{12}\)", r"\(\frac{-1}{12}\)", r"\(\frac{1}{12}\)"),
  ["D"],
  p(r"\(f_k(x) = \frac{1}{k}(\sin^k x + \cos^k x)\)",
    r"\(f_4(x) - f_6(x)\)",
    r"\(f_4(x) - f_6(x) = \frac{1}{4}(\sin^4 x + \cos^4 x) - \frac{1}{6}(\sin^6 x + \cos^6 x)\)",
    r"\(= \frac{1}{4}(1 - 2\sin^2 x\cos^2 x) - \frac{1}{6}(1 - 3\sin^2 x\cos^2 x)\)",
    r"\(= \frac{1}{4} - \frac{1}{6} = \frac{1}{12}\)"))

q(28, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\left(-2 - \frac{1}{3}i\right)^3 = \frac{x + iy}{27}\) (\(i = \sqrt{-1}\)), where \(x\) and \(y\) are real numbers, then \(y - x\) equals :"),
  opts(r"\(-85\)", r"85", r"\(-91\)", r"91"),
  ["D"],
  p(r"\(\left(-2 - \frac{i}{3}\right)^3 = \frac{x + iy}{27}\)",
    r"\(-1\left(2 + \frac{i}{3}\right)^3 = \frac{x + iy}{27}\)",
    r"\(-\left[8 + \frac{i^3}{27} + 3 \cdot 2 \cdot \frac{i}{3}\left(2 + \frac{i}{3}\right)\right] = \frac{x + iy}{27}\)",
    r"\(-\left[8 - \frac{i}{27} + 4i - \frac{2}{3}\right] = \frac{x + iy}{27}\)",
    r"\(-\frac{22}{3} - \frac{107i}{27} = \frac{x + iy}{27}\)",
    r"\(\frac{x}{27} = -\frac{22}{3}\)",
    r"\(x = -198\)",
    r"\(-\frac{107}{27} = \frac{y}{27}\)",
    r"\(y = -107\)",
    r"\(y - x = 91\)"))

at(39)

q(29, "Probability",
  p(r"Two integers are selected at random from the set \(\{1, 2, \ldots, 11\}\). Given that the sum of selected numbers is even, the conditional probability that both the numbers are even is :"),
  opts(r"\(\frac{2}{5}\)", r"\(\frac{1}{2}\)", r"\(\frac{7}{10}\)", r"\(\frac{3}{5}\)"),
  ["A"],
  p(r"Sum is even = Both are even + Both are odd",
    r"\(= {}^5C_2 + {}^6C_2\)",
    r"\(= 10 + 15\)",
    r"\(= 25\)",
    r"conditional probability that both are even \(= \frac{10}{25} = \frac{2}{5}\)"))

q(30, "Conic Sections",
  p(r"Two circles with equal radii are intersecting at the points \((0, 1)\) and \((0, -1)\). The tangent at the point \((0, 1)\) to one of the circles passes through the centre of the other circle. Then the distance between the centres of these circles is :"),
  opts(r"\(2\sqrt{2}\)", r"\(\sqrt{2}\)", r"2", r"1"),
  ["C"],
  p(r"\(r^2 + r^2 = d^2\)",
    img(30, 39, (180, 565, 520, 780), "two circles of equal radius r with centres C1 and C2 on the x-axis a distance d apart, intersecting at M(0, 1) and (0, -1), with O the midpoint of the common chord and the lines C1M and C2M drawn"),
    r"In \(\Delta C_1MO\)",
    r"\(\left(\frac{\sqrt{2}\,r}{2}\right)^2 + 1^2 = r^2\)",
    r"\(r = \sqrt{2}\)",
    r"distance between centre",
    r"\(d^2 = 2(2)\)",
    r"\(d^2 = 4\)",
    r"\(d = 2\)"))

paper.save()
