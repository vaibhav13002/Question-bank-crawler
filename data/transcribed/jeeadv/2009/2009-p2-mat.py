"""JEE Advanced 2009 Paper 2, Maths (Q20 - Q38 as printed), from the archived official paper with answers.
Skipped (matrix-match grid, no options): Q29, Q30."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(5)

q(20, "Sequences and Series",
  p(r"If the sum of first \(n\) terms of an A.P. is \(cn^2\), then the sum of squares of these \(n\) terms is"),
  opts(r"\(\frac{n(4n^2-1)c^2}{6}\)", r"\(\frac{n(4n^2+1)c^2}{3}\)", r"\(\frac{n(4n^2-1)c^2}{3}\)", r"\(\frac{n(4n^2+1)c^2}{6}\)"),
  ["C"], None)

at(6)

q(21, "Three Dimensional Geometry",
  p(r"A line with positive direction cosines passes through the point \(P(2, -1, 2)\) and makes equal angles with the coordinate axes. The line meets the plane",
    r"\(2x + y + z = 9\)",
    r"at point \(Q\). The length of the line segment \(PQ\) equals"),
  opts("1", r"\(\sqrt{2}\)", r"\(\sqrt{3}\)", "2"),
  ["C"], None)

q(22, "Conic Sections",
  p(r"The normal at a point \(P\) on the ellipse \(x^2 + 4y^2 = 16\) meets the \(x\)-axis at \(Q\). If \(M\) is the mid point of the line segment \(PQ\), then the locus of \(M\) intersects the latus rectums of the given ellipse at the points"),
  opts(r"\(\left(\pm\frac{3\sqrt{5}}{2}, \pm\frac{2}{7}\right)\)", r"\(\left(\pm\frac{3\sqrt{5}}{2}, \pm\frac{\sqrt{19}}{4}\right)\)",
       r"\(\left(\pm 2\sqrt{3}, \pm\frac{1}{7}\right)\)", r"\(\left(\pm 2\sqrt{3}, \pm\frac{4\sqrt{3}}{7}\right)\)"),
  ["C"], None)

q(23, "Straight Lines",
  p(r"The locus of the orthocentre of the triangle formed by the lines",
    r"\((1+p)x - py + p(1+p) = 0\),",
    r"\((1+q)x - qy + q(1+q) = 0\),",
    r"and \(y = 0\), where \(p \neq q\), is"),
  opts("a hyperbola", "a parabola", "an ellipse", "a straight line"),
  ["D"], None)

q(24, "Integrals",
  p(r"If",
    r"\[I_n = \int_{-\pi}^{\pi} \frac{\sin nx}{(1+\pi^x)\sin x}\,dx, \quad n = 0, 1, 2, \ldots,\]",
    "then"),
  opts(r"\(I_n = I_{n+2}\)", r"\(\sum_{m=1}^{10} I_{2m+1} = 10\pi\)", r"\(\sum_{m=1}^{10} I_{2m} = 0\)", r"\(I_n = I_{n+1}\)"),
  ["A", "B", "C"], None, multi=True)

at(7)

q(25, "Conic Sections",
  p(r"An ellipse intersects the hyperbola \(2x^2 - 2y^2 = 1\) orthogonally. The eccentricity of the ellipse is reciprocal of that of the hyperbola. If the axes of the ellipse are along the coordinate axes, then"),
  opts(r"Equation of ellipse is \(x^2 + 2y^2 = 2\)", r"The foci of ellipse are \((\pm 1, 0)\)",
       r"Equation of ellipse is \(x^2 + 2y^2 = 4\)", r"The foci of ellipse are \((\pm\sqrt{2}, 0)\)"),
  ["A", "B"], None, multi=True)

q(26, "Application of Derivatives",
  p(r"For the function",
    r"\[f(x) = x\cos\frac{1}{x}, \quad x \geq 1,\]"),
  opts(r"for at least one \(x\) in the interval \([1, \infty)\), \(f(x+2) - f(x) \lt 2\)",
       r"\(\lim_{x \to \infty} f'(x) = 1\)",
       r"for all \(x\) in the interval \([1, \infty)\), \(f(x+2) - f(x) \gt 2\)",
       r"\(f'(x)\) is strictly decreasing in the interval \([1, \infty)\)"),
  ["B", "C", "D"], None, multi=True)

q(27, "Conic Sections",
  p(r"The tangent \(PT\) and the normal \(PN\) to the parabola \(y^2 = 4ax\) at a point \(P\) on it meet its axis at points \(T\) and \(N\), respectively. The locus of the centroid of the triangle \(PTN\) is a parabola whose"),
  opts(r"vertex is \(\left(\frac{2a}{3}, 0\right)\)", r"directrix is \(x = 0\)", r"latus rectum is \(\frac{2a}{3}\)", r"focus is \((a, 0)\)"),
  ["A", "D"], None, multi=True)

q(28, "Trigonometric Functions",
  p(r"For \(0 \lt \theta \lt \frac{\pi}{2}\), the solution(s) of",
    r"\[\sum_{m=1}^{6} \operatorname{cosec}\left(\theta + \frac{(m-1)\pi}{4}\right)\operatorname{cosec}\left(\theta + \frac{m\pi}{4}\right) = 4\sqrt{2}\]",
    "is(are)"),
  opts(r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{6}\)", r"\(\frac{\pi}{12}\)", r"\(\frac{5\pi}{12}\)"),
  ["C", "D"], None, multi=True)

at(9)

q(31, "Application of Derivatives",
  p(r"The maximum value of the function \(f(x) = 2x^3 - 15x^2 + 36x - 48\) on the set \(A = \{x \mid x^2 + 20 \leq 9x\}\) is"),
  [], {"value": 7, "tolerance": 0}, None)

at(10)

q(32, "Determinants",
  p(r"Let \((x, y, z)\) be points with integer coordinates satisfying the system of homogeneous equations:",
    r"\(3x - y - z = 0\)",
    r"\(-3x + z = 0\)",
    r"\(-3x + 2y + z = 0\).",
    r"Then the number of such points for which \(x^2 + y^2 + z^2 \leq 100\) is"),
  [], {"value": 7, "tolerance": 0}, None)

q(33, "Trigonometric Functions",
  p(r"Let \(ABC\) and \(ABC'\) be two non-congruent triangles with sides \(AB = 4\), \(AC = AC' = 2\sqrt{2}\) and angle \(B = 30^\circ\). The absolute value of the difference between the areas of these triangles is"),
  [], {"value": 4, "tolerance": 0}, None)

q(34, "Limits and Derivatives",
  p(r"Let \(p(x)\) be a polynomial of degree 4 having extremum at \(x = 1, 2\) and",
    r"\[\lim_{x \to 0}\left(1 + \frac{p(x)}{x^2}\right) = 2.\]",
    r"Then the value of \(p(2)\) is"),
  [], {"value": 0, "tolerance": 0}, None)

q(35, "Differential Equations",
  p(r"Let \(f: \mathbf{R} \to \mathbf{R}\) be a continuous function which satisfies",
    r"\[f(x) = \int_0^x f(t)\,dt.\]",
    r"Then the value of \(f(\ln 5)\) is"),
  [], {"value": 0, "tolerance": 0}, None)

q(36, "Conic Sections",
  p(r"The centres of two circles \(C_1\) and \(C_2\) each of unit radius are at a distance of 6 units from each other. Let \(P\) be the mid point of the line segment joining the centres of \(C_1\) and \(C_2\) and \(C\) be a circle touching circles \(C_1\) and \(C_2\) externally. If a common tangent to \(C_1\) and \(C\) passing through \(P\) is also a common tangent to \(C_2\) and \(C\), then the radius of the circle \(C\) is"),
  [], {"value": 8, "tolerance": 0}, None)

q(37, "Complex Numbers and Quadratic Equations",
  p(r"The smallest value of \(k\), for which both the roots of the equation",
    r"\[x^2 - 8kx + 16(k^2 - k + 1) = 0\]",
    r"are real, distinct and have values at least 4, is"),
  [], {"value": 2, "tolerance": 0}, None)

q(38, "Continuity and Differentiability",
  p(r"If the function \(f(x) = x^3 + e^{x/2}\) and \(g(x) = f^{-1}(x)\), then the value of \(g'(1)\) is"),
  [], {"value": 2, "tolerance": 0}, None)

paper.save()
