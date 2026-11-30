"""JEE Advanced 2012 Paper 1, Maths (Q41 - Q60 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-p1-mat")
q, img, at = paper.q, paper.img, paper.at

KEY = "IIT-JEE 2012 official answers, printed in the archived paper"

at(19)

q(41, "Permutations and Combinations",
  p(r"The total number of ways in which 5 balls of different colours can be distributed among 3 persons so that each person gets at least one ball is"),
  opts("75", "150", "210", "243"),
  ["B"], None)

q(42, "Continuity and Differentiability",
  p(r"Let \(f(x) = \begin{cases} x^2\left|\cos\dfrac{\pi}{x}\right|, & x \ne 0 \\ 0, & x = 0 \end{cases}\), \(x \in \mathbb{R}\), then \(f\) is"),
  opts(r"differentiable both at \(x = 0\) and at \(x = 2\)",
       r"differentiable at \(x = 0\) but not differentiable at \(x = 2\)",
       r"not differentiable at \(x = 0\) but differentiable at \(x = 2\)",
       r"differentiable neither at \(x = 0\) nor at \(x = 2\)"),
  ["B"], None)

q(43, "Application of Derivatives",
  p(r"The function \(f: [0, 3] \to [1, 29]\), defined by \(f(x) = 2x^3 - 15x^2 + 36x + 1\), is"),
  opts("one-one and onto.", "onto but not one-one.", "one-one but not onto.", "neither one-one nor onto."),
  ["B"], None)

q(44, "Limits and Derivatives",
  p(r"If \(\displaystyle\lim_{x \to \infty}\left(\frac{x^2 + x + 1}{x + 1} - ax - b\right) = 4\), then"),
  opts(r"\(a = 1, b = 4\)", r"\(a = 1, b = -4\)", r"\(a = 2, b = -3\)", r"\(a = 2, b = 3\)"),
  ["B"], None)

at(20)

q(45, "Complex Numbers and Quadratic Equations",
  p(r"Let \(z\) be a complex number such that the imaginary part of \(z\) is nonzero and \(a = z^2 + z + 1\) is real. Then \(a\) cannot take the value"),
  opts(r"\(-1\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{3}{4}\)"),
  ["D"], None)

q(46, "Conic Sections",
  p(r"The ellipse \(E_1: \frac{x^2}{9} + \frac{y^2}{4} = 1\) is inscribed in a rectangle \(R\) whose sides are parallel to the coordinate axes. Another ellipse \(E_2\) passing through the point \((0, 4)\) circumscribes the rectangle \(R\). The eccentricity of the ellipse \(E_2\) is"),
  opts(r"\(\frac{\sqrt{2}}{2}\)", r"\(\frac{\sqrt{3}}{2}\)", r"\(\frac{1}{2}\)", r"\(\frac{3}{4}\)"),
  ["C"], None)

q(47, "Determinants",
  p(r"Let \(P = [a_{ij}]\) be a \(3 \times 3\) matrix and let \(Q = [b_{ij}]\), where \(b_{ij} = 2^{i+j} a_{ij}\) for \(1 \le i, j \le 3\). If the determinant of \(P\) is 2, then the determinant of the matrix \(Q\) is"),
  opts(r"\(2^{10}\)", r"\(2^{11}\)", r"\(2^{12}\)", r"\(2^{13}\)"),
  ["D"], None)

at(21)

q(48, "Integrals",
  p(r"The integral \(\displaystyle\int \frac{\sec^2 x}{(\sec x + \tan x)^{9/2}}\,dx\) equals (for some arbitrary constant \(K\))"),
  opts(r"\(-\dfrac{1}{(\sec x + \tan x)^{11/2}}\left\{\dfrac{1}{11} - \dfrac{1}{7}(\sec x + \tan x)^2\right\} + K\)",
       r"\(\dfrac{1}{(\sec x + \tan x)^{11/2}}\left\{\dfrac{1}{11} - \dfrac{1}{7}(\sec x + \tan x)^2\right\} + K\)",
       r"\(-\dfrac{1}{(\sec x + \tan x)^{11/2}}\left\{\dfrac{1}{11} + \dfrac{1}{7}(\sec x + \tan x)^2\right\} + K\)",
       r"\(\dfrac{1}{(\sec x + \tan x)^{11/2}}\left\{\dfrac{1}{11} + \dfrac{1}{7}(\sec x + \tan x)^2\right\} + K\)"),
  ["C"], None)

q(49, "Three Dimensional Geometry",
  p(r"The point \(P\) is the intersection of the straight line joining the points \(Q(2, 3, 5)\) and \(R(1, -1, 4)\) with the plane \(5x - 4y - z = 1\). If \(S\) is the foot of the perpendicular drawn from the point \(T(2, 1, 4)\) to \(QR\), then the length of the line segment \(PS\) is"),
  opts(r"\(\frac{1}{\sqrt{2}}\)", r"\(\sqrt{2}\)", "2", r"\(2\sqrt{2}\)"),
  ["A"], None)

q(50, "Conic Sections",
  p(r"The locus of the mid-point of the chord of contact of tangents drawn from points lying on the straight line \(4x - 5y = 20\) to the circle \(x^2 + y^2 = 9\) is"),
  opts(r"\(20(x^2 + y^2) - 36x + 45y = 0\)", r"\(20(x^2 + y^2) + 36x - 45y = 0\)",
       r"\(36(x^2 + y^2) - 20x + 45y = 0\)", r"\(36(x^2 + y^2) + 20x - 45y = 0\)"),
  ["A"], None)

at(22)

q(51, "Trigonometric Functions",
  p(r"Let \(\theta, \varphi \in [0, 2\pi]\) be such that",
    r"\[2\cos\theta\,(1 - \sin\varphi) = \sin^2\theta\left(\tan\frac{\theta}{2} + \cot\frac{\theta}{2}\right)\cos\varphi - 1,\]",
    r"\(\tan(2\pi - \theta) > 0\) and \(-1 < \sin\theta < -\frac{\sqrt{3}}{2}\).",
    r"Then \(\varphi\) cannot satisfy"),
  opts(r"\(0 < \varphi < \frac{\pi}{2}\)", r"\(\frac{\pi}{2} < \varphi < \frac{4\pi}{3}\)",
       r"\(\frac{4\pi}{3} < \varphi < \frac{3\pi}{2}\)", r"\(\frac{3\pi}{2} < \varphi < 2\pi\)"),
  ["A", "C", "D"], None, multi=True)

q(52, "Application of Integrals",
  p(r"Let \(S\) be the area of the region enclosed by \(y = e^{-x^2}\), \(y = 0\), \(x = 0\), and \(x = 1\). Then"),
  opts(r"\(S \ge \frac{1}{e}\)", r"\(S \ge 1 - \frac{1}{e}\)",
       r"\(S \le \frac{1}{4}\left(1 + \frac{1}{\sqrt{e}}\right)\)",
       r"\(S \le \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{e}}\left(1 - \frac{1}{\sqrt{2}}\right)\)"),
  ["A", "B", "D"], None, multi=True)

at(23)

q(53, "Probability",
  p(r"A ship is fitted with three engines \(E_1, E_2\) and \(E_3\). The engines function independently of each other with respective probabilities \(\frac{1}{2}, \frac{1}{4}\) and \(\frac{1}{4}\). For the ship to be operational at least two of its engines must function. Let \(X\) denote the event that the ship is operational and let \(X_1, X_2\) and \(X_3\) denote respectively the events that the engines \(E_1, E_2\) and \(E_3\) are functioning. Which of the following is (are) true ?"),
  opts(r"\(P\left[X_1^c \mid X\right] = \frac{3}{16}\)",
       r"\(P\)[Exactly two engines of the ship are functioning \(\mid X\)] \(= \frac{7}{8}\)",
       r"\(P\left[X \mid X_2\right] = \frac{5}{16}\)",
       r"\(P\left[X \mid X_1\right] = \frac{7}{16}\)"),
  ["B", "D"], None, multi=True)

q(54, "Conic Sections",
  p(r"Tangents are drawn to the hyperbola \(\frac{x^2}{9} - \frac{y^2}{4} = 1\), parallel to the straight line \(2x - y = 1\). The points of contact of the tangents on the hyperbola are"),
  opts(r"\(\left(\frac{9}{2\sqrt{2}}, \frac{1}{\sqrt{2}}\right)\)",
       r"\(\left(-\frac{9}{2\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)\)",
       r"\(\left(3\sqrt{3}, -2\sqrt{2}\right)\)",
       r"\(\left(-3\sqrt{3}, 2\sqrt{2}\right)\)"),
  ["A", "B"], None, multi=True)

q(55, "Differential Equations",
  p(r"If \(y(x)\) satisfies the differential equation \(y' - y\tan x = 2x\sec x\) and \(y(0) = 0\), then"),
  opts(r"\(y\left(\frac{\pi}{4}\right) = \frac{\pi^2}{8\sqrt{2}}\)",
       r"\(y'\left(\frac{\pi}{4}\right) = \frac{\pi^2}{18}\)",
       r"\(y\left(\frac{\pi}{3}\right) = \frac{\pi^2}{9}\)",
       r"\(y'\left(\frac{\pi}{3}\right) = \frac{4\pi}{3} + \frac{2\pi^2}{3\sqrt{3}}\)"),
  ["A", "D"], None, multi=True)

at(24)

q(56, "Application of Derivatives",
  p(r"Let \(f: \mathbb{R} \to \mathbb{R}\) be defined as \(f(x) = |x| + |x^2 - 1|\). The total number of points at which \(f\) attains either a local maximum or a local minimum is"),
  [], {"value": 5, "tolerance": 0}, None)

q(57, "Sequences and Series",
  p(r"The value of \(6 + \log_{\frac{3}{2}}\left(\dfrac{1}{3\sqrt{2}}\sqrt{4 - \dfrac{1}{3\sqrt{2}}\sqrt{4 - \dfrac{1}{3\sqrt{2}}\sqrt{4 - \dfrac{1}{3\sqrt{2}}\cdots}}}\right)\) is"),
  [], {"value": 4, "tolerance": 0}, None)

q(58, "Application of Derivatives",
  p(r"Let \(p(x)\) be a real polynomial of least degree which has a local maximum at \(x = 1\) and a local minimum at \(x = 3\). If \(p(1) = 6\) and \(p(3) = 2\), then \(p'(0)\) is"),
  [], {"value": 9, "tolerance": 0}, None)

q(59, "Vector Algebra",
  p(r"If \(\vec{a}, \vec{b}\) and \(\vec{c}\) are unit vectors satisfying \(|\vec{a} - \vec{b}|^2 + |\vec{b} - \vec{c}|^2 + |\vec{c} - \vec{a}|^2 = 9\), then \(|2\vec{a} + 5\vec{b} + 5\vec{c}|\) is"),
  [], {"value": 3, "tolerance": 0}, None)

q(60, "Conic Sections",
  p(r"Let \(S\) be the focus of the parabola \(y^2 = 8x\) and let \(PQ\) be the common chord of the circle \(x^2 + y^2 - 2x - 4y = 0\) and the given parabola. The area of the triangle \(PQS\) is"),
  [], {"value": 4, "tolerance": 0}, None)

paper.save()
