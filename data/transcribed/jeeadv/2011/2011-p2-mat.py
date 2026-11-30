"""JEE Advanced 2011 Paper 2, Maths (Q41 - Q58 as printed), from the archived official paper with answers.

Skipped (matrix-match grid, no options): Q59, Q60.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2011-p2-mat")
q, img, at = paper.q, paper.img, paper.at

at(19)

q(41, "Conic Sections",
  p(r"Let \(P(6,3)\) be a point on the hyperbola \(\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1\). If the normal at the point \(P\) intersects the \(x\)-axis at \((9, 0)\), then the eccentricity of the hyperbola is"),
  opts(r"\(\sqrt{\dfrac{5}{2}}\)", r"\(\sqrt{\dfrac{3}{2}}\)", r"\(\sqrt{2}\)", r"\(\sqrt{3}\)"),
  ["B"], None)

q(42, "Complex Numbers and Quadratic Equations",
  p(r"A value of \(b\) for which the equations", r"\[x^2 + bx - 1 = 0\]", r"\[x^2 + x + b = 0,\]", "have one root in common is"),
  opts(r"\(-\sqrt{2}\)", r"\(-i\sqrt{3}\)", r"\(i\sqrt{5}\)", r"\(\sqrt{2}\)"),
  ["B"], None)

q(43, "Matrices",
  p(r"Let \(\omega \ne 1\) be a cube root of unity and \(S\) be the set of all non-singular matrices of the form",
    r"\[\begin{bmatrix} 1 & a & b \\ \omega & 1 & c \\ \omega^2 & \omega & 1 \end{bmatrix},\]",
    r"where each of \(a\), \(b\), and \(c\) is either \(\omega\) or \(\omega^2\). Then the number of distinct matrices in the set \(S\) is"),
  opts("2", "6", "4", "8"),
  ["A"], None)

q(44, "Conic Sections",
  p(r"The circle passing through the point \((-1, 0)\) and touching the \(y\)-axis at \((0, 2)\) also passes through the point"),
  opts(r"\(\left(-\dfrac{3}{2}, 0\right)\)", r"\(\left(-\dfrac{5}{2}, 2\right)\)", r"\(\left(-\dfrac{3}{2}, \dfrac{5}{2}\right)\)", r"\((-4, 0)\)"),
  ["D"], None)

at(20)

q(45, "Limits and Derivatives",
  p(r"If", r"\[\lim_{x \to 0}\left[1 + x\ln(1 + b^2)\right]^{1/x} = 2b\sin^2\theta,\quad b \gt 0 \text{ and } \theta \in (-\pi, \pi],\]",
    r"then the value of \(\theta\) is"),
  opts(r"\(\pm\dfrac{\pi}{4}\)", r"\(\pm\dfrac{\pi}{3}\)", r"\(\pm\dfrac{\pi}{6}\)", r"\(\pm\dfrac{\pi}{2}\)"),
  ["D"], None)

q(46, "Integrals",
  p(r"Let \(f : [-1, 2] \to [0, \infty)\) be a continuous function such that \(f(x) = f(1 - x)\) for all \(x \in [-1, 2]\). Let \(R_1 = \displaystyle\int_{-1}^{2} x f(x)\,dx\), and \(R_2\) be the area of the region bounded by \(y = f(x)\), \(x = -1\), \(x = 2\), and the \(x\)-axis. Then"),
  opts(r"\(R_1 = 2R_2\)", r"\(R_1 = 3R_2\)", r"\(2R_1 = R_2\)", r"\(3R_1 = R_2\)"),
  ["C"], None)

q(47, "Relations and Functions",
  p(r"Let \(f(x) = x^2\) and \(g(x) = \sin x\) for all \(x \in \mathbb{R}\). Then the set of all \(x\) satisfying \((f \circ g \circ g \circ f)(x) = (g \circ g \circ f)(x)\), where \((f \circ g)(x) = f(g(x))\), is"),
  opts(r"\(\pm\sqrt{n\pi},\ n \in \{0, 1, 2, \ldots\}\)", r"\(\pm\sqrt{n\pi},\ n \in \{1, 2, \ldots\}\)",
       r"\(\dfrac{\pi}{2} + 2n\pi,\ n \in \{\ldots, -2, -1, 0, 1, 2, \ldots\}\)", r"\(2n\pi,\ n \in \{\ldots, -2, -1, 0, 1, 2, \ldots\}\)"),
  ["A"], None)

q(48, "Conic Sections",
  p(r"Let \((x, y)\) be any point on the parabola \(y^2 = 4x\). Let \(P\) be the point that divides the line segment from \((0, 0)\) to \((x, y)\) in the ratio \(1 : 3\). Then the locus of \(P\) is"),
  opts(r"\(x^2 = y\)", r"\(y^2 = 2x\)", r"\(y^2 = x\)", r"\(x^2 = 2y\)"),
  ["C"], None)

at(21)

q(49, "Continuity and Differentiability",
  p(r"If",
    r"\[f(x) = \begin{cases} -x - \dfrac{\pi}{2}, & x \le -\dfrac{\pi}{2} \\ -\cos x, & -\dfrac{\pi}{2} \lt x \le 0 \\ x - 1, & 0 \lt x \le 1 \\ \ln x, & x \gt 1, \end{cases}\]",
    "then"),
  opts(r"\(f(x)\) is continuous at \(x = -\dfrac{\pi}{2}\)", r"\(f(x)\) is not differentiable at \(x = 0\)",
       r"\(f(x)\) is differentiable at \(x = 1\)", r"\(f(x)\) is differentiable at \(x = -\dfrac{3}{2}\)"),
  ["A", "B", "C", "D"], None, multi=True)

q(50, "Probability",
  p(r"Let \(E\) and \(F\) be two independent events. The probability that exactly one of them occurs is \(\dfrac{11}{25}\) and the probability of none of them occurring is \(\dfrac{2}{25}\). If \(P(T)\) denotes the probability of occurrence of the event \(T\), then"),
  opts(r"\(P(E) = \dfrac{4}{5},\ P(F) = \dfrac{3}{5}\)", r"\(P(E) = \dfrac{1}{5},\ P(F) = \dfrac{2}{5}\)",
       r"\(P(E) = \dfrac{2}{5},\ P(F) = \dfrac{1}{5}\)", r"\(P(E) = \dfrac{3}{5},\ P(F) = \dfrac{4}{5}\)"),
  ["A", "D"], None, multi=True)

at(22)

q(51, "Conic Sections",
  p(r"Let \(L\) be a normal to the parabola \(y^2 = 4x\). If \(L\) passes through the point \((9, 6)\), then \(L\) is given by"),
  opts(r"\(y - x + 3 = 0\)", r"\(y + 3x - 33 = 0\)", r"\(y + x - 15 = 0\)", r"\(y - 2x + 12 = 0\)"),
  ["A", "B", "D"], None, multi=True)

q(52, "Relations and Functions",
  p(r"Let \(f : (0, 1) \to \mathbb{R}\) be defined by", r"\[f(x) = \frac{b - x}{1 - bx},\]",
    r"where \(b\) is a constant such that \(0 \lt b \lt 1\). Then"),
  opts(r"\(f\) is not invertible on \((0, 1)\)",
       r"\(f \ne f^{-1}\) on \((0, 1)\) and \(f'(b) = \dfrac{1}{f'(0)}\)",
       r"\(f = f^{-1}\) on \((0, 1)\) and \(f'(b) = \dfrac{1}{f'(0)}\)",
       r"\(f^{-1}\) is differentiable on \((0, 1)\)"),
  ["A"], None, multi=True)

at(23)

q(53, "Complex Numbers and Quadratic Equations",
  p(r"Let \(\omega = e^{i\pi/3}\), and \(a\), \(b\), \(c\), \(x\), \(y\), \(z\) be non-zero complex numbers such that",
    r"\[a + b + c = x\]", r"\[a + b\omega + c\omega^2 = y\]", r"\[a + b\omega^2 + c\omega = z.\]",
    r"Then the value of \(\dfrac{|x|^2 + |y|^2 + |z|^2}{|a|^2 + |b|^2 + |c|^2}\) is"),
  [], {"value": 3, "tolerance": 0}, None, status="BONUS",
  note="Official answer: marks to all (with \\(\\omega = e^{i\\pi/3}\\) the usual identity for a cube root of unity does not apply). For \\(\\omega = e^{2i\\pi/3}\\) the value would be 3; 3 is stored as the answer.")

q(54, "Complex Numbers and Quadratic Equations",
  p(r"The number of distinct real roots of \(x^4 - 4x^3 + 12x^2 + x - 1 = 0\) is"),
  [], {"value": 2, "tolerance": 0}, None)

q(55, "Differential Equations",
  p(r"Let \(y'(x) + y(x)g'(x) = g(x)g'(x)\), \(y(0) = 0\), \(x \in \mathbb{R}\), where \(f'(x)\) denotes \(\dfrac{d f(x)}{dx}\) and \(g(x)\) is a given non-constant differentiable function on \(\mathbb{R}\) with \(g(0) = g(2) = 0\). Then the value of \(y(2)\) is"),
  [], {"value": 0, "tolerance": 0}, None)

at(24)

q(56, "Matrices",
  p(r"Let \(M\) be a \(3 \times 3\) matrix satisfying",
    r"\[M\begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \\ 3 \end{bmatrix},\quad M\begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 1 \\ -1 \end{bmatrix},\quad \text{and}\quad M\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ 12 \end{bmatrix}.\]",
    r"Then the sum of the diagonal entries of \(M\) is"),
  [], {"value": 9, "tolerance": 0}, None)

q(57, "Vector Algebra",
  p(r"Let \(\vec{a} = -\hat{i} - \hat{k}\), \(\vec{b} = -\hat{i} + \hat{j}\) and \(\vec{c} = \hat{i} + 2\hat{j} + 3\hat{k}\) be three given vectors. If \(\vec{r}\) is a vector such that \(\vec{r} \times \vec{b} = \vec{c} \times \vec{b}\) and \(\vec{r} \cdot \vec{a} = 0\), then the value of \(\vec{r} \cdot \vec{b}\) is"),
  [], {"value": 9, "tolerance": 0}, None)

q(58, "Straight Lines",
  p(r"The straight line \(2x - 3y = 1\) divides the circular region \(x^2 + y^2 \le 6\) into two parts. If",
    r"\[S = \left\{\left(2, \frac{3}{4}\right), \left(\frac{5}{2}, \frac{3}{4}\right), \left(\frac{1}{4}, -\frac{1}{4}\right), \left(\frac{1}{8}, \frac{1}{4}\right)\right\},\]",
    r"then the number of point(s) in \(S\) lying inside the smaller part is"),
  [], {"value": 2, "tolerance": 0}, None)

paper.save()
